import { expect, test } from 'claude-code/testing'
import type { On } from 'claude-code'

import {
  buildPrompt,
  parseReply,
  recentConversation,
  splitDraft,
} from '../hooks/rewrite'

const BAND = {
  plugin: 'prompt-master',
  component: 'AbovePrompt',
  props: {
    hasSurvey: false,
    isCollapsed: false,
    isWorking: false,
    maxRows: 10,
    bodyColumns: 80,
    scroll: { offset: 0, bodyRows: 10 },
    view: {},
  },
} as const

const SURFACES = ['terminal', 'desktop', 'vscode', 'mobile'] as const

/** Stands for the engine: a prompt box, a model and a clipboard. */
const engine = (on: On, draft: string, reply = '<prompt>Better.</prompt>') => {
  const world = {
    box: draft,
    reply,
    takesFill: true,
    toasts: [] as string[],
    asked: [] as string[],
    copied: '',
    whileThinking: () => {},
  }

  on('prompt.read', () => ({
    value: { text: world.box, cursor: world.box.length },
  }))
  on('prompt.fill', (_, e) => {
    if (!world.takesFill) {
      return { isFilled: false, refusal: 'no_composer' as const }
    }

    world.box = e.text

    return { isFilled: true }
  })
  on('session.messages', () => ({
    value: [{ role: 'user', text: 'The login test is red.', toolUses: [] }],
  }))
  on('model.complete', (_, e) => {
    world.asked.push(e.prompt)
    world.whileThinking()

    return {
      value: {
        isAnswered: true as const,
        text: world.reply,
        usage: {
          input_tokens: 1,
          output_tokens: 1,
          cache_creation_input_tokens: 0,
          cache_read_input_tokens: 0,
        },
      },
    }
  })
  on('ui.toast', (_, e) => {
    world.toasts.push(e.text ?? '')

    return { value: undefined }
  })
  on('ui.copy', (_, e) => {
    world.copied = e.text

    return { value: { isCopied: true as const } }
  })
  on('command.register', () => ({ value: { command: 'prompt-master' } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('prompt.submit', (_, e) => ({ text: e.text }))

  return world
}

for (const surface of SURFACES) {
  test(`one press rewrites the draft, Undo puts it back: ${surface}`, async ($, on) => {
    const world = engine(on, 'fix it')
    const ui = await $.ui.mount({ ...BAND, surface })

    await ui.press({ key: 'improve' })
    expect(world.box).toBe('Better.')
    expect(world.asked[0]).toContain('The login test is red.')
    expect(world.asked[0]).toContain('<rough_prompt>\nfix it\n</rough_prompt>')

    await ui.press({ key: 'undo' })
    expect(world.box).toBe('fix it')
    expect(await ui.find({ key: 'undo' })).toBe(undefined)
    await ui.unmount()
  })
}

test('an empty box and a shell command ask nothing of the model', async ($, on) => {
  const world = engine(on, '  ')
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })

  await ui.press({ key: 'improve' })
  world.box = '!ls'
  await ui.press({ key: 'improve' })

  expect(world.asked.length).toBe(0)
  expect(world.toasts.length).toBe(2)
  expect(world.box).toBe('!ls')
  await ui.unmount()
})

test('after a second press Undo still goes back to the first text', async ($, on) => {
  const world = engine(on, 'fix it')
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })

  await ui.press({ key: 'improve' })
  world.reply = '<prompt>Even better.</prompt>'
  await ui.press({ key: 'improve' })
  expect(world.box).toBe('Even better.')
  await ui.press({ key: 'undo' })
  expect(world.box).toBe('fix it')
  await ui.unmount()
})

test('a slash command keeps its name', async ($, on) => {
  const world = engine(on, '/plan make login good')
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })

  await ui.press({ key: 'improve' })
  expect(world.box).toBe('/plan Better.')
  await ui.unmount()
})

test('a broken answer leaves the draft alone', async ($, on) => {
  const world = engine(on, 'fix it', '<prompt>Cut off in the mid')
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })

  await ui.press({ key: 'improve' })
  expect(world.box).toBe('fix it')
  expect(world.toasts[0]).toContain('unchanged')
  expect(await ui.find({ key: 'improve' })).toBeDefined()
  await ui.unmount()
})

test('text typed meanwhile is not overwritten', async ($, on) => {
  const world = engine(on, 'fix it')
  world.whileThinking = () => {
    world.box = 'fix it please'
  }
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })

  await ui.press({ key: 'improve' })
  expect(world.box).toBe('fix it please')
  await ui.press({ key: 'use' })
  expect(world.box).toBe('Better.')
  await ui.press({ key: 'undo' })
  expect(world.box).toBe('fix it please')
  await ui.unmount()
})

test('a box that refuses the text shows it with a Copy button', async ($, on) => {
  const world = engine(on, 'fix it')
  world.takesFill = false
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })

  await ui.press({ key: 'improve' })
  expect(await ui.find({ type: 'Text', text: /Better\./ })).toBeDefined()
  await ui.press({ key: 'copy' })
  expect(world.copied).toBe('Better.')
  await ui.unmount()
})

test('the command fills the box and never sends', async ($, on) => {
  const world = engine(on, '')
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })

  const ran = await $.command.run({
    command: 'prompt-master',
    args: 'fix it',
    origin: { kind: 'composer' },
    presentation: { isFullscreen: false, columns: 80 },
  })
  expect(world.box).toBe('Better.')
  expect(ran.text).toContain('Read it')
})

test('placeholders, context and slash commands', () => {
  const body = 'match this [Image #1] and [Pasted text #2 +40 lines]'
  expect(parseReply('<prompt>Match [Image #1].</prompt>', body)).toBe(
    'Match [Image #1].\n\n[Pasted text #2 +40 lines]',
  )
  expect(parseReply('no tags', body)).toBe(undefined)
  expect(splitDraft('/home/me/app is broken').lead).toBe('')
  expect(splitDraft('/plan').body).toBe('')
  expect(recentConversation([{ role: 'user', text: 'x'.repeat(9000) }]).length < 2000).toBe(true)
  expect(buildPrompt('hi', '')).toBe('<rough_prompt>\nhi\n</rough_prompt>')
})
