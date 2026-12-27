# Batch runs

Tools for running OpenPaperReviewer on many papers from one orchestrating Claude Code session. They are not part of the skill. The run's state lives in files under `opr-runs/<run>/`, so a run survives a usage-limit stop, a restart or a new session.

Read the run's `RUN_PLAN.md` first.

## Setup (once per container)

Set two names:

```bash
export RUN=run-2026-12
```

```bash
export ROOT=<your scratchpad>/opr-run
```

Pin the skill, download the papers and write the briefs (about 10 minutes for 110 papers). Run it again after a container restart: it skips what exists.

```bash
python3 -I batch/run.py --run $RUN prepare --root $ROOT --tool-version "$(claude --version 2>/dev/null | head -1 || echo unknown)"
```

## The loop

1. List what to start: `python3 -I batch/run.py --run $RUN next --root $ROOT --max 5` (add `--pilot` during the pilot). Each line is `run_id  phase  brief`.
2. For each line, start a background agent with model sonnet and effort high, with this prompt and nothing else:
   > Your full task brief is the file `<brief>`. Read it and follow it exactly.
   Then record it: `python3 -I batch/run.py --run $RUN mark <run_id> p06_running --agent <agent id>` (or `p7_running`).
3. When a Phases 0–6 agent finishes:
   - "SKIP: …" → `mark <run_id> skipped --note "<reason>"`;
   - "DONE" → `mark <run_id> p06_done`, and its Phase 7 is picked up by the next `next`.
4. When a Phase 7 agent finishes: `python3 -I batch/run.py --run $RUN check --root $ROOT <run_id>`. It validates the review, checks `run.json` against the pinned method and exports it. If it reports problems, send the Phase 7 agent one message listing them, then check again. If it still fails, mark the row `failed`.
5. After every 5 reviews: run `ledger` and `stats`, then commit and push `opr-runs/$RUN/`. If `stats` prints STOP, stop and tell the user.

## Usage limits and failures

- If agents stop on the usage limit, mark each `interrupted --phase p06|p7` and schedule a message to this session for just after the reset time the error gives. When it arrives, send each interrupted agent "Continue from where you stopped; your files are saved." and mark it running again.
- If an agent can't be resumed (for example after a container restart), start a fresh agent on the same brief with this added: "Earlier work is in the output and work folders; continue from the last complete phase."
- Each row gets one resume and one fresh retry; after that, mark it `failed`.
- Start nothing new while agents are interrupted.

## Rules for the orchestrator

- Don't discuss or change the method during a run. Agents receive the session's recent chat messages as context.
- Don't edit any review yourself; corrections go through the Phase 7 agent.
- Never commit PDFs or work folders. `check` exports only the review files.

## Quick human check

`human_check.py` builds a checking page for every Critical and Major issue in a run. For each issue the page shows the paper's abstract and plain-language summary, the claims the issue names (verbatim, with location and verdict), the reviewer's argument and full reasoning, and crops of the figures and tables it cites. The crops are found by caption, cut from the paper PDFs, and each links to its page. The reader marks every issue as real, overstated, not real or unsure.

```
python3 batch/human_check.py --reviews opr-runs/<run>/reviews --pdfs <folder of <id><version>.pdf> --out <folder outside the repo> --manifest opr-runs/<run>/manifest.tsv
```

The output (index.html, data.json, figs/) holds images cut from the papers. Like the PDFs, it stays out of the repository.
