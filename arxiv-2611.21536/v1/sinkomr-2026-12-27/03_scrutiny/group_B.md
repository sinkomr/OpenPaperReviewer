# Phase 3: Group B, Fluctuation scaling

### B-01: Excess conductivity trends

**Claim (verbatim).** "The resulting excess conductivity, shown in Figure 2(b), increases rapidly upon cooling and is suppressed with increasing magnetic field." (Sec. III A, p. 3)

**Check.** At 80 K, Δσ falls from 7.1×10⁴ S/m at 0.2 T to 1.6×10⁴ S/m at 7 T, and every curve rises on cooling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b shows both trends.

### B-02: Ullah–Dorsey fails

**Claim (verbatim).** "Within the Ullah–Dorsey framework, neither the two-dimensional nor three-dimensional scaling provides a good collapse near TcMF." (Abstract; p. 3, Fig. 2c,d; Sec. IV)

**Internal evidence.** Fig. 2c,d do not collapse. The paper does not say which Tc(H) was used. Matching the vector data of Fig. 2c,d to Fig. 2b recovers it to better than 2 % rms: 87.5 (0.2 T), 87.2, 86.8, 86.3, 86.0, 85.5, 85.2, 84.7 K (7 T), close to the 90 % ρn points. A fixed resistance criterion makes Δσ(Tc(H)) nearly field-independent (2.2–2.8×10³ S/m), while Eqs. (1)–(2) need it to fall as H^(−1/2) or H^(−1/3). Part of the mismatch in Fig. 2 is therefore built into that choice.

**Refit (this review).** Spread is the rms of ln Y between curves over their common range, 1–7 T, for Δσ above 1000 and 3000 S/m. Recovered Tc(H): 0.42–0.48 (2D), 0.37–0.43 (3D). Tc(H) free but not increasing with field: 0.11–0.17 (2D), 0.12–0.19 (3D). Modified form: 0.01–0.02 (2D), 0.04 (3D). With Tc(H) entirely free the fit makes Tc rise with field, which is unphysical.

**Literature.** Welp et al. used high-field scaling itself to determine Tc(H) [C-001].

**Alternatives.** Fields of at most 7 T are far below Hc2 (Ref. [15] extrapolates 82–292 T [C-009]), where the lowest-Landau-level form need not hold; the paper mentions this. A field-independent spread of Tc would give the same result.

**Standard practice.** Tc(H) should be stated and fitted (P-2, P-12).

**Strongest reading.** As written: neither form collapses these data well. It is a failure of this high-field scaling at low fields, which by itself does not say why.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d, Eqs. 1–3; C-001
- **Summary:** No collapse in Fig. 2; a refit with any physically ordered Tc(H) also fails, although Fig. 2 overstates the mismatch.

### B-03: Where the deviation is largest

**Claim (verbatim).** "The deviation is particularly pronounced on the lower temperature side of the scaling curves and for the lower magnetic fields." (Sec. III A, p. 4)

**Check.** The refit confirms it: adding 0.2 T raises the rms spread of the paper's scaling from 0.42 to 0.72 (2D).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** Curves separate most at negative arguments, and the low-field curves differ by the largest factors.

### B-04: Modified scaling collapses

**Claim (verbatim).** "Introducing additional field-dependent power-law factors, however, leads to a significantly improved collapse in both 2D and 3D scaling." (Sec. I, p. 2; Fig. 3; Sec. IV)

**Internal evidence.** Fig. 3 shows the collapse. Recomputing it from Fig. 2b with the recovered Tc(H) and the quoted exponents reproduces it.

**Alternatives.** Two added exponents improve any fit. Here the resulting residual powers are small (H^−0.07 and H^0.10 in 2D; H^−0.03 and H^0.09 in 3D, as the paper computes), so the content is that Δσ depends mainly on T − Tc(H). Plotting Δσ against T − Tc(H) alone already gives a spread of 0.11.

