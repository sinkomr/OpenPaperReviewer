# Group D: ac susceptibility and relaxation

### D-01: chi'' peak shifts with frequency

**Check.** Peak positions move by about 0.9 K over 97-6771 Hz with about 1 K point spacing; no uncertainties or method of peak location are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b), (d)
- **Summary:** The panel shows a falling amplitude and a small upward shift.

### D-02: Spin-glass hallmark

**Claim (verbatim).** "This frequency-dependent behavior is a distinctive hallmark of spin-glass-like systems" (Sec. III D)

**Internal evidence.** chi'' shows a weakly frequency-dependent maximum. chi' rises monotonically to 80 K with no cusp or maximum, unlike the chi' peak of spin and cluster glasses, including the FeRuMnGa comparison [C-001]. Below T_C, chi'' dispersion also arises from domain-wall dynamics.

**Literature.** FeRuMnGa shows a frequency-dependent peak near 42.5 K in chi' [C-001].

**Alternatives.** Domain-wall relaxation in a ferromagnet; a relaxation process not tied to freezing.

**Standard practice.** P-4: field dependence, memory, aging.

**Strongest reading.** Slow magnetic dissipation near 73 K with weak frequency dependence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a-b)
- **Would settle it:** ac data across 40-180 K with dc bias, plus memory experiments.
- **Summary:** chi' has no maximum, so a standard freezing signature is missing.

### D-03: Mydosh parameter

**Check.** (73.42-72.55)/(72.55 x log10(6771/97)) = 0.0065. It inherits the unstated uncertainty of peak positions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(d)
- **Summary:** Recomputed 0.0065 from the plotted points.

### D-04: Critical slowing down fit

**Claim (verbatim).** "the analysis of the experimental data results in zν ′ = 2.17 ± 0.84 and τ0 ≈ 10−9 s." (Sec. III D, Fig. 5(c))

**Internal evidence.** From the six Tf in Fig. 5(d) and log10 t in Fig. 5(c), Tg = 72.40 K reproduces the abscissae (for example 97 Hz: log10((72.55-72.40)/72.40) = -2.68). The text states Tg about 71.7 K. Refit with tau = 1/(2 pi nu): Tg = 72.4 gives z-nu' = 2.17, tau0 = 2.8e-9 s; Tg = 72.0 gives 4.3, 1e-12 s; Tg = 71.7 gives 5.7, 1e-14 s. The text writes tau = 2 pi/nu, but the plot uses 1/(2 pi nu). The fit spans under two decades.

**Literature.** Fitted parameters depend strongly on the chosen Tg [C-003].

**Alternatives.** The same data fit a canonical-spin-glass tau0 and exponent for a lower Tg.

**Standard practice.** P-14: show the Tg determination and sensitivity.

**Strongest reading.** With Tg = 72.4 K the plotted points do give z-nu' = 2.17 and tau0 near 3e-9 s; because Tg is not fixed by the data, neither value is determined.

**Headline note.** Not headline: the title and abstract do not state this value or statement; the abstract's glassy state (D-09, D-02) survives in narrower form without it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(c)-(d); C-003
- **Would settle it:** Joint fit of tau0, z-nu', Tg with uncertainties over more decades (down to 1 Hz).
- **Summary:** Values follow only for an unstated Tg = 72.4 K; the stated 71.7 K gives z-nu 5.7 and tau0 1e-14 s.

### D-05: Vogel-Fulcher values

**Claim (verbatim).** "From the linear fit, the parameters are found to be Ea /kB = 0.49 ± 0.07 K and T0 = 75 ± 0.6 K." (Sec. III D, Fig. 5(d); Table I)

**Internal evidence.** The axis is labelled 1/log(nu0/nu), yet its values (3.93-5.78) equal log10(nu0/nu) with nu0 about 5.8e7 Hz for all six frequencies (x + log10 nu = 7.76-7.77). The straight line has slope -0.49 K per unit and intercept 75.3 K: the reported Ea/kB and T0. Eq. (11) needs Tf linear in 1/ln(nu0/nu). T0 = 75 K is above every Tf (72.55-73.42 K), so Eq. (10) has a negative exponent. Refit of Eq. (11) to the same points: nu0 = 1e9 Hz gives Ea/kB = 41 K, T0 = 70.0 K; 1e12 Hz gives 93 K, 68.5 K.

**Literature.** Vogel-Fulcher form tau = tau0 exp(E/kB(T-T0)) [C-004].

**Alternatives.** None; the arithmetic is fixed by the figure.

**Standard practice.** P-14.

**Headline note.** Not headline: the title and abstract do not state this value or statement; the abstract's glassy state (D-09, D-02) survives in narrower form without it.

**Strongest reading.** Ea/kB is tens of kelvin and T0 about 68-70 K for plausible nu0; the values are weakly determined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(d); C-004
- **Would settle it:** Refit against 1/ln(nu0/nu) with nu0 stated.
- **Summary:** The plotted abscissa is log10(nu0/nu), not its inverse; 0.49 is K per decade and T0 exceeds Tf.

### D-06: Strong intercluster coupling

**Claim (verbatim).** "the system in the strong interaction regime and suggesting significant coupling among spin clusters" (Sec. III D; Secs. III G, IV)

