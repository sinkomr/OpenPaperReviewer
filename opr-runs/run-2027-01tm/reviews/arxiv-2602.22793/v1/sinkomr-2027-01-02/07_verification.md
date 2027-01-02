# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Yashiro et al. 2000 (TaPtSi) | metadata | could not open | none | kept as unverified; A-01 confidence High to Medium |
| C-004 | Ghosh, Annett, Quintanilla 2021 (loop currents) | full_text | error | unsupported | source requires a D > 1 irrep, which D2h lacks; loop-current alternative dropped, F-01 re-judged |

Valid: C-002, C-003, C-005 to C-011 (9 sources). All 11 records match by identifier lookup. The stored quotations of C-002 to C-008, C-010 and C-011 were matched mechanically against the downloaded texts; C-009's rests on the abstract recorded in Phase 4.

For C-001, a web-search summary reported a publisher-style abstract (superconductivity near 3.5 K). The page itself could not be opened (acnpsearch.tweb-dev.unibo.it does not resolve from this session), so it is not counted.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-06, I-1 (earlier draft) | Chern number 0 for the model "at the scale of Fig. 5"; not converged at smaller Δ0 | 0 at Δ0 ≥ 0.04t; magnitude 4 per κz block (8 total) at Δ0 = 0.005t, 0.01t, 0.02t | adaptive Wilson loop (800 kz points, refined in ky and kz); link-variable grid 1600 × 1600 at 0.01t and 0.02t gives the same; sign flips with η → η*; at 0.03t one block 2, one 0 | partly: right at 0.4t, wrong as a verdict on the model |
| F-06 | zero line Berry phases at Δ0 = 0.4t | 0 on kz = 0 and π in each block | per-block Wilson loop | yes |
| F-07 | Fig. 5(a) follows from Eq. 14 | follows from Eq. 3 plus the constant of Eq. 14; literal Eqs. 14–15 do not give Fig. 5(a,b) and have Chern number 0 | eigenvalues at ky = 0, π; projected bulk gaps against Fig. 5(b) | corrected |
| F-05 | slab states at abs(E) ≈ 0.005 Δ0 at kz = 0, on the surfaces | 0.005 Δ0, weight 0.99 in the outer 10 layers | 80-layer slab, Δ0 = 0.4t | yes |
| F-04, I-3 | gap 0.05 min, 0.13 (5th), 0.33 median, 0.54 (95th) Δ0 | 0.047, 0.130, 0.326, 0.542 | rerun of the contour scan at Δ0 = 0.005t | yes |
| F-04 | abs(q) = 0.71, ratio 2.4 | 0.707, 2.41 | sin(π/4); √((1+q)/(1−q)) | yes |
| F-03 | sublattice minimum 0.015 Δ0 at Δ0 = 0.02t | below 0.001 Δ0 on a 1600 × 1600 grid (near a transition); 0.047 at 0.005t holds | grid minimum | corrected |
| C-01, I-2 | Λ rise (2.6 ± 0.5)×10⁻³ µs⁻¹; χ² 35/7 | 2.60 ± 0.47; 35.4 | points read from Fig. 2(b) | yes |
| C-01 | Δ difference −0.0036 ± 0.0014 µs⁻¹; polarization differs by ≤ 0.015 | −0.0036 ± 0.0014; 0.0147 | Eq. 1 with fitted values | yes |
| C-03 | 0.060 ± 0.015 G; 0.043 ± 0.008 G | 0.060 ± 0.015; 0.043 ± 0.008 | √2 δΛ / γµ | yes |
| D-02 | 1.88; error ±0.21 | 1.881; 0.212 | 0.59 / (0.08617 × 3.64) | yes |
| B-02 | 4πχ = −1.97 | −1.97 | density 14.92 g/cm³ | yes |
| B-05, D-04 | ξ 19.12 and 16.70 nm; Tc/TF 0.0021 | same | Φ0/(2πξ²); 3.64/1718 | yes |

