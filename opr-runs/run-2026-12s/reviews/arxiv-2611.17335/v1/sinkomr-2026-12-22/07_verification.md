# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Dietz 1971 | metadata | could not open | — | kept as unverified |
| C-002 | Newman and Chrenko 1959 | metadata | could not open | — | kept as unverified |
| C-006 | Betto 2017 | metadata | could not open | — | kept as unverified |
| C-008 | Nag 2020 | metadata | could not open | — | kept as unverified |
| C-009 | Lacerda et al. 2017 | full_text | error (content supports; wrong title, no authors) | misattributed | reference corrected |
| C-010 | JCGM 100:2008 (GUM) | metadata | could not open (not opened) | — | removed; statement marked unverified judgement |

Valid: C-003, C-004, C-005, C-007 (4 sources; authors and year added to C-007). Quotations of C-003, C-004, C-005, C-007 and C-009 were matched in the downloaded texts. Record lookup: 9 matches among the 9 entries it compared after the fixes, plus C-010 matched before and after.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | weight at 858.4 eV ≈0.4±1.3 | ≈1.7±0.8 | Fig. 2c at 600 dpi: the 0.4±1.3 bar is at 858.0 eV; the bar next to the 858.4 eV line is 1.7±0.8 | no, fixed |
| C-01 | anti-Stokes/Stokes 0.4 (2M), 0.06 (1M) | 0.35, 0.05 | Fig. 1e Gaussian areas ×≈10.8 (elastic peak) and ×10 (Fig. 3e unit, checked against Fig. 3b differences) | yes |
| C-01 | 10¹–10² above n | ≈50 (1M), ≈300 (2M) | 0.06/1.2×10⁻³; 0.4/1.2×10⁻³ | no, fixed |
| C-07, D-01 | ≈45 K | 44 K | 16 µJ/cm² / 120 nm = 14.9 J/mol; Debye θ=600 K, 2 atoms | yes |
| C-02 | 2.4σ, 1.4σ; χ² 2.5 and 8.8 | same | script on digitised points | yes |
| C-03 | 17, 27.7, 43, 93 ps | same | script on digitised points | yes |
| C-04 | 168, 102, 36 | same | 28, 17, 6 ps / 0.167 ps | yes |
| C-05 | 270 fs ↔ 2.4 meV; 150 meV ↔ 4 fs | paper uses h/Γ: 15 meV; 28 fs | h = 4.136 meV·ps | no, block rewritten |
| D-03 | 1.97 ps/η | 1.97 | 1/(410 × 1.24×10⁻³) | yes |
| B-02 | 16 and 58 µJ/cm² | 16.3, 57 | incident × (1−e^−αd) | yes |
| A-04, C-10, C-06 | 105.6 meV; 1.6σ, 1.4σ; 58% | same | direct | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's text: 27 exact, 1 as words only (C-02), 3 not found by the program (B-04, C-01, E-04). Those three and C-02 were checked by hand and are verbatim across line-end hyphens. C-03's text stopped before its number and was completed in the registry and block.

## 4. Consistency

No differences between blocks and `claims.json` after it was rebuilt from the registry and blocks. The synthesis table was updated for C-05, C-07 and C-09.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | pump selection rule creates correlated ∆MS=0 pairs | yes: nothing shows the correlation survives or that the signal is those pairs | none | — |
| B-05 | selection rule excludes direct double magnons; resonance differs | yes: Fig. 2c window includes elastic and 1M weight | none | — |
| B-01 | difference is larger despite 3.5× less energy | yes | none | — |
| B-02 | same as B-01 | yes | wrong supporting number fixed | — |
| B-04 | caption defines the window | yes: not a 2M quantity | none | — |
| C-01 | excess well above errors | yes | none | — |
| C-02 | 4 ps lies above the resolution-broadened step | yes: one point | none | — |
| C-03 | stated ±11 ps | yes: model dependence | none | — |
| C-04 | p3 and p8 distinguish dephasing from recovery | partly; block wrongly said the abstract omits it | answered with evidence; Major kept on the uncertainty of the factor | — |
| C-07 | offered only as "likely"; 2M decay is read separately | no | severity lowered Major → Minor | p8 and Fig. 3c caption (p7) hedge it as possible thermal contribution; p8 rests the separate timescale on the measured decay, not the origin, so conclusions stand; overlap is carried by C-01 |
| C-09 | spectra show the 1M peak unmoved | no | verdict Unsupported → Partially Supported; severity Major → Minor | Fig. 3a (p7): 1M maximum unmoved within about 20 meV at 4, 10, 200 ps; the order conclusion rests on the linewidth (Fig. 3c, p8) |
| D-01 | no broadening; little heating | yes | none | — |
| D-02 | claim is hedged "likely" | yes | none | — |
| D-04 | 2M weight persists tens of ps | yes | none | — |
| E-03 | theory allows finite-momentum pairs | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2c value at 858.4 eV misread | ≈1.7±0.8 | group_B, 00_extraction | B-02 | no |
| 2 | Time conversion: paper's numbers follow h/Γ, not ħ/Γ; 28 fs matches the secondary width | C-05 rewritten | group_C, synthesis, ref_19, ref_21 | C-05 | Unsupported → Cannot Evaluate |
| 3 | Said a per-delay 1M shift was not a free parameter; Methods fit the reference separately | removed; Fig. 3a used | group_C, synthesis | C-09 | Unsupported → Partially Supported; Major → Minor |
| 4 | Severity of hedged thermal attribution | Minor | group_C, synthesis | C-07 | Major → Minor |
| 5 | Size of excess understated | ≈50 and ≈300 times | group_C, synthesis | C-01 | no |
| 6 | Said the abstract omits the dephasing caveat | reworded | group_C, synthesis | C-04 | no |
| 7 | GUM cited without being opened | removed | 05_methods, citations.json, synthesis | none | no |
| 8 | C-009 title and authors; C-007 authors | fixed | citations.json | D-01, C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than in its corrected form, and no use of the removed source.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 and C-002 (pump energy below electronic excitations, A-01; absorption coefficients behind n_mag and the 1.20 eV comparison, B-02, C-01); C-001 and C-006 (equilibrium widths, C-05); C-008 (double-magnon dominance of the equilibrium 2M signal, B-04, B-05). No Contradicted verdict or Critical severity rests on them.
