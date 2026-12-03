# Lockdown

A free AI guide that walks you through securing your phone, computer and email, one small step at a time: updates, two-step sign-in, passkeys, a password manager and SIM-swap protection. No tech skills needed. Works in ChatGPT, Claude or any chat.

It's plain text. An agent that can use your computer does the settings with you. A plain chat walks you through them and you click each one. Either way it never asks for your passwords and never needs them.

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
- It never signs in for you or types your passwords and codes. In a plain chat you do each step yourself. With an agent that can use your computer, it does the clicking and you do the passwords, codes and payments.

## Install

Best route: use an agent (Codex or Claude Code). Drop `lockdown.zip` into it and say "Install the lockdown skill from lockdown.zip for me." It does the install itself. Then say "lock down my phone." If your agent can use your computer, it opens each settings screen and does the steps with you. You type your own passwords and codes.

Get an agent: [Codex in the ChatGPT desktop app](https://chatgpt.com/download) or [Claude Code in the Claude desktop app](https://claude.com/download).

No agent yet? Copy `lockdown-prompt.txt`, paste it into any chat and send. A chat can walk you through it, but you'll click every step yourself. That's also the version for your phone.

Full steps are in [HOW-TO-INSTALL.md](HOW-TO-INSTALL.md).

## Works on

| AI | Status |
| --- | --- |
| Claude (app and Claude Code) | Tested as a skill, using Claude through the command line. Upload in the Claude app follows Anthropic's help page but nobody here clicked through it on every plan |
| ChatGPT | Tested with the paste-in prompt, using OpenAI's GPT models outside the ChatGPT app. Skills upload exists on some plans, and we haven't confirmed it accepts the zip |
| Gemini | Partly tested with the paste-in prompt, on small free-tier models. It worked, but it slipped on some rules in every run (skipped a recovery-copy step, stacked steps). Use it, and say "one step at a time" if it rushes |
| Any other AI chat | Should work with the paste-in prompt. Not tested |
| Phones | Use the paste-in prompt. Phones can't install skills, and computer use works on a computer, not a phone |
| Grok | Not supported. We couldn't get a test through |

Menus change. If a path in a step doesn't match what you see, Lockdown tells you to use the search bar in Settings. Where we couldn't confirm a carrier's menu, it says so and sends you to the carrier's help or a phone call.

## Sources

Every menu path and carrier step is listed with its official page in [SOURCES.md](SOURCES.md). Anything we couldn't confirm is marked UNVERIFIED.

## Check it

`python3 tests/check.py` confirms the skill and the paste-in prompt both still carry the safety rules.

## License

MIT. See [LICENSE](LICENSE).

Made by Electric Head. electrichead.ai/get/lock
