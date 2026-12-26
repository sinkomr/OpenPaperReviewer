# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001 to C-010 (10 sources). All ten records matched in the record lookup. The quotations for C-001, C-002 and C-006 to C-010 were found in the arXiv copies, and the C-001 cell parameters and site occupancies (the basis of the C14 Laves finding) were re-read there. C-006 names the Re0.56 cell (a ≈ 5.255 Å, c ≈ 8.593 Å) a 12-atom C14 Laves phase. The abstracts of C-003, C-004 and C-005 were re-read through OpenAlex; their full texts were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 slope, 0–8 GPa | −0.029 K/GPa | −0.029 | least squares on 3.910, 3.718, 3.688, 3.667, 3.647 K: −1.154/40 | yes |
| D-05 slope, 2–8 GPa | −0.012 K/GPa | −0.012 | −0.234/20 | yes |
| D-02 change for x = 0.10 | 17% | 17.4% | (48.8 − 40.3)/48.8 | yes |
| B-01 GL Hc2, onset (x = 0.10 / 0.20) | 6.2 / 8.6 T | 6.5 / 9.0 T | own colour extraction of Fig. 2, 95% level; paper plots 6.19 / 8.8 T | yes, within criterion spread |
| B-01 GL Hc2, midpoint | 5.7 / 6.5 T | 5.7 / 6.4 T | own extraction, 50% level | yes |
| B-01 GL Hc2, near-zero | 5.3 / 3.5 T | 5.4 / 3.0 T | own extraction, 3% level; few points for x = 0.20 | reversal yes; value depends on threshold |
| B-03 Maki, midpoint / near-zero (x = 0.20) | 0.86 / 0.58 | 0.90 / 0.50 | √2 × WHH / (1.86 Tc) on own points | yes, approximately |
| B-07 M at 2 mT from Fig. 5 | −0.2 emu/g | −0.21 (x = 0.10), −0.20 (x = 0.20) | inset slopes read from fig5: about 0.10 emu/g/mT × 2 mT | yes |
| B-07 full shielding | −0.18 emu/g | −0.175 | 20 Oe/(4π × 9.1 g/cm³) | yes |
| C-01 Hc1 from λ, κ | 1.48 mT | 1.48 mT | Φ0/(4πλ²) × (ln κ + 0.12), λ = 740 nm, κ = 121 | yes |
| C-04 implied Tc(Nb) | ≈ 8.8 K | 8.75–8.80 K | three Table 1 averages with Re 1.70, Ti 0.40, Zr 0.61, Hf 0.128 K. Table rows give Tc(Nb) − Tc(Re) ≈ 7.0 K, and Tc(Nb) ≤ 9.0 K even if Ti, Zr and Hf contribute nothing | yes |
| C-04 ratios with Nb 9.25 K | 0.97, 1.13, 1.87; midpoint x = 0.20 1.00 | same | 5.423/5.57, 5.419/4.81, 3.907/2.095, 4.83/4.81 | yes |
| A-06 resistivity ratio | 4.4 | 4.4 | 217/49; 261/60 | yes |
| B-04 ξ | 7.29, 6.12, 9.67 nm | same | (Φ0/2πHc2)^½ | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text by `build_claims.py`; 34 matched exactly. A-05 and B-02 were not matched because of a line break and a hyphenation; both are verbatim on checking by hand (pp. 5 and 7).

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table was updated to the same values. The B-01 summary ("onset criterion only") contradicted its own midpoint figures (correction 1).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Ref. 31, the source of the structure, calls the phase hcp | yes: its own refinement is a C14 cell | none | — |
| A-04 | The difference is one of Tc criterion | partly | answered with evidence (Fig. 4(c) onset about 3.7 K, further from 4.4 K) | — |
| B-01 | Onset is the stated criterion and the ranking holds at midpoint too | no; the review said onset only | wording corrected; confidence High to Medium; severity kept, since bulk shielding sets in only below about 2.5 K (Fig. 4(b)) | — |
| B-03 | 0.86 at midpoint is still close to unity | partly | wording corrected; confidence High to Medium; severity kept with B-01 | — |
| B-05 | The 4.46 K onset lies inside the resistive transition, which the paper says is broad | no | verdict lowered from Contradicted to Partially Supported; severity Major to Minor | p. 5 and Fig. 1(a) inset (broad transition, midpoint 4.83 K); the critical-field consequence stays in B-01 |
| B-07 | Fig. 4 is used only for onset temperatures and ZFC–FC separation; Hc1 comes from Fig. 5, which is consistent with full shielding | no | severity lowered, Major to Minor | pp. 9–10, Figs. 4 and 5: no conclusion uses the Fig. 4 magnitude |
| C-01 | The value follows the standard procedure on measured data | yes | none | — |
| C-04 | Other reference values give ratios above one | yes: Table 1 itself requires Tc(Nb) ≤ 9.0 K | none | — |
| D-05 | The slope is called approximate and the sign, the main point, holds | yes | none | — |
| E-01 | "A key organizing variable" is meant within this series | yes | none | — |
| E-03 | Broad transition and minimum RRR are direct signs of disorder | no (RRR not addressed) | verdict Unsupported to Partially Supported; severity Major to Minor | p. 5 ("compositional inhomogeneity, disorder, or granularity") and Fig. 1(c): inhomogeneity is shown, and no headline result rests on the ranking of disorder |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 and the synthesis said the x = 0.20 ranking holds only for onset values; the midpoint values keep it | states onset and midpoint, reversal only near zero; near-zero value marked threshold-dependent; confidence Medium | group_B.md, 05_methods.md, 06_synthesis.md | B-01, B-03 | no |
| 2 | B-05 judged Contradicted although the magnetic onset lies inside the resistive transition | Partially Supported, Minor | group_B.md, 06_synthesis.md | B-05 | yes |
| 3 | B-07 rated Major although no conclusion uses the Fig. 4 magnitude | Minor; moved from main problems to minor points | group_B.md, 06_synthesis.md | B-07 | no |
| 4 | E-03 judged Unsupported, Major, without weighing the RRR minimum, while its own text allowed a narrower statement | Partially Supported, Minor | group_E.md, 06_synthesis.md | E-03 | yes |
| 5 | A-04 did not use the paper's magnetic onset for x = 0.56 | added | group_A.md | A-04 | no |
| 6 | Main findings renumbered after corrections 3 and 4 | I-7 is now I-6 | 06_synthesis.md | C-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003, C-004 and C-005 were read as abstracts only.
