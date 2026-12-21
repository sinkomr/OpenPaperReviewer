"""Blinding audit: list every tool call a grader made that touched anything outside its own bundle folder.

Usage: audit_blinding.py <scratch_dir> <transcript.jsonl> [...]
Each transcript is a grader sub-agent's JSONL log. The grader's folder is found from its first prompt.
Prints one line per transcript: tool-call count, and any call that names a path outside the folder,
the key folder, the repository, or git.
"""
import json, re, sys

G = sys.argv[1].rstrip("/")
BAD = re.compile(r"grade01-key|key\.json|OpenPaperReviewer|opr-runs|opr-reviews|\bgit\b|run\.json|claims\.json|/root/\.claude|tasks/")
PATH = re.compile(r"(/(?:tmp|home|root|usr|etc|var|opt)[^\s\"'`;|&)<>]*)")
OKPATH = re.compile(r"^/(usr|etc|opt|var/lib)/|^/tmp/claude-0/s/\d+/scratchpad/grade0\d$")


def calls(path):
    for line in open(path, errors="replace"):
        try:
            o = json.loads(line)
        except Exception:
            continue
        msg = o.get("message") or {}
        c = msg.get("content")
        if isinstance(c, list):
            for b in c:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    yield b.get("name"), json.dumps(b.get("input"))
        elif isinstance(c, str) and msg.get("role") == "user":
            yield "_prompt", c


for t in sys.argv[2:]:
    own, n, flags, web = None, 0, [], set()
    for name, inp in calls(t):
        if name == "_prompt":
            m = re.search(re.escape(G) + r"/([0-9.]+)/", inp)
            if m and own is None:
                own = f"{G}/{m.group(1)}"
            continue
        n += 1
        for u in re.findall(r"https?://([^/\"\\\s]+)", inp):
            web.add(u)
        if BAD.search(inp):
            flags.append((name, inp[:200]))
            continue
        for p in PATH.findall(inp):
            if own and not p.startswith(own) and not OKPATH.search(p):
                flags.append((name, inp[:200]))
                break
    print(f"{(own or '?').split('/')[-1]}: {n} tool calls, {len(flags)} flagged, web hosts {sorted(web) or 'none'}")
    for name, inp in flags:
        print("    FLAG", name, inp)