**Standard practice.** No collapse metric, optimisation method or exponent uncertainty is given (P-2, P-3). The 0.2 T curve, shown in Fig. 2, is left out of Fig. 3; including it raises the spread to 0.05–0.08. Neither omission changes the claim of an improvement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Eqs. 4–7
- **Summary:** Reproduced from the digitized data: rms spread falls from about 0.4 to 0.02 (2D) and 0.04 (3D) for 1–7 T.

### B-05: Field mainly shifts Tc

**Claim (verbatim).** "the weak residual field dependence of the modified horizontal scaling variable suggests that the magnetic field primarily shifts Tc(H) toward lower temperatures, with little effect on the characteristic temperature region for the superconducting fluctuation" (Sec. III A, p. 4)

**Internal evidence.** With the recovered Tc(H), Δσ at T − Tc = −4 K runs from 2.1×10⁴ S/m (0.2 T) to 1.3×10⁴ S/m (7 T), and at T = Tc from 2.7 to 2.2×10³ S/m. The curves mainly shift.

**Alternatives.** The equality at T = Tc is partly built into the 90 % criterion (B-02); the agreement away from it is not.

**Literature.** No outside source is needed.

**Standard practice.** Depends on the Tc(H) definition (P-2).

**Strongest reading.** For Tc(H) taken as about 90 % ρn, field acts mainly as a temperature shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 3
- **Summary:** At fixed T − Tc(H), Δσ changes by less than a factor of about 1.7 from 0.2 to 7 T.

### B-06: Weaker suppression than theory

**Claim (verbatim).** "the reduced field dependence of the vertical scaling variable suggests a much weaker suppression of the excess conductivity than predicted by conventional Ullah–Dorsey scaling" (Sec. III A, p. 4)

**Internal evidence.** The fitted residual powers are small compared with H^(1/2) and H^(1/3).

**Literature.** The comparison is with Eqs. (1)–(2).

**Alternatives.** The comparison depends on Tc(H): with Tc(H) chosen differently the implied field dependence changes (B-02).

**Standard practice.** P-12.

**Strongest reading.** At fixed distance from the 90 % ρn temperature, Δσ depends weakly on field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1–2, Fig. 2b
- **Would settle it:** The same comparison with an independently determined Tc(H).
- **Summary:** The suppression is weaker than the conventional prediction only relative to the chosen Tc(H).

### B-07: Field reduces Tc(H) considerably

**Claim (verbatim).** "Consequently, the magnetic field can considerably reduce Tc(H) while producing only weak changes in the fluctuation width and conductivity amplitude." (Sec. III A, p. 5)

**Internal evidence.** Fig. 6 puts Hc2 near 87 K at 0.2 T and 83.3 K at 7 T, and the recovered scaling Tc(H) runs from 87.5 to 84.7 K. "Considerably" is not borne out for this criterion. The strong field effect in Fig. 1 is in the low-resistance foot, not near Tc(H).

**Literature.** None needed.

**Alternatives.** A lower resistance criterion gives a larger shift.

**Standard practice.** P-10.

**Strongest reading.** Field shifts Tc(H) slightly and changes Δσ(T − Tc) little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, p. 5
- **Would settle it:** A statement of the Tc(H) values.
- **Summary:** Tc(H) falls by only about 3 K (3 %) from 0.2 to 7 T; the weak change in shape holds.

### B-08: Sample 2 agrees

**Claim (verbatim).** "Similar scaling results for sample 2 are presented in the Supplemental Material [31]." (Sec. III A, p. 4)

**Internal evidence.** Asserted only. The arXiv record lists no ancillary files.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** A second crystal is the main protection against a sample-specific effect (P-11).

**Strongest reading.** Nothing can be drawn from it here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Ref. [31]
- **Would settle it:** Supply the Supplemental Material.
- **Summary:** The Supplemental Material is not available, so no second sample can be checked.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
