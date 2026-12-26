# OPR 0.2.3: where the cost goes and how to cut it

2026-12-19. Fable 5.2 sub-agent at medium effort, read-only pass. AI-generated; no person has checked it.

**Labels.** [data] = read from the named file. [calc] = my arithmetic, shown. [spec] = judgement, with its assumption and how sensitive the conclusion is to it.

**Short names.** MAN = `manifest.tsv`; GR = `grading-v01-vs-v023/` (REPORT.md, grades/, key.json); CT = `cost_test/README.md`; PR = `opr-reviews/PROCESS_REVIEW.md`; SU = `opr-reviews/SCALE_UP_REVIEW.md`; MC, S1, S2, S2R = the reports in `opr-reviews/comparison/`; LEDGER = `opr-runs/run-2026-12/ledger.tsv` (0.2.0 pilot); REV = the 131 folders under `reviews/`.

**SESS** = the `result` events of three 0.2.3 session records, which I read with the session tools: S0060 ($4.75, cheapest), S0038 ($7.53, median), S0003 ($11.50, dearest). They are not in the repository. Each gives token totals for the whole session and for the main agent alone, so the Phase 7 sub-agent is the difference. Prices used: Sonnet 5.5 at $10/MTok output, $0.10 cache read, $2.50 cache write (5 min), $4.00 cache write (1 h). These reproduce each session's recorded cost to the cent [calc].

---

## 1. Answer first

**The changes I can defend bring the mean from $7.65 to about $5.6 (range $5.1–6.2), not to $5.** Getting to $5 or below needs medium effort, which has never been run on 0.2.x and must be tested first.

| # | Change | Saving alone | Changes verdicts? | Needs a graded test? |
|---|---|---|---|---|
| A | Hold the Phase 7 sub-agent to its stated scope | $0.8–1.2 | Slightly (fewer low-stakes checks) | Yes |
| B | Start review sessions with a lean tool set (89k tokens of fixed context per call today) | $0.3–0.65 | No | No |
| C | Finish in 3 calls instead of 7–12; no wait loops | $0.2–0.4 | No | No |
| D | Stop writing what a script or a static table can supply | $0.2–0.4 | No, by construction | Rides on A's test |
| E | Medium effort | $1.4–2.2 after A–D | Possibly | **Yes, before any use** |

- [calc] **Combined A–D: $1.4–2.5**, a little under the $1.5–2.65 that adding the rows gives. A and B both remove cache reads on Phase 7 calls: if A cuts those calls by 40%, B's Phase 7 part falls by 40% (up to $0.14). D's tokens are disjoint from A's (main agent against sub-agent). Midpoint: $7.65 − $2.0 ≈ **$5.6**; range $5.1–6.2.
- [calc] **The $10 ceiling.** 6 of 131 reviews cost over $10; the maximum is $11.50 (MAN). In S0003 the Phase 7 sub-agent alone cost $5.50 (SESS). A–C save most on exactly these papers, so the ceiling should hold after A. [spec] This rests on one expensive session.
- [spec] **E is the only single lever that reaches $5, and the one with the weakest accuracy argument.** I list it for a test, not for adoption.

**Main gap in the data:** there is no per-call token log for 0.2.3. The split below comes from three sessions. See section 2.

---

## 2. Where the money goes in 0.2.3

### Whole run

- [data] 131 reviews, $1,001.80, mean $7.65, median $7.53, 10–90% range $5.78–9.54 (MAN). The 19 skipped papers cost $0.37 each, $7.05 in all.
- [calc] Cost against claim count over the 131: cost ≈ $5.28 + $0.060 × claims, r = 0.36 (MAN, `claims.json`). Under v0.1 it was $3.37 + $0.093 × claims, r = 0.51 (PR). **About 70% of a 0.2.3 review's cost is now fixed overhead**, so trimming per-claim work buys little.
- [calc] Redo papers cost $8.26 (n = 24) against $7.51 for new ones (n = 107) (MAN).

### By agent, three sessions [data: SESS; calc: prices above]

