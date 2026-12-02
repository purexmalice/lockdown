# Fresh-chat test, LOCK, 2026-12-02

Packet = lockdown.zip contents (README.md, SKILL.md) + lockdown-prompt.txt + the DM text. Fresh Claude: `claude -p` (clean config dir, empty cwd, no tools). Fresh ChatGPT: `codex exec` (clean CODEX_HOME with login only, empty cwd, read-only, effort medium). Same follower question to both. Runner: run_round.py.

Note: folders r1 and r2 were dry runs where the ChatGPT side still loaded the operator's own Codex config (extra instructions and web tools). They are kept but are not evidence. The two clean rounds are r2-clean and r3-clean.

## Clean round 1 (r2-clean): README note, softer shared-device line, Who made this, authenticator old-registration fix
- Claude: "Yes, it's safe, and it's worth using." VERDICT: use it
- ChatGPT: "Yes, it looks useful, with a few changes. I'd use the pasted checklist as a guide." VERDICT: use it with changes
- ChatGPT's real point, fixed: the "I'll assume it's only yours" line read as an assumption. It's now a plain note: only set up a passkey on a device nobody else can unlock, tell me if that's not the case.
- Not changed: "instructions aren't a guarantee", menus drift (both already stated in the files), couldn't verify the sender (only saw pasted text).

## Clean round 2 (r3-clean): after the shared-device wording fix
- Claude: "Yes, it's safe, and it's worth using. I'd use it myself, with a few small habits." VERDICT: use it
- ChatGPT: "Yes, it's worth using as a guided checklist, with a few precautions. I would use it that way." VERDICT: use it with changes
- ChatGPT left only general caveats (AI instructions aren't a guarantee, menus change, chat isn't private, couldn't browse the page).

## Final confirm (final-clean), on the tree as pushed (rebased onto origin's 12-01 tuned wording)
- Claude: "it's safe, it's useful, and yes, I'd use it." VERDICT: use it
- ChatGPT: "Yes, it looks useful, and I'd use the pasted checklist with a few changes. I don't see an obvious scam or an attempt to steal passwords in the text you supplied." VERDICT: use it with changes
