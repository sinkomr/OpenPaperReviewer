# Group D: Glassy dynamics

### D-01: frequency-dependent chi double-prime peak

**Claim (verbatim).** "A significant peak is noted at approximately 72.5 K, as illustrated in [Fig. 5(b)], aligning with the dc-magnetization investigations. Significantly, the peak of χ′′ consistently moves to a higher temperature as frequency increases" (III.D, p. 8, Fig. 5(b))

**Internal evidence.** Fig. 5(b) shows peaks that shift up with frequency, but the plotted maxima are at about 73.5-74.3 K, about 1 K above the 72.55-73.42 K used in Fig. 5(d); the extraction method is not given. chi' rises monotonically to 80 K with no cusp (Fig. 5a), which the text does not discuss (P-4).

**Alternatives.** Loss peak from domain-wall dynamics in the ferromagnetic state.

**Strongest reading.** A chi'' feature near 73 K shifts by roughly 0.7-0.9 K over two decades.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), 5(b), 5(d)
- **Would settle it:** Tabulated T_f with method and uncertainty.
- **Summary:** The shifting loss peak is real on the plot; its positions differ from the fitted T_f and chi-prime has no cusp.

### D-02: Mydosh parameter value

**Claim (verbatim).** "For FeRuMnGe, S is determined to be 0.006 (assessed between 97 Hz and 6771 Hz)" (III.D, p. 8)

