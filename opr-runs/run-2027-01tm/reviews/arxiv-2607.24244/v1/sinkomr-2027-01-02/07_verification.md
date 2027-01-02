# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 13 records match. C-009 "mismatch" is the year only (arXiv 2025, published 2026; Crossref gives Science 393, 272-279, doi:10.1126/science.adx3027). C-015 was not found under the recorded identifier. Quotations were matched mechanically against the downloaded copies; all were found except C-002, whose abstract was not reopened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ryu et al. 2012 | abstract | could not open (full text) | — | status set to unverified: the 410 µΩ cm value attributed to it was never seen |
| C-005 | Narayanan et al. 2015 | full_text | error | unsupported | D-07 sentence rewritten; corrected |
| C-015 | Hulliger 1973 | metadata | could not open | — (recorded DOI was wrong) | DOI replaced with …90150-1; stays unverified |

Valid: C-001, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (12 sources). The recorded quotations of C-001 and C-008 did not bear on the statements attached to them, although the sources do; both quotations were replaced. Sources behind Critical and Major findings were reopened at the relevant passage or figure (C-001 Fig. 4a, C-003, C-005 Fig. 1a, C-006, C-007, C-009, C-010).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-3 ratios | 3.1-4.1; 3.5-4.6; 8.3-10.9 | same | 410, 460, 1100 divided by 132 and 101 | yes |
| D-07, I-2 densities | 1.8e25, 2.4e25 m^-3; factor 1.3 | 1.78e25, 2.37e25; 1.33 | n = B_c/(ρe), ρ = 49, 58 µΩ cm | yes |
| D-03 | 10^0.143 = 1.39; 10^0.342 = 2.20 | same | direct | yes |
| I-1, C-08 mean free path | 26 nm; 1.8 µm | 25.9 nm; 1.82 µm | l = ħk_F/(ne²ρ), k_F = (3π²n)^(1/3) | yes |
| C-06 Bloch-Grüneisen | n = 1.9-2.2, R² > 0.996 | 1.92, 2.23; 0.997 | numerical J5, fit over 10-100 K, Θ = 250, 300 K | yes |
| C-09 slopes | 0.30, 0.28, 0.80, 0.43, 1.07 | same within reading error | (ρ300 − ρ2)/298 | yes |
| C-02 | seven; 1.4-1.5 | 7.4; 1.37-1.51 | 74/10, 74/54, 74/49 | yes |
| E-01 | 10-13 times NbAs; about 60 times Cu | 10.3-13.4; 59 | 100, 130 / 9.7; 100/1.7 | yes |
| D-02 derivative | "1.4 to about 1.6 %/T from 1 T to 10 T, and vanish at B = 0" | values right, sentence unclear | 2 × 0.7 %/1 T | reworded |

Fig. 5c (arrow near 1.75 T, slope 2 from 0.3 to 1.6 T), Fig. 3c (Γ-Z crossing) and the NbSiSb curve of C-001 Fig. 4a were looked at again.

## 3. Quotations

`build_claims.py` found 37 of 40 claim texts exactly. A-01, A-05 and D-09 were checked by hand: verbatim, broken only by hyphenation at line ends.

## 4. Consistency

No differences among blocks, synthesis appendix and `claims.json` after rebuilding it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 | Several indications converge; TaAs2 wires showed Aharonov-Bohm oscillations | partly | answered with evidence (different compound) | — |
| D-08 | The claim says "likely" | yes: the Conclusions drop the hedge | none | — |
| D-07 | Cited classical cases keep linear MR at 300 K | yes, wording wrong | answered with evidence (rewritten) | — |
| D-03 | The plotted numbers are log10 of tesla | yes | none | — |
| C-03 | p. 14 says "up to", and bulk TaSiAs data are unavailable | no | answered with evidence; Major kept, since a headline range must be restated | — |
| C-04 | Only a general trend is claimed | yes | none | — |
| C-06 | The text says "suggests" | yes: the Conclusions state it as fact | none | — |
| C-07 | p. 12 states the surface-bulk overlap; the claim says "suggestive" | yes: the caveat does not address topology | none | — |
| C-09 | It is a subsidiary argument that no conclusion repeats | no | severity lowered, Major to Minor | Conclusions, pp. 19-20, do not use the electron-phonon argument; the surface conclusion is judged in C-08 |
| C-10 | "Likely" to enrich surface states | yes | none | — |
| A-07 | Same SiO2 shell protected TaAs2 wires (p. 4) | yes | none | — |
| B-01 | Linearity holds apart from spin-orbit gaps; Fig. S16 | partly | answered with evidence (Fig. 3b, Fig. S16) | — |
| B-04 | A crossing that survives spin-orbit coupling on a C4 line is itself the symmetry argument; Cd3As2 is the precedent | no | verdict changed to Supported; severity removed | Fig. 3c and p. 11: gapless crossing on Γ-Z with SOC; representations are an optional explicit check, so the hedged wording "indicative of" holds |
| B-07 | The bands give qualitative transport features | no | severity lowered, Major to Minor | pp. 11-12 (steep bands, surface bands); Conclusions, pp. 19-20, report the calculations without any transport prediction, so no conclusion changes |
| E-01 | Applications are worded as potential | no | severity lowered, Major to Minor | Conclusions, p. 19, "suggest their potential use"; no experimental conclusion rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 asked for an explicit check the claim does not need | Supported, no severity; summary, headline table, Section 2, Topic I-6 and minor list updated | group_B, synthesis, claims.json | B-04 | yes: Partially Supported (Major) to Supported |
| 2 | Severity too high | B-07, C-09, E-01 to Minor; I-5 reduced to A-07 | group_B, C, E, synthesis, claims.json | B-07, C-09, E-01 | no |
| 3 | C-005 cited for something it does not say | Rewritten; C-008 added to (iii) | group_D, citations, synthesis | D-07 | no |
| 4 | Wrong DOI for ref. 33 | Replaced | citations, ref_33, synthesis | C-11 | no |
| 5 | C-002 marked confirmed for a value not seen | Unverified | citations, synthesis | C-03 | no |
| 6 | Unclear derivative sentence | Reworded | group_D | D-02 | no |
| 7 | Replies not addressed | Added to blocks | group_B, C, E | B-01, B-07, C-03, C-08, C-09, E-01 | no |
| 8 | Quotations of C-001 and C-008 did not bear on the use | Replaced; uses of C-008 and C-014 completed | citations | C-03, C-08, D-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the removed C-005 statement or the wrong DOI. The registry needed no change.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the NbSiAs value of 410 µΩ cm, taken from the paper, used in the ratios of C-03); C-015 (ref. 33, C-11, Cannot Evaluate). Neither supports a Critical finding or a Contradicted verdict.
