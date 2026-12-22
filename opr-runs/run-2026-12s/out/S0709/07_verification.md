# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the review's calculation files, not the reasoning that wrote them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Li et al. 2017, J. Alloys Compd. 724, 659 | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-008 | Gul, Master's thesis 2012 | none | could not open | — | kept as unverified; C-06 stays Cannot Evaluate; C-10 lowered (row 4 below) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-010 (8 sources). Records: `verify_citations.py` gave 9 matches and 1 entry without identifier (C-008). C-006 now resolves; its title was compared by hand (the registry title carries markup). Quotations of C-001 to C-004 were matched in the downloaded texts, those of C-005, C-006, C-009 and C-010 in abstracts re-fetched from OpenAlex. C-010's abstract does not state outer-surface accumulation; the review already says so (ref_16). Phases 1 to 6 cite no outside source without an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 means | up 3845, 4805; down 3430, 4195 | same | Table S1 pairs | yes |
| C-03 Welch t | 5.6 (p≈0.03); 3.8 (p≈0.16) | 5.6 (df 1.9); 3.8 (df 1.0, p 0.16) | difference / combined standard error | yes |
| C-03 capacitance | 49.9; 40 aF; 31 aF; ratio 0.76 | 49.9 pF/m; 40.1; 30.6 aF; 0.762 | ε_eff formula; stored 3D output × 0.8 (not rerun) | yes |
| C-03 mobility shift | 15-35% lower | 14-34% | 1 − 26.3/30.6; 1 − 26.3/40.1 | yes |
| C-05, I-1 | 6×10^3 electrons; 9×10^17 cm^-3 | 6.3×10^3; 9.0×10^17 | 26 aF × 39 V / e; / (6990 nm² × 1013 nm) | yes |
| D-02 reanalysis | peaks and amplitudes | same | fft.py rerun on the stored digitized traces | yes |
| D-02 filter pass | 0.5 at 1.5, 0.9 at 2.25 T^-1 | 0.50; 0.89 | 1 − sinc(0.4 f) | yes |
| D-02 area | 10340 nm², 63 nm | 10339; 63.1 | h/(e·0.4 T) | yes |
| D-08 | 1.7 T^-1 ↔ about 51 nm | 52 nm | sqrt(1.7 h/e / 2.598) | no, corrected |
| A-04 means | 81.0/83.4/114.0; 17.5/24.6/19.0 nm | same | Figs. S1-S3 bar labels | yes |
| A-05 | 82 nm conflicts with Fig. 3a (97 nm) | EDS maps 84 nm core, 128 nm outer; Fig. 3a 93 nm ring, 139 nm outer | pixel widths against each panel's scale bar | no, corrected |

The Figs. S5-S6 panel counts (16, 8), Fig. 2c values and the Fig. S11 peak positions were confirmed.

## 3. Quotations

`build_claims.py`: 37 claim texts exact, 1 (A-06) matching only without numbers. A-06 was checked by hand: a page number falls inside the sentence in the text extraction; the quote is verbatim. Short quotations from the paper in the scrutiny blocks behind Major findings were checked against the text. The I-4 heading paraphrased "no significant defects" as "defect-free"; corrected.

## 4. Consistency

Verdict, severity and confidence agreed between blocks, synthesis table and claims.json. `claims.json` was rebuilt from the registry and blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | More than 30 wires per x were counted and averaged | yes (B-02, I-3) | none; a headline claim that stands only in narrower form is Major by the rubric | — |
| B-06 | The sentence concerns core and shell interiors seen in high resolution | partly | verdict Contradicted → Partially Supported; severity Major kept (the interface bears on the quality and dislocation conclusions) | p.10, Fig. 3b-c: the interiors show no significant defects; the ring is not shown to be defects |
| C-03 | Both sweeps and all devices are tabulated; the model follows ref. 25 | yes (C-03) | none | — |
| C-05 | The measured devices were sectioned and have similar outer radii | no: core sizes of sample statistics were used as a device confounder | answered with evidence: confounder removed; verdict and severity stand on carrier density and band alignment | Table S1 radii 59.5-67.1 nm |
| C-06 | The value is cited from ref. 21 | yes | none | — |
| C-09 | Pinch-off curves show smaller negative voltages at x=0.35 | yes (narrow form stated) | none | — |
| D-02 | The 2.5 T^-1 peak persists in the stated 0.4 T processing | yes | none | — |
| D-03 | The claim is hedged ("-like", "suggesting") | yes | none; angle and gate-statistics tests are still absent | — |
| D-04 | The averaged spectrum keeps the peak | yes | none | — |
| D-08 | The claim says only "Aharonov-Bohm-like" for device C | yes | none; it is the only replication offered | — |
| E-02 | Improvement from x=0.15 to 0.35 is shown | yes | none; the sentence compares with GaAs-InAs | — |
| E-03 | Misfit dislocations on GaAs cores are known from literature | yes | none | — |
| E-04 | Fault density and mobility move together with mismatch | yes | none | — |
| E-05 | "Toward" makes it an outlook | yes | none; headline claim standing in narrower form | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 called Contradicted; the 82/22 nm values match the EDS maps | Restated as a disagreement between TEM, EDS, line-scan and S3 scales | group_A, 00, 05, 06 | A-05 | Contradicted → Partially Supported (confidence High → Medium) |
| 2 | A-04 called Contradicted although the core trend holds | Narrower form stated | group_A, 06 | A-04 | Contradicted → Partially Supported |
| 3 | B-06 called Contradicted while the block says the ring's nature is undecided | Narrower form stated; I-4 heading fixed | group_B, 06 | B-06 | Contradicted → Partially Supported (Major kept) |
| 4 | C-10 Supported on one device that attributes the effect to thickness | Lowered | group_C, ref_18, 06 | C-10 | Supported → Partially Supported, Minor |
| 5 | Core diameters of grown samples presented as a confounder of the measured devices | Replaced by the device radii of Table S1; core sizes of B-D unreported | group_C, 05, 06 | C-05 (I-1) | no |
| 6 | Loop side 51 nm for 1.7 T^-1 | 52 nm | group_D | D-08 | no |
| 7 | C-001 quotation was a line fragment; fit range not noted | Fuller quotation; t/R* ≈ 5.2 below the fitted range noted | citations.json, group_C | C-03 | no |

Group verdict counts in group_A, group_B and group_C were updated.

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (what ref. 24 says about incomplete shells, A-01; A-01 rests on the paper's cross-sections). C-008 (the GaAs/InAs mobility below 500 cm2/Vs, C-06, and the pinch-off statement, C-10).
