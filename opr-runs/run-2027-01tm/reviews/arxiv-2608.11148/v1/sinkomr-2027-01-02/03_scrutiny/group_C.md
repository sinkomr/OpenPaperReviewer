# Group C: Hall effect and Berry curvature

### C-01: Zero Hall signal at B=0 shows intrinsic origin

**Claim (verbatim).** "Confirmation that this contribution is of intrinsic nature comes from the fact, that in contrast to the traditional AHE observed in ferromagnets, Hall signal in our samples vanishes at zero field" (Results, p9)

**Internal evidence.** Only 0 to 14.5 T traces are shown; no reversed sweeps. An odd-in-B Hall signal vanishes at zero field for ordinary multi-band conduction too.

**Literature.** Liang et al. get a large anomalous Hall term only when the field splits the Weyl nodes, and fit it together with an ordinary Drude term [C-001].

**Alternatives.** Two or more carrier species give a Hall curve that bends and is zero at B=0.

**Standard practice.** P-8.

**Strongest reading.** No ferromagnetic remanence is apparent in the plotted curves.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p9, Fig. 2B; C-001
- **Would settle it:** Field sweeps in both directions showing no hysteresis, plus a multi-band conductivity analysis.
- **Summary:** A Hall signal vanishing at B=0 is required by symmetry for any non-magnetic mechanism.

### C-02: IAHE in three WSM samples

**Claim (verbatim).** "Results reveal linear ρyx versus magnetic field dependencies for samples from regions I and III and anomalous behavior (IAHE) for three samples from the WSM region" (Fig. 2 caption, p10)

**Internal evidence.** The 29, 38 and 40 % traces saturate, the 6 and 60 % traces are linear. Taking the high-field plateau as ρAHE leaves no ordinary Hall slope at high field, which a carrier density n should give. S.II says a two-carrier model fails but shows no fit. The 38 % trace is still rising at 14.5 T.

**Literature.** Liang et al. see a similar bend-over in Pb1−xSnxTe:In under pressure and include both terms [C-001].

**Alternatives.** Multi-band conduction; compensation near the n–p crossover; inhomogeneity.

**Standard practice.** P-8, P-7.

**Strongest reading.** Hall resistivity is strongly nonlinear in three samples near the inversion composition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, S.II
- **Would settle it:** Fits of σxx(B) and σxy(B) with two and three carriers, shown, against the anomalous-Hall model.
- **Summary:** The nonlinearity is shown; that it is an intrinsic anomalous Hall effect is not.

### C-03: F_z zero outside the window

**Claim (verbatim).** "Our analysis reveals that samples with compositions from the WSM region exhibit enhanced F z (Fig.2C), while for samples with the trivial compositions F z = 0." (Results, p10–11)

**Internal evidence.** Fig. S1A (x=0.24, below the stated 0.25 edge) gives F_z ≈ 5×10^-16 m^2 up to 70 K and labels it WSM. In magnitude this equals x=0.26 (−5) and x=0.40 (2–6). No F_z value is shown for the 6 % or 60 % samples; their linear Hall traces imply none was assigned.

**Literature.** No source needed.

**Alternatives.** If x=0.24 is within composition error of 0.25, the window edge is not defined to the precision stated; x uncertainties are not given.

**Standard practice.** P-3.

**Strongest reading.** Strongly linear Hall traces at x=0.06 and 0.60 give no anomalous term.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S1A
- **Would settle it:** F_z from the same procedure for several samples on both sides of the window.
- **Summary:** The Supplement's x = 0.24 sample has F_z ≈ +5e-16 m2, as large as x = 0.26 and 0.40.

### C-04: Values of F_z

**Claim (verbatim).** "F z =σAHE /n versus temperature determined for three samples from the WSM region." (Fig. 2C caption; Fig. S1)

**Internal evidence.** Recomputed with Eqs. S4–S5, ħ/e² = 4108 Ω. x=0.40, 4 K: ρAHE=3.4×10^-8 Ωm (Fig. 2B), ρxx=9.5×10^-5 Ωm (Fig. 2A), n=7×10^22 m^-3 (Fig. 1C): σAHE=ρAHE/(ρAHE²+ρxx²)=3.8 S/m; F_z=4108×3.8/7×10^22=2.2×10^-19 m². Plotted: 2.2×10^-16. x=0.38, 100 K: ρAHE=4.2×10^-7, ρxx=2×10^-4 (Fig. 3I), n=4×10^22 (Fig. 5D): σ=10.5 S/m; F_z=1.1×10^-18 m²; plotted 1.0×10^-15. The low-field slope of that ρyx trace (about 1.3×10^-7 Ωm/T, ±30 %) implies n≈5×10^25 m^-3, again 1000 times Fig. 5D or more, while the linear 6 % trace agrees with Fig. 1C. x=0.29, 50 K (ρyx 1.6×10^-8, ρxx about 3×10^-6 Ωm, n 5.5×10^23) gives about 1×10^-17 against 2.4×10^-15 plotted, about 200 times. Reading errors are tens of percent. Scaling ρyx by 1000 fixes x=0.40 but leaves x=0.38 at 2×10^-16 with Eq. S4 (1×10^-15 only if ρAHE² is dropped), and x=0.29 about five times low.

**Literature.** The method follows Liang et al. [C-001].

**Alternatives.** A unit error on the Fig. 2B axes of the three nonlinear samples, or a different formula than stated; the paper alone cannot tell.

**Standard practice.** P-7 (recompute derived numbers) fails.

**Strongest reading.** The temperature trends of F_z may survive a constant scale error; its magnitude and the x=0.38 value are not reproducible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1C, Fig. 2A–C, Fig. 3I, Fig. 5D, Eqs. S4–S5
- **Would settle it:** Publish the ρyx, ρxx and n used for each F_z point, with units, and correct the axis or the values.
- **Summary:** The plotted ρyx, ρxx and n give F_z about 200 (x = 0.29) to 1000 (x = 0.38, 0.40) times smaller than plotted.

### C-05: Berry curvature relates to transport

**Claim (verbatim).** "verify the relationship between the magnitude of the experimentally determined Berry curvature and the electrical properties of these materials." (Abstract, p2; Conclusions, p27)

**Internal evidence.** Fig. 5A (x=0.38): depth and |F_z| both peak at intermediate T, but at 35 K the depth is 26 % while F_z≈0. Fig. S3B (x=0.26): fitted C_w and F_z both fall with T. Across samples F_z changes sign (+ at 0.24, − at 0.26, + at 0.30–0.35, − at 0.38, + at 0.40) and varies tenfold without explanation. The values themselves are not reproducible (C-04). The abstract's 'verify' is stronger than two trends.

**Literature.** No outside test.

**Alternatives.** Both quantities depend on mobility and multi-band transport, so a common temperature trend is expected without Berry curvature.

**Standard practice.** P-4, P-10: no uncertainties on F_z.

**Strongest reading.** F_z as defined and the negative magnetoresistance follow broadly similar temperature trends in x=0.26 and x=0.38 above about 60 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5A, Fig. S1, Fig. S3B
- **Would settle it:** A stated functional relation between anomaly strength and F_z, tested on all samples with uncertainties.
- **Summary:** Rough co-variation with temperature in two samples; no quantitative relation.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
