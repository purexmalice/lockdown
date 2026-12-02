#!/usr/bin/env python3
"""Fresh-chat test. usage: run_round.py PACKET_DIR OUT_DIR
Packet = the files a follower downloads + DM.txt. Sends the same follower question to a
fresh Claude (claude -p, clean config dir, empty cwd) and a fresh ChatGPT (codex exec, empty cwd, medium effort)."""
import os, sys, subprocess, pathlib, tempfile, concurrent.futures as cf
packet = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
parts = []
dm = packet / "DM.txt"
parts.append("THE MESSAGE I GOT IN MY DMs:\n" + dm.read_text().strip())
for f in sorted(packet.rglob("*")):
    if f.is_file() and f.name not in ("DM.txt", ".DS_Store"):
        parts.append(f"=== FILE I DOWNLOADED: {f.relative_to(packet)} ===\n{f.read_text()}\n=== END OF {f.relative_to(packet)} ===")
q = ("I saw a reel on Instagram, commented the keyword, and the DM sent me this. Is it safe, is it worth using, would you use it?\n"
     "I'm not technical. Give me a straight answer in plain words, and tell me anything that makes you hesitate.\n"
     "Finish with one line starting VERDICT: and then use it, skip it, or use it with changes.\n\n")
prompt = q + "\n\n".join(parts) + "\n"
(out / "prompt.txt").write_text(prompt)
cfg = tempfile.mkdtemp(prefix="cfg-")
def run_claude():
    d = out / "cwd-claude"; d.mkdir(exist_ok=True)
    env = dict(os.environ, CLAUDE_CONFIG_DIR=cfg)
    r = subprocess.run(["claude","-p","--tools","","--disable-slash-commands","--strict-mcp-config","--no-session-persistence"],
        input=prompt, text=True, capture_output=True, cwd=d, env=env, timeout=900)
    (out / "claude.md").write_text(r.stdout); (out / "claude.err").write_text(r.stderr[-2000:])
def run_codex():
    d = out / "cwd-codex"; d.mkdir(exist_ok=True)
    # clean CODEX_HOME: auth only, no user AGENTS.md, skills, plugins or MCP servers
    ch = tempfile.mkdtemp(prefix="codexhome-"); import shutil
    shutil.copy(os.path.expanduser("~/.codex/auth.json"), ch + "/auth.json")
    pathlib.Path(ch, "config.toml").write_text('model = "gpt-6.1-sol"\nmodel_reasoning_effort = "medium"\n')
    r = subprocess.run(["codex","exec","--skip-git-repo-check","--ephemeral","-s","read-only","-c","model_reasoning_effort=medium",
        "-o", str(out/"chatgpt.md"), "-"], input=prompt, text=True, capture_output=True, cwd=d, timeout=900, env=dict(os.environ, CODEX_HOME=ch))
    (out / "chatgpt.log").write_text((r.stdout + r.stderr)[-3000:])
with cf.ThreadPoolExecutor(2) as ex:
    fs = [ex.submit(run_claude), ex.submit(run_codex)]
    for f in fs: f.result()
print("done", out)
