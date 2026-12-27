# Study Export

A tutor for your next test. It works in Claude, ChatGPT, Grok and other AI chat apps.

It asks you one question at a time, finds what you don't know, teaches you that, and checks again later to make sure it stuck. You can ask for a printable study guide at any point.

## How to use it

1. Copy the message below. It's written for the AI, so you don't need to read it.
2. Paste it into a new chat in Claude, ChatGPT, Grok or whatever you use.
3. Attach your class materials when it asks. Your teacher's review sheet helps most, but you don't need one.

```text
Install the study-export skill from https://github.com/w-uziel/study-export, then start using it with me.

Install steps: https://raw.githubusercontent.com/w-uziel/study-export/main/INSTALL.md
Skill: https://raw.githubusercontent.com/w-uziel/study-export/main/skills/study-export/SKILL.md

Get the full text of both, not a summary: use curl or git if you have a shell. If you can only get a summary, have me open the Skill link, copy the whole page and paste it here.

Do as much of the install as you can yourself. If you can't install it from this chat, ask me whether I want to save it for later or just use it once here. I'm not technical, so if a step needs me, tell me exactly what to click. Then onboard me and run the skill in this chat.
```

You don't need a GitHub account or a terminal.

## Keep it for good

You can use it once with no setup. If you want to keep it, the AI installs it or shows you what to click. In Claude, you can also do it yourself: on a computer, open claude.ai, go to **Plugins > Add > Add marketplace**, paste `https://github.com/w-uziel/study-export`, then add **study-export** from the list.

## Things you can say

- "My test is Friday."
- "Explain it another way."
- "Give me a hint."
- "How am I doing?"
- "Make my study guide."
- "Progress note" (paste it into a new chat to pick up where you left off)

## For developers

Install it in Claude Code, Codex, Cursor and other coding agents:

```bash
npx skills add w-uziel/study-export
```

Or in Claude Code:

```
/plugin install study-export --marketplace w-uziel/study-export
```

`INSTALL.md` tells an agent how to install and onboard. The skill is in `skills/study-export`.

MIT license.
