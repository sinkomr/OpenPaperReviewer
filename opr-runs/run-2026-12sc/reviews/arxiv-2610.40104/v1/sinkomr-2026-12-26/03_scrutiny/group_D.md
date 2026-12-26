# Group D

### D-01: Continuous evolution

**Check.** Figs. 3 and S4 show α and ρ_C varying with gate voltage over sampled points without jumps larger than the errors. The top-gate family carries most of the variation. 'Continuous' is at the resolution of the sampling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Gradual variation is shown.

### D-02: ρ_C approaches h/4e² at convergence

**Claim (verbatim).** "Where the three regimes converge, the critical resistivity approaches h/4e2, consistent with the self-dual limit" (abstract)

**Internal evidence.** Along the top-gate family ρ_C = 1.07 at V_FG = −0.71 V (Fig. 3(d)). Along the frame-gate family the closest point to the meeting region, V_TG = −1.5 V, has ρ_C = 5.6 (Fig. 3(b)). The meeting point in Fig. 1(c) is near (V_FG, V_TG) = (−0.75, −2.0) V, not defined quantitatively. ρ_C varies steeply there: 1.73 at −0.75 V, 0.68 at −0.69 V.

**Literature.** Fisher et al. [C-002] argue for a universal critical resistance; the abstract read does not fix it at h/4e². A pure boson-Hubbard calculation gives σ* = 0.285 σ_Q (ρ ≈ 3.5 ρ_Q) [C-003], and dirty-boson Monte Carlo gives 0.14 and 0.55 σ_Q [C-004].

**Alternatives.** ρ_C passing through 1 is expected on any monotonic path from 2.25 to 0.38.

**Standard practice.** P-7: the approach is shown from one direction only.

**Strongest reading.** ρ_C takes the value h/4e² on the top-gate family near V_FG = −0.71 V, close to where the regimes meet.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-08
- **Basis:** paper: Figs. 1(c), 3(b,d); C-002; C-003
- **Would settle it:** Show ρ_C approaching the same value along a second trajectory into the triple point.
- **Summary:** The approach holds along one gate family only; the other ends near 5.6 ρ_Q.

### D-03: α approaches quantum percolation at convergence

**Claim (verbatim).** "while the scaling exponent approaches the quantum-percolation estimate" (abstract)

**Internal evidence.** At ρ_C ≈ 1, α = 0.50 ± 0.04; α = 0.43 at V_FG = −0.69 and −0.65 V; frame-gate, α = 0.51 ± 0.07 at −1.5 V; device 2 gives 0.48 at −0.65 V and no point at the triple point.

**Literature.** Reference values: ν ≈ 2.4 [C-006] and 2.593 [C-010] for quantum-Hall network models, giving α ≈ 0.42 and 0.39.

**Alternatives.** A crossover between regimes passes through 0.43 without quantum percolation being realized.

**Standard practice.** P-12, P-10: z is assumed, and the fit window is short.

**Strongest reading.** α is between about 0.4 and 0.5 near the meeting region.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-08
- **Basis:** paper: Figs. 3(a,c), S4(c); C-010
- **Would settle it:** α with window-dependent errors at the triple point from both directions, and an independent z.
- **Summary:** α near the triple point is 0.43 to 0.51 and continues falling through it.

### D-04: Trend toward stronger insulating behaviour

**Claim (verbatim).** "Tuning toward stronger insulating behavior raises the critical resistivity and shifts the scaling exponent toward the classical-percolation value" (abstract)

**Internal evidence.** Top-gate family, toward negative V_FG (toward the insulating region of Fig. 1(c)): ρ_C rises to 2.25 and α to 0.63 in device 1, and to 2.31 and 0.59 in device 2. Frame-gate family, which the text also treats as a route away from the meeting point (p. 4, raising V_TG): ρ_C rises from 5.6 to 6.3 and α from 0.51 to 0.74 in device 1; in device 2 ρ_C rises from 3.65 to 4.4, and the two α values (0.74 ± 0.05, then 0.66 ± 0.04) do not show the rise.

**Literature.** No outside source bears on it.

**Alternatives.** Changes of α within one device from fit window and disorder.

**Standard practice.** P-8, P-9.

**Strongest reading.** Making V_FG more negative raises ρ_C and α toward the classical value in both devices; the second route shows it in device 1 only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S4
- **Would settle it:** Frame-gate family on more points and devices.
- **Summary:** Holds toward negative V_FG in both devices; the second device does not confirm the α rise along the other, frame-gate route.

### D-05: Single-subband regime

**Check.** No carrier density or subband occupation is measured at the relevant gate settings; the mobility maximum is at V_FG = 0 (Fig. S1(d)). The text says 'may'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1(d)
- **Would settle it:** Density and quantum oscillations, or a self-consistent electrostatic model, at the triple-point voltages.
- **Summary:** A hypothesis with no direct measurement.

### D-06: Mobility maximum near −2 V

**Check.** Fig. S1(d): the main maximum of both devices is near V_TG = −0.6 V. Near −1.75 V there is a weak shoulder or small local maximum; at −2 V the mobility is about 0.8–0.9×10³ cm²/Vs and falling. It is measured at V_FG = 0, not at V_FG ≈ −0.7 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1(d)
- **Would settle it:** Hall data at V_FG ≈ −0.7 V.
- **Summary:** A weak secondary feature lies near −1.75 V, at a different frame-gate voltage from the triple point.

### D-07: Disorder raises ρ_C

**Check.** Cha et al. [C-003] treat the disorder-free case and say that a one-dimensional analysis suggests disorder might make the universal conductivity somewhat smaller, that is ρ_C larger. That is a weaker statement than a prediction for two dimensions. Steiner et al. [C-005] find ρ_C below ρ_Q with classical exponents for weakly disordered films and ρ_C near ρ_Q with quantum exponents for strongly disordered ones, a different pattern. That the gates add scattering is assumed. Abstract only for [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-005
- **Would settle it:** A disorder calculation in 2D for this array, or a measured scattering rate against ρ_C.
- **Summary:** The cited support is a tentative 1D-based remark.

### D-08: α and localization

**Check.** No measure of localization is compared with α along the frame-gate family, and device 2 does not repeat the increase (C-06).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Localization length or WL amplitude versus V_TG at the crossings.
- **Summary:** Consistency is asserted without a test.

### D-09: Normal transport below ρ_Q

**Check.** Fig. 3(d) shows ρ_C below ρ_Q on the metallic side, of the order of the normal-network resistivity in Fig. 4 (0.15 to 0.6, at V_TG = −4 V). Steiner et al. [C-005] report the same tendency in weakly disordered films, and the text says 'suggests'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged and reasonable reading.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
