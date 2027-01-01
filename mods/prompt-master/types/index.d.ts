export type Phase =
  | { kind: 'idle' }
  | { kind: 'working' }
  // The box took the rewrite, `after`; `before` is what the person typed.
  | { kind: 'done'; before: string; after: string }
  // The rewrite did not go into the box; the band offers it instead.
  | { kind: 'ready'; text: string; note: string }

declare module 'claude-code' {
  interface PluginState {
    'prompt-master': { phase: Shaped<Phase> }
  }
}
