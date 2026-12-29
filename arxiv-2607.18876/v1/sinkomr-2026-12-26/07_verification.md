# Verification log

Done in a fresh context: yes
Web access: yes (record lookups through Crossref; sources were read from the open copies downloaded earlier in this run; the publisher site was not contacted)

## 1. Sources

`verify_citations.py` reported 18 records matching, with no mismatch. Titles it could not match as strings contain markup or formulas. All 17 recorded quotations were found in the text of the copy read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Rakhmanov et al. 2026, paper's ref. [40] | metadata | could not open | none | stays unverified; A-04 and C-06 stay Cannot Evaluate |

Valid: C-001 to C-017 (17 sources). Checked further, against the text or figures of the copies, because Critical, Major or Contradicted items rest on them: C-001 (susceptibility about 0.44e-4 emu/g, H in the ab plane, Fig. 1c; reflectance near 0.4), C-002 (no line near 1430 cm−1 in the Fig. 1 reflectance; resistivity about 18 mΩ cm above Tc; mode strengths), C-003 (low reflectance; phase separation), C-005 (no line near 1430 cm−1 in the Fig. 1 reflectance; ambient cleave; gap at 95 cm−1), C-006 (broad peak near 1600 cm−1; 5-10% loss), C-011 (gap near 8 meV, spin waves to 70 meV), C-017 (carbonate range).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03 ωpl² of the band | 5.7e5 cm−2, ωpl 750 cm−1 | 5.67e5, 753 | σpeak[Ω−1cm−1] = ωpl²/(60γ) with ωpl, γ in cm−1; 60 × 150 × 63 | yes |
| F-03 Δε | about 70 | 70 | 5.67e5 / 90² | yes |
| F-03 Δμ | ≤ 4e-3 | 2.2e-3 to 3.3e-3 | CGS: volume χ = 0.44e-4 emu/g × (4 to 6 g/cm3); Δμ ≤ 4πχ, since the resonance's share of the static susceptibility, (2/π)∫χ''/ω dω, cannot exceed the whole. K0.8Fe1.6Se2 with about 107 Å3 per formula unit gives 4.3 g/cm3 | yes |
| F-03 equivalent Δε | ≲ 0.4, over 100 times too small | ≲ 0.4; ratio about 175 | at normal incidence a thick sample measures sqrt(μ/ε), so analysis with μ = 1 returns ε/μ and a magnetic resonance enters with size about |ε|Δμ. |ε| = 100 is generous (ε2 = 60σ1/ω is about 70 at 90 cm−1) | yes |
| C-07 | axis too small by 1e4 | ρ = 1/70 = 1.43e-2 Ω cm; axis reads 0.0143 × 1e-4 | σ1 × ρ(plotted) = 1.0 at all seven points of Fig. 6c, d | yes |
| E-05 | ωpl must be squared | ωpl/γ is dimensionless, a conductivity in cm−1 units is a frequency | page image confirms that no square is printed | yes |
| E-02 refit | q 1.18-1.38, 1/q 0.72-0.85, ω0 1428-1430, γ 18-21 | same | script rerun on the Fig. 4 image; rms 3.8 for the linear wide-window baseline (q 1.18), 1.9-2.3 for the others (q 1.31-1.38) | yes; fit quality added to E-02 |
| C-03 | σ(0) = 70 Ω−1cm−1 | 69.8 | 586² / (60 × 82) | yes |
| C-04 | ratios 12-13 | 13.4, 12.3 | 7840/586, 7200/586 | yes |
| F-02 | 180-250 cm−1 | 176 (C-002), 246 (C-005) | quadrature sum of the 65-122 cm−1 modes; single 96.8 cm−1 entry | yes |

The F-03 conclusion holds for magnetic-dipole absorption by the antiferromagnet. It does not bound electric-dipole processes that involve magnons, and it uses the susceptibility of a related crystal. The wording was narrowed accordingly.

## 3. Quotations

`build_claims.py` matched 37 of 44 claim texts (22 exactly, 15 as words only). A-02, B-05, B-06, C-04, C-05, C-09 and E-05 were not matched and were compared by hand with the layout text or page image; they agree. The texts behind F-03, E-03, E-06, G-02, C-02, B-04, C-07 and E-05 agree with the paper. The Raman wording in E-06 was checked against the copy of C-006.

## 4. Consistency

Before the changes below, blocks, synthesis table and `claims.json` agreed. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 (Critical) | The text only supposes a relation and says the origin deserves further study; 'related to' could mean an electric-dipole process involving magnons | partly | answered with evidence: the abstract and Sec. 4 drop the hedge; no such process is proposed. Verdict and severity kept | — |
| E-03 (Major) | The line is narrow, unlike a carbonate layer; related crystals cleaved the same way show none; 'presumably' hedges the discrete mode | yes | none. The line raises R (Fig. 2); a thin absorbing film on a weakly metallic substrate can do that too, so the direction does not decide the surface question. A Fano shape does not say which continuum | — |
| E-06 (Major) | A side remark that no conclusion uses; mesoscopic coexistence agrees with the Raman study's phase separation | no | severity lowered to Minor; verdict kept | Abstract and Sec. 4, p. 9 state mesoscopic coexistence and do not use the dispute, so every conclusion stands once the sentence is removed or reworded |
| G-02 (Major) | Only 'support' is claimed; microstructure, superconductivity and family literature all agree | yes | none on verdict or severity; confidence High to Medium, a judgement resting partly on F-03 | — |
| C-02 (Major) | The fixed γ and its reason are stated; transport agrees; σ(0) is tied to the data | partly | answered in the block; severity kept, because the abstract and Sec. 4 list the scattering-rate dependence without the restriction, so the stated-limitation cap does not apply. Confidence High to Medium | — |

Contradicted verdicts below Major were also read for a reply. B-04: 'other IBS' may have meant other families; verdict kept, confidence High to Medium. C-07 and E-05: nothing in the paper answers them.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 rated Major although no conclusion rests on it | Minor; moved from main problems to minor points; later problems renumbered | group_E, 06 | E-06 | no (severity) |
| 2 | E-06 block omitted that the Raman abstract says 'falls sharply' | added | group_E | E-06 | no |
| 3 | F-03 said the estimate would fail only for an electric-dipole-active magnon; the hedge in the paper was not addressed | scope restated; defence added; plain-language sentence narrowed | group_F, 06 | F-03 | no |
| 4 | C-02 compared a zero-frequency Drude value with a band peak as if at one frequency; disclosure by the paper not weighed | reworded; defence added; confidence Medium | group_C, 06 | C-02 | no |
| 5 | Confidence higher than the judgement allows | B-04 and G-02 Medium | group_B, group_G, 06 | B-04, G-02 | no |
| 6 | E-02 range did not say that 1.18 comes from the poorest fit | added | group_E | E-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (the paper's ref. [40]): A-04 (transport transition), A-06 (comparison compositions) and C-06 (agreement with measured resistance), all Cannot Evaluate. No Critical finding and no Contradicted verdict rests on it.
