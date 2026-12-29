# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (verify_citations.py): 8 of 8 entries with a DOI match; 15 entries have no identifier. Sources C-001 to C-008 were compared with the text copies read in this review (arXiv versions).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Gunnarsson et al., 2003 | full_text | error | unsupported | 0.1–0.3 mΩ cm range and "implausibly large" removed; C-06 argument redone |
| C-009 to C-023 | paper refs. 8, 10, 12, 17, 26–31, 33, 40–42, 45 | none | could not open (not attempted in Phase 7) | — | added to the table as unverified; no verdict rests on them |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources).

## 2. Numbers

Figs. 3d, 4c, 2e, 2f and S6b were rendered at 300 dpi or more and re-read.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, Fig. 3d | Cp/T 0.036 at 0.11 K, 0.18 at 0.47 K | same | Cp 0.0040 and 0.084 J/mol/K | yes |
| D-06 | C ∝ T^2.1 | 2.11 | ln(0.084/0.004)/ln(0.465/0.11) | yes |
| D-06 | Ces/γT ≈ 0.016 BCS, 0.31 observed | 0.018, 0.31 | 8.5·exp(−1.44Tc/T)/(T/Tc) at T/Tc = 0.18; 0.036/0.115 | yes |
| D-06 | Δ1/kBTc ≈ 0.24 | 0.25 | 0.15/0.6 | yes |
| D-05 | 1.09 | 1.09 | (0.24−0.115)/0.115 | yes |
| C-04, Fig. 4c | N(EF) ≈ 20; γband 47; ratio 2.6 | same | 2.359 × 20; 121/47 | yes |
| C-06, Fig. S7 | 3.5 T/K | 3.5 | 4kBeN(0)ρ0/π with N(0) = 8.3×10⁴⁷, ρ0 = 1.515×10⁻⁶; cross-check 4.48×10⁴γρ = 35 kOe/K | yes |
| C-06, Fig. 2f | ρ(300 K) 4.1 mΩ cm | 4.1 | read | yes |
| C-06 (new) | about one hole per f.u.; 1–2.5 mΩ cm | 0.8–1; 1.2–2.5 | DOS integrated above EF; 3π²ħ/e²kF²l, n ≈ 1 per 388 Å³, l = 6–3 Å | new |
| C-07 | 1.05×10⁻⁵; 2×10⁻⁶ if factor 5 | 1.05×10⁻⁵; 2.1×10⁻⁶ | 0.154/121²; /5 | yes |
| C-04 (new) | band χ 6.5×10⁻⁴ emu/mol | 6.5×10⁻⁴ | 3.23×10⁻⁵ × 20 | new |
| E-04, Fig. 2e | α 0.24 (69Ga), 0.15 (71Ga) at 30 K | 0.244, 0.151 | α = S·(1/T1T)/K²; also 0.28 and 1.8 at 100 and 250 K with 71Ga | yes |
| E-02, Fig. S6b | K0 ≈ +0.11 % | +0.11 % | line intercept | yes |
| F-05 | flat band at −0.10 eV | −0.10 | −0.49+0.24+0.15 | yes |
| C-02 | terms equal at 7 K | 20.1 and 20.9 mJ/mol/K² | 0.41×49; 0.0087×2401 | yes |
| D-03 | 35 nm | 35.4 nm | Φ0/2πξ², Hc2 = 0.262 T | yes |
| E-05 | RW 3.2 without χ0 subtraction | 3.25 | 72900×0.0054/121 | yes |

## 3. Quotations

build_claims.py on the plain text: 22 claim texts exact, 16 as words only, 6 not found (D-05, D-08, E-04, F-01, F-05, G-06). The six were checked by hand against the extracted text; the differences are symbols, subscripts and line breaks. The Major claims matched as words only (C-04, C-06, C-07, D-06, G-03) were checked by eye for their numbers. Other words-only matches were not checked further.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; build_claims.py reports no problem. D-10 is changed in its block, the synthesis table, the group summary and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Molar γ is large, and the susceptibility is strongly enhanced over band values | partly | answered with evidence; Major kept, since the enhancement is exchange, not mass | — |
| C-06 | T² fit holds; a multidomain sample and a low carrier density explain a high ρ | partly | saturation argument weakened; verdict and Major kept on the Hc2 slope | p.8 (heavily p-doped bands) answers the saturation argument only, not the slope |
| C-07 | The arithmetic is right and the value is the heavy-fermion one | yes | carrier-density dependence added; Major kept | — |
| D-06 | Two-gap form fits; NQR shows a full gap | partly | answered; verdict and Major kept, the Cp data themselves do not show it | — |
| D-10 | NQR shows a coherence peak and three decades of fall; the text says "likely" | partly | verdict lowered to Partially Supported (less severe); Major kept | Fig. 3f supports the narrower statement; the premise of agreement with Cp still fails (Fig. 3d,e) |
| F-05 | A symmetry-based lattice model reproduces the feature | yes | none | — |
| G-01 | "Heavy-fermion-like" is hedged; γ is condensed | yes | none | — |
| G-02 | The abstract says "suggest" | yes | none | — |
| G-03 | Differences from Fe-based, LiV2O4 and f-electron systems are argued on p.9–10 | yes | none | — |

Headline flags (A-01, A-02, D-01, E-07, F-01, F-02, F-04, F-05, G-01 to G-03) follow the title and abstract; every headline claim not Supported is Major, with a narrower form standing.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Saturation range of "good metals" attributed to C-006 and applied to a low-carrier compound | Removed; own Ioffe–Regel estimate and Hc2 slope with multiband caveat; C-006 marked corrected | group_C, 05, 06, citations.json | C-06, C-07 | no |
| 2 | KW finding rested mainly on geometry | Added dependence on carrier density [C-003] | group_C, 06 | C-07 | no |
| 3 | NQR evidence for a gap understated in D-10 | Verdict Unsupported → Partially Supported; I-3 reworded; NQR reply added to D-06 | group_D, 06, claims.json | D-10, D-06 | D-10 yes |
| 4 | Large susceptibility enhancement over band value not mentioned | Added as what speaks for the paper | group_C, 06 | C-04 | no |
| 5 | Unopened paper references mentioned without table entries | C-009 to C-023 added, unverified | citations.json, 06, group_G | G-03 | no |
| 6 | "refs. 31–33 agree with a later paper" | Now "the quoted Z benchmarks agree with ref. 32" | 06 | E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed C-006 statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 to C-023. The γ comparisons (refs. 8, 27, 28; C-04), the A and KW comparisons (refs. 40–42; C-06, C-07), heat-capacity comparisons (refs. 26, 29, 30), Pd and YFe2Zn20 originals (refs. 31, 33; E-05, E-06), flat-band literature (refs. 17, 45; F-05) and frustrated d-electron precedents (refs. 10, 12; G-03) were not opened; no verdict rests on them.
