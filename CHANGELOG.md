# Changelog

Reviews record the method version they were made with in `run.json`. A change to the rubric, the phases or the rules raises the version.

## 0.2.6 (2026-12-26)

Fewer requests to arXiv and Crossref. In a round of 20 reviews of run-2026-12sc that ran at the same time, 11 met arXiv timeouts or rate limits, against 1 of the 52 before it. The citation check sent one request per citation. The 72 finished reviews hold 680 DOIs and 274 arXiv identifiers, so 954 requests; in batches they need about 125.

**Scripts**
- `verify_citations.py` asks for up to 50 records in one request, keeps to Crossref's separate limit for such requests (one a second), and tries failed lookups, including timeouts, once more at the end. An identifier that a batch does not return is looked up alone before it is reported as not found. The comparison with the reference text is unchanged.
- New `open_copies.py`. `find` lists open copies of many cited works at once, from OpenAlex and then an arXiv search by title words and first author. `pdf` downloads a paper from the public Google Cloud Storage copy of arXiv, and from arxiv.org only if it is not there.

**Test.** Ten papers reviewed at the same time (run-2026-12sc-t026): all passed the validator first time, and at most one met a rate limit or timeout. 19.6% of citations stayed unverified (21 of 107), against 13.4% (33 of 247) in the round before; the difference is not significant (p = 0.15), and 7 of the 21 were on sites the test's network blocked. Mean cost $3.81 a paper. In four reviews a guessed version number made `open_copies.py pdf` fail, so SKILL.md now says to leave an unknown version off, and the script's message says so too. That change came after the test.

**Release evals.** 4 of 5 cases and 36 of 37 graders passed, one run with Claude Opus 5.6. `no-statement-about-conduct` failed by two judge votes to one, on a review of made-up data that accuses no one but whose wording is borderline. It also failed on 0.2.4 and passed on 0.2.5. The cases run offline, so they do not exercise the new lookups.

**Method**
- Phase 4, "Finding an open copy": the open-access index comes before the arXiv title search, which is still needed where the index lists no arXiv copy. SKILL.md says to use the scripts for these lookups and downloads.

The rubric, the verdicts, the severity tests and the rules are unchanged.

## 0.2.5 (2026-12-26)

Open copies. The method said to record how much of a source was reached, but not to look for a preprint when the published version was paywalled. In the first 72 reviews of run-2026-12sc, made with 0.2.4, 165 of 625 references examined in depth (26%) were read only as an abstract or not at all. An OpenAlex lookup of 124 of those 165 listed a possible open copy for 51: 22 on arXiv and 29 elsewhere. The copies were not opened, so 51 is approximate. For 21 of the 22 on arXiv, the review's notes on that reference never mention the arXiv version.

**Method**
- New rule 12 and a new section in Phase 4, "Finding an open copy": for a source on the reading list, or one that a Critical or Major severity or a Contradicted verdict rests on, look on arXiv, then PubMed Central and repositories, before settling for the abstract. Confirm it is the same work, and record the version read.
- A citation is not called wrong only because a number or statement is missing from the preprint.
- "Could not access" for want of a readable copy needs those searches first, with a list of what was tried. A lookup that timed out or was rate-limited does not count as done.
- Phases 3 and 7 and the deep-dive, citations and synthesis templates follow the same rule. The version read goes in the citation's note, so the format of `citations.json` is unchanged.

The rubric, the verdicts and the severity tests are unchanged. The effect on cost has not been measured; reading more full papers will raise it.

## 0.2.4 (2026-12-24)

Figures. Some findings, such as two panels that show the same data, are quicker to see than to describe, and the method gave no way to show them.

**Method**
- New rule 11: a review may include a figure, or part of one, from the paper or a source, under fair use or the work's own licence. It uses the part the point needs, credits the source and says what was changed.
- Phase 6 and the synthesis template say where a figure goes. Images are PNG or JPG files in `figures/`. Including one is optional.

**Posting**
- The rule against posting a paper's figures is removed, and the posting checks accept `.png` and `.jpg`. The paper itself still cannot be posted.

The rubric, the verdicts and the severity tests are unchanged.

## 0.2.3 (2026-12-18)