| | S0060 | S0038 | S0003 |
|---|---|---|---|
| Session total | $4.75 | $7.52 | $11.54 |
| Main agent, Phases 0–6 | $3.05 (64%) | $4.22 (56%) | $5.90* (51%) |
| Phase 7 sub-agent | $1.42 (30%) | $2.75 (37%) | $5.50 (48%) |
| Main agent after Phase 7 (check, commit, push, report) | $0.28 | $0.55 | in * , plus $0.14 for two stray wake-ups |
| Main-agent calls, Phases 0–6 / after | 42 / 7 | 54 / 12 | 77 in all |
| Main context at end of Phase 6 | 307k | 382k | 424k |
| Cache written by the sub-agent | 162k | 217k | 365k |

\* S0003's main agent waited for Phase 7 inside its turn with a wait loop, so its waiting and finishing cannot be separated.

- [calc] **Phase 7 is what separates a cheap paper from a dear one.** Its cost spans 3.9× across the three ($1.42 to $5.50); the main agent's spans 1.9×. In the 0.2.0 pilot the same split was $4.86 + $2.67 over 17 papers (LEDGER), so Phase 7 is 35–40% of a typical review.
- [calc] **The "about forty actions" budget is not being met.** The S0038 sub-agent read 14.6M cached tokens. Its context cannot have exceeded about 300k (217k written plus its starting context), so it made at least 49 calls, and about 75–85 if its context grew evenly. The same arithmetic gives about 35 calls for S0060 and about 115 for S0003. [spec] The even-growth assumption could be off by 30% either way; the lower bounds do not depend on it.

### By token type [data: SESS]

| | S0060 | S0038 | S0003 |
|---|---|---|---|
| Cache reads | $1.66 (35%) | $3.19 (42%) | $5.49 (48%) |
| Cache writes | $1.41 (30%) | $1.86 (25%) | $2.35 (20%) |
| Output | $1.68 (35%) | $2.47 (33%) | $3.69 (32%) |
| of which thinking | $0.71 | $1.21 | $1.91 |

- [data] **Every main-agent call starts from 89k tokens** before the paper is touched: `first_request_input_tokens` is 89,280 to 89,401 in all three sessions, of which 66,468 is a cached prefix (system prompt and 61 tool schemas) and about 23k is session start-up (skill listing, connector instructions, brief).
- [calc] In S0038 that base was re-read on 66 main calls: 66 × 89k × $0.10/M = $0.59, or 8% of the review, before counting the sub-agent's own base.
- [calc] **Written review files are a small part of output.** A review folder holds 222 kB (REV mean). Less `claims.json`, which the script builds, that is about 195 kB, or roughly 50k tokens, against 247k output tokens in S0038. Thinking is 121k (49%). The remaining 75k or so is tool calls, edits and commentary.
- [calc] **Main agent, S0038, Phases 0–6:** output $1.69 (thinking $0.82), cache writes $1.26, cache reads $1.27. The main agent writes its cache at the 1-hour rate ($4/M); the sub-agent uses the 5-minute rate.

### What is missing

- **No phase-level split for 0.2.3.** PR has one for v0.1 (Phase 0 26%, Phase 3 20%, Phase 7 25%), but 0.2.x changed Phases 0, 3 and 7.
- **No breakdown of the main agent's 125k or so tokens of tool results** (paper text, page images and crops, method files, fetched sources, script output). [calc] The method files total 76 kB, about 19k tokens, which costs about $0.19 a paper, so they are not the answer.
- **n = 3.** I chose the three by cost rank, not at random.

**The one measurement that fills this:** for 10 sessions, export `usage` from every assistant message of the main agent and of the sub-agent, tag each call by the next phase file written (as PR did), and total the tool-result sizes by kind. It costs no model time, and it turns the [spec] ranges in section 3 into [calc].

---

## 3. Recommendations

### A. Hold Phase 7 to its scope — $0.8–1.2

**Change, in `references/phases/07-verification.md`:**

