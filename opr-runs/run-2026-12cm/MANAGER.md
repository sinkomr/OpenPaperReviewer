# run-2026-12cm: 500 experimental condensed matter papers

Michael asked on 2026-12-26 for this batch to run after the superconductor batch (`run-2026-12sc`), newest papers first, to make use of the weekly usage limit that resets at **2026-12-27 10:00 UTC (05:00 New York)**.

- **Papers:** `manifest.tsv`, rows M0001 on, in the order to run them. 500 finished reviews are wanted; the rows after M0500 are reserves that replace skipped papers.
- **Reviewer:** claude-sonnet-5-6 at medium effort, one cloud session per paper.
- **Method:** the released OpenPaperReviewer 0.2.6, the same commit as the rest of `run-2026-12sc`.

## Before the first paper

1. Wait until `run-2026-12sc` has 500 finished reviews and nothing running or queued for retry.
2. Pin the method. `run.json` here has no commit yet, because 0.2.6 was not published when the list was made. `brief` and `collect` fail until it is set. Once `run-2026-12sc/run.json` holds the released 0.2.6 commit:

   ```bash
   python3 -I -c "import json; a=json.load(open('opr-runs/run-2026-12sc/run.json')); p='opr-runs/run-2026-12cm/run.json'; b=json.load(open(p)); assert a['method_version']=='0.2.6'; b.update({k:a[k] for k in ('method_version','commit','commit_full')}); open(p,'w').write(json.dumps(b,indent=2)+'\n')"
   ```

   If that file records the pin another way, copy the released commit by hand.

## Running it

Follow `../run-2026-12sc/MANAGER.md` (loop, collection, repairs, checks after each round, rules), with these differences:

- `S` stands for `python3 -I batch/sessions.py --run run-2026-12cm`.
- Session titles: `OPR run-2026-12cm <row> arXiv:<id> (0.2.6)`.
- Check out the commit in this folder's `run.json`, not the one named in that file.
- Pace, set by Michael on 2026-12-26 for both batches: one round of 20 on 0.2.6 (in the superconductor batch), then a rolling 50 if that round is clean, handling finished reviews in groups about every 10 minutes. This batch carries on at that pace; it does not start again at 20.
- **Status, 2026-12-30: 508 reviews done; start no more.** 28 skipped, 0 failed, 52 not started. Eight paused reviews were asked to resume at Michael's request (2026-12-27): M0431, M0432, M0433 and M0435 finished; M0426, M0429, M0430 and M0434 were blocked by a permission check, and with Michael's approval were restarted in new sessions on 2026-12-30 and finished. All 508 reviews are on the `reviews` branch (last 4 posted 2027-01-02 with Michael's yes).
- Carry on until 500 reviews are done (Michael, 2026-12-27, after the weekly limit reset). This replaces the earlier rule to start nothing after 2026-12-27 09:15 UTC. Keep 5 reviews running at a time.

The list was sorted from titles and abstracts only, so some papers will be skipped as not experimental. That is expected and is not a failure.
