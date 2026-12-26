# Group D: Validation and generality

### D-01: Synthetic fluctuators test the method's robustness

**Claim (verbatim).** "To assess the robustness of the localization methodology, we generated several synthetic fluctuators spanning different locations, orientations, and electric dipole moment magnitudes." (p. 4)

**Internal evidence.** Five synthetic TLFs: one in the main text (vertical, 6 eÅ, with two assumed uncertainty sets; Fig. 3) and four in App. D (7 eÅ y, 2 eÅ z, 9 eÅ x, 4 eÅ y; Fig. 7). Inputs are generated "from the simulated data", i.e. by the same simulator and grid used for the inversion, so there is no model mismatch, and the accepted set always contains the truth if the truth is on the grid and the intervals include it. In Fig. 7 the true position (yellow cross) lies inside the accepted volume in all four cases. For Fig. 3(b), (c) the true position and its coordinates are not given. The four Appendix D cases are run with the "tighter uncertainty bounds" (20 uV, 0.1 ueV/mV, text p. 4) and are mostly poorly localized (a, c and d span tens of nm to most of the box; only the vertical 2 eÅ case in 7(b) is elongated and narrow). The paper does not say how the five were chosen ("representative"), and gives no trial statistics. The synthetic uncertainties (1 ueV/mV and 0.1 ueV/mV on lever arms; 50 and 20 uV on the shift) bracket the real lever-arm bounds (0.1 to 1.45 ueV/mV wide) without matching them.

**Literature.** For inversion problems, tests generated with the forward model used in the inversion are known to be optimistic ("inverse crime"); this is recalled, not checked in a source I opened, and I rely only on the paper's own text for the lack of mismatch here.

**Alternatives.** The synthetic recovery could be less good with model mismatch (permittivity, geometry, tuning) or with noise.

**Standard practice.** Validation on synthetic data with a different forward model or perturbed parameters, with coverage statistics over many trials (P-6, P-19, P-24). Not done.

**Strongest reading.** In five hand-chosen cases, with exact forward model and no noise, the accepted volume contained the true position wherever it is marked (four cases), and its size depends strongly on orientation and assumed uncertainty. This is a consistency test of the code and search, not a test of robustness against model error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3, Fig. 7, App. D
- **Would settle it:** many synthetic trials generated with a perturbed forward model and noise, reporting how often the true position is inside the accepted region.
- **Summary:** Five exact-model cases show consistency of the search; robustness to model error is not tested.

### D-02: Tighter uncertainties improve the synthetic localization

**Check.** Text (p. 4): at 20 uV and 0.1 ueV/mV the accepted set has only vertical configurations, 6 eÅ except one at 5 eÅ, z = 16 to 38 nm, x -160 to -158 nm, y 195 to 200 nm. Fig. 3(c) shows a thin elongated cluster consistent with this (read from the plot, +/- 5 nm in z). The statement is an observation of the paper's own output; whether the true position is inside is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Text matches Fig. 3(c) at plot resolution; recovery of the truth is judged in D-01.

### D-03: Localization is more effective for vertical fluctuators, and why

**Claim (verbatim).** "localization is more effective for vertically oriented fluctuators due to their greater influence on the sensing dot's chemical potential and larger gate-TLF detuning lever arms." (Conclusion, p. 5)

**Internal evidence.** Fig. 7 shows the vertical case (b) with a narrower volume than the three horizontal ones (a, c, d), and Fig. 3(c) shows a tight vertical case. The comparison is of one or two vertical cases against three horizontal cases, which also differ in dipole magnitude (2, 6 vs 4, 7, 9 eÅ) and position (read from Fig. 3(a) and 7, +/- 10 nm: horizontal cases in the oxide, near the well and below it; vertical cases at about 10 and 40 nm depth). The reason offered, larger lever arms, is supported by the text "on average" (p. 4) with no data shown; App. D cites "Fig. 6(b)", which shows the P lever arm against depth for one orientation, not a vertical-versus-horizontal comparison. The sensor-shift part is supported by Fig. 4(d) (counts below the noise threshold: z about 1.1 x 10^6; x about 4.7 x 10^6; y about 5.7 x 10^6).

**Literature.** None needed.

**Alternatives.** The apparent difference could come from the particular positions and magnitudes chosen.

**Standard practice.** A comparison across orientations with positions and magnitudes matched, and the stated mechanism shown (P-19, P-21).

**Strongest reading.** In the five cases tried, the one low-dipole vertical case and the high-uncertainty vertical case are localized more tightly than the horizontal ones; the explanation is a plausible but undemonstrated mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4(d), Fig. 7, App. D
- **Would settle it:** lever arms and shifts for matched positions and magnitudes in each orientation.
- **Summary:** Five cases with confounded positions and magnitudes; the stated mechanism is not shown. No other result depends on it.

### D-04: A vertical TLF is much more likely to be measured

**Claim (verbatim).** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment." (p. 4)

**Internal evidence.** Fig. 4 shows, across the whole simulated volume, more configurations of x and y orientation than of z orientation having shifts at or below 20 uV (about 4.7 and 5.7 versus 1.1 x 10^6, read from the bar chart, +/- 0.2 x 10^6): that is, horizontal dipoles are more often invisible. "Much more likely" would need a prior over orientations and positions and the probability of a visible shift (about 200 uV, not 20 uV), not the count of undetectable configurations. How 20 uV was chosen as the noise threshold is not stated (Q-12). The direction (horizontal dipoles give weaker shifts) is physically expected from screening by the gates and 2DEG and is supported by Fig. 4.

**Literature.** [3] treats a TLF in the oxide as a dipole perpendicular to the 2DEG due to screening [C-003]; consistent in direction.

**Alternatives.** None that change the direction.

**Standard practice.** A probabilistic statement needs a stated prior (P-11, P-21).

**Strongest reading.** Vertical dipoles are less often below the detection threshold than horizontal ones in the simulated volume, so a detected TLF is more likely to be vertical under a uniform prior.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), p. 4
- **Would settle it:** the fraction of simulated TLFs of each orientation with shift near 200 uV, under a stated prior.
- **Summary:** The direction is supported; "much more likely" has no stated prior and uses a threshold ten times below the observed shift.

### D-05: Applicability across positions, dipoles and orientations

**Claim (verbatim).** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations" (p. 5)

**Internal evidence.** The procedure runs on all five synthetic cases. For horizontal TLFs it does not localize: Fig. 7(a), (c), (d) show volumes tens of nm across, up to most of the simulated box in (d), and App. D says "all electric dipole moments tested are represented" in the accepted sets. The high-uncertainty vertical case (Fig. 3b) spans z 5 to 79 nm. Only the low-uncertainty vertical case in Fig. 3(c) and the 2 eÅ vertical case in Fig. 7(b) give a small or narrow volume. The paper states that localization is more precise for vertical TLFs and that more validation is needed.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** A claim of applicability across a range should show the precision achieved across the range (P-13, P-19).

**Strongest reading.** The procedure can be run for a range of TLF types; precise localization is shown only for vertical TLFs in two cases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7, App. D
- **Would settle it:** accepted-volume sizes over many synthetic TLFs per orientation at the real data's uncertainty.
- **Summary:** The procedure runs for all types but localizes horizontal TLFs only to tens of nm, which the headline "route" (G-06) depends on.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
