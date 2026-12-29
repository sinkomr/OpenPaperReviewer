# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked, including the image host of PubMed Central)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Sun et al., PRB 104, L100301 (2021) | metadata | could not open | none | stays unverified; statement marked as such |
| C-007 | Hohenberg and Halperin, RMP 49, 435 (1977) | metadata | could not open | none | stays unverified; background only |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). The record lookup matched all 7 records.

How each was checked in this phase:

- C-001, C-002, C-004: the quotation and the specific statements attached to them were checked in the saved copies, by reading the relevant passages and searching the rest. The full_text level is Phase 4's.
- C-003: Phase 4 had only a partial read (part verbatim, part tool summary), which did not justify full_text. The whole main text of the PubMed Central copy was opened and read in this phase, so full_text now stands for the article's text. Its figures and supplement were not viewed, and E-05's 140 K value stays unchecked.
- C-005: Phase 4 had searched passages only. The whole converted text was read in this phase.

## 2. Numbers

Figure values were re-extracted with the reviewer's scripts and compared by eye with the page images. The model was rerun.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-2 ratios at E/E0 = 0.14, 0.25, 0.33, 0.50 | 3.9, 2.0, 1.9, 1.5 | 3.87, 2.01, 1.86, 1.53 | data / (0.0501 x^2) | yes |
| B-04 log-log exponent | 1.3 "six upper points" | 1.30 (all seven), 1.39 (six upper) | log-log least squares | wording corrected |
| B-04 offset alternative | fits "about as well" as a 1.5 power | rms 0.0025 against 0.0029 mrad; offset 0.0041 mrad | a + b x^2 against k x^1.5 | wording corrected |
| C-04 ratio | 2.5 | 2.51 | 0.108 / 0.043 | yes |
| D-02 rise times, Gamma = 4.2e-4, 170/172/175/180 K | 136, 299, 383, 141 ps | 136, 299, 383, 141 | rerun of the model | yes |
| D-03 rise times at 172 K | 247-299 (4.2e-4), 128-175 (8.1e-4) | same; increases 21% and 37%, data 33-48% | rerun; 175/132, 175/118 | yes |
| D-02 amplitudes above Tc | 3 to 7 times below data | 3.1, 5.3, about 7.5 at 175, 177, 180 K | 0.87/0.28, 0.53/0.10, 0.28/0.037 | yes, approximately |
| D-02 sensitivity | factor up to 1.6 for 1 K; under 15% and up to 25% for dT | same | rerun with offsets and scaled dT | yes |
| D-01 | 1.9 times | 1.93 | 8.1 / 4.2 | yes |
| E-03 absorbed fluence | 0.1 and 0.02 mJ/cm2 | 0.095 and 0.017 | C dT / Vm x 510 nm, Vm = 65.9 cm3/mol | yes |
| A-02 | implied pulse integral 0.12 ps | 0.121 ps | 9.5 J/m2 / 7.85e13 W/m2 | yes |

## 3. Quotations

All 25 claim texts were matched against the paper's text: 22 exact, 2 as words only (A-02, C-02; numbers and symbols checked by hand) and 1 not matched by the script (E-05; a line-break hyphen, verbatim by hand). B-06 was not verbatim in the draft (the sentence opening had been reworded); it now quotes the Introduction as written. The other short quotations from the paper in the scrutiny blocks were checked by eye against the text.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis appendix was updated to match it. No other mismatch was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Rotation and ellipticity agree, a plateau outlasts the pulse, and the signal vanishes near Tc | yes, in the B-03 block | none | — |
| B-04 | The curve is a quadratic fit; the low-field excess is a small floor with no error bars to judge it | partly | verdict lowered, Contradicted to Unsupported; severity kept | Fig. 2(b): the same window average is 0.002-0.005 mrad above Tc, and 100 and 101 K differ by 0.010 mrad. The data are therefore not clearly inconsistent with a square law, only insufficient to show it |
| B-05 | A metal absorbs the pulse, so heating is the natural mechanism | yes, "plausible; the data do not select it" | none | — |
| C-04 | The peak is seen over several temperatures and nothing uses absolute amplitudes | no | severity lowered, Major to Minor | Figs. 3(b) and S3(a) (peak over 170-175 K); p. 4 (model compared with amplitudes normalized to their maximum); Fig. S2(d) inset (rise time agrees with Fig. 3(c)). The peak and the model comparison stand as written |
| D-01 | Gamma does not depend on temperature in either calculation, and both values are printed | partly | verdict lowered, Contradicted to Partially Supported; severity lowered, Major to Minor | SM p. 10: "held it fixed at all other temperatures", then Gamma = 8.1e-4 stated for Fig. S7. The sentence needs a correction; the consequence for the model tests is rated under D-02 and D-03 |
| D-02 | The claim is qualitative and both peaks are reproduced | yes; the narrower form is stated | none | — |
| D-03 | The increase with field appears with either Gamma | yes, in the D-03 block | none: the agreement shown in Fig. S7, offered as further support, depends on the refit | — |
| E-01 | THz photons act on carriers near the Fermi level | yes (field-driven excursions; B-03) | none | — |
| E-07 | The abstract sentence claims no superiority, and the slow dynamics are resolved | no | answered in the block: the conclusion, introduction and discussion claim an advantage that is not compared | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 claim text not verbatim | Replaced with the paper's sentence | 02, group_B, claims.json | B-06 | no |
| 2 | B-04 judged Contradicted although a floor of the needed size appears in Fig. 2(b) | Unsupported; I-2 and summary reworded; fit wording fixed | group_B, 05, 06, claims.json | B-04, B-05 | yes |
| 3 | D-01 judged against a reading the sentence does not strictly make | Partially Supported, Minor | group_D, 06, claims.json | D-01 | yes |
| 4 | C-04 rated Major although no conclusion changes | Minor; former I-3 moved to section 4; later issues renumbered | group_C, 06, claims.json | C-04 | severity only |
| 5 | E-07 did not say which passage carries the advantage claim | Reply and answer added | group_E, 06 | E-07 | no |
| 6 | E-04 relied on a tool summary of Ref. [16] | Quoted the article; confidence Low to Medium | group_E, 06, claims.json | E-04 | confidence only |
| 7 | C-003 recorded as full_text on a partial read | Read in full in this phase; notes updated | citations.json, ref_16, 06 | E-03, E-04, E-05 | no |
| 8 | C-005 recorded as full_text on searched passages | Whole text read; notes updated | citations.json, ref_23 | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-006 (Sun et al.): the paper's report that slowing was seen in reflectivity (E-04). Not opened in Phase 4 (publisher refused; no open copy found).
- C-007 (Hohenberg and Halperin): that relaxational critical slowing down is standard theory (C-02, D-04). Both verdicts rest on the paper's own data and equations.
