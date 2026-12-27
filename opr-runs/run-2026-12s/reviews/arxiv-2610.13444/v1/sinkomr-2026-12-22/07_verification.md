# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts downloaded earlier in this run were read from local copies)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kriegner 2017 | full_text | error | other (quotation joined two passages) | patched with a verbatim quotation; statement stands |
| C-003 | Efrem D'Sa 2004 | full_text | error | other (stitched quotation) | patched with a verbatim quotation; statement stands |
| C-014 | Yumnam 2024 | abstract (earlier in run) | could not open the full text | — | stays unverified (D-02, Minor) |
| C-015 | Burlet 1997 | abstract (earlier in run) | could not open the full text | — | stays unverified (D-08, Supported; TN not relied on) |
| C-016 | Scattering lengths, form factor | none | could not open | — | stays unverified (model checks in B-01, B-04, C-03, C-07) |

Valid: C-002, C-004 to C-013 (11 sources). The record lookup matched all 15 entries with an identifier (C-015 title compared by hand); C-016 has none. No new attempt was made to open C-014 to C-016: no Major finding or Contradicted verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Fig. 3c at −2 T | +45, −13, −4, −82 % | same | re-read from a 500 dpi render | yes |
| B-03, Fig. 3c at +2 T | +29, −8, −17, −79 % | same | same render | yes |
| B-03, 230 K model | +35 vs +45 % | +35.0 % | structure-factor script; the same script gives +44.5 % at 2 K against +29 % observed | arithmetic yes; argument dropped |
| C-02 M² ratio | 1.37 | 1.375 | (4.62/3.94)² | yes |
| C-02 FCC ratio | 1.08 | 1.08 | 4200/3880, Fig. 5a | yes |
| C-02, D-03 branch gap | 15–17 % | 15, 16, 16 % | (4650−3950)/4650; (4430−3730)/4430; (3250−2720)/3250 | yes |
| Fig. 3e changes | −79, −34 % model −80, −35 % | −80.1, −35.0 % | script, balanced to 0.97:0.03:0 | yes |
| C-03 | rB = 0.10 gives −71 % | −71.3 % | same | yes |
| D-05 Bragg angle change | 0.018° | 0.0175° | sin θ = 0.834/(2×3.156), θ = 7.59°; tan θ × 0.00229 | yes |
| D-05 rocking shift | 0.06–0.1° | about 0.07–0.08° | Fig. 6a at 800 dpi | yes |
| D-06 strain ratio | about 70 | 76 | 2290/30 | changed to about 75 |
| C-07 limit | 0.2 µB | 0.20 µB | I_M/I_N = (2.97/4.1)² = 0.52; √(0.02/0.52) | yes |
| D-07 tilt field | 35–70 mT | 35–70 mT | 2 T × sin 1°, 2° | yes |
| A-03, Fig. 2d at 2 K | 4.1 and 4.75 | same | re-read | yes |

## 3. Quotations

All 30 claim texts were matched against `plain.txt`: 28 exact, D-04 as words only, B-03 not found. B-03 was compared by hand with Sec. IV A and is verbatim (the match fails on the symbols around "−2 T"). Source quotations in `citations.json` were matched mechanically against the local texts; C-001 and C-003 failed and were replaced.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Verdict, severity and confidence in the synthesis Appendix A were updated to match the blocks changed here. D-06 listed D-05 as blocking it, although D-06 fails on its own grounds; the blocked-by line was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | (1,1,1), purely magnetic, reaches −82 % against −79 %; all four change in the same sense; zero-field recovery; 230 K and 2 K differ | partly | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 3c and caption, Sec. IV A. The alignment conclusions rest on the 2 K data and Table II (Figs. 3, 4), so they stand with a caveat on the reversal test |
| C-02 | The moment is from 61 reflections at 2 K, where FCC and FCW agree; it matches film values | no | argument corrected; verdict and severity kept (no extinction treatment; headline rule makes a narrowed headline claim Major) | — |
| D-03 | The paper reports the window as observed and shows both branches | yes | none (FCC and FCW differ far above 88 K, which the text does not address) | — |
| D-05 | d comes from the detector centroid and arm angle, so rotation cannot produce it (Sec. IV C) | no; the block said rotation shifts the centroid | answered with evidence: block corrected; displacement and single reflection remain, so kept at Major | — |
| D-06 | Offered only as "could be understood"; origin stated as open | partly | severity Major to Minor; verdict kept | Abstract ("possible"), end of Sec. IV C ("remains open"); Sec. V draws no conclusion from the mechanism |
| D-09 | (1,1,0) is flat, a reference against beam or scale changes (Fig. 5b); two instruments show anomalies at similar temperatures | no | answered in the block; verdict and severity kept (abstract calls the effects intrinsic); confidence High to Medium | — |
| A-03 (Contradicted) | "Separate over" means the curves diverge in that window | partly | verdict Contradicted to Partially Supported | Fig. 2d and its grey band T*: onset near the window is compatible; further growth below it is not stated |
| E-01 (Contradicted) | A 30° turn from [1,1,0] toward [1,0,0] ends on a* | no | verdict Contradicted to Supported; severity removed | Sec. V: "rotates by ∼30°, toward the [1,0,0] direction", agrees with C-006 |
| E-02 (Contradicted) | [1,0,0] read as a reciprocal index agrees with the sources | partly | verdict kept (the paper uses direct-lattice indices); confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 treated "toward [1,0,0]" as ending on [1,0,0] | Supported | group_E, ref_50, 05_methods, synthesis | E-01 | yes |
| 2 | B-03 compared different temperatures and used a model that misses the 2 K value | rewritten | group_B, synthesis, 05_methods | B-03 | yes; Major to Minor |
| 3 | A-03 ignored the onset reading | Partially Supported | group_A, synthesis | A-03 | yes |
| 4 | D-05 said crystal rotation shifts the detector angle; the paper's answer was missed | rewritten | group_D, 05_methods, synthesis | D-05 | no |
| 5 | (1,1,0) reference reflection overlooked | added | group_D, 05_methods, synthesis | D-03, D-09 | no; D-09 confidence lowered |
| 6 | C-02 applied a high-temperature branch gap to the 2 K moment | restated | group_C, synthesis | C-02 | no |
| 7 | D-06 severity above what the test supports; blocked-by wrong | Minor; line removed | group_D, synthesis | D-06 | no |
| 8 | Two source quotations not verbatim | replaced | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (C-001 and C-003 remain in use with corrected quotations.) `00_extraction.md` keeps its open questions as written before scrutiny.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the 0.317 powder value, D-02); C-015 (MnTe2 transition temperature, D-08); C-016 (constants in the structure-factor checks, B-01, B-04, C-03, C-07).
