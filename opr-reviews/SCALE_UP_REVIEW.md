# Scale-up review: OpenPaperReviewer before a 100–1000 paper run

2026-12-17. Fable 5.2 sub-agent at xhigh effort, read-only pass over the repository at commit b51148e. AI-generated; no person has checked it.

**Labels.** [data] comes from a named file. [calc] is my arithmetic, shown. [spec] is judgement, with its assumption. Short names: BS = `BATCH_SUMMARY.md`; PR = `PROCESS_REVIEW.md`; MC = `comparison/MODEL_COMPARISON_SUMMARY.md`; S1, S2, S2R = `comparison/V02_STAGE1_BASELINE.md`, `V02_STAGE2_COMPARISON.md`, `V02_STAGE2_REPEAT_AND_SEVERITY.md`. "claims.json" means counted from those files in the folders named.

## 1. Bottom line

- [spec] **Ready for 100. Not ready for 1000, and nothing is ready to post.** The method text isn't what's missing. After 221 reviews no person has checked a finding, the next run's purpose isn't written down, and the harness is a chat session. (Assumption: others are meant to rely on these reviews.) [calc] 221 = 131 batch folders + 90 under `comparison/`.
- [data] **The skill is mechanically sound.** All 21 Stage 2 folders pass `validate_review.py`, and the 77 validator and `build_claims` tests pass (my runs at b51148e).
- [spec] **Freeze the method and stop tuning severity.** Use Stage 2 (90b5089) plus the Phase 7 passage rule, without the "at least Major" floor, tagged 0.2.0, on Sonnet 5.5 at high effort with a separate Phase 7: about $7.30–8 a run. (Assumption: for production, a tested configuration beats a better untested one.)
- [spec] **Run a designed 100 plus 10 repeats:** a 20-run pilot with gates, then the rest. Decide on 1000 after you have hand-checked 30 findings.
- [calc] **Stop counting Critical and Major.** In the 131 reviews, 133 of 141 Critical and 663 of 1,092 Major ratings sit on headline claims, where the validator fixes severity from the verdict; 74 of the Criticals are blocked-by another claim (claims.json). The counts measure how a paper was cut into claims.
- [calc] **Paper-level results repeat; claim-level labels don't.** Between two identical Sonnet 5.5 high runs on ten papers, the share of claims Supported correlates at r = 0.95, mean difference 6 points (claims.json, `sonnet-nocards-high` and `-repeat`; the ten span bad to clean, which flatters r). [data] Only about half of Critical ratings recur (MC), and identical Stage 2 runs agree on 69% of issues at Major or above (S2R). [calc] One paper went from 5 of 8 headline claims Supported to 0 of 5 between them (claims.json, `v02-stage2-sonnet-high` and `-repeat`, p2611348121).

## 2. What the large run is for

[data] The files don't say. PR §6.8 leaves the audience open, and the 131-review batch ended in a ranked list (`CRITICAL_FINDINGS.md`) that nobody has read against the papers. [spec] The plausible purposes, as I read them:

| Purpose | What it needs | Shape of the run |
|---|---|---|
| A. Public corpus of reviews | A person's estimate of how often findings are right; labels that mean something | Staged release, after a hand-checked sample |
| B. Benchmark of the method | Ground truth: papers with public referee reports, papers you know to be sound, repeats | 30–100 chosen papers, not a random draw |
| C. Finding problem papers | A stable ranking; a person to read the top of it | Cheap pass on all; second run and a person on the top tenth |
| D. Dataset for later study | A defined frame, a random draw, a pinned method, a ledger, repeats | 300–1000, stratified by category and month |

- [spec] **Recommendation: run the 100 as a small D with a B stratum inside it, and hold A until the hand-check is in.** A documented random sample says something about the field, which the keyword-picked 131 cannot, and control papers give the first evidence on false alarms. (Assumption: the goal is a credible public release, as `README.md` and `RELEASING.md` describe.)
- [spec] **Reading time, not compute, is the limit.** A synthesis runs 3,400–4,200 words ([calc] `wc -w` on three). You might read 20–30 of 100 and under 3% of 1000. Past 100, first name who uses the output.
- **You decide:** whether reviews go public, and which population the sample stands for.

