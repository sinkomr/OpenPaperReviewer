# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source is in error and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-011 (11 sources).

- The record lookup (`verify_citations.py`) matched C-002 to C-009. It found no record for the three Zenodo DOIs (C-001, C-010, C-011), which its registry does not cover; these were checked against the saved Zenodo record files.
- Quotations for C-001, C-005, C-007, C-008, C-010 and C-011 were matched against the opened files. C-002, C-003, C-004, C-006 and C-009 are abstracts, fetched again from Europe PMC or OpenAlex.
- C-010 was cited for what video frames show. The frames were not examined again in this phase (no Major finding rests on them).
- C-006 wording was tightened in C-01: the abstract supports recovering a potential from forces measured against location; the point about conjugacy is the review's own.

## 2. Numbers

Items on O-valley data were recomputed from the deposited files with a separate script (own loader, moving-average smoothing, Savitzky–Golay rate).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2 | Fig. 20 integral ≈21 µJ | 21 µJ | 0.4 mm × 37 mN + 0.09 mm × 70 mN | yes |
| C-02, I-2 | Fig. 4B ≈2.3 µJ at u≈0.49 mm | 2.3–2.4 µJ | read from the rendered p.7 | yes |
| C-02, I-2 | Fig. 28 minus line ≈20 µJ | 20 µJ | 350 − (0.641×0.488 + 0.147×0.488²/2 = 330) | yes |
| C-02 | O7 trial 1: 22.5 µJ | 22.3 µJ | cumulative ∫(F − line) du to the first cut | yes |
| C-02 | O6, O18: 9.9–13 µJ; O7 trial 3: 30 µJ | 9.9–13.1; 30.3 µJ | same | yes |
| C-02 | Figs. 6, 25 share the low scale | ≈11 µJ against ≈1.2 (Fig. 6); ≈16 against ≈1.7 (Fig. 25) | triangle or mean-force estimate from the plotted force | yes |
| C-04, I-1 | O7: −11 to −12 / −35 to −38 mN | −10 to −12 / −35 to −38 | mean F − line on the unbound branch | yes |
| C-04, I-1 | O6: 0 to −2 / −23 to −30 mN | 0 to −2 / −23 to −30 | same | yes |
| C-04, I-1 | O18: +16 / −10 mN | +16 / −10 | same | yes |
| C-04, I-1 | O28: +5 to +6 / −7 mN | +5 to +7 / −6 to −8 | same | yes, within method scatter |
| C-03 (spot check) | S12: −39 to +50 mN, 4.1–4.2 µJ | −39 to +49 mN, 4.0–4.2 µJ | line 0.273 N/mm (Fig. 21) | yes |
| C-04 | D offset 300–380 px (33–42 mm) | 290–372 px (32–41 mm) | minimum deposited distance, 9 px/mm | no; corrected |
| B-02 (spot check) | 180–680 µm | 180–680 µm | Fig. 3 axes | yes |
| A-03 (spot check) | 0.3–1.3 % of 152 and 305 mm; 1–2 % of 102 mm | same | 1–2 mm over each length | yes |
| methods Topic 1 | O-valley forces 0.11–0.12 N below Fig. 3A | 0.117 N at u = 0 | 0.641 − 0.524 | yes |

## 3. Quotations

All 21 claim texts were compared with the paper by `build_claims.py`: 19 matched exactly. B-04 matched as words only and C-05 was not matched; both were located by hand (a page break and a line-end hyphen) and are verbatim. Page locations of the quoted passages were checked against single-page extractions: C-08 is on p.8, not p.7 (corrected); one question in the extraction cited p.35 for p.34 (corrected).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after the changes below. One rubric conflict was found before them: C-02 was marked headline with a Contradicted verdict and Major severity.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The paper puts "pair potential" in quotation marks, calls the measurement indirect and says the background share of the slope is unknown (p.33) | yes: the abstract and p.6 state the signs without that condition | none; Major stays | — |
| C-02 | A scale factor on an axis leaves every shape and qualitative conclusion standing, so this is Minor | partly | headline flag removed (energy values are not among the headline claims); Major stays because the plotted potential is a main-figure result and no passage answers the discrepancy | — |
| C-04 | The binding branches repel on all four sheets, the alternate line repels on both O7 branches, and the line is declared arbitrary (p.27) | partly | answered with evidence: both facts added to the block and I-1. Both lines cross the loop, and without subtraction the energy is monotonic (Fig. 28), so the sign is not fixed by the data. Major stays | — |
| C-05 | The body says the S-ridge data are inconclusive (p.6) | yes: the abstract drops that condition | none; Major stays | — |
| C-07 | The sentence only compares the alternate line (Figs. 25, 27) with Fig. 4B–C, and there the qualitative features are preserved | no | verdict changed from Partially Supported, Major, to Supported | p.29, "An alternate subtraction method", Figs. 24–27: hysteresis, hump, unobserved range and sign pattern all persist. The dependence on the background is carried by C-01 and C-04 |
| D-01 | A phenomenological model claims topology only; the paper calls the comparison qualitative and the S-ridge data inconclusive | no | verdict changed from Partially Supported, Major, to Supported; the narrow scope is noted in section 4 of the synthesis | p.5 "qualitative relationships", p.6 "qualitatively compared" and "insufficient to be conclusive", p.8 on the S-ridge u–D form. A quantitative fit is an optional test, not a condition of the claim |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 marked headline; Contradicted with Major breaks the headline rule | headline set to no; removed from the headline table | registry, group C, synthesis | C-02 | no |
| 2 | C-07 judged on a test the sentence does not claim | Supported | group C, synthesis, methods | C-07 | yes |
| 3 | D-01 lowered for limits the paper states and for a missing optional fit | Supported; issue I-3 removed | group D, synthesis, methods | D-01 | yes |
| 4 | I-1 and C-04 did not show the authors' best evidence; O28's positive means are also within noise | added | group C, synthesis | C-04 | no |
| 5 | D offset range misstated | 290–370 px, 32–41 mm | group C, synthesis | C-04 | no |
| 6 | C-08 location and one extraction page wrong | p.8; p.34 | registry, group C, ref_14, extraction | C-08 | no |
| 7 | Verification line said partial although every source is confirmed | all | synthesis, run.json | — | no |
| 8 | A-01 basis omitted two sources used in its block | C-003, C-009 added | group A | A-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified. Read as abstracts only: C-002, C-003, C-004, C-006, C-009. Figure 17 of [14] was not seen, so C-08 stays Cannot Evaluate. C-007 and C-008 were read as arXiv versions.
