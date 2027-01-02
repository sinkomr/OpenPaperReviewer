# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Goldman, Cox, Brenner 1967 | metadata | could not open | none | stays unverified; no verdict rests on it. The wall-lift formula in C-02 is labelled as recalled and not verified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). Records: `verify_citations.py` matched 8 of 9; C-009 is the unregistered DOI that is itself the finding, rechecked with the doi.org handle API (responseCode 100). Quotations of C-001 to C-006 were matched against the local copies (C-001 and C-002 by hand, because of column layout). C-008 (abstract) was not reopened. No Phase 1 to 6 source was found without an entry that a verdict rests on; refs. 6, 9–11, 35 and 36 are only mentioned as the paper's own citations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | Re = 5e-5 | 5e-5 | 1000 × 2e-5 × 2.5e-6 / 1e-3 | yes |
| B-05 | exponent 0.44 ± 0.05; residuals 0.73, 0.80, 0.91 µm² | 0.43 ± 0.05; 0.76, 0.79, 0.95 | refit of own readings of Fig. 2d (3.8, 4.2, 5.9, 6.6, 7.3, 9.2) | yes, within reading precision |
| C-01 | Fg = 1.3e-13 N, χ ≈ 8 | 1.28e-13 N, 8.1 | (4π/3)a³ × 200 × 9.81; ηa⁴f/r² = 1.6e-14 N at 7 µm, 20 Hz | yes |
| C-02 | wall lift 3 µm/s at h = 5.5 µm; sedimentation 1–8 µm/s | 3.35; 1.4–8.2 | (Ωa/8)(a/h)⁴; 2a²Δρg/(9η) | arithmetic yes; distance dependence was omitted (correction 1) |
| D-03 | exponent 2.0; residuals 4.4 and 0.5 Hz² | 2.04; 4.45; 0.50 | refit of midpoints | yes |
| E-02 | free speed 19 µm/s, 13 along edge | 18.8, 13.3 | 0.03 × 2π × 2.5 × 40, × cos 45°. θ is the angle between edge and rolling direction (Sec. II.D; movies) | yes |
| E-02 | movie approach/edge ratio 7–9 | 9–10 | tracked red trace tip in SM4 and SM5: about 27 and 33 µm/s approach, 3.0 and 3.2 µm/s along edge | no (correction 2) |
| F-02 | dipole peak 1.5e-12 N, 33 µm/s; cycle average about a quarter, repulsive | 1.5e-12 N, 31–33 µm/s; radial average 1/8, repulsive | rotating moments, pair axis at 45° to x: ⟨cos²α⟩ = 1/4 | average no (correction 3) |
| E-07 (figure values) | 5b 1.5 µm/s at 5 Hz; 5d 2.7–3.3 µm/s | confirmed on a 300 dpi crop (visible points) | — | yes |

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 39 of 41 claim texts exact; B-03 and B-04 match as words (symbols), consistent with the paper on reading. Quotation strings in the synthesis and scrutiny files were matched against the paper and supplement; the only non-matches were two source quotations, of which the ref. 21 one in C-09 had an added comma (removed).

## 4. Consistency

`claims.json` was built from the registry and blocks after the corrections. The synthesis table was updated for E-02, E-07 and F-02; no other difference was found. The headline rule holds for every headline claim.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The pillar size is stated openly and the simulations are only qualitative support | yes: they are the only direct evidence of rising, and the mismatch is not discussed | none (Major) | — |
| B-05 | 0.44 ± 0.05 agrees with 1/2 | yes: other forms fit comparably | none (Major) | — |
| C-01, C-05 | Fig. S1 shows the rise; ref. 23 measured height on this system | yes: no height or force in this experiment | none (Major) | — |
| C-02, C-03 | Sec. III.A argues the flow asymmetry over a short pillar | yes: height is never varied | none (Major) | — |
| C-04 | Wall coupling decays steeply, so it is short-ranged (Sec. III.A) | partly | kept Major; distance dependence added. It favours the paper at the plateau but not near closest approach | — |
| C-06 | Eq. 3 is stated to be an effective scaling (Sec. III.A, p. 4) | yes: the conclusions still derive f^1/2 from it | none (Major) | — |
| E-02 | "Without suppressing" means without stopping it; the paper's own lift weakens rolling | no | severity lowered Major to Minor; confidence High to Medium; verdict kept | Sec. III.A, p. 5 (lift reduces δ(z/a)) and Fig. 5b (speeds as measured); the conclusions in Sec. IV do not use the no-suppression statement, so sliding, saturation and the mechanism stand once it is reworded |
| E-07 | The account is two competing effects, so v depends on both f and d | no | verdict Unsupported to Partially Supported; Major to Minor | Sec. III.C, p. 7 with Figs. 5c and 5d: at the most probable d the speeds level off at high f. The 5b/5d mismatch at low f needs clarification |
| F-02 | Speed-up grows with f, d comparable, field fixed up to 20 Hz | no: magnetic forces were treated as an open alternative | verdict Partially Supported to Supported; Major to none | Fig. 7a and 7b with Sec. II.C: the excess grows from about 0.3 to 2.2 µm/s between 5 and 15 Hz at one field; internal pair forces also sum to zero. A bare-substrate run is an optional control |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Wall-lift estimate quoted at one distance as comparable to sedimentation at 40 Hz | h⁻⁴ dependence stated: 9 µm/s at closest approach, 0.4 µm/s at the plateau | group_C, synthesis | C-02, C-04 | no |
| 2 | Movie ratio 7–9 | 9–10 | group_E, synthesis | E-02 | no |
| 3 | Dipole cycle average overstated; internal forces and frequency dependence ignored | 1/8 radial average; F-02 rewritten | group_F, synthesis, 05_methods | F-02 | yes |
| 4 | E-02 severity | Minor; moved to the minor points | group_E, synthesis | E-02 | no |
| 5 | E-07 verdict too strong; "at d ≈ 5 µm, about 3 µm/s at 5 Hz" had no 5 Hz point there | block rewritten | group_E, synthesis | E-07 | yes |
| 6 | Added comma in a quotation from ref. 21 | removed | group_C | C-09 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. 31), cited for the paper's shear-force scaling in C-05 and as a benchmark in checklist item P-20; no verdict rests on it. The wall-lift formula in C-02 and C-04 is recalled and unverified; both verdicts rest on the absence of a demonstration in the paper, not on the formula.
