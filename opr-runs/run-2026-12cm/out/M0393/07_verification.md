# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records of all six were looked up with `verify_citations.py` (6 matches). Quotations of C-001, C-002, C-003, C-005 and C-006 were matched in the copies read; the C-005 quotation is split by a page header. C-004 was re-read as an abstract record (OSTI), which covers metals on CdTe and ZnTe and nothing on InAs. The published version of C-002 was requested from Europe PMC and was not retrieved, so what the review says about its not mentioning ZnTe stays tied to the preprint.

One finding about a source was wrong although the source record was right: C-04 said that neither ref. 12 nor ref. 13 proposes ZnTe passivation. Ref. 13 (C-003) says in its introduction that a tunnel barrier "may act as a passivation layer on top of the semiconductor nanowire" (correction 2).

## 2. Numbers

Device values were re-extracted from the vector objects of PDF page 11 with pdfplumber (one marker per stroked path, so coincident markers are counted) and compared with the plotted mean dots.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-02 | CS1 0.13, C1 0.71, CS6 0.53, C6 4.91 V; 82 %, 89 % | 0.130, 0.707, 0.527, 4.913 V; 81.7 %, 89.3 % | means of 13, 23, 16, 8 markers | yes |
| D-02, I-1 | CS3 2.0±1.4 V; bare cores sevenfold | 2.02±1.42; 6.95 | 4.913 / 0.707 | yes |
| D-02, I-1 | CS1 sweeps end at +15 or +18 V, C1 at +30 V | +15.0, +18.0; +30.0 | trace end points against tick positions; top panel unlabelled, same tick values assumed | yes, with that assumption (now stated) |
| D-05, I-2 | CS1 8.6±1.8, C1 11.8±3.4; SE 0.9; t 3.7; p < 0.001 | 8.56±1.77, 11.83±3.41; 0.88; 3.73; 0.0007 | Welch, sample variances, n = 14, 23 | yes |
| D-05 | CS6/C6 4.1 vs 5.1, 20 % lower, p ≈ 0.2 | 4.05 vs 5.07; 20 %; 0.17 | Welch, n = 17, 8 | yes |
| D-11, D-15, I-3 | CS7x 0.79±0.18 V, CS1 0.13±0.06 V, CS6 chip 1 0.45±0.14 V; V_th -4.4, +0.8 V | 0.788±0.178, 0.130±0.065, 0.452±0.143; -4.36, +0.82 | marker means, population SD | yes |
| D-09, D-11, extraction | CS6 chip 1 V_th -4.0 V | -4.05 V | 8 markers | rounding changed to -4.1 |
| D-13 | plotted counts | CS6 chip 2 9 (8 hysteresis), C6 8, CS7x 7, CS1 hysteresis 13 | marker counts | yes |
| D-06 | C6 5.1±1.6 | 5.07±1.63 (population), 1.74 (sample) | 8 markers | yes |
| A-08, A-11 (random) | 0.40, 1.67, 2.51, 6.94, 10.92, 5.92 nm | 0.40, 1.67, 2.51, 6.95, 10.93, 5.92 nm | Eq. 3 of C-001 integrated numerically | yes |
| A-09, A-10 (random) | mismatch 0.75 % | 0.749 % | (6.1037 - 6.0583) / 6.0583 | yes |
| D-14 (random) | 47 nm at 1e17, 100 nm at 1e18 cm⁻³ | 47, 102 nm | l = (ħµ/e)(3π²n)^(1/3), µ = 5000 cm²/Vs | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's text by `build_claims.py`: 40 exact. A-07 was not matched because of the overbarred Miller indices; it was checked by eye on PDF page 7 and is verbatim. Page numbers of all claims were checked against the PDF pages. Many were off by one (abstract given as p. 1, conclusion as p. 12, and others); corrected (correction 4).

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the changes below; `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Table I and the cited growth study reach about 1 nm; p. 9 states the oxide limit | yes; the abstract still states 1 nm | none (I-5 now gives the growth-study estimate) | — |
| B-04 | The statement only reports non-detection, and CS4 shows it | yes, for CS4; CS5 cannot separate surface and interface | none | — |
| B-05 | The profile is in the SI | yes: not available | none | — |
| C-01, C-02 | The open circuit is reported and DFT agrees; "suggests" is hedged | yes, I-6 | none | — |
| D-02 | Two same-day pairs both show reductions above 80 % | yes: windows differ, bare cores differ sevenfold | none | — |
| D-03 | Hysteresis is "typically attributed" to traps, so the inference is standard | yes: no equal-protocol comparison, no charge density | none | — |
| D-05 | p. 12 states the negative trend and calls it within the standard deviation; p. 3 calls mobility a relative metric | yes: the SD is not the uncertainty of the difference | confidence High to Medium (whether 28 % is "comparable" is a judgement) | — |
| D-11 | The two named in situ samples differ 3.5-fold in hysteresis and 5 V in V_th; CS7x matches CS6 chip 1 in V_th and is sub-volt in hysteresis | no | verdict Contradicted to Partially Supported; severity stays Major; confidence High to Medium | Fig. 4c, e, and p. 11 ("leaving open the question of which factors determine the hysteresis"): the threshold half holds against CS6 chip 1, the hysteresis does not match either named sample closely, so the comparison survives only in the narrower form |
| D-12 | Both CS2x and CS7x are ex situ | yes: oxygen and transport were not measured on the same sample | none | — |
| D-15 | The abstract compares with in situ shells in general, and CS7x lies inside their range | yes, D-15 and I-3 | confidence High to Medium | — |
| E-02 | p. 5 reports oxygen in CS2x and none in situ | yes: ex situ evidence unavailable | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-11 verdict did not allow for the narrower form that holds | Contradicted to Partially Supported; strongest reading rewritten | group_D, synthesis, claims.json | D-11 | yes |
| 2 | C-04 said ref. 13 does not propose ZnTe passivation | Verdict Supported; ref. 12 kept as a citation-form note | group_C, ref_12, ref_13, synthesis, citations.json, claims.json | C-04 | yes (Partially Supported/Minor to Supported) |
| 3 | `figures/fig4_transport.png` was mis-cropped: left part of panels a and b and top of panel c cut off | Re-rendered from page 11 with the whole figure; caption notes the unlabelled top axis | figures, synthesis | D-02 | no |
| 4 | Page locations off by one | Corrected to PDF page numbers | registry, group blocks, extraction, checklist, ref files, synthesis, claims.json | A-01, A-03, A-04, A-06, A-07, A-10, C-01 to C-04, D-02, D-05, D-07, D-10 to D-12, D-15, E-01 to E-04 | no |
| 5 | Sweep-window reading did not say the top panel of Fig. 4b has no voltage labels | Stated in D-02 and the limits | group_D, synthesis | D-02 | no |
| 6 | Confidence too high for judgements of "comparable" | High to Medium | group_D, synthesis, claims.json | D-05, D-11, D-15 | no |
| 7 | I-5 did not mention the growth study's estimate of about 1 nm | Added | synthesis | A-03 | no |
| 8 | Rounding of CS6 chip 1 V_th; garbled B-07 summary | -4.1 V; summary reworded | group_B, group_D, extraction, claims.json | D-09, D-11, B-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read as an abstract only; C-002 and C-005 as arXiv versions.
