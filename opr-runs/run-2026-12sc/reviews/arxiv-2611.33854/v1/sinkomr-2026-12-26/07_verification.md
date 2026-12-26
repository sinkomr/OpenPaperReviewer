# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reviewer's reasoning; same model)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Burnett et al. 2019 (arXiv:1901.04417v2) | full_text | error | unsupported | E-01 literature sentence reworded to what the source says; the citation removed from methods Topic 3; other uses (A-02) hold |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). C-007 (Weeden et al., ref. 17) was downloaded earlier but not cited; it is now cited in A-04. Records: `verify_citations.py` gives 7 of 7 matches, and 35 of 35 on the paper's reference list; the one notice is the correction to ref. 5, not opened. Quotations for C-001 to C-007 were matched mechanically against the arXiv PDFs. The published page of ref. 20 returned HTTP 503 again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, TC#4 minus TC#3 at CDF 0.10–0.90 | 0.24, 0.22, 0.20, 0.21, 0.29 M | same | re-ran the digitisation after checking its axis pixels and colour masks on Fig. 3b; matches the medians and 10th/90th percentiles of Fig. 3c by eye | yes |
| D-01, KS distance | 0.13 (paper) | 0.12 | largest gap between the digitised cycle envelopes | yes |
| D-06, mixture bound | f ≥ 0.45 | 0.45 (0.35–0.53) | (0.90 − 0.82)/(1 − 0.82) | yes, under an assumption now stated: affected frequencies are a typical sample of the baseline; otherwise only f ≥ 0.08 |
| D-05, truncation | 1.48 M both | 1.484, 1.485 M | quantiles at 0.30 + 0.70/2 and 0.08 + 0.92/2; rises 0.27 and 0.07 M against tabulated 0.23 and 0.07 | yes; wording softened to "can produce" |
| D-06, window D | 0.17 = 2.8 σ0 | 2.8 | σ0 = √(2/540) = 0.061 | yes |
| D-06, window near 3.05 GHz | counted against the claim | not valid | that window contains the TC#3 resonance near 3.17 GHz (Fig. S4a) | no; removed |
| D-06 / F-02, medians | 10 %, 24 % | same | 0.12/1.19; 0.30/1.25 | yes |
| E-01, die means and test | 1.18, 1.13 M; 0.04 ± 0.06 M; p = 0.5 | 1.176, 1.134; 0.042 ± 0.058; 0.50 | Fig. 4d values checked on the figure | yes; added that 3 against 3 cannot give p < 0.1, and the paired test (t = 2.4, p ≈ 0.14) |
| F-01, offset | 17 % | 17.5 % | 0.21/1.20 | yes |
| C-04, ratios | 12, 22 | 12.3, 22 | 74/6; 1.54/0.07 | yes |
| Methods Topic 1 | frequency step not given | about 0.9 MHz by division | 2.7 GHz/3000 | corrected |

## 3. Quotations

All 33 claim texts were matched by `build_claims.py`: 24 exact, 4 as words only (A-01, B-02, B-03, C-08; symbols), 5 not found (A-02, A-05, E-05, F-02, F-04). The five were checked by hand against the text and are verbatim; line-end hyphenation and column or page breaks defeat the match. Locations are right.

## 4. Consistency

No verdict, severity or confidence differed between blocks and the synthesis table before this phase. `claims.json` was built from the registry and blocks. The D-01 block said TC#1–TC#3 span two warm-ups from room temperature; the paper (p. 3) gives one, plus one to 3.6 K. Corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The claim excepts strong-TLS reshuffling; the χ²r cut removes far more of TC#3 than TC#4; the upper band agrees | partly | answered with evidence; verdict and severity kept | — |
| D-06 | Above about 4.5 GHz the two sweeps agree, which a uniform setup offset would not give | no | answered with evidence; 3.05 GHz window removed; bound's assumption stated; kept, because the conclusion restates the claim for everything away from the resonances | — |
| E-01 | The sentence is about differences between qubits, not dies, and Fig. 4d shows them beyond the 1-day repeat | no | verdict lowered in severity to none: Partially Supported, Major → Supported | Abstract sentence 7; p. 4, "resolve fabrication uniformity above the variation of repeated sweeps on one copy"; Fig. 4d. The conclusion is drawn at qubit level, within one cycle. The die-level statements stay under E-03 and E-04. (A headline claim cannot be Partially Supported and Minor.) |
| E-04 | All four KS distances are given, and the conclusion rests on qubit medians | no | severity lowered, Major → Minor | p. 3–4 (0.04, 0.08 against 0.01, 0.04; Fig. 4d sentence). Rewording the caption leaves every conclusion standing |
| F-01 | Repeatable within a cycle and over TC#1–TC#3; copies are resolved | yes, in F-01 | none | — |
| F-02 | The conclusion itself gives the 10–24 % variation | partly | kept: by the paper's own KS measure, 0.13 against a floor near 0.02 is not stationary, and the attribution to reshuffling is open | — |
| F-03 | Fig. 2 shows single narrow measurements scattering 37–74 % on one of the six qubits | no | verdict lowered, Unsupported Major → Partially Supported Minor; blocked-by removed | p. 3 (spreads, Fig. 2c) and Fig. 3 caption (same qubit). The sentence holds as "would probably have masked" for one-off measurements |

A-04 (Contradicted, Minor) was checked against the sources. The preprint of ref. 20 says its method replaces hundreds of hours with several minutes; ref. 13 reports that one scan of about 20 minutes correlates with the nine-month mean (R 0.76–0.84). Against it: ref. 17 repeats 20-minute scans over 24 hours, refs. 18 and 19 were not opened, and the published ref. 20 was not reached. The verdict is kept at Medium confidence.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 rated a die-level reading the abstract does not state | Supported, none | group_E, synthesis | E-01 | yes |
| 2 | E-04 severity too high | Minor | group_E, synthesis | E-04 | severity |
| 3 | F-03 called Unsupported although Fig. 2 bears on it | Partially Supported, Minor | group_F, synthesis | F-03 | yes |
| 4 | D-06 counted a window that contains a strong resonance; upper-band agreement and the bound's assumption not stated | rewritten | group_D, synthesis | D-06, D-01 | no |
| 5 | D-05 said convergence "is expected" from truncation | "can arise" | group_D, synthesis | D-05 | no |
| 6 | D-01 miscounted warm-ups within TC#1–TC#3 | fixed | group_D | D-01 | no |
| 7 | C-005 attributed a statement it does not make | reworded or removed | group_E, methods | E-01 | no |
| 8 | "Frequency step" and "fit model" listed as not given | step follows by division; fit is stated as exponential | methods, synthesis | — | no |
| 9 | A-04 omitted the case on the other side and the snapshot's correlation | added, with C-007 | group_A, synthesis | A-04 | no |
| 10 | I-2 (die difference) listed as Major | moved to Minor points; former I-3 is now I-2 | synthesis | E-01, E-04 | follows 1–2 |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Published versions of refs. 5, 11, 12, 13, 17 and 20 and the correction to ref. 5 were not read; the paper's other references were checked for their records only and no finding rests on them.
