# Phase 3: group C

### C-01: Two regimes in all films

**Check.** Fig. 3 shows a slow tail then a steeper rise for all thicknesses. For 5, 7 and 25 nm the points flatten at about 3e-7 below 0.2-0.5 K, so the power law covers well under one decade in temperature for 25 nm (about 0.6-1.7 K), and no fit ranges are given (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** State fit ranges and noise floor for each film.
- **Summary:** Two regimes are visible, but the thick-film power laws cover a short range above a noise floor.

### C-02: Range of b

**Check.** Table I spans 2.33-2.82. The blue power-law lines drawn in Fig. 3a, read from the figure's vector paths, have b ≈ 2.79, 3.11, 2.86 and 2.34 for 2.8, 5, 7 and 25 nm, so the 5 and 7 nm lines do not match the Table I exponents. Fig. S8a gives b = 3.249 for another 5 nm mode. Both are outside the stated range (P-6, P-7). The authors' wider point, no systematic thickness trend, survives a range of 2.3-3.1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, S8a, Table I
- **Would settle it:** Reconcile Table I with the plotted fits and quote b with the spread over all modes.
- **Summary:** The paper's own Fig. 3 fit lines (b ≈ 3.1 at 5 nm) and Fig. S8a (3.25) fall outside 2.3-2.8.

### C-03: b insensitive to disorder

**Check.** Table I's b falls from 2.82 to 2.33 between 5 and 25 nm, no b has an uncertainty, and values for one thickness differ by up to about 0.4-0.6 (5 nm: 2.82, 3.11, 3.25). No dependence is resolved, which is weaker than showing insensitivity. The TLS bias of B-02 applies mainly to the 2.8 nm point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. S7-S9
- **Would settle it:** b with errors for several modes per film.
- **Summary:** No trend is resolved within a scatter of about 0.5 between values for one thickness.

### C-04: Microwave and DC Tc agree

**Claim (verbatim).** "The mean-field transition temperature Tc obtained from the higher-temperature M–B component closely agrees with the value extracted from DC transport." (p.4)

**Internal evidence.** Fig. 3c, read at 900 dpi (±0.15 K): DC/M-B = 7.8/6.1, 9.8/9.1, 10.5/11.4, 11.7/12.2 K. The differences are -21 %, -7 %, +9 % and +4 %. The largest is for the 2.8 nm film, on which the paper's argument is built.

**Literature.** None needed.

**Alternatives.** A gap ratio different from 1.764, or a fit window dependence, could give the offset; neither is discussed.

**Standard practice.** Quote both with uncertainties (P-6, P-9).

**Strongest reading.** The two agree to within about 10 % for 5, 7 and 25 nm, and both rise with thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** A two-component fit with the gap free, with uncertainties.
- **Summary:** Agreement holds to about 10 % for three films; for 2.8 nm the M-B fit gives 6.1 K against 7.8 K from transport.

### C-05: High-T term tied to the transition

**Claim (verbatim).** "Its agreement with transport therefore shows that the higher-temperature contribution is tied to the physical superconducting transition. It is not merely compensating for the low-temperature power-law term." (p.4)

**Internal evidence.** The M-B Tc rises with thickness as the transport Tc does (Fig. 3c), which supports an activated high-temperature term linked to the transition. The agreement is poor for 2.8 nm (C-04). The plotted M-B curves are standalone fits to the high-temperature data (B-04), so they do not test whether the term is separable from the power law.

**Literature.** None.

**Alternatives.** A free fit of an activated curve to any steep high-temperature rise returns a Tc of the right order.

**Standard practice.** Combined fit with covariance between power-law and gap parameters (P-9).

**Strongest reading.** An activated term whose gap tracks Tc across the series accounts for the steep rise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 3c, Fig. 2b
- **Would settle it:** The combined fit of B-04 and its gap values.
- **Summary:** The high-temperature gap scale tracks Tc across films; that it is not compensating the power law is untested without a joint fit.

### C-06: T0 rises with Θ(0) in Table I

**Check.** The four Table I values of T0 rise with Θ(0) (20.9, 22.9, 36.8, 115 K). No errors are given. The 5 and 7 nm pairs of b and T0 do not reproduce the Fig. 3 data (C-07), but T0 recomputed from those data with Table I's b (about 32 and 50 K) still rises.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True of the four tabulated values.

### C-07: Trend reproduced on several films

**Claim (verbatim).** "The same trend is reproduced across several nominally identical films measured at each thickness." (p.5)

**Internal evidence.** No per-film values, counts or error bars are shown, and the supplement's extra data do not fill the gap. (1) Fig. S9, labelled as another 25 nm mode, repeats the 5 nm data of Fig. 3a: 36 points agree to about 0.001 K and 0.002e-3 (vector coordinates). (2) Fig. 3c calls its points averages, but the 2.8 nm value (20.9 K) equals the single Fig. 2b fit. The sister 2.8 nm insets (Fig. S7) imply about 33 K. (3) Table I's 5 and 7 nm pairs (b, T0) give 2.2-2.6 times the shift plotted for those films in Fig. 3; with Table I's b the data need T0 ≈ 32 and 50 K. (4) The Fig. S7-S8 main panels are ten times smaller than their insets; the insets fit the size of the Fig. 3 data.

**Literature.** None.

**Alternatives.** A slip in Table I's b (the plotted Fig. 3 lines have 3.11 and 2.86, with T0 near the tabulated values) and a mislabelled S9 would explain (3) and (1).

**Standard practice.** Table of T0 and b for every film and mode (P-7).

**Strongest reading.** T0 is much larger at 25 nm than at 2.8-7 nm; finer steps are not shown to reproduce.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3, S7-S9, Table I
- **Would settle it:** Per-mode T0 and b table with errors; corrected Figs. S7-S9 and Table I.
- **Summary:** No replicate values are shown; Fig. S9 repeats 5 nm data, and Table I's 5 and 7 nm fit values do not reproduce Fig. 3.

### C-08: Linear T0 relation beats proportionality

**Claim (verbatim).** "a stiffness-only proportionality does not fully capture the data. Instead, the correlation is better described empirically by the linear relation" (p.5, Eq. (5))

**Internal evidence.** Least squares on Table I: T0 = 0.185Θ + 10.1 K, residuals +5.9, -4.3, -2.9, +1.3 K. Proportional fit T0 = 0.21Θ: residuals +15.5, +3.6, +3.3, -2.3 K. A proportionality gives about 5 K for 2.8 nm, while every 2.8 nm mode shown gives 20 K or more (Figs. 2b, S7). So the rejection of proportionality holds up. The numbers do not: with the 2.8 nm sister value (33 K) the fitted offset is 16 K, and with 5 and 7 nm T0 recomputed from Fig. 3 it is 18 K. No errors are given, and α (0.99 to 0.76) is ignored, a small effect.

**Literature.** Khvalyuk et al. find T0 ∝ Θ(0) with slope 5.5 for InOx [C-001].

**Alternatives.** A TLS correction (B-02) raises T0 at 2.8 nm and so does not remove the offset.

**Standard practice.** Uncertainties and a goodness-of-fit comparison (P-2, P-7).

**Strongest reading.** T0 is not proportional to Θ(0) in this series; a positive offset of order 10-20 K describes it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Figs. 2b, 3, S7
- **Would settle it:** Per-mode TLS-corrected T0 with errors.
- **Summary:** Non-proportionality holds across the values shown; the slope and the 10 K offset are not determined.

### C-09: Offset as a pairing scale

**Check.** The only argument is that 10 K is close to the average Tc; Tc itself varies by 1.5 and the offset has no uncertainty. The paper words it as a possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5)
- **Would settle it:** Show the offset scaling with Tc across films at fixed Θ.
- **Summary:** A numerical coincidence with an unconstrained offset.

