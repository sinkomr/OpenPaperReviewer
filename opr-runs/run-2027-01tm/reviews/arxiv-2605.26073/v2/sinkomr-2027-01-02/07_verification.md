# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Albrecht 1961 | metadata | could not open (not attempted beyond the record) | none | stays unverified; no finding rests on it |
| C-011 | Balkanski et al. 1983 | metadata | could not open (not attempted beyond the record) | none | stays unverified; no finding rests on it |
| C-012 | Anastassakis and Burstein 1972 | metadata | could not open (not attempted beyond the record) | none | stays unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources). Quotations of C-001 to C-004 and C-006 to C-008 were matched against the downloaded texts; C-005 and C-009 against the OpenAlex abstracts, fetched again. The C-002 quotation was broken across two columns and was replaced by the continuous sentence. The record check first flagged the year of C-006 and C-008 (preprint year against journal year); their identifiers are now the journal DOIs, with the preprint read noted, and all 12 records match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-1: AFM moment at 0.5 T | "about as much" as FM; M/Ms 0.25-0.32 against 0.36, linear M(H) | FM 2.9 muB (0.47), AFM 1.8-2.45 muB (0.27-0.36) | read from C-003 Fig. 1a-c (600 dpi) and C-002 Fig. 2g | no; replaced |
| E-05: AFM DCP expected from M | 0.4-0.5 | 0.36-0.48; about 0.16 against a saturated FM crystal | 2x/(1+x^2), x = 0.30 × M_AFM/M_FM | narrowed |
| D-01: x for DCP 0.55 | 0.30 | 0.30 | 2(0.30)/1.09 = 0.55 | yes |
| D-04: Fig. 3d | 0.56, 0.55, -0.42, fit 0.60 | same | read at 400 dpi | yes |
| D-04, D-12: Fig. 3b,c peak heights | II +0.57, -0.44; III +0.12, -0.09 | II +0.56, -0.45; III +0.13, -0.09 | (h- - h+)/(h- + h+) | yes |
| D-05: plateau at 4.2 and 10 K | 400 and 500 mT equal | II at 10 K rises 0.49 to 0.52; III flat (0.060, 0.058) | Figs. 3d, S7 | no for II at 10 K; corrected |
| C-05, C-07: Fig. 2d onset | II and III below 0.4 Tc | II below about 0.3 Tc, III below about 0.6 Tc | III 0.775 at 0.6, 0.845 at 0.38 | partly; corrected |
| C-06: Bose-corrected ratios | II 1.25, 1.17, 1.16, 1.40; III 1.31, 1.38, 1.43, 1.78 | II 1.26, 1.16, 1.17, 1.39; III 1.31, 1.39, 1.42, 1.77 | raw × (n0+1)(296)/(n0+1)(T) | yes within reading error; table updated |
| A-04: Fig. 2c widths, 6 cm-1 | 0.19-0.30 meV; 0.74 meV | same | 6 × 0.12398 | yes |
| A-05: heating | 107, 36, 11, 3.6 K | same | P/(4ka) | yes |
| C-04: table values | -9.2 meV, 20 meV | -9.24, 20.4 | Eqs. S3, S4 at T/Tc = 11.3 | yes |
| E-04: Fig. 4d | at most 0.03, -0.068 at 0 mT | same | read at 300 dpi | yes |

## 3. Quotations

All 40 claim texts were matched with `build_claims.py --paper`: 33 exact, 4 as words only (A-05, B-02, D-08, F-01), 3 not found (B-04, D-01, D-13). The three not found and B-02, A-05 were checked by hand: they differ only by line-break hyphenation, a page break or the micro sign. D-08 and F-01 differ by line breaks in the extraction.

## 4. Consistency

Appendix A of the synthesis had a duplicated column in every row (seven cells under six headers); it was removed. No other disagreement in verdict, severity or confidence was found before the changes below; after them `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (Critical) | p. 8: 500 mT is far below the alignment field, so the AFM net moment is much smaller than the FM one; different crystals from the published ones | partly | answered with evidence: published M(H) gives a smaller AFM moment (60-85% of FM), still far too large to explain 0.01 against 0.55; kept Critical | — |
| C-06 (Critical) | p. 5: rise below Tc is gradual from long-range order; AFM crystal shows none (Fig. S9); a 20-25% rise survives the Bose correction | partly | answered: onset does not track Tc, AFM control reaches only 0.47 TN; kept Critical, as the attribution is not shown in any firmer form than a possibility | — |
| B-04 | The frequencies agree | yes | none | — |
| B-05 | The claim is about the Raman modes' polarization dependence | yes (symmetry gives isotropy anyway) | none | — |
| C-05 | The rise is below Tc, as stated | yes (only II and III; IV not plotted) | none | — |
| C-07 | p. 5: the increase is gradual below Tc | no | answered in the block; kept Major | — |
| D-01 | Slope falls with temperature as magnetization does (Fig. 3e); a coefficient can differ between crystals | yes, in part | none; kept Major on the AFM null and the missing M(H). A judgement experts might weigh differently | — |
| D-04 | The linear fit reaches 0.60 | yes | none | — |
| D-05 | Flat at both field signs for II at 4.2 K | yes | none (10 K wording corrected) | — |
| D-11 | Both A modes show a field-odd response and the E mode does not | no | verdict raised to Supported, severity removed | Fig. S7 (III rises to 0.072 ± 0.005), Fig. 3c (reverses), Fig. 3d inset and S8 (no E trend). The zero-field rules and the small size of III do not contradict the claim as written |
| D-07 | The cause is hedged ("seem") and not repeated in the abstract or conclusion | no | severity lowered to Minor | Abstract and p. 9 state saturation without a cause, so removing the clause leaves the conclusions standing |
| A-03 | p. 2 gives the c-axis condition; the abstract says "candidate" | no | severity lowered to Minor | p. 2, "when the spin configuration is lying along the c-axis"; no result rests on the premise |
| A-04 | The spectra resolve 0.2 meV, so only the quoted figure is off | partly | severity lowered to Minor | Fig. 3b (II about 0.2 meV wide); a corrected figure leaves the width conclusions standing |
| F-01 | A framing sentence about motivation | yes (no observable probes topology) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | AFM moment at 0.5 T described as about equal to FM, from an assumed linear M(H); published curves show FM larger | measured values used; prediction restated with a saturated-FM bound | group_E, group_D, 06, ref_15, ref_41 | E-05, D-01 | no |
| 2 | D-07 magnetization estimate | uses the published FM curve | group_D | D-07 | no (severity Major to Minor) |
| 3 | 400 and 500 mT called equal at 10 K for II | corrected | group_D, 06 | D-05 | no |
| 4 | Onset of the intensity rise given as 0.4 Tc for both modes | 0.3 Tc (II), 0.6 Tc (III); AFM control range added | group_C, group_E, 06 | C-05, C-06, C-07, E-03 | no |
| 5 | D-11 | Partially Supported, Major to Supported | group_D, 06 | D-11 | yes |
| 6 | A-03, A-04 severity | Major to Minor; moved to section 4, topics renumbered | group_A, 06 | A-03, A-04 | no |
| 7 | Appendix A columns | rebuilt | 06 | all | no |
| 8 | C-002 quotation; C-006 and C-008 identifiers | fixed | citations.json, ref_41 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the paper's reference for the fourth-power law, B-07, which is judged on the paper's own spectra), C-011 (the anharmonic model's source, C-02), C-012 (morphic effects, D-01, noted there as not opened). No verdict or severity rests on them.
