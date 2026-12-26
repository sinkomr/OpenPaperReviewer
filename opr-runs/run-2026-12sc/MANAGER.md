# Manager instructions: papers C0051 on

You manage the rest of this run: one Claude Code cloud session per paper, until 500 reviews are finished. C0001-C0050 are done. State lives in `manifest.tsv`, so the run survives restarts: always resume from it.

Work on branch `claude/project-thread-k93ihe` (draft PR 11). Below, `S` stands for `python3 -I batch/sessions.py --run run-2026-12sc`.

## Loop

1. `S next --max <step size>` lists rows to start, newest paper first, with each row's branch. It stops at 500 and moves on to reserves by itself when papers are skipped.
2. For each row, get the prompt with `S brief <row> --parent <your session id>` and start a session with exactly that text and nothing added:
   - repository `sinkomr/OpenPaperReviewer` at revision `3a4b78a9d69875b0f2e65d4b72c147afee59889f` (v0.2.6; C0001-C0073 ran on 0.2.4, C0074-C0083 on the 0.2.6 test commit `afa2a75d`), output branch as listed
   - sparse checkout of `plugin/skills/open-paper-reviewer` only, if the tool offers it
   - model `claude-sonnet-5-6`, effort `medium`, permission mode auto
   - environment `OpenPaperReviewer` (your own, if you were started there)
   - title `OPR run-2026-12sc <row> arXiv:<id> (0.2.6)`

   Then `S mark <row> running --session <id>`.
3. Each session messages you when it is done, skipped or failed. Read its cost from `get_session` (`external_metadata.usage.cost_usd`), run `S collect <row> --cost <usd>`, and archive that session once collected. `collect` validates the review and copies it into `reviews/`.
4. If `collect` reports problems, send that session one message listing them and collect again. A row gets one such repair and one fresh retry, then `S mark <row> failed --note "<reason>"`. Set a row back to `queued` for a retry.
5. Work in groups to keep the manager's context small: about every 10 minutes, handle everything that has finished since the last check together (steps 3 and 4), refill, run `S status`, and commit `opr-runs/run-2026-12sc/` and push once per group. A finish message alone needs no action until then.

Steps, changed by Michael on 2026-12-26 (07:25 UTC, project chat): one round of 20 on the released 0.2.6, collected and checked in full. If it is clean, go straight to 50 running at once and refill as reviews finish. If it isn't, hold and report what went wrong. v0.2.6 was published on 2026-12-26. Check for:

- sessions stopped or interrupted by a usage limit
- failed reviews, repairs and retries
- citation checking worse than in C0001-C0052 (`review.citation_verification` in `run.json`, and unverified entries in `citations.json`), or sessions reporting refused or throttled requests to arXiv, Crossref or publisher sites
- lost finish messages, or sessions that would not start

Report the result of the check to Michael. While 50 are running, repeat it about every 50 finished reviews, and stop refilling if it finds a problem.

Check results:

