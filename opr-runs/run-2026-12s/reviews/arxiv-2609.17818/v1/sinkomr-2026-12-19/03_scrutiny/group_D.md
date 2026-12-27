# Group D: Entropy against interdot tunnelling (Fig. 4)

### D-01: Weak tunnelling, all states thermally accessible

**Check.** Fig. 4(c) (400 dpi crop): ETP ln 5.0, HTP ln 8.0, right-hand plateau ln 4.0–4.1, all within 0.1 of the degeneracy counts (1 + 4; 4 + 4; 4); the minimum between the two triple points is ln 4.6, above the ln 4 of the text because the two peaks overlap thermally (the triple points are about E_Cm = 0.3 meV apart, about 7 k_B T̄_e; the theory line shows the same). t_c = 6.5 ± 8.2 µeV is consistent with zero, so the data show that t_c is small compared with k_B T̄_e and no more. The exchange J ≈ 0.05 µeV recomputes from J = 4t_c²/(E_C − E_Cm) = 4 × 6.5²/2700 µeV = 0.063 µeV for the Methods values of E_C and E_Cm (for this device these are not stated, Q-15; any E_C − E_Cm ≳ 1 meV gives J ≲ 0.2 µeV, far below k_B T̄_e).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ln 5, ln 8 and ln 4 are measured at the triple points and the plateau; t_c and J are small against k_B T̄_e.

### D-02: Intermediate tunnelling, only the bonding states remain

**Check.** Fig. 4(f): plateau between the triple points ln 2.0 (±0.05), ETP peak ln 2.9, HTP peak ln 5.1–5.2, against ln 2, ln 3 and ln (2 + Ω_(1,1)) ≈ ln 5.1 expected for 2t_c = 420 µeV ≫ k_B T̄_e (14 times 30 µeV, 10 times 40 µeV) and Ω_(1,1) ≈ 3.1. t_c = 210.2 ± 9.3 µeV from the n_L(ε) fit (Fig. 4(e)), whose width is far above thermal broadening, so it is well determined. The ln 4 → ln 2 change is large (0.69 k_B) against the ≈ 0.1 k_B scale of systematic deviations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The one-electron plateau falls from ln 4 to ln 2 at t_c = 210 µeV, as two bonding states predict.

### D-03: Triplet contribution reduced at t_c = 210 µeV

**Claim (verbatim).** "reducing the contribution of the triplet states to the entropy, leading to … somewhat reduced from" (p. 8)

**Internal evidence.** The right-hand plateau in Fig. 4(f) is at ln 3.4 in the data (3.3–3.5) and ln 3.15 in the theory line, against ln 4.0–4.1 in Fig. 4(c): 0.16–0.19 k_B less. The text says "∼ k_B ln 3". J = 58 µeV is computed; it needs E_C − E_Cm = 4t_c²/J = 3.05 meV, and E_C, E_Cm for this device are not given (Q-15). With the singlet at −J and three triplets at 0, J = 58 µeV gives Ω = 2.59 at k_B T = 30 µeV, 3.10 at 40 µeV and 3.40 only at 50 µeV; the paper's own temperatures give k_B T̄_e ≈ 30 µeV (A-06). The estimator ΔS = k_B ∫ (ΔN/Δθ) dV returns the average of S(T) over [T_e,0, T_e,1]; for J = 58 µeV and 220–480 mK that is Ω = 2.48 (350 mK alone: 2.59). The data sit 0.32 k_B above the model at the stated temperatures and 0.08 k_B above the model line (about 40 µeV).

**Literature.** J ∝ t_c² is standard (refs. 22, 24, not opened). C-002, C-003 use steps of ≈ 20–50 mK.

**Alternatives.** A higher temperature than stated; a smaller J; a systematic offset of about 0.1 k_B (Fig. S6 shows one); sensor effects (B-02). None is excluded.

**Strongest reading.** The (1,1) entropy at t_c = 210 µeV is lower than at weak tunnelling by about 0.17 k_B, as expected when J ~ k_B T; the size cannot be tied to J = 58 µeV with the temperatures given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), (f), p. 20; p. 8; Fig. S6, p. 34
- **Would settle it:** T_e,0, T_e,1, E_C − E_Cm and a measured J.
- **Summary:** A reduction from ln 4 to ≈ ln 3.4 is seen; "∼ ln 3" and its tie to J = 58 µeV rest on an unstated temperature.

### D-04: Merged single dot

**Check.** Fig. 4(i): peaks ln 3.0 at both transitions (red and blue circles), plateau ln 2.0–2.1, final ln 1; the theory line, a single-level model in gate-voltage units with free parameters (S7), overlays the data. The plotted entropies (ln 3, ln 2, ln 1) are parameter-free counts for a spin-degenerate single level, as in refs. 4, 5 [C-003]. Fig. 4(h) shows no charge-sensor step between (1,0) and (0,1), as expected for merged dots. The lever arm is unknown here (S1 p. 24), which does not matter for the entropy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The merged-dot trace shows the single-dot ln 3, ln 2, ln 1 pattern.

### D-05: Evolution from atomic to molecular to merged

**Check.** Fig. 4(a), (d), (g) show the charge stability diagram going from two crossing line pairs with a short ETP–HTP segment (t_c ≈ 6.5 µeV), through a visibly anticrossed pair (210 µeV), to single lines (merged dot); Fig. 4(b), (e), (h) show n_L(ε) going from a step (width set by T) to a broadened curve to no contrast; Fig. 1(b) shows t_c rising monotonically with V_MG. These are different gate settings of one device (Q-14).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stability diagrams, n_L(ε) and t_c(V_MG) show the atomic, molecular and merged regimes.

### D-06: Entropy decreases as the splitting exceeds the thermal energy

**Check.** The one-electron entropy at ε = 0 falls from ln 4 (t_c ≈ 6.5 µeV: 2t_c < k_B T̄_e) to ln 2 (210 µeV: 2t_c > k_B T̄_e) in Fig. 4, and from ≈ ln 3.8 to ≈ ln 2.4–2.6 between t_c = 6.9 and 86.4 µeV in Fig. 5(a) (2t_c = 173 µeV ≈ 4–6 k_B T̄_e). The two-electron entropy falls from ln 4 to ≈ ln 3.4 (D-03) and its peak falls from ≈ ln 5.0–5.6 to ≈ ln 4.0 between t_c = 14.4 and 33.7 µeV in Fig. 5(c) (E-03).

**Alternatives.** A lower temperature at the larger t_c settings would also lower the entropy, but only if k_B T fell below 2t_c, and the weak-tunnelling plateaus sit at integer counts; the one-electron drop of 0.69 k_B cannot come from a temperature change at these settings. The two-electron changes are small (0.17–0.5 k_B) and each rests on one data set.

**Strongest reading.** The one-electron entropy decreases as 2t_c passes k_B T̄_e, clearly; the two-electron entropy decreases with t_c in the expected direction, with a smaller effect size.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The one-electron drop from ln 4 to ln 2 is clear; the two-electron changes are smaller and in the expected direction.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
