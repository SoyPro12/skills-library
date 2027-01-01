# Prompt Master

A mod for Claude Code. It puts a **✨ Prompt Master** button above the prompt box. Type a rough prompt, press the button, and the better version replaces it in the box. Nothing is sent until you send it.

- **Undo** puts your own text back.
- If you keep typing while it works, your text is left alone and the new version is offered beside it.
- It reads the last few messages of the conversation, so "fix that" can become the thing you meant.
- It keeps your language, and leaves the name of a slash command as it is.
- `/prompt-master <rough prompt>` does the same from the keyboard.

Each press is one request to Claude on your own account. The model is Sonnet; the `model` option also takes `haiku` (faster) or `opus` (more careful).

## Install

In the Claude desktop app: press **+** next to the prompt box, choose **Plugins**, then **Add marketplace**, enter `SoyPro12/skills-library`, and add **prompt-master**.

In a terminal:

```
claude plugin install prompt-master --marketplace SoyPro12/skills-library
```

## Develop

```
claude plugin validate mods/prompt-master
claude plugin test mods/prompt-master
```

The rewriting instructions are in `hooks/rewrite.ts`. They were written for this mod; the idea comes from [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) (MIT).