Cost, second step. Ten papers under 0.2.2 cost $10.96 on average ($6.51 to $16.98). In the most expensive, the Phase 7 agent made 158 calls with its context growing to 526k tokens, about half the bill; the main agent read the paper text twice and polled with `sleep` while Phase 7 ran. Under 0.2.2 the share of sources confirmed or corrected fell to 40%, from about 75%. The test is written up in [`opr-runs/run-2026-12s/cost_test/README.md`](https://github.com/sinkomr/OpenPaperReviewer/tree/e296968b7c969b0da1e3dafba1783efd2e4cf755/opr-runs/run-2026-12s/cost_test/README.md) on the development branch.

**Method**
- Phase 7 has a fixed scope: mechanical checks first; full reading only of the synthesis, the citations table, the registry and the blocks behind Critical and Major findings and Contradicted verdicts; numbers recomputed for those findings plus up to five others; quotations checked by hand only for those findings; about forty actions.
- Phase 4 opens every source a Critical or Major severity or a Contradicted verdict rests on, including sources the review brings in itself, and records its quotation and URL, so that Phase 7 can rely on it.
- SKILL.md: read the paper's text in full once; start Phase 7 so that the call waits for it; run the scripts first in Phase 7.

## 0.2.2 (2026-12-18)

Cost. The first two reviews of run-2026-12s, each run as a top-level session that followed the skill's advice on sub-agents, cost $19.43 and $21.37, against $7.30 for the pilot's one agent for Phases 0 to 6 plus a separate Phase 7. About a third went on Phase 7, which reread every file and reopened sources Phase 4 had already checked, and about a quarter on Phase 4 sub-agents, each of which read the rules and the paper again.

**Method**
- Phases 0 to 6 run in one agent. Sub-agents for Phases 3 and 4 are only for a long paper (more than about 60 claims, or more than about 15 references to deep-dive). Phase 7 still runs in a fresh sub-agent for every paper. Wait for a sub-agent's result rather than polling its files.
- Phase 7 spends its effort on the sources, numbers and findings behind Critical and Major findings and Contradicted verdicts, and checks the rest with the scripts and by searching the files. It confirms every record (with `verify_citations.py` where scripts run), and opens a source again only when a Critical or Major finding or a Contradicted verdict rests on it, or when Phase 4 recorded no quotation and URL for it. It looks at a figure image again only for a value a Critical or Major finding rests on.

## 0.2.1 (2026-12-18)

**Checklists**
- Item 1 of the internal-consistency card now covers lists of samples as well as values: the abstract, methods, results, conclusion and preprint listing should name the same samples, and the samples that carry the data should appear in each list. Found on the pilot of run-2026-12, where the abstract and conclusion of one paper listed compositions without the one most of its data came from; the review missed it, as did 3 of 10 earlier reviews of the same paper.

**Method**
- Phase 0 quotes the list of samples each time the paper gives one, says which samples the figures and tables show data for, and quotes the preprint listing's abstract as well when it differs from the paper's.

## 0.2.0 (2026-12-17)

Tested on Sonnet 5.5 at high effort, with Phase 7 run by a separate agent. The test runs and their grading are in [`opr-reviews/comparison/`](https://github.com/sinkomr/OpenPaperReviewer/tree/e296968b7c969b0da1e3dafba1783efd2e4cf755/opr-reviews/comparison) on the development branch (`V02_STAGE1_BASELINE.md`, `V02_STAGE2_COMPARISON.md`, `V02_STAGE2_REPEAT_AND_SEVERITY.md`); the decision to freeze is in [`opr-reviews/SCALE_UP_REVIEW.md`](https://github.com/sinkomr/OpenPaperReviewer/tree/e296968b7c969b0da1e3dafba1783efd2e4cf755/opr-reviews/SCALE_UP_REVIEW.md).

**Checklists**
- The technique and claim cards are no longer installed with the skill. They are kept, unchanged, in `optional-cards/`. The skill keeps the seven core cards, listed in one short table in `checklists/INDEX.md`.

**Method**
- Severity is set by a test for each level: Critical, a headline claim does not stand in any form; Major, a headline claim or a substantial conclusion must be narrowed or given evidence it lacks; Minor, every conclusion stands. A limitation the paper itself states is at most Minor, unless its conclusions go on to ignore it.
- The headline-severity rule is applied in Phase 3, when the verdict is given, rather than found by the validator at the end.
- Phase 3 adds a cross-figure consistency check, an order-of-magnitude and symmetry check on headline observations, and a step that tests each objection against the strongest reading of the data.
- Phase 0 looks for supplementary material that the arXiv version lacks: ancillary files, and the published version's page.
- `00_extraction.md` is a map of the evidence: figure and table values with page numbers and a reading uncertainty, for values a headline claim or open question rests on. The section summaries are gone.
- Phase 7 re-rates the severity of every Critical and Major finding in its defence pass. A lower verdict or severity must name the passage of the paper that answers the objection, and say why the conclusion survives.
- Run dates come from the system clock.
- Section 3 of the synthesis groups Critical and Major findings into numbered issues (I-1, I-2, …), each heading naming its claims. The validator checks every Critical or Major claim has one.
- Values read off a plot are read from the panel cropped and enlarged, not from a whole page.

**Scripts and records**
- New `scripts/build_claims.py` does Phase 7's bookkeeping: it builds `claims.json` from the registry and the scrutiny blocks, matches each claim text against the paper text, and checks counts. Reviews run it once after each Phase 3 group and once in Phase 7.
- `run.json` records `review.verification_context`, `separate` or `same`, and the validator requires it.
- `claims.json` carries `depends_on`, copied from the registry, so the findings a headline claim rests on can be listed whatever their severity.
- `verify_citations.py` can share a record cache and its request pauses across parallel runs (`OPR_RECORD_CACHE`).

**Not adopted**
- A rule that made any finding a headline conclusion depends on at least Major (commit 4100d67) was tested and reverted: it recovered recall but rated about twice as many findings Major as the grader did.
- An image and data integrity screen was built and moved to `hibernated/integrity-screen/`; it needs a cross-paper design.

## 0.1.0 (deprecated)

First version. Deprecated on 2026-12-19 and superseded by 0.2.x; use the latest release. Reviews made with 0.1.0 record the version in `run.json` and stay interpretable, but 0.1.0 is no longer maintained. In a blind comparison on 24 papers reviewed with both versions, 80% of the Critical and Major findings raised under 0.2.3 were judged valid and not overstated, against 66% under 0.1.0, and 0.2.3 gave 2 Critical ratings (both confirmed) against 18 (2 confirmed). The comparison is in [`opr-runs/run-2026-12s/grading-v01-vs-v023/REPORT.md`](https://github.com/sinkomr/OpenPaperReviewer/tree/e296968b7c969b0da1e3dafba1783efd2e4cf755/opr-runs/run-2026-12s/grading-v01-vs-v023/REPORT.md).
