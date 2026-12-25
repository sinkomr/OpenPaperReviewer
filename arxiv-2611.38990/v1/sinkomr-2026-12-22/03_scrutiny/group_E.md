# Group E: Transport for H along [100]

### E-01: MR jumps at the transitions

**Claim (verbatim).** "distinct MR jumps coinciding with the two metamagnetic transitions seen in the M (H ) data, highlighting a strong coupling between the magnetic phases and charge transport." (Sec. 3.5, p.8, Fig. 6a)

**Internal evidence.** MR rises to about 15% at the first step and falls to about -35% at the second, with hysteresis; S5a shows the temperature evolution. Transport steps sit up to about 0.2 T from the M steps, probably from different crystals or demagnetization.

**Literature.** Ortiz et al. report the same pattern with +40% and -50% [C-002]; the difference in size is not discussed.

**Alternatives.** Contact or thermal artefacts would not track the magnetization.

**Standard practice.** Both sweep directions and several temperatures: done.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 6a, S5a; C-002
- **Summary:** Large hysteretic MR steps at the magnetization steps, also reported earlier.

### E-02: spin-disorder reading

**Check.** The plateau is an ordered state, and band folding by magnetic order is reported [C-004, C-009], so a carrier-side cause is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; C-004
- **Would settle it:** Band-structure or quantum-oscillation comparison between the phases.
- **Summary:** Resistance is higher on the plateau; spin disorder is one possibility, Fermi-surface reconstruction another.

### E-03: Hall peak

**Claim (verbatim).** "the Hall resistivity, which shows a pronounced peak near the second metamagnetic transition." (Abstract; Fig. 6b)

**Internal evidence.** Fig. 6b(i) shows spikes near +/-2.9 T; S5b shows them from 2 to about 6 K; none at the first step.

**Literature.** Cheng et al. report Hall spikes at TbTi3Bi4 metamagnetic transitions [C-004].

**Alternatives.** Mixing of the longitudinal MR jump into hysteretic Hall data through imperfect antisymmetrization. The procedure is not stated (P-5); the persistence in earlier work makes a pure artefact less likely.

**Standard practice.** State the pairing of +H and -H branches and show raw data.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 6a, 6b, S5b; C-004
- **Would settle it:** State antisymmetrization and show raw Hall voltage.
- **Summary:** The spike appears in both sweep polarities and at several temperatures; the antisymmetrization is not described.

### E-04: electron-like slope

**Check.** The high-field slope is negative; the paper itself notes multiband caveats.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** A hedged reading consistent with the negative slope.

### E-05: ordinary Hall coefficient

**Claim (verbatim).** "the magnitude of R0 was determined to be approximately ∼ 6.8 x 10−10 Ω-m/T." (Sec. 3.5, p.9)

**Internal evidence.** Digitizing Fig. 6b(ii) from 3.5 to 5.9 T, both polarities: slope 0.058 micro-ohm cm/T = 5.8e-10 ohm m/T (+/-0.2e-10), intercept 0.00 +/- 0.01; the red model curve has slope 0.060. Fig. 6a and S5b agree (0.053-0.058). The stated 6.8e-10 would give -0.41 micro-ohm cm at 6 T before any anomalous term; the data are -0.34.

**Literature.** None needed.

**Alternatives.** A linear fit with a free intercept of +0.06 could yield 6.8e-10, but the data above 3.5 T do not have that slope.

**Standard practice.** Give fit window, intercept and uncertainty (P-2, P-12).

**Severity.** The red curve of Fig. 6b(ii) evidently uses about 6.0e-10, and with that value the printed alpha, beta reproduce it (E-06). Correcting the number leaves the decomposition and the electron-like sign standing; S6 (E-08) needs recomputing.

**Strongest reading.** The high-field slope is about 5.8e-10 ohm m/T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 6a, 6b, S5b
- **Would settle it:** Publish the fit window, intercept and data.
- **Summary:** The plotted data give about 5.8e-10 ohm m/T, not 6.8e-10; the plotted model curve itself uses about 6.0e-10.

### E-06: model reproduces the data

**Claim (verbatim).** "The simulated curve closely aligns with the experimental data, indicating that the peaks observed in the experimental Hall resistivity data are most likely due to the anomalous Hall effect." (Sec. 3.5, p.9, Fig. 6b(ii))

**Internal evidence.** The red curve has a spike of the right size near 2.9 T. Between 1 and 2.8 T it departs from one branch of the data by up to about 0.07 micro-ohm cm, similar to the spike itself. Calculation at 6 T with rho_yy = 4.76 micro-ohm cm (S6), M = 8.1 muB/f.u. = 39.7 emu/g: alpha rho M = +0.113, beta rho^2 M = -0.108, sum +0.005 micro-ohm cm. With R0 = 6.8e-10 the model is -0.40; the curve plotted is -0.355, which needs R0 about 6.0e-10. For any rho_yy, this alpha and beta give at most +0.030. With R0 = 6.0e-10 instead, the printed alpha, beta do reproduce the red curve: at 2.2 T (M about 15 emu/g, rho_yy about 8.4 micro-ohm cm) the model gives -0.183 against -0.181 plotted.

