# Verification log

Done in a fresh context: yes (a separate agent with the phase files and not the reasoning that produced them)
Web access: yes (sources checked in the copies downloaded in this run; records looked up with verify_citations.py)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources; all records match). Text re-read for C-001 to C-005; C-006 and C-007 carry no Critical, Major or Contradicted finding and keep their recorded quotations. Qualifications added to the notes of C-001 to C-004.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 g-factors | g_c 0.86, g_ab 2.57 | 0.857, 2.571 | g_J = 6/7; doublet ±1/2: g_J and 3 g_J | yes |
| C-06 excited doublet | 1.4, 1.9 | 1.37, 1.89 | 2 g_J ×0.801; g_J × 2×0.758×0.651×√5 | yes |
| C-06 low-T χ ratio | 1.8, then 1.35 | 130/70 = 1.86; √ = 1.36 | CEF model: χab/χc ≈ 10 at 2 K before λ = 58 mol/emu, 1.43 after | incomplete: exchange term now stated |
| C-06 Rashba enhancement | ab 1.36; c not given | ab 1.36, c 3.64, ratio 2.7 | 1/√(1 − a²/(2(1+a²))); √(1+a²), a = 3.5 | c-axis value was missing |
| C-06 enhancement over HP(g) | 4.2, 4.0 | 4.2, 4.0 | 6.9/1.63; 2.2/0.55 | yes |
| B-02 B20 | 1.93 K, split 7.0 K | 1.93 K, 7.0 K (B40 = −0.18) | 10×18.5/96; diagonalization; formula checked on the rendered page 12 | yes |
| C-02 | HP 0.70 T; 1.6 and 0.55 T | same | 1.85×0.38; ×2/g | yes |
| C-03 | 6.8, 16 T | 6.85, 16.1 T | 0.693×0.38×(26, 61) | yes |
| A-07 ratio | 0.93–0.94 | 1.40/1.50 = 0.93; 0.48/0.52 = 0.92 | embedded images of Figs. 2 and 3 viewed again | yes |
| A-04 Fig. S1 identity | 0 T curve equals Fig. 2(c) | about 1.51 at 0.42 K, 0.53 at 0.1 K | embedded Fig. S1 image against Fig. 2(c) | yes, by eye |
| B-08 CeRh2As2 ρc, ρa | ≈129, ≈60 µΩ cm | ≈129–130, ≈60 | Fig. 2(b,c) of C-005 | yes |
| B-08 ρc from C-003 | 119 µΩ cm | 55 × 2.17 = 119 | derived with the ratio from C-005 | yes, but not independent |

## 3. Quotations

All 33 claim texts were matched by build_claims.py: 14 exact, 15 as words only, 4 not found. The four not found (A-05, B-01, C-02, D-03) and the words-only texts of the Major findings, B-08 and D-07 were read against the layout text; they are verbatim, split there by figures, columns or symbols. The remaining words-only texts (A-01, A-06, A-07, B-03, D-02, D-05, D-06) were not all checked symbol by symbol.

## 4. Consistency

No difference between blocks, synthesis appendix and `claims.json` after the changes. The registry cited C-009 for reference [38]; it is C-007.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The text says "typically"; the introduction calls the state "putative even-parity" | yes: partly Pauli-limited triplets are not excluded | none, Major | — |
| C-06 | The bilayer model itself gives c/ab ≈ 2.7; the raw χ ratio gives g ratio only 1.36 | no | answered with evidence; verdict and Major kept, since the share still depends on g | — |
| C-08 | It is a model estimate "∼ 3.5" using published CeRh2As2 models | yes: inputs and g are not stated | none, Major | — |
| D-01 | The introduction says "putative even-parity state" (p. 1) | yes | none, Major: the abstract states it as fact | — |
| D-03 | The paper only "challenges", and offers lower two-dimensionality (p. 5) | partly: disorder reply added, with the robustness reported in C-004 | answered with evidence, Major | — |
| D-04 | "suggests" is hedged; other theories are offered (p. 5) | partly | confidence High to Medium; Major kept | — |
| B-08 | The sentence follows "ρab = 125 µΩ cm", so it means in-plane, where CeRh2As2 is far lower | no | verdict lowered (Contradicted to Partially Supported); severity Major to Minor | p. 3, "superconductivity onsets at the remarkably high resistivity of ρab = 125 µΩ cm"; with "in-plane" added, the comparison and B-09 stand |
| B-09 | ρ(Tc) and C/T are within about 20% of UBe13; UBe13's ρ also falls at Tc | partly | falling ρc no longer used as a difference; Major kept: equal incoherence still needs carrier density or disorder control | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 read against the in-plane context of the sentence | Partially Supported, Minor; moved from main problems to minor points | group_B, synthesis, claims.json, ref_44 | B-08 | yes |
| 2 | C-06 omitted the larger c-axis Rashba enhancement and the exchange term in the χ ratio | Both stated | group_C, synthesis | C-06, C-08 | no |
| 3 | C-07 was Contradicted on an assumed compound name | Unsupported, Minor | group_C, synthesis, claims.json | C-07 | yes |
| 4 | [36] ρc presented as if a second measurement | Stated as derived from [44] | group_B, synthesis, citations.json | B-08 | no |
| 5 | B-09 used the fall of ρc as a difference from UBe13 | Removed as a difference | group_B, synthesis | B-09 | no |
| 6 | Disorder argument omitted that C-004 finds the odd phase fairly robust | Added | group_D, synthesis, citations.json | D-03 | no |
| 7 | D-04 confidence | High to Medium | group_D, synthesis, claims.json | D-04 | no |
| 8 | Wrong citation id in the registry | C-009 to C-007 | 02_claims_registry | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that the review relies on. Ott et al. [2], Rauchschwalbe et al. [24] and references [21], [22] were not opened and carry no finding.
