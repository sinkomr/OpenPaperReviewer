# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): 7 of 7 records match (first author and year; titles with markup compared by hand). Supporting quotations found in the open copies read (C-005 checked by eye, two-column layout).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Oka et al. 2015 | full_text | error | other (hedge stated as finding) | patched in B-02 and synthesis |
| C-003 | Ok et al. 2021 | full_text | error | unsupported (one phrase in C-06) | patched; argument unchanged |
| C-004 | Zhang et al. 2021 | full_text | error | unsupported (one phrase in synthesis) | patched; argument unchanged |

Valid: C-001, C-005, C-006, C-007 (4 sources). All seven open copies are preprints or an accepted manuscript.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 sheet resistance | 0.11 Ω | 0.113 Ω | 1.02×10⁻⁹ Ω m / 9×10⁻⁹ m | yes |
| A-04 mean free path | 2 µm | 2.04 µm | k_F = (3π²·10²⁷)^(1/3) = 3.09×10⁹ m⁻¹; ħk_Fµ/e | yes |
| A-04 cyclotron radius, 5 T | 0.4 µm; 47 nm at lower n | 0.41 µm; 47 nm | ħk_F/(eB), n = 10²⁷ and 1.5×10²⁴ m⁻³ | yes |
| B-01 A from Fig. 2a | 9.7×10⁻⁴, 175× | 9.71×10⁻⁴, 175× | (2.83 − 0.102)/53²; /5.54×10⁻⁶ | yes |
| B-02 resistivity implied by source | some tens of times ρ0 | 4.2 µΩ cm, 41× | 1/(neµ), n = 1.5×10²² cm⁻³, µ = 100 cm²/Vs | yes |
| B-02 A from source Fig. 5a | 3×10⁻⁴ µΩ cm K⁻² | 2.5–3×10⁻⁴ | marker read on the figure | yes |
| B-04 inset against MR | about 20 % below | 16 % below | 1.04 / (0.102 × 12.2) | no, corrected |
| C-01 Hall angles | 0.20, 0.10; swapped 0.16, 0.127 | 0.199, 0.101; 0.159, 0.127 | ρxy/ρxx with ρxx = 1.25, 1.96 | yes |
| C-02 fit against data, 5 T | σxx 0.4, σxy one third | 0.4, 0.33 | 0.3/0.75; 0.4/1.2 (Figs. 2e,f re-read) | yes |
| C-05 width ratio | about seven times | 7.2, 6.7 | 1.8/0.25; 1/0.15 (Fig. 3 re-read) | yes |
| E-03 cell mismatch | 0.7 %, 2.7 %; 2.2 %, 0.3 % | same | 5.56, 5.67 against 5.522 and 5.685 Å | yes |
| A-03 c from peaks | 4.03, 4.09, 3.95 Å | 4.03, 4.09, 3.95 Å | λ/sin θ; ε_z = 2ν/(1−ν)·0.0064 | yes |

The printed two-band formula (C-03) was compared with the rendered p. 6 and with the inversion of Eqs. (3)–(4): the finding holds.

## 3. Quotations

All 31 claim texts were matched against the paper's text by build_claims.py: 27 exact, 2 as words only (C-04, E-01: symbols), 2 not found (C-02: page break and superscripts; F-03: hyphenation). All four were checked by hand and are verbatim and correctly located.

## 4. Consistency

No disagreement between scrutiny blocks and the synthesis table was found in the draft. claims.json was rebuilt from the registry and the blocks after the changes. Group C verdict counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | LaFeO3 buffer separates SrNbO3 from the substrate | no | answered in block: untested | — |
| B-02 | nothing rests on the sentence; other SNO/STO reports are cited | no | severity lowered Major → Minor | Sec. IV p. 10 (no use of ρ0 or A); p. 6 (comparison with [51, 81]): conclusions stand without the sentence |
| C-02 | deviation is stated; only orders of magnitude quoted | partly | answered; Major kept | — |
| C-03 | typesetting error; model stated correctly earlier | partly | severity lowered Major → Minor | Eqs. (2)–(4), p. 5, give the standard model, so correcting the printed line changes no conclusion; the model output is judged in C-05 |
| C-05 | only the dip–peak–dip structure is claimed | no | verdict lowered Contradicted → Partially Supported; Major kept (C-06 leans on it) | Fig. 3(f), p. 6, shows the same sign sequence; the width mismatch remains |
| C-06 | hedged wording; M–H hysteresis | partly | answered; unchanged | — |
| D-02 | initial rise is plotted; "partial" negative MR | partly | answered; Major kept (headline rule) | — |
| D-04 | orientation-specific, two samples, absent in bare film | partly | answered; unchanged | — |
| D-05 | control is reported in the supplement | no | answered; Major kept | — |
| D-06 | only "consistent with" | no | answered; unchanged | — |
| E-03 | layer-projected bands justify the surrogate cell | no | answered; unchanged | — |
| E-04 | bands touch at a single point | no | answered; unchanged | — |
| E-05 | curvatures are opposite as stated | no | answered; unchanged | — |
| F-01, F-02 | hedged "Weyl-like"; theory supports the role of distortion | yes, via D-04 and E-03 | none | — |
| F-03 | Sec. III D says "could contribute" | no | answered; unchanged | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 verdict stronger than the claim's wording allows | Partially Supported | group_C, synthesis, claims.json | C-05, C-06 wording | yes |
| 2 | B-02 rated Major | Minor; moved to minor points | group_B, synthesis, claims.json | B-02 | no (severity) |
| 3 | C-03 rated Major | Minor; moved to minor points | group_C, synthesis, claims.json | C-03 | no (severity) |
| 4 | Source statements overstated (C-002, C-003, C-004) | reworded | group_B, group_C, synthesis, citations.json | B-02, C-06, D-06 | no |
| 5 | "about 20 % below" | about 16 % | group_B | B-04 | no |
| 6 | Parish–Littlewood cited from recall, not in the table | cited to C-005, which discusses it | group_B, citations.json | B-05 | no |
| 7 | "S6/S7" inconsistency misdescribed (no S6 is cited) | reworded | synthesis | none | no |
| 8 | Citation verification marked partial for paper references the review does not rely on | all; limit kept in Appendix C | synthesis, run.json | none | no |

Main problems I-9 to I-12 of the draft are renumbered I-8 to I-11.

Final sweep: after corrections, a search of every phase file found no remaining use of a removed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's references listed in Appendix C of the synthesis were not opened, and no verdict rests on their content.