1. *Step 8, repair:* correct the scrutiny block and the synthesis only, and rebuild `claims.json` with the script. Log other files' errors in the corrections table without editing them (`00`, `01`, `04`, `05`), unless a verdict changes.
2. *Step 4, numbers:* at most the numbers named in the Basis of each Critical, Major or Contradicted finding, plus five. Do all of them in one script run.
3. *Step 2, sources:* for a source no Critical, Major or Contradicted finding rests on, judge the recorded quotation as it stands in the citations table. Do not fetch it.
4. *Step 1:* do not add sources that no claim uses.
5. *Step 5:* no sweep of quotations through the whole folder.
6. *Stop rule:* replace "aim to finish in about forty actions" with "after forty tool calls, write the log and list under Outcome what was not checked".

Also in `SKILL.md`, "Sub-agents": the sentence "Every sub-agent starts by reading the rules, the phase file and the paper again" should exempt Phase 7, which searches the paper's text.

**Why it saves.** It removes sub-agent calls, each of which re-reads 150–300k tokens.
- [data] Phase 7 logs 9.4 corrections a review, each touching 2.8 files: 26 file edits a review (REV, section 6 of the 131 logs).
- [data] It recomputes 20.4 numbers a review, against 7.6 Critical, Major or Contradicted findings (REV).
- [data] S0038's log shows the overrun: nine abstract-level sources fetched again, six record-only sources added that "no finding rests on", page numbers corrected in six files, and "every quotation of two or more words" tested.
- [spec] If every Phase 7 ran at S0060's size ($1.42), the mean would fall by about $1.3. I assume the stop rule gets two-thirds of the way. If the sub-agent ignores it as it ignores "about forty", the saving is nearer $0.4, which comes from items 1–5 alone.

**Why accuracy should hold.**
- [data] What the grader scored is `claims.json`: quote, verdict, severity, summary (GR, confound 4). Phase 7 reaches those through the defence pass and through the checks on Critical, Major and Contradicted findings. All of that stays.
- [data] Of 1,235 logged corrections, 54 changed a verdict (4%) and 109 a severity (9%). The rest are numbers (39%), citation records (27%), quotation wording (14%), bookkeeping and locations (11%) (REV; classified by keyword, so approximate).
- [data] Number checks disagree 4% of the time (108 of 2,668). Capping them drops checks behind Minor and Supported claims, which cannot move a Major finding.

**Risk.** A wrong number or misdescribed source behind a Minor finding stays in the audit files. The log says so, where today the file is silently fixed.

**Cheapest test.** There is no saved copy of any review as it stood before Phase 7, so Phase 7 cannot be re-run alone today. Add one line to the brief, "commit the output folder before starting Phase 7", and re-run the 24 graded papers once with A–D (about 24 × $5.6 = $135 [calc]). Grade blind against the existing 0.2.3 reviews with the same `grader_brief.md`. After that, any Phase 7 variant can be tested on the saved Phase 0–6 files for about $2 a paper ($48 for the 24), with no run-to-run noise from Phases 0–6.

Pass rule, fixed in advance [spec]: net loss of real Major issues raised at Major of 5 or fewer out of 111, and over-rated share at or under 28% (now 23%). Identical runs agree on only 69% of issues at Major or above (S2R), so this test can exclude a large drop, not a small one.

### B. Lean session — $0.3–0.65

**Change (run set-up, not the method):** start review sessions in an environment with no connectors or plugins beyond what a review uses (shell, file tools, web fetch, the Agent tool, `send_message`).

**Why it saves.** [calc] Each 1k tokens removed from the base saves 133 calls × 1k × $0.10/M = $0.013 a paper (66 main calls in S0038, about 67 Phase 7 calls from LEDGER). Removing 45k of the 89k gives $0.30 on the main agent and up to $0.35 on the sub-agent. [spec] I don't know the sub-agent's base size or how much of the 89k is removable; the saving is linear in both.

**Why accuracy holds.** Nothing the method reads or writes changes.

**Risk.** Removing a tool the run needs. The first run shows it.

**Test.** Type `/context` in one review session to see what the 89k is. Then compare cost on the next 10 queued papers. No grading needed.

### C. Finish in three calls — $0.2–0.4

