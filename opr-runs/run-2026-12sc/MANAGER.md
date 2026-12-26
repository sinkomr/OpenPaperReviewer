# Manager instructions: papers C0051 on

You manage the rest of this run: one Claude Code cloud session per paper, until 500 reviews are finished. C0001-C0050 are done. State lives in `manifest.tsv`, so the run survives restarts: always resume from it.

Work on branch `claude/project-thread-k93ihe` (draft PR 11). Below, `S` stands for `python3 -I batch/sessions.py --run run-2026-12sc`.

## Loop

1. `S next --max <step size>` lists rows to start, newest paper first, with each row's branch. It stops at 500 and moves on to reserves by itself when papers are skipped.
2. For each row, get the prompt with `S brief <row> --parent <your session id>` and start a session with exactly that text and nothing added:
   - repository `sinkomr/OpenPaperReviewer` at revision `8d82e00e8d8025fc80156177cf5bf4958cec46f4`, output branch as listed
   - sparse checkout of `plugin/skills/open-paper-reviewer` only, if the tool offers it
   - model `claude-sonnet-5-6`, effort `medium`, permission mode auto
   - environment `OpenPaperReviewer` (your own, if you were started there)
   - title `OPR run-2026-12sc <row> arXiv:<id> (0.2.4)`

   Then `S mark <row> running --session <id>`.
3. Each session messages you when it is done, skipped or failed. Read its cost from `get_session` (`external_metadata.usage.cost_usd`), run `S collect <row> --cost <usd>`, and archive that session once collected. `collect` validates the review and copies it into `reviews/`.
4. If `collect` reports problems, send that session one message listing them and collect again. A row gets one such repair and one fresh retry, then `S mark <row> failed --note "<reason>"`. Set a row back to `queued` for a retry.
5. After each round, run `S status`, commit `opr-runs/run-2026-12sc/` and push.

Steps, set by Michael on 2026-12-26: 2 papers (done), then a round of 20, then 30, then 40, then 50 at a time. Finish and collect each round before starting the next, and check it first for:

- sessions stopped or interrupted by a usage limit
- failed reviews, repairs and retries
- citation checking worse than in C0001-C0052 (`review.citation_verification` in `run.json`, and unverified entries in `citations.json`), or sessions reporting refused or throttled requests to arXiv, Crossref or publisher sites
- lost finish messages, or sessions that would not start

Report the result of each check to Michael. If a check finds a problem, do not go up a step; tell him what it was.

Check results:

- Round of 20 (C0053-C0073, 2026-12-26): 20 done, 1 skipped, 0 failed, no usage-limit stops, no repairs, no lost messages. Unverified citations 13.4% (33 of 247), against 10.1% in C0001-C0052. **Problem: arXiv lookups timed out or were rate-limited in 11 of 20 reviews, against 1 of the 52 before.** The sessions recovered by repeating the lookup or using Crossref or the paper itself. Held at 20.
- Test of 0.2.6 (C0074-C0083, run-2026-12sc-t026, 2026-12-26): 10 done, no repairs, no arXiv or Crossref limits in the scripts, 19.6% of citations unverified (21 of 107). See `../run-2026-12sc-t026/RESULTS.md`. Michael called it a qualified pass, and decided that these 10 count toward the 500 and that the rest continues on 0.2.6 once v0.2.6 is published.

## Rules

- Don't edit a review yourself and don't change the method during the run.
- Never commit PDFs or work folders.
- Nothing goes to the `reviews` branch, and no per-paper branch is deleted, without Michael's yes.
- If sessions stop on a usage limit, start nothing new, and schedule a message to yourself for just after the reset.
- Stop and tell Michael if more than 10% of attempted papers fail. There is no cost limit (Michael, 2026-12-26); still record the cost of every paper.
- Set a reminder for yourself while sessions run, in case a finish message is lost.

## At the end

Report finished, skipped and failed counts and the total cost. Offer copies without `00_extraction.md`, which the posting rules bar.

`manifest_subagents.tsv` and `stats_subagents.tsv` are the records of C0001-C0050 from `batch/run.py`. Don't use `batch/run.py` on this run any more.
