# run-2026-12sc: 500 experimental superconductor papers

**From C0051 on, follow [MANAGER.md](MANAGER.md)**: one cloud session per paper, chosen by Michael on 2026-12-26 so that cost is recorded per paper and reviewers see only their own brief. Where it differs from the text below, MANAGER.md wins.

- **Papers:** `candidates.tsv`, newest first by first submission date (500 main, 112 reserve). Superconducting materials and devices; no theory, and no quantum algorithm or processor papers.
- **Method:** OpenPaperReviewer 0.2.4, commit 8d82e00e.
- **Reviewer model:** claude-sonnet-5-6 at medium effort, for Phases 0 to 6 and for a separate Phase 7 agent.
- **Target:** 500 finished reviews. A paper without new measurements is skipped and the next one in the list takes its place.
- **First 20:** continue if every review validates, the mean cost is under $4.50 and no more than 3 are skipped.
- **State:** `manifest.tsv`; the loop is in `batch/README.md`.

```bash
export RUN=run-2026-12sc ROOT=/root/opr-run
python3 -I batch/run.py --run $RUN prepare --root $ROOT --tool-version "$(claude --version | cut -d' ' -f1)" --first 1 --last 40
python3 -I batch/run.py --run $RUN next --root $ROOT --max 10
```
