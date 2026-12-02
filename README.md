# Lockdown

A free AI guide that walks you through securing your phone, computer and email, one small step at a time: updates, two-step sign-in, passkeys, a password manager and SIM-swap protection. No tech skills needed. Works in ChatGPT, Claude or any chat.

It's plain text. Your AI walks you through it, it never asks for your passwords and never needs them, and you change every setting yourself.

## Who made this

Electric Head, electrichead.ai. It's free. Every word is public in this repo.

## What it does

You tell it your phone, computer and email. Then it gives you one step per message, and waits until you say "done".

1. Update your phone, and turn on automatic updates.
2. Update your computer, and turn on automatic updates.
3. Update your browser.
4. Set up passkeys (sign in with your face, fingerprint or screen lock).
5. Turn on two-step sign-in for your email, with a safe way back in if you lose your phone.
6. Set up a password manager, using the free one already on your phone.
7. Ask your phone carrier for a PIN and port-out protection, which makes a SIM swap harder.
8. Learn the scam-text rules in one short message.

At the end you get a checklist of what's done and what you skipped.

## What it doesn't do

- It never asks for your passwords, codes or PINs. If you paste one by mistake, it tells you what to do next.
- It can't fix problems inside your bank's or an app's own security. Those get fixed by the company, through updates.
- It can't make you safe. It makes the common attacks harder. No single setting stops a SIM swap or a scam by itself.
- It doesn't sign in for you, click anything for you or look at your accounts. You do each step yourself.

## Install

Fastest route for any AI: copy `lockdown-prompt.txt`, paste it into a new chat, and send. That's it.

| Where | Fastest route |
| --- | --- |
| Claude app (desktop or web) | Customize > Skills > + > Create skill > Upload a skill > `lockdown.zip` |
| Claude Code | `unzip lockdown.zip -d ~/.claude/skills`, then say "lock down my phone" |
| ChatGPT | Paste `lockdown-prompt.txt` into a new chat. (Skills upload exists on some plans, steps in HOW-TO-INSTALL.md) |
| Gemini, Copilot, any other chat | Paste `lockdown-prompt.txt` |
| Your phone | Paste `lockdown-prompt.txt` into the chat app |

Full steps are in [HOW-TO-INSTALL.md](HOW-TO-INSTALL.md).

## Works on

| AI | Status |
| --- | --- |
| Claude (app and Claude Code) | Tested as a skill, using Claude through the command line. Upload in the Claude app follows Anthropic's help page but nobody here clicked through it on every plan |
| ChatGPT | Tested with the paste-in prompt, using OpenAI's GPT models outside the ChatGPT app. Skills upload exists on some plans, and we haven't confirmed it accepts the zip |
| Gemini | Partly tested with the paste-in prompt, on small free-tier models. It worked, but it slipped on some rules in every run (skipped a recovery-copy step, stacked steps). Use it, and say "one step at a time" if it rushes |
| Any other AI chat | Should work with the paste-in prompt. Not tested |
| Phones | Use the paste-in prompt. Phones can't install skills |
| Grok | Not supported. We couldn't get a test through |

Menus change. If a path in a step doesn't match what you see, Lockdown tells you to use the search bar in Settings. Where we couldn't confirm a carrier's menu, it says so and sends you to the carrier's help or a phone call.

## Sources

Every menu path and carrier step is listed with its official page in [SOURCES.md](SOURCES.md). Anything we couldn't confirm is marked UNVERIFIED.

## Check it

`python3 tests/check.py` confirms the skill and the paste-in prompt both still carry the safety rules.

## License

MIT. See [LICENSE](LICENSE).

Made by Electric Head. electrichead.ai/get/lock
