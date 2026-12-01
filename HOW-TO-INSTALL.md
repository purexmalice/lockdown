# How to install Lockdown

Lockdown is free. It walks you through locking down your phone, computer and main accounts, one small step at a time. Pick the section that matches what you use.

Fastest route for anything: paste the prompt (next section). It works in any AI chat and takes 30 seconds.

## Paste the prompt (ChatGPT, Claude, Gemini, any chat, and every phone)

1. Open `lockdown-prompt.txt` and copy everything in it.
2. Start a new chat in ChatGPT, Claude, Gemini, Copilot or whatever you use.
3. Paste it and send. It says hi and asks what phone and computer you have.

## On your phone

Phones can't install skills, so use the paste-in prompt above. Open `lockdown-prompt.txt` (or the page at electrichead.ai/get/lock), copy the text, and paste it into the chat app on your phone. You can do the whole thing from the phone.

## Claude app (desktop or web)

1. Download `lockdown.zip` and keep it as a zip. Don't unzip it.
2. In Claude, go to Customize > Skills.
3. Click the + button, then + Create skill, then Upload a skill.
4. Choose `lockdown.zip`. Make sure the Lockdown switch is on.
5. If Claude says code execution is off, go to Settings > Capabilities and turn on code execution and Create and edit files.
6. Start a new chat and type: "Lock down my phone."

On a work plan, the owner may have turned off custom skills. If you don't see the option, use the paste-in prompt.

## Claude Code

1. Unzip so the folder ends up at `~/.claude/skills/lockdown/SKILL.md`. From a terminal: `unzip lockdown.zip -d ~/.claude/skills`
2. Start a new session (Claude Code usually picks up new skills without one, but a new session is the safe move). If it still doesn't show, run `/reload-skills`.
3. Say "lock down my phone", or type `/lockdown`.

## ChatGPT (Skills)

Skills in ChatGPT is limited to some plans (OpenAI lists Business, Enterprise, Healthcare and Edu). If you don't see it, use the paste-in prompt instead.

1. In the left sidebar, click Plugins.
2. Open the Skills tab.
3. Click Add, then Upload from your computer.
4. Choose `lockdown.zip`.
5. Start a new chat and type: "Lock down my phone."

OpenAI's help page doesn't say which file types the upload takes, and we haven't confirmed that a zip is accepted. If the upload isn't accepted, or ChatGPT marks it Blocked or Needs Review, use the paste-in prompt.

## One rule, whichever way you go

Never type a password or a code into the chat. Lockdown will never ask for one.