## 3. Changes before the run

### Must do

| # | What | Why | Effort |
|---|---|---|---|
| 1 | One-page run plan: purpose, sampling frame, N, what gets posted | Section 2 | 30 min, you |
| 2 | **Freeze and stamp.** Version 0.2.0 in `SKILL.md`, both `plugin.json` files, `run-record.md` and README; tag it. The harness pins a skill copy carrying its version and commit, and a script checks each `run.json` against it | [data] Every version string at HEAD says 0.1.0; `CONTRIBUTING.md` step 4 requires a new version when the rubric changes. [data] The four new-rules reviews record commit 90b5089 because their brief says so (`brief_v02_stage2_new_severity_p06.md`); S2R says they ran 4100d67. [data] Nine round-4 dates came from a brief (BS) | 1–2 h |
| 3 | **State in files, not chat.** `manifest.tsv`: arXiv id, version, stratum, status, attempts, agent ids, folder (`arxiv-<id>/<version>/…`, outside this repository's main line). `ledger.tsv`: tokens, cost, turns, times, interrupted. Resume by reading the manifest. Five agents at a time; one resume and one retry per paper, then `failed` | [data] Costs exist only in session transcripts (`comparison/cost.py` reads a hard-coded path). [data] The limit stops work every 16–20 reviews at five in parallel (`METHOD_NOTES.md`). [calc] 30 of 131 folder names lack an arXiv id; 131 reviews are 26 MB, so 1000 are about 200 MB | 2–3 h |
| 4 | **Build the sample by script:** categories, dates, seeded random draw, de-duplication against the 135 papers already reviewed, the experimental screen applied to the abstract, old reposts dropped | [data] Four non-experimental papers and a 2020 repost were reviewed; selection was keyword-filtered and skewed to superconductivity (BS, PR §6.9). [spec] The filter stays outside the skill, as you chose. [calc] 135 = 131 + 4 fresh test papers | 2 h |
| 5 | A dedicated session with no method talk; agents copy any forwarded chat text into `prompt.md` | [data] All eight repeat agents received your message describing the new rules (S2R) | 15 min |
| 6 | 20-run pilot with gates (section 5) | [spec] It tests the harness, not the method | One window |
| 7 | Hand-check 30 findings before posting or passing 100 (section 5) | [data] No person has checked a review or a grade (BS, MC, S2, S2R) | About 5 h, you |

### Should do

| # | What | Why | Effort |
|---|---|---|---|
| 1 | `build_claims.py` copies the registry's "Depends on" line into `claims.json` | [spec] "A Minor finding that a headline claim depends on" becomes a query, so the floor isn't needed. [calc] All 144 registries I parsed carry the line, on 43–52% of claims. [data] The new-rules Phase 7 already used it (`v02-stage2-new-severity/opr-review-p2611215931/07_verification.md`, §4) | 1 h |
| 2 | Fix the form of issue headings in synthesis §3 (id, title, claim ids); the validator checks each Critical or Major claim sits under one | [data] The top-ranked paper's 9 Criticals are 3 issues (`opr-review-srtao3-srtio3-rashba/06_synthesis.md`). [data] Every comparison needed an LLM matcher to rebuild issues (MC, S2) | 1–2 h |
| 3 | Phases 0–6 crop and enlarge a panel before reading a value from it | [data] Briefs render pages at 100 dpi. One separate Phase 7, at 500 dpi, corrected a reading of 0.3–0.4π to 0.8π and three other figure readings (same log, §2) | 15 min |
| 4 | Shared record cache and one global pause for `verify_citations.py` | [data] Its 3 s arXiv pause is per process; one review reports rate-limited lookups (same folder, synthesis Appendix C) | 1–2 h |
| 5 | Controls in the pilot: the 9 papers Fable 5.2 has graded, and 5–6 recent papers you consider sound | [data] README: "not yet calibrated on sound papers". [calc] 1 of 131 reviews has every headline claim Supported (claims.json) | 30 min, you |

### Don't bother

- [spec] **More severity experiments,** including the `headline_dependency` test S2R proposes.
- [calc] **Medium effort, Opus 5.5 or xhigh before the 100.** Medium would save about $2 × 110 = $220 (MC: $3.10 against $5.07), and v0.2 has never run at medium.
- [data] **Technique cards and the integrity screen.** Cards cost 20% more and scored lowest (MC); the screen flagged 25% of papers, none confirmed (`INTEGRITY_SCREEN_TRIAL.md`).
- [data] **Cost cuts inside Phases 0–6** (Stage 1 saved nothing, S1) **and real top-level sessions per paper** (2.3× the cost for the same result, S2).
- [spec] **The strict sandbox audit.** A production run is not a blind comparison; one rule is enough: read no other review folder.
- [data] **Re-running the 131.** Each fails today's validator on one missing field, `verification_context` (my run); a script can add it.

## 4. Recommended configuration

| Item | Choice | Evidence |
|---|---|---|
| Model and effort | Sonnet 5.5, high, both agents | [data] The only setting v0.2 was tested at (S1, S2, S2R); Sonnet 5.5 matched Opus 5.5 at half the price (MC) |
| Keep | Core cards only; Stage 1 bookkeeping; Stage 2 severity scale, strongest reading, cross-figure and first-principles checks, SI fetch; the Phase 7 passage rule | [data] Headline-rule validator failures 5 → 0 (S1); severity offset from the grader +0.55 → +0.15 on fresh papers (S2); each downgrade now cites its evidence (S2R) |
| Revert | The "at least Major" floor from 4100d67: rubric rule 5, its Phase 3 bullet, its clause in Phase 7 step 7 | [data] Share of its Major findings the grader also rates Major: 41%, against 48–56% (S2R). [calc] On the same four papers it also changed verdicts: headline claims Supported fell from 18 of 41 to 9 of 44, and Majors per paper rose from 31/4 = 7.8 to 61/4 = 15.3 (claims.json, `v02-stage2-repeat` and `-new-severity`) |
| Phase 7 | Separate agent, on all of the 100 | [data] $2.90–3.47 a paper (S2, S2R). [calc] It logs 10.7 corrections a review (17 logs) against 7.6 in the same context (9 Stage 1 logs), by my rough count of rows in §6 of each `07_verification.md` |

Cost and time:

- [data] Cost per run: $6.84–7.75 on the four fresh papers, $9.40 on the five worst (S2, S2R). [spec] Use $7.30–8, assuming a random sample resembles the fresh papers.
- [calc] One usage window: 16–20 Opus 5.5 medium reviews × $7.40 = $118–148 of API-equivalent work per 5 hours, so 15–20 runs at $7.30–8. [spec] This assumes the limit charges Sonnet 5.5 in proportion to its API price; the pilot's first window will measure it.
- [calc] **100 papers + 10 repeats = 110 runs:** $800–880; 110 ÷ 15–20 = 6–8 windows, so 30–40 hours at best and [spec] 2–4 days in practice.
- [calc] **1000 papers + 100 repeats = 1,100 runs:** $8,000–8,800; 55–73 windows, so 11–15 days with no window missed and [spec] 3–4 weeks in practice. A scheduled task that resumes the manifest at each reset would close most of that gap.
- [calc] By API key: the same dollars; at 10–20 runs in parallel and 40 minutes a paper, 1,100 × 40 ÷ 10–20 = 37–73 hours. [spec] The 40 minutes is a guess: v0.1 took a median 23 (PR) and Stage 2 times were not recorded.
- [spec] If the 100 shows the separate Phase 7 rarely matters, run 1000 as Phases 0–6 plus the scripts, at $3.94–4.26 a paper ([data] S2R), with Phase 7 only for reviews to be published.

## 5. Quality control at scale

**Measure on every run, from the files, at no model cost** [spec]:

- validator attempts; `run.json` method fields against the pinned copy;
- claims per review ([calc] batch median 43), headline claims (median 10), share Supported, share Cannot Evaluate (batch 212 of 5,733 = 3.7%; claims.json);
- claim quotes matched in the paper text ([data] 249 of 252 in S1); share of sources unverified;
- Phase 7 corrections by kind; cost, run time and interruptions.

**Sample:**

- [spec] **30 findings, by you.** Take 15 random papers and the top two issues in each synthesis §3. For each: is the factual basis right, is the physics right, would you raise it as a main point? About 10 minutes each. [calc] 24 right of 30 gives a 95% Wilson interval of 63–91%: enough to decide on posting, not to publish a precision figure.
- [spec] **Run the Fable 5.2 grader on the same 30.** That calibrates the grader behind MC, S2 and S2R against a person for the first time (MC's first open question).
- [spec] **10 papers twice.** [calc] Baseline: share of claims Supported differs by 6 points (ten v0.1 papers) and 9 (four Stage 2 papers) between identical runs (claims.json).

**Stop conditions** [spec; the thresholds are my choices]:

- *Pilot gates, 20 runs:* at most one folder needs hand repair; version, commit and dates right in all 20; mean cost under $10; the grader's 5 Critical issues on the known papers raised at Major or above ([data] all eight v0.1 settings did, MC); you judge the sound-paper reviews fair, from their summary and §9.
- *During the run:* stop if the rolling 25-run mean cost passes 1.5× the pilot's, if more than 10% of runs fail after one retry, if Cannot Evaluate passes 5% or unverified sources pass 50%, or if 3 of the first 10 hand-checked findings are factually wrong.
- *From 100 to 1000:* at least 24 of 30 hand-checked findings right; repeat difference in share Supported at or under 10 points; a named user for the output.

## 6. Where the testing went off-track

**Worth it:**

- [data] the cost accounting (PR), and the cards and Sonnet 5.5-against-Opus 5.5 tests, which together cut cost by more than half (MC);
- [data] the identical-run repeat, which showed most differences between settings are noise (MC), and should have come first;
- [data] the Stage 1 bookkeeping (S1) and the separate Phase 7, which catches misread figures (log cited above).

**Rabbit holes:**

- [calc] xhigh, max, Opus 5.5 high and real sessions: about 10 × $10.81 + 5 × $26 + 5 × $13 + 4 × $18 = $375 on settings no large run would use (MC, S2; $26 and $13 are MC's ratios applied to xhigh).
- [data] Four generations of issue tables, and the merge-two-runs analysis MC itself reversed.
- [data] The integrity screen: a different product, added and hibernated the same day (commits 56a9a23 to 31048fd).
- **The severity loop.** [data] Stage 1 found 19 of 20 grader-Major issues at 40% precision, Stage 2 found 15 at 56%, the new rules 18 at 41% (S2, S2R). [spec] That is one trade-off curve with a threshold sliding along it. [calc] What gets noticed barely moved: Stage 2 raised 18 of the 20 at some severity, since 3 of its 5 misses were rated Minor (S2). [data] The target was also mismatched: the grader's Major means "materially weakened", the rule's means "a headline depends on it" (S2R). [calc] And the validator sets most Majors anyway: 23 of 31 in the repeat arm are headline claims judged Partially Supported (claims.json).

**The underlying error** [spec]: each test ended by proposing the next, at "about $65", with no exit rule, and a model grader stood in for the expert the project already has. [data] PR §6 asked for a human precision check on 14 December. It is still open.

**Should not block the run** [spec]: severity wording; medium against high; grader stability; cards for subfields.
**Should block posting, not running** [spec]: the hand-check and the look at sound papers.

## 7. Questions for you

1. What is the run for, and who reads the output (A to D in section 2)?
2. Will any review be posted under your handle, with severity labels, before you have checked a sample?
3. Will you give about 5 hours to hand-checking, and name 5–6 recent papers you consider sound?
4. Which arXiv categories and dates make up the population, and is the draw random?
5. Past 100: subscription windows (3–4 weeks) or an API key (about $8,000–8,800, 2–3 days)?
6. Do you accept the frozen method: Stage 2 plus the passage rule, no Major floor, tagged 0.2.0?