**Literature.** The scaling form is the standard one [C-007].

**Alternatives.** Multiband changes of the ordinary Hall effect at the transition, or mismatch of M and rho_yy measured on different crystals: not excluded. The two terms nearly cancel, so the result is sensitive to rho_yy.

**Standard practice.** Report how alpha, beta were obtained, uncertainties and both terms (P-12).

**Strongest reading.** With the printed alpha, beta and R0 near 6.0e-10 the form reproduces the spike and the high-field line, but not the split between sweep branches on the plateau.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b(ii); C-007
- **Would settle it:** Publish R0, alpha, beta, rho_yy(H), M(H) from the same crystal and recompute.
- **Summary:** The spike is reproduced (with R0 near 6.0e-10, not the printed value), but one sweep branch below it is missed by up to about 0.07 micro-ohm cm, comparable to the spike.

### E-07: domain-wall or texture origin

**Claim (verbatim).** "Analysis of the Hall response suggests that this feature may originate from an enhanced anomalous Hall contribution arising from domain-wall scattering or other non-equilibrium magnetic textures." (Abstract)

**Internal evidence.** The model uses only rho_yy and M with constant alpha, beta. If it reproduces the spike (it does, given R0 near 6.0e-10; E-06), no extra mechanism is required; if it does not (E-06), the analysis says nothing. Coincidence in field with ac dispersion (measured near 6-7 K, Hall at 2 K) is indirect.

**Literature.** Domain-wall skew scattering is proposed for GdTi3Bi4 from spikes in a thin flake [C-005], and Cheng et al. call the TbTi3Bi4 spikes likely domain-wall effects [C-004].

**Alternatives.** Product of M and rho_yy switching at slightly different fields; multiband ordinary Hall change; antisymmetrization residue.

**Standard practice.** Thickness or domain-density dependence, or imaging correlated with the spike (P-3).

**Strongest reading.** A domain-wall contribution is a possibility consistent with related work; the analysis here does not add evidence for it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b(ii); C-004; C-005
- **Would settle it:** Hall spike amplitude versus thickness with field-resolved MFM.
- **Summary:** The paper's own model has no domain-wall term, so its success cannot indicate one; the possibility rests on other work.

### E-08: anomalous Hall conductivity

**Check.** At 6 T, rho_zy - R0 H with the slope of the plotted data (E-05) is about 0, against +0.05 micro-ohm cm implied by 2300 /(ohm cm). The printed alpha, beta give about 0.005 micro-ohm cm, about 240 /(ohm cm). The 2300 corresponds to the plotted value minus 6.8e-10 x 6 T (0.053 micro-ohm cm), so it inherits the printed R0. Cheng et al. report about 5e4 to 1.5e5 /(ohm cm) for this compound [C-004]; the difference is not discussed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 6b, S6; C-004
- **Would settle it:** Recompute with a documented R0 fit.
- **Summary:** It follows from the stated R0; with the plotted slope or the printed alpha, beta the value is near zero or about ten times smaller.

### E-09: no spikes for other axes

**Check.** A useful null comparison: no metamagnetism, no spikes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 6c, 6d
- **Summary:** The curves are smooth.

### E-10: nonlinear above TN

**Check.** No data above TN are shown. Ortiz et al. show nonlinear Hall data above TN for H||[001] [C-002].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 6c, 6d; C-002
- **Would settle it:** Add Hall data at 30 K and above.
- **Summary:** The panels stop at 20 K, below the 20.4 K TN; the multiband suggestion itself is reasonable.

### E-11: all three directions

**Check.** No current along [001] is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs 1d, 6, 7
- **Would settle it:** a geometry-calibrated repeat measurement on a second crystal.
- **Summary:** Fields span three directions; currents only [100] and [010].

### E-12: transport confirms the distinction

**Claim (verbatim).** "This is further confirmed by the magnetotransport measurements, where a peak-like feature in the Hall resistivity appears in the field range associated with the second metamagnetic transition." (Sec. 4, p.10; abstract "corroborated")

**Internal evidence.** The spike occurs at the second step only. Its presence follows from how rho_yy and M switch (the paper's own model), with no time dependence. Hall data are at 2 K; the ac dispersion is at 6-7 K.

**Literature.** Spikes at other TbTi3Bi4 transitions, including low-field ones, are reported [C-004], so their location need not single out dynamics.

**Alternatives.** Static differences in how resistivity and magnetization switch at the two steps.

**Standard practice.** Sweep-rate or time dependence of the spike would link it to dynamics (P-4, P-6).

**Strongest reading.** The two steps also differ in their Hall signature (this much stands); it does not confirm different dynamics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 6a, 6b
- **Would settle it:** Sweep-rate and relaxation dependence of the spike.
- **Summary:** A dc Hall spike does not probe dynamics, and the paper reproduces it from quasi-static M and resistivity.

## Group E summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-05, E-06, E-12
- Registry changes made in this phase: none
