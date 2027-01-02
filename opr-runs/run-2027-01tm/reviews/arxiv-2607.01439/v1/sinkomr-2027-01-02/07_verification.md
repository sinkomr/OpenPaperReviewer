# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. `citations.json` holds the sources that were checked.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Qu et al., J. Low Temp. Phys. 170, 397 (Ref. [39]) | none | could not open | — | kept as unverified; D-12 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources). Record lookup: 9 DOIs match (the C-001 title differs only by markup in the registry record); C-004 has no identifier. The nine recorded quotations were matched mechanically in the arXiv texts read; published versions were not opened. No new search for C-004: Phase 4 had logged one, and it bears on no Critical or Major finding and no Contradicted verdict.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-11 | bar 0.100–0.156 T^-1 | 0.056 T^-1 | inset of Fig. 2d, enlarged: bar ends against the 0.10 and 0.15 ticks | yes |
| D-11 | 0.0046 / 0.0091 T^-1 | 0.0046 / 0.0091 | g e/(h n) = g/(4.136e-15 Wb × 5.3e16 m^-2), g = 1, 2 | yes |
| D-11 | 4–9e11 cm^-2 | 4.4–8.7e11 | n = g e F/h with F = 1/0.056 = 18 T | yes |
| D-03 | −100 V row is device 2 at −110 V | 3.8e12, 2200 at −110 V; 5.3e12, 1720 at −100 V | Fig. 2a,b, page image | yes |
| E-04 | largest peak 0.63–0.65 T^-1; 1.73 at most about half | same | Phase 2–3 scripts rerun; independent sweep of 1440 spectra | yes; sweep added to E-04 |
| E-01 | ±B branches correlate at 0.38 | 0.385 | cubic detrend, 2–12.9 T, Fig. S8a | yes |
| E-05 | h/e period 3.4 T (10 nm), 1.15 T (30 nm); 22 nm for 0.65 T^-1 | 3.45, 1.15 T; 22 nm | 4.136e-15 Wb / (120 nm × t) | yes |
| C-01 | 7–100 times the estimate | 7–106 | 2.1e12/3e11; 1.06e13/1e11 | yes (worded "about") |
| C-01 (added) | 2–18 times for 60 nm | 2.1–18 | 2.1e12/1e12; 1.06e13/6e11 | yes |
| B-04 | 1–3e11 cm^-2 | 1–3e11 | 1e17 cm^-3 × 10–30 nm | yes |
| B-05 | 2.5, 2.8, 2.1; factor 5 spread | same | 5.46/2.20, 5.46/1.96, 2.20/1.06, 1.06/0.21 | yes |
| A-01 | SdH density 1.0e17 cm^-3 | 1.0e17 | (2eF/ħ)^1.5/(3π²), F = 6.9 T | yes |
| Methods, Topic 1 | 7.4e10 cm^-2 per volt | 7.4e10 | 3.9 ε0/(290 nm × e) | yes |

## 3. Quotations

All 35 claim texts were matched against the paper text: 31 exactly, 1 ignoring numbers and symbols (D-02, a line break inside "4-6"), 3 not matched by the script (B-01 split by Table I, D-09 split across pages, F-02 hyphenated word). All four are verbatim on checking by hand; D-03 is a table row quoted with ellipses. Other quoted strings in the phase files were matched mechanically against the paper and sources. One misquotation (D-10 block) and two reworded quotations in the synthesis (B-02, E-07) were corrected. Locations spot-checked against the page layout.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for the two severity changes. No other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | the SI calls the crystal only "moderately insulating" | yes, A-02 block | none; the title still says bulk-insulating | — |
| B-05 | Fig. 5b and four non-baked devices replicate the baking effect; PMMA was chosen also for simplicity; no conclusion quotes the factors | partly | severity lowered to Minor | App. B and Fig. 5b (p. 7), Figs. 2a and S5a support the baking half; SI V and Sec. V (p. 6) show the choice and conclusions do not rest on the capping factor |
| C-01 | the conclusion concedes bulk quality is not reached; flakes may be thicker than 10–30 nm | partly | answered with the 60 nm case | — |
| D-06 | "suggests"; devices 3, 4 reach 1.4–1.9e12 | no | answered in the D-06 block | — |
| D-10 | worded as "weak" and "onset" | yes; Sec. V states an onset in several devices without periodicity | none | — |
| D-11 | "coarse" agreement; another pocket or formula | yes (6–12 times; pocket discussed) | none | — |
| E-01 | symmetric reproducible features; four-terminal asymmetry is expected | yes (alternatives listed) | none | — |
| E-03 | worded as "first evidence"; not carried into the conclusions | no | severity lowered to Minor | Sec. IV (p. 5) wording; the nanowire paragraph of Sec. V (p. 6) makes no surface-transport claim, and F-01 concerns Hall bars |
| E-04 | unknown outlier rule or window; digitization | partly | answered by the 1440-spectrum sweep; verdict and Medium confidence kept | — |
| E-05 | the paper states the thickness is assumed | no | answered: Sec. IV still concludes the trajectories encircle the perimeter; Major kept | — |
| E-06 | "interpret", "consistent with" | yes; topology preserved on etching is still drawn as a conclusion | none | — |
| E-07 | the coherent-transport dip shows quality | yes | none | — |
| F-01 | conclusion concedes bulk quality not reached | yes | none | — |
| F-02 | "toward" is hedged | yes; nanowire half not shown | none | — |

Contradicted verdicts: D-03 (confirmed against Fig. 2a,b), D-11 (confirmed against the figure), E-04 (see below).

**E-04.** The caption of Fig. 3d describes symmetrization, outlier removal, exclusion of |B| < 2 T, a first-order Savitzky–Golay derivative and a Fourier transform. The outlier rule and window are not given. On the symmetrized data no variant tried makes 1.73 T^-1 the largest peak. A second derivative of the raw −B branch does give 1.72 T^-1 first, so an undescribed or different processing step could explain the inset; it would not show that the described analysis gives the claimed result. Contradicted stands at Medium confidence, not High, because the test uses digitized pixels and a reconstructed chain.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Major | Minor; moved to minor points; findings renumbered | group_B, 06_synthesis | B-05 | severity only |
| 2 | E-03 rated Major | Minor; listed in minor points | group_E, 06_synthesis | E-03 | severity only |
| 3 | E-04 did not report sensitivity to processing | sweep and raw-branch exception added | group_E, 06_synthesis | E-04 | no |
| 4 | E-05, E-06 marked blocked by E-04 although each also fails on its own | blocked-by removed | group_E | E-05, E-06 | no |
| 5 | Density excess assumed 10–30 nm only | 60 nm case added | group_C, 06_synthesis | C-01 | no |
| 6 | Replies on D-06, E-05 not addressed | added | group_D, group_E | D-06, E-05 | no |
| 7 | Inexact quotations | made verbatim | group_D, 06_synthesis | D-10, B-02, E-07 | no |
| 8 | C-001 quotation did not state the Fermi-level point used for A-02; `used_for` lacked A-01, D-10 | quotation replaced, ids added | citations.json, ref_15 | A-01, A-02, D-10 | no |

Final sweep: no source is marked as an error, so none remains in use in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (Ref. [39]), on which only D-12 (Cannot Evaluate) rests.

Not checked: published versions of the sources; the residual in the Fig. 2d inset (not re-derived from data); the authors' numerical data and code (not available); device 3 and 4 values were read from Fig. S5 by eye.