### C-10: Temperature extent of power law

**Check.** In Fig. 2b the 2.8 nm data leave the power law near 2.2 K, about 0.28 Tc; at 0.35 Tc = 2.7 K the data are about 40 % beyond it. In absolute terms the departure is near 2 K for both 2.8 and 25 nm, so the narrowing in T/Tc mostly reflects Tc (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3b
- **Would settle it:** Define the departure criterion and tabulate the crossover temperature.
- **Summary:** The 2.8 nm limit is nearer 0.28 Tc, and no departure criterion is given.

### C-11: Anomaly suppressed with thickness

**Claim (verbatim).** "With increasing thickness, this anomalous regime is progressively suppressed, marking a continuous crossover toward conventional, gap-dominated electrodynamics." (Abstract)

**Internal evidence.** In Fig. 3b the low-temperature δf/f at fixed T falls steadily from 2.8 to 25 nm (about 2e-4 to about 1.6e-5 at 1 K). Fig. S9, offered as a second 25 nm mode, repeats the 5 nm data (C-07), so no replicate at 25 nm is shown. The 25 nm film still has a power law.

**Literature.** Consistent with the expectation that stiffer films show weaker fluctuation effects [C-001].

**Alternatives.** Surface-layer or dielectric contributions would also weaken with thickness; this concerns cause, not the observed suppression.

**Standard practice.** Replicates per thickness (P-7); four thicknesses support a trend, not a demonstration of continuity (P-5).

**Strongest reading.** Across four thicknesses the low-temperature anomaly shrinks as the film thickens.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The anomaly's size decreases with thickness in the data shown.

### C-12: Θ(0)/Tc governs the crossover

**Claim (verbatim).** "Overall, the crossover is governed by the ratio of superfluid stiffness to pairing energy, Θ(0)/Tc" (Abstract)

**Internal evidence.** In the one thickness series Θ/Tc, Θ, R□, d, α and surface-to-volume ratio all change together. No film pair holds one fixed while varying another, and no crossover quantity is plotted against Θ/Tc; Fig. 3c uses Θ. Because Tc varies by only 1.5 while Θ varies by 21, Θ/Tc is nearly Θ.

**Literature.** The theory in [C-001] organises the effect by disorder and stiffness.

**Alternatives.** Thickness itself (surface oxide fraction, dimensionality) or R□ orders the four films identically.

**Standard practice.** Independent variation of the candidate control parameter (P-3, P-5).

**Strongest reading.** Θ(0)/Tc is a label that orders this thickness series, as R□ or d would.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3
- **Would settle it:** Films of equal thickness with different disorder, or equal R□ with different Tc, with the crossover metric plotted against each candidate.
- **Summary:** Θ(0)/Tc correlates with the crossover, but nothing separates it from Θ, R□ or thickness.

### C-13: Span of Θ/Tc

**Check.** Recomputed 3.4, 9.4, 15 and, with the 25 nm Lk from Eq. (1) (15.2 pH/□), about 44 instead of 48. Θ spans more than a decade and Tc less than a factor of two either way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Eq. (1)
- **Would settle it:** Correct the 25 nm Lk and Θ.
- **Summary:** The upper end is about 44, not 48, from the paper's own inputs.

### C-14: Sister-sample modes, b ≈ 2.6

**Check.** The captions give b = 2.456, 2.442, 2.428 (mean 2.44, not 2.6). In Figs. S7 and S8 the main-panel axis (×1e-3) and the log inset differ by about a factor of ten (S7a at 2 K: 0.10e-3 in the main panel, 1.0e-3 in the inset). The S8b main panel times ten matches the 7 nm data of Fig. 3a, so the main-panel axis is the likely error (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S7, S8
- **Would settle it:** Correct the main-panel axis labels and state the exponent spread.
- **Summary:** Power laws are seen, but the mean exponent is 2.44 and the panels disagree in scale by ten.

## Group C summary

- Verdicts: 2 Supported, 9 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-11
- Registry changes made in this phase: none
