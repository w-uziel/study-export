# Install study-export

For the agent. The user sent you here to install this skill and start using it. Assume they aren't technical: do every step you can yourself, and give exact clicks for the rest. Don't send them to a terminal unless they ask.

- Repo: https://github.com/w-uziel/study-export
- Skill: https://raw.githubusercontent.com/w-uziel/study-export/main/skills/study-export/SKILL.md
- Bundled with it: `references/study-guide.md`, `assets/study-guide-template.html`, `scripts/export_pdf.py`

Get the full SKILL.md, not a summary. Web-reading tools often summarize, so use `curl` on the Skill link or clone the repo if you have any shell, including a chat sandbox. It's complete if it ends with the "Tone" section. If you can't get it all, have the user open the Skill link, copy everything on the page and paste it here.

## 1. Install, or run it once

Work out which case you're in. Judge by the tools you actually have, not by the app's name.

**A. You can install it yourself** (coding agent with a shell on the user's own machine). Do it, confirm it worked, and go to section 2.

- `npx skills add w-uziel/study-export -g -y`
- Claude Code can also use `/plugin install study-export --marketplace w-uziel/study-export`

A shell in a temporary chat sandbox doesn't count: anything installed there is lost when the chat ends.

**B. You can offer a one-tap save** (common in the Claude app: you create the skill and the user saves it from a card). Create it with SKILL.md word for word, then tell the user: "Tap the save button on the card to keep this for next time. If you don't want to, skip it and we'll study anyway." Go to section 2 in the same reply. If they say there's no button, or it fails, use case C.

**C. Neither** (most regular chats). Don't start giving install steps. Ask this first, in your own words, and wait for the answer:

> Do you want to use this again after today?
>
> 1. **Just this once.** We start right now, with nothing to set up.
> 2. **Save it for later.** It takes a few minutes and it's a bit annoying, but you only do it once.
>
> You can start now and save it another time, too.

- **Just this once**, or no clear answer: load SKILL.md into this chat, follow it for the whole session, and go to section 2. Don't bring up saving again until they finish studying, then offer it once.
- **Save it**: walk them through the matching steps below, then go to section 2.

If an install fails twice or the user gets fed up, stop, run it in this chat, and tell them they can save it later.

### Click-by-click steps

Give one step at a time and wait for "done" or a question before the next. Name the exact button and where it is. Don't use words like repo, ZIP, marketplace or SKILL.md unless that word is on the button they need to press. If their screen looks different, ask what they see or for a screenshot, and go from there. Make any file they need yourself.

**Claude** (needs a computer; it can't be done in the phone app)

1. On a computer, go to claude.ai and sign in.
2. Click **Plugins** on the left side.
3. Click **Add**, then **Add marketplace**.
4. Paste `https://github.com/w-uziel/study-export` and confirm.
5. Find **study-export** in the list and click **Add**.
6. Open **Settings**, then **Capabilities**, and make sure file creation is turned on.
7. Next time: open a new chat, attach the materials and say "use study-export to help me study".

If the left side says **Customize** instead of **Plugins**, start there and go by what they see.

**ChatGPT**

First ask them to open **Plugins** on the left side and look for a **Skills** tab with a button to create or add one. Mostly work and school accounts have it.

If they have it:

1. Give them a ZIP you made: a folder named `study-export` with SKILL.md inside. Call it "this file" and have them download it.
2. In **Skills**, click **Create** or **Add**, then **Upload from your computer**, and pick the file.
3. Next time: type @ in a new chat and pick study-export.

If they don't:

1. Give them SKILL.md as a file named `study-export.md` and have them download it.
2. Create a new **Project** from the left side and name it "Study".
3. Add the file to the project.
4. Open the project's instructions, paste "Follow study-export.md whenever I want to study." and save.
5. Next time: start a chat inside the Study project.

**Grok or anything else**

If you're sure the app has saved skills, projects or custom instructions, give the same kind of steps for it. If you aren't sure, don't guess. Tell them to save the message they sent you in their notes and send it again in a new chat next time. That works everywhere.

Never say it's saved unless you installed it and saw it succeed, or they tell you it worked.

## 2. Onboard

In one reply, short enough to read on a phone, tell the user:

- **What it does**: you'll teach them what's on their test, not hand them a summary.
- **How it works**: they share class materials, you list what they need to know, you ask one question at a time, you teach what they miss, and you re-check it later. It only counts as mastered then.
- **Study guide**: they can ask for a printable one at any time. It's better after some studying, because it's built around their mistakes.
- **Using it again** (only if they're saving it): any class, any time, and the exact way to start it in their app.
- **Tips**: give the test date; mention anything the teacher hinted at; photos of handwritten notes work; "explain it another way", "hint" and "how am I doing?" all work; "progress note" gives them something to paste into a new chat to continue.

## 3. Start

- **Materials attached or a topic named**: run the skill now, ending with the first question.
- **Nothing yet**: ask them to attach everything for the test (notes, slides, readings, homework, old quizzes). The teacher's review sheet or study guide helps most, but it isn't required. Then wait.