Model construction checked against the paper: intralayer terms as Eq. 14 (constant outside κz), pairing as given in Sec. III b, lower Nambu block −h*(−k) as Eq. 16.

## 3. Quotations

All 36 claim texts were compared mechanically with the paper's text: 33 exact. E-02, E-04 and F-03 were checked by hand (line breaks, stacked fractions and symbols); all are present where stated. The paper quotations inside the Major blocks (C-02, E-06, G-02) were found in the text.

## 4. Consistency

claims.json was rebuilt from the registry and blocks with no problems reported. Synthesis appendix rows for A-01, F-01 and F-06 were updated to match. G-02 no longer lists F-06 as blocking it, because it fails for its own reasons.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-06 (was Critical) | The model's INT state is topological at any realistic, small Δ0 | no; the review said its Chern number was zero | verdict Unsupported to Partially Supported; severity Critical to Major | Eqs. 3, 14–16 with η as given (SM and Fig. 5 caption): Chern number ±4 per block at Δ0 ≤ 0.02t, so a narrower claim (the 2D model is topological) stands. Nothing establishes it for TaPtSi |
| A-01 | "New member" means newly studied; the SM cites [37] openly | partly | severity kept (Major); confidence High to Medium; defence added to block. Sec. IV still says "new nonsymmorphic superconductor", and the title of [37] states superconductivity | — |
| C-01 | The rise is about 5σ, Δ is constant within scatter (Fig. 2(b) inset), relatives show the same | yes | none; the missing LF test below Tc and the free Δ keep it at Major | — |
| C-02 | "5 K" in the legend is a label slip | yes, as an alternative | none; no text or caption gives another temperature | — |
| E-03 | Elongated rings (Fig. S6) may touch across the zone boundary | yes | none | — |
| E-06 | Spin-momentum locking is generic for SOC surface states | yes | none; no spin-resolved result is shown | — |
| F-01 | D2h has only 1D irreps; nonsymmorphic symmetry adds no multicomponent order | no; the review relied on loop currents, which need D > 1 | verdict Partially Supported to Supported; severity Major to none | Sec. III b, with [60]; C-004's own D > 1 requirement. The conclusion survives as written; accidental degeneracy is noted |
| F-02 | Single irreps are excluded and INT fits the relatives | yes | loop-current alternative removed; s + is kept with its two-transition condition; Major | — |
| F-04 | The relatives' INT fit with small abs(q) looks single-gapped | yes | none; the paper's own η gives abs(q) = 0.71 and nothing is computed for TaPtSi | — |
| F-05 | Chern number implies Majorana edge modes | no | block updated; Major kept, since the result concerns a 2D model only | — |
| G-01 | Three of four named compounds show signals | yes | none | — |
| G-02 | The hourglass and INT coexist in one model | yes | "blocked by F-06" removed; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Chern number reported as zero for the model; weak-pairing value not computed | Computed: ±4 per block at Δ0 ≤ 0.02t | group_F, 05, 06, claims.json | F-05, F-06, G-02 | F-06 yes |
| 2 | C-004 cited for a loop-current alternative without its D > 1 requirement | Alternative removed; source now cited for the requirement | group_F, 06, citations.json, ref_21 | F-01, F-02 | F-01 yes |
| 3 | "Eq. 14" given as reproducing the figures; Eq. 15 sign inconsistency missed | Noted Eqs. 3 + 14; Eq. 15 added to F-07 | group_F, 05, 06 | F-07 | no |
| 4 | F-03 minimum gap at Δ0 = 0.02t too high | Corrected | group_F | F-03 | no |
| 5 | A-01 confidence High while resting on an unread source | Medium | group_A, 06, claims.json | A-01 | no |
| 6 | Summary named topology as the main problem | Now names the TRS-breaking evidence; no Critical findings | 06 | — | — |

Final sweep: C-004 is the only source with an error; a search of the phase files found no remaining use of it for a loop-current alternative in TaPtSi (the checklist card and triage table only name it).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (Ref. [37]). A-01's statement that TaPtSi's superconductivity was reported before rests on that reference's title.