**Change, in `batch/brief_session.md`:**
- one shell command for validate, add, commit and push; then `send_message`; then a final message of two lines;
- "If the Agent call returns before the sub-agent has finished, end your turn with one line and wait for its completion notice. Start no watch, sleep or polling loop."

**Why it saves.** [data] After Phase 7 the main agent made 7 calls at 315k context in S0060 ($0.28) and 12 at 390k in S0038 ($0.55). [calc] Three calls cost about $0.12. [data] In all three sessions the harness ran the sub-agent in the background despite the foreground request. Two main agents ended their turn and waited free of charge. S0003's ran a wait loop, then paid $0.14 for two stray wake-ups.

**Why accuracy holds.** The Phase 7 sub-agent already runs the validator. Nothing is judged in these calls.

**Risk.** A failed push takes an extra call.

### D. Let scripts and static text do the copying — $0.2–0.4

**Change:**
- `build_claims.py --write` also writes Appendix A and Appendix B of the synthesis (6.4 kB a review today, REV). Phase 7 step 6 then has nothing to compare, and a severity change is one edit.
- Phase 1 takes the core-card items from a static table shipped in the skill and writes only "applies to" and the ad hoc items (Part A is 6.4 kB a review; PR proposed this on 14 December).
- Routine tier-1 claims judged Supported go in one table per group, one row each. [data] 75% of tier-1 blocks already use the short form, but it averages 763 characters, most of it five fixed bullet lines; tier-1 blocks total 18 kB a review (REV).
- `prompt.md` is copied from the brief by `cp`.

**Why it saves.** [calc] Roughly 15–20 kB less written per review, 4–5k tokens. Each main-agent output token costs $10 output + $4 cache write + about $2 in later reads per million: $0.07–0.08. The rest of the estimate is fewer consistency edits in Phase 7 and less thinking over boilerplate, which I cannot measure. [spec] The low end is the safer figure.

**Why accuracy holds.** [data] Tier-1 claims gave 15 of 923 Major or Critical findings in 0.2.3 (1.6%; REV) and 58 of 1,233 in v0.1 (PR). The table row keeps the verdict; a claim that fails a check gets a full block, as now.

**Risk.** A tier-1 problem is passed over because a table row invites less thought.

**Test.** Covered by A's re-run: count tier-1 Major findings before and after.

### E. Medium effort — test only

- [data] On v0.1, Sonnet 5.5 medium cost $3.10 against $5.07 at high (−39%, ten papers). Recall of the grader's Major issues was 82% against 87% and 78% for two identical high runs. Grader scores were 5.8–6.8 for both (MC).
- [spec] So the only evidence shows no detectable loss. But it is on v0.1, whose severity rules differ, and MC also found that effort "buys judgement more than coverage" between high and xhigh. 0.2.3's gain over v0.1 is judgement of severity. I would not assume it survives.
- **Test:** the same 24 papers at medium with A–D, about 24 × $4 = $96 [calc], graded with A's arm in one three-way blind bundle. Same pass rule. [calc] If it passes, the 650 queued papers cost $900–1,400 less (650 × $1.4–2.2).

---

## 4. Things that look like savings but probably are not