**Internal evidence.** 75/0.49 = 153 as stated, but both numbers come from D-05. With the reviewer refit (Ea/kB 41 K, T0 70 K) Ea/(kB T0) = 0.59, on the canonical side of the Ea/(kB T0) criterion [C-003] for that nu0; with nu0 = 1e12 Hz it is 1.35. The cross-series claim that Ge has the strongest coupling (T0 = 75 against 10 and 14.9 K) compares T0 values that also scale with the freezing temperature.

**Literature.** [C-003] uses Ea/(kB T0) above or below 1.

**Standard practice.** P-14.

**Strongest reading.** Interactions are present (Arrhenius fails, D-08; refitted T0 about 68-70 K, close to Tf), but the T0 >> Ea/kB strong-coupling regime is not established: T0 kB/Ea is about 1.7 (nu0 = 1e9 Hz) or 0.74 (1e12 Hz).

**Headline note.** Not headline: the title and abstract do not state this value or statement; the abstract's glassy state (D-09, D-02) survives in narrower form without it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 5(d); C-003
- **Would settle it:** Correct fit with independent nu0.
- **Summary:** Interaction is indicated, but the ratio of 150 is wrong; a refit gives T0 kB/Ea of about 0.7-1.7.

### D-07: Tholence criterion

**Claim (verbatim).** "The calculated value of ≃ 0.002 is consistent with those reported for cluster-glass systems" (Sec. III D)

**Internal evidence.** With Tf = 72.5 K and T0 = 75 K, (Tf-T0)/T0 = -0.033; with the highest Tf, -0.021. Neither gives +0.002.

**Strongest reading.** The quoted value does not follow from the paper's numbers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Sec. III D; Fig. 5(d)
- **Would settle it:** Recompute after refitting Eq. (11).
- **Summary:** (Tf-T0)/T0 with stated T0 is negative, about -0.03.

### D-08: Arrhenius fails

**Check.** From the plotted points, ln(6771/97) / (1/72.55 - 1/73.42) = 2.6e4 K, giving an unphysical attempt frequency. Plot is not shown but the result follows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(d)
- **Summary:** Reproduced: Ea/kB of order 26,000 K.

### D-09: Cluster glass

**Claim (verbatim).** "Based on this comprehensive analysis, FeRuMnGe can be classified as a cluster glass system." (Sec. III D; Abstract; Sec. IV)

**Internal evidence.** The classification rests on tau0, T0/Ea and the Tholence value, none of which holds (D-04 to D-07). S = 0.006 lies in the canonical range quoted by the paper (0.004-0.08). No memory, aging or cluster-size evidence is given.

**Literature.** The FeRuMnGa study had chi' peaks and relaxation [C-001].

**Alternatives.** Canonical-like glass, or domain-wall dynamics in a disordered ferromagnet.

**Standard practice.** P-4, P-6.

**Strongest reading.** Glass-like slow dynamics near 73 K inside a ferromagnetic-like state; cluster versus canonical glass, or re-entrant glass, is not decided.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-003
- **Would settle it:** Memory, aging, dc-field ac, corrected dynamic fits.
- **Summary:** The quantitative tests used to choose cluster glass fail; slow dynamics remain.

### D-10: Stretched exponential parameters

**Claim (verbatim).** "The fitting yields β = 0.20 ± 0.01 and 0.12 ± 0.01, and τr = 153 s and 1.36 s for 10 K and 40 K, respectively, indicating slow relaxation dynamics" (Sec. III E, Fig. 6)

**Internal evidence.** Fig. 6 shows M falling after a 10 Oe field is applied to a zero-field-cooled sample (11.1 to 9.9 emu/g at 10 K, 12.4 to 3.2 at 40 K). ZFC magnetization should rise (the FeRuMnGa protocol does [C-001]); a fall is expected for remanence after field removal, which the text's 'IRM' suggests. The values (about 10 emu/g at 1 mT) exceed the 0.61 emu/g plotted at 5 T. Text says duration 1e6 s, figure ends near 1.4e4 s. tau at 40 K is 100 times shorter than at 10 K with beta near 0.1, weakly constrained.

**Literature.** ZFC relaxation in FeRuMnGa rises toward saturation [C-001].

**Alternatives.** Mislabelled protocol; field-removal transient; instrument settling in the first points.

**Standard practice.** P-15.

**Strongest reading.** A slowly varying magnetization exists under some protocol.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-001
- **Would settle it:** State the actual protocol, units and raw M(t).
- **Summary:** Slow M(t) is shown, but its direction and size conflict with the described protocol and M(H).

### D-11: Relaxation supports glass

**Claim (verbatim).** "The non-exponential nature of the relaxation, along with the strong temperature dependence of τr , further supports the presence of magnetic frustration and multiple metastable states" (Sec. III E)

**Internal evidence.** Stretched exponential relaxation also occurs in ordinary ferromagnets through domain motion (established in general; recalled, unverified). Two temperatures, both far below T_C, with no control above T_C or aging with wait time.

**Alternatives.** Domain-wall creep.

**Standard practice.** P-4, P-15: wait-time dependence.

**Strongest reading.** Relaxation is non-exponential.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** M(t) at several wait times and temperatures with defined protocol.
- **Summary:** Protocol is unclear and ferromagnetic domain relaxation is not excluded.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-09
- Registry changes made in this phase: none
