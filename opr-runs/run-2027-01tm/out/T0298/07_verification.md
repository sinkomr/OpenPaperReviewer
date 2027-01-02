# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Couder, Phys. Rev. Lett. 22, 890 (1969) | abstract | could not open | none | stays unverified; only the 0.19 m0 mass behind D-06 (Minor) rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records of all seven matched by DOI lookup. Sources were re-read from the copies saved in this run. C-001 figures and Hall-bar size come from the preprint. C-003 was quoted correctly, but the review had left out its statement that Berry-phase properties extend over at least 50 meV, which bears on D-08 (corrections 1). The uses of [2]-[22] background records not checked in Phase 1 rest on no finding.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | 4.8×10¹² cm⁻² | 4.8×10¹² | ε0·3.9·20 V/(90 nm·e) | yes |
| A-05 | 0.54, 2.80 W | 0.54, 2.80 | P·1.06×10⁻⁵ cm² / (πd²/4) | yes |
| A-06, E-02 | 6.5 µV; 12 µV/W | 6.5; 12 | J·50 Ω | yes |
| B-05, D-01 | 40 nA/W | 27-47 nA/W | current scales as 1/length: 70 pA/W × 9.2×10⁵ µm² / (W·46 µm), W = 51 or 30 µm | method corrected; same order |
| C-05 | derived/printed = ωτ | ωτ | sympy from (S11), (S4) at ωτ = 0.1, 0.91, 1, 3, 10; Eq. (10) also reproduced | yes |
| C-06 | ω_pl/2π 1.2, 0.9, 0.34, 0.25 THz | same | s² = ne²d/(mε0ε), q = 2π/5 µm | yes |
| C-06 | at most 13 % change | 13 % at 1.07, 24 % at 2.02 THz | resonance factor for ω_pl ≤ 1.2 THz, hole τ | no, corrected |
| D-04 | n/p 6.8 vs 2.6 | 6.76 vs 2.6 | (520/200)²; µp/µn | yes |
| D-05 | 1.92, 1.96, 0.52; τ 1.14×10⁻¹⁴ s | same | Eqs. (8), (9), printed (13) | yes |
| D-06 | 2.5, 3.1, 6.7 | 2.49, 3.08, 6.73 | Eqs. (8), (9); (f2/f1)³ | yes |
| D-07, I-3 | hole/electron 6-11 | 4.3-11.2 | Eq. (8), τ_n = 1.14 or 1.3×10⁻¹⁴ s, with and without factor 2 | no, corrected |
| D-07 | measured ratio 0.8, 0.4 | 0.85, 0.42 | Fig. 4 at ∓22 V | yes |
| D-02 | E_F 57-60 meV | 57.5, 60 | 2πħ²n/(m gs gv) | yes |

## 3. Quotations

All 34 claim texts were matched against the paper text by `build_claims.py`: 33 exact. E-01 was not matched because of a line-break hyphen ("two-dimensional"); checked by hand, verbatim and correctly located. Source quotations: C-001, C-003, C-005, C-006 matched mechanically; C-002 and C-004 are split by two-column layout and were checked by hand.

## 4. Consistency

Before the corrections no difference was found between blocks, synthesis table and registry. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Fig. S1 shows nearly equal σ+ and σ− response without grating | partly | none (Major kept: one condition, and D-01 leans on it) | — |
| C-02 | No mirror plane, so Ξy is not zero by symmetry | partly | verdict lowered to Partially Supported; severity kept | Sec. I, p. 2 and Fig. 1a: C1 symmetry establishes "nonzero" in the symmetry sense, not the size, so the finding stays Major |
| C-03 | Eq. (5) with Ξy ≠ 0 gives a current along x | partly | verdict lowered to Partially Supported; severity kept | Eq. (5), Sec. I: allowed along x; not shown to be the expected direction |
| D-01 | Control lacks the circular term; signal exceeds the intrinsic estimate | partly | answered with evidence (estimate restated as inconclusive); kept Major | — |
| D-02 | Boltzmann rise and degenerate saturation are argued in Sec. IV | yes | none | — |
| D-03 | A grating potential induced by the gate would reverse with it | yes (block) | none | — |
| D-07 | Trend at positive U_G and electron-side ratio agree | yes; magnitude argument lacked the equal-Ξ assumption | answered with evidence; kept Major | — |
| D-08 | [23] gives Berry-phase properties over at least 50 meV, so these electrons are Weyl fermions | no | verdict lowered from Contradicted to Unsupported, confidence High to Medium; severity kept (the Summary sentence must be narrowed) | Sec. IV, p. 5 (Weyl point at the conduction-band bottom) with [23]; character of carriers is allowed, dependence of the current on it is not shown |
| D-09 | Gate sweep through neutrality plus known band structure fixes the regimes | no | verdict changed from Partially Supported to Supported; severity Major to none | Sec. II (CNP, density at ±20 V), Sec. IV (node at band bottom), Fig. 4: neutrality in a wide-gap flake is in the gap, and small positive U_G is at the band edge where the node lies |
| D-10 | "Chirality" means the extrinsic chirality of the grating device (Introduction) | no | reasoning rewritten; kept Partially Supported, Major (headline claim stands only in a narrower form: D-01, C-02 open) | Introduction, p. 1-2 |
| C-05 (Contradicted) | A different Ω definition | yes | none (re-derived; Minor) | — |
| C-07 (Contradicted) | The relation could be meant loosely for the linear band | yes | none (a mass and energy-independent γ do not apply; Minor) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 omitted the source's 50 meV topological window and called the claim Contradicted | Unsupported, Medium; I-4 rewritten | group_D, ref_23, synthesis, citations | D-08 | yes |
| 2 | D-09 treated the Fermi-level regimes as not established | Supported; dependence on D-08 removed | group_D, registry, synthesis | D-09 | yes |
| 3 | C-02, C-03 rated Unsupported although a narrower symmetry statement holds | Partially Supported | group_C, synthesis | C-02, C-03 | yes |
| 4 | D-10 and I-5 did not mention the paper's definition of extrinsic chirality | rewritten; depends on D-01 added | group_D, registry, synthesis | D-10 | no |
| 5 | Intrinsic-current conversion scaled by area; "probably not the whole signal" overstated | scaled by length; stated as inconclusive | group_B, group_D, synthesis | B-05, D-01 | no |
| 6 | Hole/electron ratio "6-11" | "4-11", equal-Ξ assumption stated | group_D, synthesis | D-07 | no |
| 7 | Plasmon factor "at most 13 %" | 13 % at 1.07, 25 % at 2.02 THz | group_C | C-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source is marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Couder 1969): only that the paper cites it for the hole mass 0.19 m0, used in D-06 and in the D-07 magnitude estimate; the latter is a statement about the paper's own parameters.