| Idea | Why not |
|---|---|
| **Drop Phase 7, or run it in the same context** | [calc] Saves about $2 (separate $2.67–2.75; same-context was 25% of a v0.1 review, PR). [data] But across the 131 logs Phase 7 found 88 source errors (46 "unsupported") and 108 wrong numbers. The grader saw only `claims.json`, so it cannot see this loss. The 24-paper test would pass a method that had become worse at what the method calls its most damaging error. |
| **Different model** | [data] Opus 5.5 costs twice as much per token and matched Sonnet 5.5 at equal effort (MC). Nothing smaller has been tested, and no test used a different model for Phase 7 alone. |
| **Sub-agents for Phases 3–4, or splitting the main agent to shrink its context** | [data] 0.2.1 did this and cost $19.43 and $21.37 (CT). Real sessions with sub-agents cost 2.3× (S2). Each fresh agent pays the 89k base, the rules and the paper again. |
| **Orchestrated sub-agents instead of sessions** | [data] The 0.2.0 pilot cost $4.86 + $2.67 = $7.53 that way (LEDGER, n = 17). Same as now. |
| **Shorter method text** | [calc] All of it is about 19k tokens and costs about $0.19 a paper. Halving it saves $0.10. |
| **Shorter review files in general** | [calc] Files are about 50k of 247k output tokens. A 20% cut is about $0.16. S1 tried to shrink `00_extraction.md` and it grew. |
| **5-minute cache for the main agent** | [calc] Would save $0.36–0.54 (242–358k tokens at $1.50/M less). But the main agent waits 3–7 minutes or more for Phase 7 (SESS), and an expired cache costs about $0.95 to rewrite. Only worth it if the main agent does nothing after Phase 7, and only if the setting is yours to change. |
| **Merging two cheaper runs** | [data] Already reversed in MC. |
| **Technique cards, the Major floor, the integrity screen** | Settled (CHANGELOG, S2R, SU). |

---

## 5. Superfluous or duplicated, even where small

- **The Phase 7 severity re-rate is not clearly a gain.** [data] On the 24 graded papers the defence pass examined 205 findings and lowered 33; 26 ended at Minor or below. Against the grades: 6 the grader also rates Minor, 4 are real Majors that were lost, 6 are real Majors still raised through another claim, and 10 the grader never saw (GR, REV). [calc] Without those four, recall would be 102 of 111 (92%) instead of 88%, and over-rated findings at least 36 instead of 30. This is the same trade as the Major floor, in the other direction. I am not proposing a change. It is section 6, question 4.
- **Sources behind Critical and Major findings are opened twice.** CHANGELOG says Phase 4 records quotation and URL "so that Phase 7 can rely on it"; Phase 7 step 2 still opens them. This may be intended independence. If so, say so in the phase file.
- **The validator runs twice at the end:** once in Phase 7, once in the main agent (brief).
- **`00_extraction.md`:** "Headline claims" (1.2 kB) is repeated by the registry's headline flags; the verbatim abstract (1.5 kB) is in the paper text the agent already holds.
- **`05_methods.md` checklist close-out** (2.4 kB): one row per item, about 25 rows. [data] 47% of v0.1's Major and Critical findings cited no checklist item (PR).
- **Registry coverage table** (1.9 kB) and ten lines per claim entry, for tier-1 claims too.
- **Synthesis sections 6 and 7** (1.6 kB) summarise files `04` and `05`.
- **"After Phase 2, tell the user what you found"** (`SKILL.md`): nobody reads it in a batch run.
- **`citations.json` entries no claim uses**, added in Phase 7 step 1.
- **The brief's "foreground" instruction** has no effect in this harness (SESS, 3 of 3).

All of these together are worth perhaps $0.1–0.2 [spec]. They are listed because you asked, not because they move the mean.

---

## 6. Open questions

1. **What is being limited?** CT says the account is on a subscription and these dollars "measure usage, not money spent". If the real limit is the 5-hour window, do cache reads count toward it at the same weight? If not, the ranking above changes: A and B are mostly cache reads, E is mostly output.
2. **Can you start sessions without the connectors and plugins?** B depends on it. Can the cache lifetime be set?
3. **Who reads files `00`, `01`, `04` and `05`?** If they are working notes, A.1 is free. If they are part of the published record, Phase 7 has to keep correcting them.
4. **Do you want Phase 7 to lower severities at all?** 6 right, 4 wrong, 10 unjudged on the 24 papers. A cheap check that runs no new review: have the grader judge those 10, and the 26 as they stood before Phase 7 (the old severities are in each log's defence table).
5. **Should the grader see citations and numbers?** Until it does, no test on the 24 papers can show whether trimming Phase 7 hurt the part of the review Phase 7 exists for.
6. **May I assume a re-run of the 24 (about $135) and a medium-effort arm (about $96) are acceptable spends?** They would guide about 650 queued papers, where $2 a paper is $1,300.
7. **Is opening Critical and Major sources twice intended?**
