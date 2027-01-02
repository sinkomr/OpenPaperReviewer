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
- **Pace:** keep 25 reviews running at a time (set by Michael on 2027-01-02; it was 5 before). If there are any issues or refused starts, go down to 20 and stay there. Collect, archive and refill in larger groups, so that managing the run does not slow it down. In earlier batches the platform refused new sessions at about 27 to 29 running reviews.
- No deadline applies. The December cutoffs in the older files were for that week's usage limit.
- At the end there is no next batch to start. Report finished, skipped and failed counts and the total cost to Michael.

Still in force: nothing goes to the `reviews` branch and no per-paper branch is deleted without Michael's yes; stop and tell him if more than 10% of attempted papers fail.

If the reserves run out before 500 are finished, stop and tell Michael; more papers can be added from before 2025-06-21.

## Size, from the last two batches

Reviews averaged about $4 each in the recorded session cost, so about $2,000 for 500. About 2% to 5% of attempted papers were skipped, or 10 to 28 papers, against 45 reserves here.

## Check results

- First 50 finished reviews (T0001-T0049, T0051 and T0052, without T0038; 2027-01-02): 50 done, 1 skipped (T0038, a review article), 0 failed, all on attempt 1, no repairs, usage-limit stops, refused starts or lost messages; mean cost $4.05, max $5.39 (T0033). All 50 had a separate verification context. Citations: 85 of 634 unverified (13.4%), inside the 10-28% of the earlier batches; the highest share is T0051 (10 of 20). A keyword search of the review files found lookup rate limits or timeouts in five reviews: T0001, T0003, T0005 and T0004 on reference lookups, and T0033, where Zenodo limits left four figure source files unread. No review mentions HTTP 503 (corrected at the 100-review check: the T0029 match was the length 5.503 Å). About 22 reviews mention HTTP 403 from a publisher, and about 23 mention hosts blocked by the network settings. Session transcripts were not sampled. Judged fit to continue.
- Second 50 finished reviews (T0050, T0053-T0101 without T0068, and T0104; 2027-01-02): 50 done, 1 skipped (T0068, a theory paper), 0 failed, all on attempt 1, no repairs, usage-limit stops, refused starts or lost messages; mean cost $4.05, max $5.02 (T0091). All 50 had a separate verification context. Citations: 69 of 584 unverified (11.8%); the highest shares are T0090 (8 of 15), T0083 (10 of 19) and T0055 (11 of 21). A keyword search of the review files found no lookup rate limits or timeouts. 17 reviews mention 403, mostly publishers refusing access. Session transcripts were not sampled. Judged fit to continue.
- Third 50 finished reviews (everything finished after the second 50, up to T0152; 2027-01-02): 50 done, 0 skipped, 0 failed, all on attempt 1, no repairs, usage-limit stops, refused starts or lost messages; mean cost $4.39, max $6.83 (T0144). All 50 had a separate verification context. Citations: 44 of 638 unverified (6.9%), below the 10-28% of the earlier batches; the highest shares are T0145 (4 of 10) and T0137 (2 of 6). A keyword search of the review files found a lookup rate limit in one review, T0152, where Zenodo (HTTP 429) left one reference read as an abstract only. 17 reviews mention 403. Session transcripts were not sampled. Judged fit to continue.
- Fourth 50 finished reviews (everything finished from T0153 up to the 200th; 2027-01-02): 50 done, 2 skipped (T0178, T0203), 0 failed, all on attempt 1, no repairs or usage-limit stops; one refused start (T0219, below), which started on a later message; mean cost $3.96, max $5.38 (T0201). All 50 had a separate verification context. Citations: 62 of 600 unverified (10.3%); the highest shares are T0157 (12 of 22) and T0190 (6 of 14). A keyword search of the review files found lookup rate limits in three reviews: T0159 and T0196 (Crossref) and T0169 (a Zenodo download). 24 reviews mention 403. Of these 50, the 19 from T0185 on, run at up to 25 at a time, had 11.2% of citations unverified against 9.8% for the 31 before, and one of the three rate limits: too few to show a difference. Session transcripts were not sampled. Judged fit to continue.
- Fifth 50 finished reviews (T0185, T0204 and everything finished from T0207 up to the 250th; 2027-01-02): 50 done, 0 skipped, 0 failed, all on attempt 1, no repairs or usage-limit stops; no refused starts since T0219's, which is counted above; mean cost $4.06, max $6.78 (T0236). All 50 had a separate verification context. Citations: 70 of 659 unverified (10.6%); the highest shares are T0222 (10 of 20), T0216 (4 of 9) and T0214 (6 of 14). A keyword search of the review files found lookup rate limits in three reviews: T0215 (a publisher), T0219 (one reference) and T0247 (Zenodo, so its data record was not read). 11 reviews mention 403. Session transcripts were not sampled. Judged fit to continue.
- Sixth 50 finished reviews (T0252, T0253, T0255 and everything finished from T0258 up to the 300th; 2027-01-02): 50 done, 2 skipped (T0290, T0303), 0 failed, all on attempt 1, no repairs or usage-limit stops; no refused starts since T0219's; mean cost $4.12, max $5.95 (T0260). All 50 had a separate verification context. Citations: 56 of 631 unverified (8.9%); the highest shares are T0300 (14 of 27), T0271 (4 of 11) and T0253 (7 of 20). A keyword search of the review files found a lookup rate limit in one review, T0297 (some reference lookups). 18 reviews mention 403. Session transcripts were not sampled. Judged fit to continue.
- Seventh 50 finished reviews (T0276, T0305 and everything finished after the 300th up to the 350th; 2027-01-02): 50 done, 1 skipped (T0329), 0 failed, all on attempt 1, no repairs or usage-limit stops; no refused starts since T0219's; mean cost $4.19, max $7.00 (T0339). All 50 had a separate verification context. Citations: 74 of 611 unverified (12.1%); the highest shares are T0331 (10 of 14), T0322 (4 of 9), T0330 (4 of 11) and T0346 (4 of 12). A keyword search of the review files found lookup rate limits in four reviews: T0317, T0320 and T0330 (Zenodo data deposits, not read or not rechecked) and T0355 (bibliographic lookups, resolved on retry). 14 reviews mention 403. Session transcripts were not sampled. Judged fit to continue.

- 2027-01-02, 15:53 UTC: at 25 running, the start of T0219 was refused for a session limit (the session was created but did not start). Pace is now 20 at a time, as Michael set for this case.