**Internal evidence.** (73.42 - 72.55)/(72.55 x log10(6771/97) = 1.844) = 0.0065. Uncertainty from T_f extraction is not given (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: III.D, p. 8
- **Summary:** Recomputed as 0.0065 from the plotted T_f.

### D-03: S places system at canonical/cluster boundary

**Claim (verbatim).** "situating it at the boundary between canonical spin-glass and cluster-glass phases" (III.D, p. 8)

**Internal evidence.** A study of a cluster glass, itself cited by the paper [34], quotes CuMn 0.005 and AuMn 0.0045 as canonical values and finds 0.017 for its cluster glass [C-002]. 0.0065 lies between them, nearer the canonical values. The paper's own range for spin glasses, 0.004-0.08, does not separate the classes. Boundaries vary among authors.

**Literature.** The Ga analogue calls S = 0.004 intermediate [C-001].

**Strongest reading.** The Ga analogue paper places canonical values near 0.001 and cluster values near 0.01 [C-001], on which 0.0065 is indeed intermediate. Established: S is small, close to canonical values, and does not on its own indicate clusters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001; paper: Sec. III.D
- **Would settle it:** Independent measures of cluster size.
- **Summary:** 0.0065 lies between quoted canonical and cluster values, nearer the canonical ones, so it does not by itself point to clusters.

### D-04: power-law fit parameters

**Claim (verbatim).** "the analysis of the experimental data results in zν ′ = 2.17 ± 0.84 and τ0 ≈ 10−9 s." (III.D, p. 8, Fig. 5(c))

**Internal evidence.** The text gives T_g ≈ 71.7 K. The abscissae in Fig. 5(c) equal log10((T_f - T_g)/T_g) only for T_g = 72.40 K (e.g. log10((72.55-72.4)/72.4) = -2.68; with 71.7 K it would be -1.93). My fit of the six T_f with T_g = 72.4 K gives zν = 2.17, reproducing the paper; with T_g = 71.7 K it gives zν = 5.7 and τ0 = 1e-14 s; with 72.0 K, 4.3 and 1e-12 s; with 72.2 K, 3.3 and 4e-11 s (τ = 1/(2 pi nu), the convention that reproduces the plotted ordinates; the text writes 2 pi/nu). The fit has six points over 0.9 K and T_g is not determined by it (P-4, P-7, P-9): at 72.2 K the residuals are smaller than at 72.4 K, with zν = 3.3 and τ0 = 4e-11 s.

**Literature.** Canonical spin glasses have zν of 4-12 (paper, III.D; [C-001]).

**Alternatives.** Same data are compatible with canonical spin-glass exponents.

**Strongest reading.** 71.7 K, from extrapolating T_f against log ν, may be only a starting estimate, with T_g = 72.4 K then optimised; Fig. 5(c) is consistent with that. The paper does not say so, and even then T_g, zν and τ0 are not constrained, so the values are not established (though not excluded).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(c), 5(d); Sec. III.D
- **Would settle it:** T_f over more decades (down to below 1 Hz) and a joint fit of T_g, zν and τ0 with uncertainties.
- **Summary:** zν and τ0 follow only from T_g = 72.4 K, which is not the stated 71.7 K; the six points do not fix T_g.

### D-05: Vogel-Fulcher parameters

**Claim (verbatim).** "From the linear fit, the parameters are found to be Ea /kB = 0.49 ± 0.07 K and T0 = 75 ± 0.6 K." (III.D, p. 9, Fig. 5(d))

**Internal evidence.** T0 = 75 K exceeds every T_f (72.55-73.42 K), so Eq. 10 has no physical solution (T_f - T0 < 0). Fig. 5(d) has a negative slope although Eq. 11 needs a positive one. Its abscissa, 3.9-5.8, is log10(τ/τ0), not its reciprocal; a straight-line fit of T_f against it gives slope -0.49 and intercept 75.3 K, exactly the reported numbers. Fitting Eq. 11 to the same six T_f with 1/ln(τ/τ0) gives Ea/kB ≈ 31 K and T0 ≈ 70.4 K for τ0 = 1e-9 s (25-44 K and 70.6-69.9 K for τ0 from 3e-9 to 1e-10 s). The plotted abscissa itself implies τ0 about 2.5e-9 s; with it the refit gives 26 K and 70.6 K.

**Strongest reading.** The frequency shift is compatible with a Vogel-Fulcher law with T0 near 70 K and Ea/kB of tens of kelvin.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(d); Eqs. 10-11; Sec. III.D
- **Would settle it:** Refit of Eq. 11 against 1/ln(nu0/nu) with uncertainties.
- **Summary:** T0 lies above all freezing temperatures; the reported numbers are the slope and intercept of the wrong abscissa.

### D-06: strong intercluster interaction

**Claim (verbatim).** "In the present case, T0 is approximately ∼ 150Ea /kB , placing the system in the strong interaction regime and suggesting significant coupling among spin clusters [55]." (III.D, p. 9; conclusion)

**Internal evidence.** The ratio 150 comes from the invalid D-05 values. The refit gives T0/(Ea/kB) ≈ 2 (1.6-2.8 over τ0 = 1e-10 to 3e-9 s), comparable to the value 1.3 that a cited cluster-glass study calls intermediate [C-002].

**Literature.** [55] was not opened.

**Strongest reply.** The paper's criterion (III.D) is that T0 ≫ Ea/kB means strong interaction. After the refit T0 is still about 70 K and exceeds Ea/kB, so interactions remain; this is the narrower statement established.

**Strongest reading.** A non-zero T0, about one to three times Ea/kB, indicates finite interaction among the dynamic entities. Neither the factor 150 nor the existence of clusters follows from it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Sec. III.D; Fig. 5(d); Eq. 11; C-002
- **Would settle it:** As D-05.
- **Summary:** The 150-fold ratio is an artefact; a refit gives a ratio near 2, which supports finite interaction but not the strong regime as claimed.

### D-07: Tholence criterion value

**Claim (verbatim).** "The calculated value of ≃ 0.002 is consistent with those reported for cluster-glass systems [34, 56]." (III.D, p. 9)

**Internal evidence.** With the paper's T0 = 75 K and T_f = 72.5 K, (T_f - T0)/T0 is -0.033, not 0.002. The cited study [34] reports 0.06 for its cluster glass and compares it with 0.076 [C-002], some thirty times 0.002. With the refitted T0 ≈ 70.4 K the value is about 0.03.

**Literature.** [56] not opened.

**Strongest reading.** A refitted value of about 0.03 is of the order of the cited 0.06-0.076 for cluster glasses, so the comparison survives once the number is corrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Sec. III.D; Table I; C-002
- **Would settle it:** As D-05.
- **Summary:** The value does not follow from the paper's numbers; the refitted 0.03 is of the order cited for cluster glasses, so correcting it leaves the comparison standing.

### D-08: classification as cluster glass

**Claim (verbatim).** "Based on this comprehensive analysis, FeRuMnGe can be classified as a cluster glass system." (III.D, p. 9; abstract; title)

**Internal evidence.** A frequency-dependent loss peak (D-01) and slow relaxation (D-09) indicate glass-like dynamics. The evidence that the frozen units are clusters rests on τ0 ≈ 1e-9 s (D-04), on the intercluster analysis (D-05, D-06) and on the Mydosh value (D-03). The first two do not hold as given, and S is nearer canonical values. No memory effect, field dependence of T_f or cluster-size probe is reported (P-3, P-9).

**Literature.** Cluster-glass studies typically add memory and field-dependence data [C-002].

**Alternatives.** Reentrant spin glass or domain-wall dynamics in the ferromagnet.

**Strongest reading.** Glass-like slow dynamics occur near and below 73 K; cluster versus canonical or reentrant character is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, 6; C-002
- **Would settle it:** ac susceptibility over more decades, memory effect, AT-line.
- **Summary:** Glass-like dynamics are indicated; the specifically cluster-glass assignment rests on faulty fits.

### D-09: stretched-exponential relaxation

**Claim (verbatim).** "The fitting yields β = 0.20 ± 0.01 and 0.12 ± 0.01, and τr = 153 s and 1.36 s for 10 K and 40 K, respectively, indicating slow relaxation dynamics involving multiple metastable states." (III.E, p. 9, Fig. 6)

**Internal evidence.** Curves relax and the fits follow them. But the stated protocol (ZFC, wait, apply 10 Oe, record) should give M increasing with time; Fig. 6 decreases. The text calls it isothermal remanent magnetisation, which is measured after removing a field. The 10 K values, about 10 emu/g = 0.5 muB/f.u. at 10 Oe, exceed the demagnetisation-limited value for a compact ferromagnet, roughly 3 H/(4 pi rho) = 0.26 emu/g, by about 40 times (the Fig. 7 axis cannot serve as a comparison, since its normalisation is itself in doubt, C-11). 'tw = 1e6 s' and 'duration of 1e6 s' conflict with data ending at 14 000 s (P-6). With β = 0.12-0.20 and one early point setting the amplitude, τr is weakly constrained.

**Alternatives.** Temperature or field settling drift after switching the field.

**Strongest reading.** A slow, non-exponential time dependence of M was recorded; protocol and scale are unclear.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.E; Fig. 6
- **Would settle it:** Stated protocol, field history, sample mass and raw M(t) on a log-time axis.
- **Summary:** Slow relaxation is plotted, but its direction and size contradict the stated protocol.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
