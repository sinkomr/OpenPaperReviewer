# run-2027-01tm: 500 experimental topological materials papers

Michael asked for this batch on 2027-01-02, to be handed to the manager session. Newest papers first. Nothing has been started.

- **Papers:** `manifest.tsv`, rows T0001 on, in the order to run them. 500 finished reviews are wanted; T0501-T0545 are reserves that replace skipped papers. How they were chosen: `SELECTION.md`.
- **Reviewer:** claude-sonnet-5-6 at medium effort, one cloud session per paper.
- **Method:** OpenPaperReviewer 0.2.6, commit `3a4b78a9d69875b0f2e65d4b72c147afee59889f`, already pinned in `run.json`. It was the head of `main` on 2027-01-02.
- **Branch:** work on `claude/project-thread-wvtv8t`, not the branch named in the superconductor file. The thread that made the list pushes nothing more there once you start.

## Running it

Follow `../run-2026-12sc/MANAGER.md` (loop, collection, repairs, checks about every 50 reviews, rules), with these differences:

- `S` stands for `python3 -I batch/sessions.py --run run-2027-01tm`.
- Session titles: `OPR run-2027-01tm <row> arXiv:<id> (0.2.6)`.
- Commit `opr-runs/run-2027-01tm/` after each group.
- **Pace:** keep 5 reviews running at a time. That is the last pace Michael set (2026-12-27, for the condensed matter batch), carried over as a default; he has not set one for this batch. If he raises it, the platform refused new sessions at about 27 to 29 running reviews.
- No deadline applies. The December cutoffs in the older files were for that week's usage limit.
- At the end there is no next batch to start. Report finished, skipped and failed counts and the total cost to Michael.

Still in force: nothing goes to the `reviews` branch and no per-paper branch is deleted without Michael's yes; stop and tell him if more than 10% of attempted papers fail.

If the reserves run out before 500 are finished, stop and tell Michael; more papers can be added from before 2025-06-21.

## Size, from the last two batches

Reviews averaged about $4 each in the recorded session cost, so about $2,000 for 500. About 2% to 5% of attempted papers were skipped, or 10 to 28 papers, against 45 reserves here.
