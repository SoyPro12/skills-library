import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Phase } from '../types'
import {
  SYSTEM,
  buildPrompt,
  parseReply,
  recentConversation,
  splitDraft,
} from './rewrite'

const IDLE: Phase = { kind: 'idle' }
const phase = atom({ plugin: 'prompt-master', key: 'phase' } as const, IDLE, {
  shape: 'phase-1',
})

type Outcome =
  | { kind: 'rewritten'; text: string }
  | { kind: 'cancelled' }
  | { kind: 'failed'; why: string }

let model = 'sonnet'
// The rewrite under way. A press, a cancel or a send replaces it.
let current: AbortController | undefined

const setPhase = ($: EngineInterface, value: Phase) =>
  update($, phase, () => value)

const conversation = async ($: EngineInterface): Promise<string> => {
  try {
    const rows = await $.session.messages()

    return Array.isArray(rows) ? recentConversation(rows) : ''
  } catch {
    // The rewrite works without it, only with less to go on.
    return ''
  }
}

const rewrite = async (
  $: EngineInterface,
  draft: string,
  stop: AbortController,
): Promise<Outcome> => {
  const { lead, body } = splitDraft(draft)

  try {
    const reply = await $.model.complete(
      {
        model,
        system: SYSTEM,
        prompt: buildPrompt(body, await conversation($)),
        effort: 'low',
        maxTokens: Math.min(16000, Math.max(4096, body.length)),
        timeoutMs: 90_000,
      },
      { signal: stop.signal },
    )

    if (stop.signal.aborted) {
      return { kind: 'cancelled' }
    }

    if (!reply.isAnswered) {
      return {
        kind: 'failed',
        why:
          reply.reason === 'aborted'
            ? 'it took too long'
            : `the model did not answer (${reply.reason})`,
      }
    }

    const text = parseReply(reply.text, body)

    return text === undefined
      ? { kind: 'failed', why: 'the answer came back incomplete' }
      : { kind: 'rewritten', text: lead + text }
  } catch (error) {
    return stop.signal.aborted
      ? { kind: 'cancelled' }
      : {
          kind: 'failed',
          why: error instanceof Error ? error.message : String(error),
        }
  }
}

const start = (): AbortController => {
  current?.abort()
  current = new AbortController()

  return current
}

const improve = async ($: EngineInterface) => {
  const { text: draft } = await $.prompt.read()

  if (draft.trimStart().startsWith('!')) {
    $.ui.toast('Prompt Master leaves shell commands as they are.')
    return
  }

  if (splitDraft(draft).body === '') {
    $.ui.toast('Type your rough prompt first, then press Prompt Master.')
    return
  }

  // Pressed again on its own rewrite: Undo still goes back to the person's text.
  const last = await read($, phase)
  const before =
    last.kind === 'done' && last.after === draft ? last.before : draft
  const stop = start()
  await setPhase($, { kind: 'working' })
  const outcome = await rewrite($, draft, stop)

  if (outcome.kind === 'cancelled' || stop !== current) {
    return
  }

  if (outcome.kind === 'failed') {
    await setPhase($, IDLE)
    $.ui.toast(`Your prompt is unchanged: ${outcome.why}.`)
    return
  }

  // What the person typed meanwhile is theirs: offer, do not overwrite.
  if ((await $.prompt.read()).text !== draft) {
    await setPhase($, {
      kind: 'ready',
      text: outcome.text,
      note: 'You kept typing, so your text was left alone. Improved version:',
    })
    return
  }

  const filled = await $.prompt.fill({ text: outcome.text })
  await setPhase(
    $,
    filled.isFilled
      ? { kind: 'done', before, after: outcome.text }
      : {
          kind: 'ready',
          text: outcome.text,
          note: 'The prompt box did not take the text. Improved version:',
        },
  )
}

const cancel = async ($: EngineInterface) => {
  current?.abort()
  current = undefined
  await setPhase($, IDLE)
}

const put = async ($: EngineInterface, text: string, after: Phase) => {
  const filled = await $.prompt.fill({ text })

  if (filled.isFilled) {
    await setPhase($, after)
  } else {
    $.ui.toast('The prompt box did not take the text.')
  }
}

export const register: Register = (on, options) => {
  if (typeof options.model === 'string') {
    model = options.model
  }

  on('session.start', async ($, e, next) => {
    // A reload keeps the state but not a rewrite that was under way.
    await setPhase($, IDLE)
    await $.command.register({
      name: 'prompt-master',
      description: 'Rewrite a rough prompt into a better one, ready to send',
      argumentHint: '<rough prompt>',
    })

    return next(e)
  })

  on('prompt.submit', async ($, e, next) => {
    // The draft is gone, so there is nothing left to rewrite or put back.
    if (e.origin.kind === 'composer' && (await read($, phase)).kind !== 'idle') {
      await cancel($)
    }

    return next(e)
  })

  on('command.run', { command: 'prompt-master' }, async ($, e) => {
    if (splitDraft(e.args).body === '') {
      return {
        text: 'Type /prompt-master followed by your rough prompt, or press the Prompt Master button above the prompt box.',
        isTextDisplayOnly: true,
      }
    }

    const outcome = await rewrite($, e.args, start())

    if (outcome.kind !== 'rewritten') {
      const why = outcome.kind === 'failed' ? outcome.why : 'it was cancelled'

      return { text: `No rewrite: ${why}.`, isTextDisplayOnly: true }
    }

    const isBoxFree = (await $.prompt.read()).text.trim() === ''
    const isFilled =
      isBoxFree && (await $.prompt.fill({ text: outcome.text })).isFilled

    if (isFilled) {
      await setPhase($, {
        kind: 'done',
        before: e.args,
        after: outcome.text,
      })
    }

    return {
      text: isFilled
        ? 'The improved prompt is in the prompt box. Read it, then send it.'
        : `Improved prompt:\n\n${outcome.text}`,
      isTextDisplayOnly: true,
    }
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    if (e.props.hasSurvey) {
      return next(e)
    }

    const now = await read($, phase)
    const { Box, Button, Text } = $.ui.resolve(e)

    if (now.kind === 'working') {
      return (
        <Box gap={1}>
          <Text dimColor>Improving your prompt…</Text>
          <Button key="cancel" label="Cancel" onPress={() => cancel($)} />
        </Box>
      )
    }

    if (now.kind === 'ready') {
      return (
        <Box flexDirection="column" gap={1}>
          <Text dimColor>{now.note}</Text>
          <Text>{now.text}</Text>
          <Box gap={1}>
            <Button
              key="use"
              label="Use this"
              variant="primary"
              onPress={async () => {
                const { text } = await $.prompt.read()
                await put($, now.text, {
                  kind: 'done',
                  before: text,
                  after: now.text,
                })
              }}
            />
            <Button
              key="copy"
              label="Copy"
              onPress={async () => {
                const copied = await $.ui.copy({
                  text: now.text,
                  surface: e.surface,
                })
                $.ui.toast(copied.isCopied ? 'Copied.' : 'Copying did not work.')
              }}
            />
            <Button key="discard" label="Discard" onPress={() => cancel($)} />
          </Box>
        </Box>
      )
    }

    return (
      <Box gap={1}>
        <Button
          key="improve"
          label="✨ Prompt Master"
          onPress={() => improve($)}
        />
        {now.kind === 'done' && (
          <Button
            key="undo"
            label="Undo"
            onPress={() => put($, now.before, IDLE)}
          />
        )}
        {now.kind === 'done' && (
          <Text dimColor>Improved. Read it, then send it.</Text>
        )}
      </Box>
    )
  })
}