- Round of 20 (C0053-C0073, 2026-12-26): 20 done, 1 skipped, 0 failed, no usage-limit stops, no repairs, no lost messages. Unverified citations 13.4% (33 of 247), against 10.1% in C0001-C0052. **Problem: arXiv lookups timed out or were rate-limited in 11 of 20 reviews, against 1 of the 52 before.** The sessions recovered by repeating the lookup or using Crossref or the paper itself. Held at 20.
- Test of 0.2.6 (C0074-C0083, run-2026-12sc-t026, 2026-12-26): 10 done, no repairs, no arXiv or Crossref limits in the scripts, 19.6% of citations unverified (21 of 107). See `../run-2026-12sc-t026/RESULTS.md`. Michael called it a qualified pass, and decided that these 10 count toward the 500 and that the rest continues on 0.2.6 once v0.2.6 is published.
- Round of 20 on 0.2.6 (C0084-C0103, 2026-12-26): 20 done, 0 skipped, 0 failed, no repairs, retries, usage-limit stops or lost messages; mean cost $3.77. No arXiv or Crossref limits in the reviews' own notes (all 20) or in the transcripts read (9 sessions, about 07:41-08:00 UTC, not the whole sessions); publisher sites returned HTTP 503 in C0090 and C0091. Unverified citations 28.0% (70 of 250), but 41 of the 70 are reference-list entries that C0095 recorded without opening; 13.9% (29 of 209) without those. Many of the others are on hosts the environment's network policy refuses, or have no open copy. Judged clean: on to 50 running at once from C0104.
- Start limit (2026-12-26 08:16-08:20 UTC): the platform refused to start C0133 with 27 reviews running, and C0135 with 29. The limit it hit is not named; about 30 sessions at once, this one included, fits both. A refused session keeps its prompt: when others have finished and been archived, send it one message to start it. Do not create a second session for the row. Stop creating at the first refusal.
- C0104-C0153 on 0.2.6 (2026-12-26): 48 done, 2 skipped, 0 failed, all on attempt 1, no repairs or usage-limit stops; 2 sessions refused at start (see Start limit), both recovered; mean cost $4.07. Citations: 86 of 560 unverified (15.4%), 33 of them in C0127 and C0140. That is above C0001-C0052 (10.1%) and below C0084-C0103 (28.0%). The review notes name no arXiv or Crossref limits, only publisher HTTP 503s in about 8 notes; session transcripts were not sampled. Judged fit to continue.
- C0154-C0203 on 0.2.6 (2026-12-26): 49 done, 1 skipped, 0 failed, all on attempt 1, no usage-limit stops or refused starts; mean cost $3.98, max $6.11. C0196 was archived by the manager by mistake before it had finished; it was reopened, finished and collected cleanly. Citations: 117 of 632 unverified (18.5%), 49 of them in C0190, C0154, C0161 and C0200. That is above C0001-C0052 (10.1%) and C0104-C0153 (15.4%), and close to the 0.2.6 test (19.6%). A keyword search of the review files found lookup limits mentioned in 2 reviews: C0191 left reference [38] unchecked (low priority), and C0200 matched all 23 identifiers in the end; about 7 lines name publisher HTTP 50x errors. Session transcripts were not sampled. Judged fit to continue.
- C0204-C0253 on 0.2.6 (2026-12-26): 49 done, 1 skipped (C0227), 0 failed, all on attempt 1, no usage-limit stops or refused starts; mean cost $4.00, max $6.02 (C0241). Citations: 69 of 556 unverified (12.4%), against 18.5% in C0154-C0203 and 10.1% in C0001-C0052. A keyword search of the review files found one lookup limit: in C0236 a Crossref search for notices pointing at one DOI was rate-limited and not completed. Several notes name hosts blocked by the network settings or publisher HTTP 503/403 errors. Session transcripts were not sampled. Judged fit to continue.
- C0254-C0303 on 0.2.6 (2026-12-26): 47 done, 3 skipped, 0 failed, all on attempt 1, no usage-limit stops or refused starts; mean cost $4.06, max $8.40 (C0283, a long session with 58 claims). Citations: 81 of 631 unverified (12.8%), against 12.4% in C0204-C0253 and 10.1% in C0001-C0052. A keyword search of the review files found lookup limits in one review: in C0265 Crossref rate-limited some lookups and nature.com returned HTTP 503. Some notes name hosts blocked by the network settings or publisher HTTP 503 errors. Session transcripts were not sampled. Judged fit to continue.
- C0304-C0353 on 0.2.6 (2026-12-26): 49 done, 1 skipped, 0 failed, all on attempt 1, no usage-limit stops or refused starts; mean cost $3.93, max $5.21 (C0352). Citations: 70 of 597 unverified (11.7%), against 12.8% in C0254-C0303 and 10.1% in C0001-C0052. A keyword search of the review files found no rate limiting; publisher HTTP 503 errors appear in nine reviews (C0309, C0320, C0324, C0326, C0327, C0330, C0345, C0347, C0350). Some notes name hosts blocked by the network settings. Session transcripts were not sampled. Judged fit to continue.
- C0354-C0403 on 0.2.6 (2026-12-26): 49 done, 0 skipped, 1 held back (C0378: a page-fetch helper ran on Haiku 5.5 with no effort shown, so `collect` refused it; awaiting Michael's decision), all on attempt 1; mean cost of the 49 done $3.94, max $5.82 (C0400). Citations: 134 of 616 unverified (21.8%), against 11.7% in C0304-C0353; 54 of the 134 are from C0368, which listed its paper's reference list as record lookups; without that review it is 80 of 551 (14.5%). A keyword search of the review files found a lookup rate limit in C0359 only and publisher HTTP 503 errors in six reviews (C0365, C0370, C0371, C0373, C0389, C0390). C0400's Phase 7 effort was corrected from "1.5" to medium by the session, inferred from inheritance, not read from a transcript. Session transcripts were not sampled. Judged fit to continue.
- C0404-C0453 on 0.2.6 (2026-12-26): 49 done, 1 skipped (C0431), 0 failed, all on attempt 1; mean cost $4.16, max $6.62 (C0404). Citations: 84 of 612 unverified (13.7%), against 14.5% in C0354-C0403 without C0368. A keyword search of the review files found lookup rate limits in C0427 and C0440, which left some references unchecked, and publisher HTTP 503 in nine reviews. C0430 is a withdrawn paper, reviewed as v1 with the withdrawal notice applied. Session transcripts were not sampled. Judged fit to continue.
- C0454-C0503 on 0.2.6 (2026-12-26): 48 done, 2 skipped (C0456, C0468), 0 failed, all on attempt 1; mean cost $4.02, max $6.58 (C0454). Citations: 100 of 619 unverified (16.2%), against 13.7% in C0404-C0453. A keyword search of the review files found a lookup rate limit in C0477, which left some DOIs unresolved, and publisher HTTP 503 in eleven reviews. Session transcripts were not sampled. Judged fit to continue.

## Rules

- Don't edit a review yourself and don't change the method during the run.
- Never commit PDFs or work folders.
- Nothing goes to the `reviews` branch, and no per-paper branch is deleted, without Michael's yes.
- If sessions stop on a usage limit, start nothing new, and schedule a message to yourself for just after the reset.
- Stop and tell Michael if more than 10% of attempted papers fail. There is no cost limit (Michael, 2026-12-26); still record the cost of every paper.
- Set a reminder for yourself while sessions run, in case a finish message is lost.

## At the end

Then start the condensed matter batch Michael asked for: follow `../run-2026-12cm/MANAGER.md`.

Report finished, skipped and failed counts and the total cost. Offer copies without `00_extraction.md`, which the posting rules bar.

`manifest_subagents.tsv` and `stats_subagents.tsv` are the records of C0001-C0050 from `batch/run.py`. Don't use `batch/run.py` on this run any more.
