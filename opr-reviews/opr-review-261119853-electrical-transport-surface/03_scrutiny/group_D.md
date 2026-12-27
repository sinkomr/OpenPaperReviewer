# Group D: Resistance extraction and temperature dependence

Passages re-read: Sec. V (pp. 6-7), Eqs. 5-7, Figs. 4-5 (page images viewed), Sec. VI (pp. 7-8). Reference deep-dives for [29] and [30] were written before the verdicts on D-04 and D-05 (see `04_references/`).

### D-01: R extracted from the in-phase response

**Claim (verbatim).** "Despite this, we managed to extract the resistance of the electron system from its in-phase response" (Abstract)

**Internal evidence.** Eq. 5, R = (omega C)^-1 sqrt(V0/Vx - 1), was validated on helium (A-08). On neon it is applied with V0 = 255 uV from the scaled estimate C = 0.42 pF (C-04), not measured. Three consequences follow from the paper's own numbers:
(i) With omega C = 2 pi x 750 kHz x 0.42 pF = 1.98e-6 S, the low-temperature plateau R ~ 1.1-1.2 MOhm is just Eq. 5 at Vx ~ 40-45 uV: (1/1.98e-6) x sqrt(255/45 - 1) = 1.09 MOhm. The plateau level is therefore set by the ratio of the assumed V0 to the largest measured signal.
(ii) The same model then predicts Vy = -V0 omega C R/(1+(omega C R)^2) ~ -92 uV at R = 1.18 MOhm; Fig. 4 shows ~ -6 uV. The model used to define R is off by ~15x in the other component at the same point.
(iii) At R = 10-14 MOhm (18-20 K), Eq. 3 gives Vx = V0/(1+(omega C R)^2) ~ 0.65-0.33 uV. These values sit on top of an in-phase cross-talk of ~1.2 mV (B-07) that was measured in a separate warming run and subtracted; a 0.03-0.05% difference between runs is as large as the signal. The paper shows no repeatability test of the cross-talk at that level (P-13, P-27).

**Literature.** The lumped treatment [17, C-010] and its limits [18, C-011] were checked only at record level.

**Alternatives.** A small, quadrature-poor response can arise from partial coverage of the electrodes, a distributed (transmission-line) response, or charge that couples capacitively but does not move. Each would make the Eq. 5 quantity differ from the sheet resistance. None is tested.

**Standard practice.** Extraction of R normally requires that the circuit model fit both components (P-32); robustness to V0/C and to the cross-talk subtraction should be shown (P-14). Neither is done. The paper is candid that the model fails and calls for better methods (Sec. VI).

**Strongest reading.** A quantity defined by Eq. 5 with an assumed V0 was extracted as a function of T; its identification with the sheet resistance of the electrons is validated on helium only.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 5; Fig. 4 inset; Sec. V p. 6
- **Would settle it:** an analysis showing R(T) changes little when V0 is varied over a plausible range, together with a repeatability test of the cross-talk subtraction at the sub-uV level.

### D-02: Exponential rise 16-20 K

**Check.** On the semi-log Fig. 5, R rises from ~1.5 MOhm at 15 K to ~14 MOhm at 20 K, roughly linearly on the log scale. As an observation about the plotted quantity it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Agreement with vapour-atom scattering, 16-20 K

**Claim (verbatim).** "In a high-temperature range between 16 and 20 K, the resistance behavior is found to agree very well with the vapor-atom scattering mechanism" (Abstract)

**Internal evidence.** The Eq. 7 fit (dashed line, Fig. 5) has two free parameters (RS, ns/gamma); the temperature dependence is fixed by the calculated mu(T), which goes as T/P(T) through the Antoine equation. That the fixed shape tracks the data over a factor ~10 in R is a real test, not a fit of the activation energy. The inset shows R linear in mu^-1 with scatter growing to ~±15% at mu^-1 ~ 0.1 Vs/m^2. No residuals or uncertainties are given (P-25). One sample is shown.

**Literature.** The mobility formula [25, C-004] (abstract only; formula not checked) and the Antoine coefficients [30, C-006] (not reachable) are standard inputs; the shape test is insensitive to the cross-section value (D-05), which only scales mu.

**Alternatives.** (1) Any process with activation energy near the neon sublimation energy would mimic the shape, e.g. vapour-related changes in the cross-talk or in the dielectric; the vapour itself is a weak dielectric (estimated ~1e-4 relative at 39 mbar), so this is unlikely to dominate but is not excluded given D-01(iii). (2) Since in the high-R limit R ~ Vx^-1/2, the test is equivalent to Vx scaling as (T/P)^2, i.e. a statement about the signal, conditional on Eq. 5. (3) A temperature-dependent roughness term, which the paper says "can not be excluded even at high temperatures up to 20 K" (Sec. VI), would alter the slope.

**Standard practice.** Thermometry location and calibration are not given (P-22); because R depends exponentially on T, a 0.2 K offset between thermometer and neon surface changes P by ~15-20% at 18 K (from Eq. 6), which would mainly move ns/gamma.

**Strongest reading.** For one sample, the T-dependence of the Eq. 5 quantity between 16 and 20 K follows the calculated neon-vapour scattering rate, which supports vapour scattering as the dominant temperature-dependent process there, provided Eq. 5 measures the sheet resistance.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 and inset; Sec. V p. 6; Sec. VI p. 8
- **Would settle it:** the same fit on all three samples, with residuals and the thermometer-to-surface calibration.

### D-04: Vapour pressure 1.5-39 mbar

**Check.** From Eq. 6: at 16 K, 10^(3.7564 - 95.599/14.497) bar = 1.45 mbar; at 20 K, 10^(3.7564 - 95.599/18.497) bar = 38.7 mbar. Agrees with the text. The NIST source [30, C-006] could not be opened, so whether these coefficients apply to the solid (sublimation) branch below the triple point was not confirmed; B ln 10 = 220 K corresponds to ~1.8 kJ/mol, a plausible sublimation enthalpy (reasoning, not verification).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Scattering length as = 0.38 A

**Claim (verbatim).** "A = 4πa_s^2 = 1.815 × 10^-20 m^2 is the cross-section of electron scattering by the neon atom (as = 0.38 Å is the scattering length [29])" (Sec. V, p. 6)

**Internal evidence.** 4 pi (0.38e-10 m)^2 = 1.815e-20 m^2; the arithmetic is right. No uncertainty or alternative value is discussed.

**Literature.** The cited source [29, C-003] is a density-functional study of localized excess-electron states in rare-gas fluids that uses "a contact potential for the electron-atom interaction"; its abstract does not give the value used, so whether it supports 0.38 A could not be judged (see `04_references/ref_29.md`). Two sources opened at abstract level give the s-wave scattering length of neon directly: Fedus 2014, "0.227 a 0" from a fit to beam and swarm data [C-001]; O'Malley 1963, "approximately ... 0.24 ... a0" for Ne from Ramsauer-Kollath data [C-002]. 0.227-0.24 a0 = 0.120-0.127 A, about one third of 0.38 A. With 4 pi as^2, the cross section would be ~1.8-2.0e-21 m^2, about 9-10x smaller than used.

**Alternatives.** (1) At electron energies ~kB T (1-2 meV at 16-20 K), the neon momentum-transfer cross section is energy dependent, and an effective cross section larger than 4 pi as^2 might be appropriate; the paper does not argue this, and it does not use the momentum-transfer cross section. (2) The value in [29] may be an effective pseudopotential parameter for dense fluids rather than the free-atom scattering length. Either way, the sentence calls 0.38 A "the scattering length", which the opened sources contradict.

**Standard practice.** Input parameters that set the absolute scale of a headline number should come from a primary measurement with an uncertainty, and sensitivity to them should be shown (P-18, P-34).

**Strongest reading.** The arithmetic from 0.38 A is correct; the value itself is not the zero-energy scattering length of neon reported in the opened sources.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** a source and justification for the cross section used, ideally the measured momentum-transfer cross section of neon at 1-2 meV, with the effect on ns/gamma and mu shown.

### D-06: R vs mu^-1 almost linear; slope reliably determined

**Claim (verbatim).** "the observed relationship between R and µ^-1 is almost linear, allowing its slope to be reliably determined." (Sec. V, p. 6)

**Internal evidence.** Fig. 5 inset: points from 0 to ~0.11 Vs/m^2 are close to the fitted line; scatter grows to roughly ±1.5 MOhm at the high end, i.e. at the points that rest on sub-uV in-phase signals (D-01(iii)). No slope uncertainty, residuals or fit range are given. Sec. VI states that a temperature-dependent surface contribution "can not be excluded even at high temperatures up to 20 K", which would bias the slope.

**Literature.** Matthiessen decomposition following [14, C-009] (record only).

**Alternatives.** A T-dependent RS between 16 and 20 K (the paper's own caveat) or a drift in the cross-talk would change the slope without spoiling apparent linearity over this short range.

**Standard practice.** Fit uncertainties and residuals (P-25, P-26).

**Strongest reading.** The data are approximately linear in mu^-1; the slope is determined only up to an unstated uncertainty and under the assumption of a T-independent RS that the paper itself questions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 inset; Sec. VI p. 8
- **Would settle it:** the slope with its fit uncertainty, and its change when the fit range is restricted (e.g. 17-20 K).

### D-07: Plateau below 10 K indicates roughness scattering

**Claim (verbatim).** "At temperatures below about 10 K, the resistance is only weakly dependent on T, which indicates the scattering of electrons by the surface roughness" (Sec. V, p. 7)

**Internal evidence.** Fig. 5 shows a flat R ~ 1.05-1.2 MOhm from 1.4 to ~10 K. As shown in D-01(i), this level equals Eq. 5 evaluated at the largest measured Vx with the assumed V0; it is fixed by how much smaller the signal is than predicted.

**Literature.** Earlier work attributing T-independent mobility on solid substrates to roughness [7, 14, 22] (not opened).

**Alternatives.** Any T-independent reason for the signal to be ~5.7x below V0 (smaller covered area, a fraction of immobile charge, an overestimated C) produces the same plateau with no resistance behind it. Nothing in the paper excludes this.

**Standard practice.** A check that the plateau R scales correctly with frequency (P-21) would distinguish a resistance from a reduced capacitance.

**Strongest reading.** The extracted quantity is temperature independent below ~10 K, as expected for roughness scattering; that it measures a roughness-limited resistance is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. 4 inset; Eq. 5
- **Would settle it:** Argand plots at two or more frequencies showing R independent of frequency at low T.

### D-08: T-dependent roughness scattering at lower temperatures

**Claim (verbatim).** "at lower temperatures it is consistent with temperature-dependent scattering by surface roughness." (Abstract)

**Internal evidence.** Fig. 5: between ~11 and ~16 K the data rise above the dashed Eq. 7 line by up to ~20-30%; between ~4 and ~11 K they lie slightly below it. "Other samples ... showed a similar behavior" is asserted without data. Sec. VI notes Sokolov et al. find non-monotonic T dependences for some correlation lengths [23].

**Literature.** [23, C-005]: abstract confirms a Gaussian-correlation roughness model for hydrogen with lateral width ~1e-8 m and roughness-dominated mobility above 5 K. Applied to neon by analogy.

**Alternatives.** Departure of the data from a two-parameter model could come from the model (T-independent RS), from D-01 issues (V0, quadrature failure), or from T-dependent cross-talk residues. The deviation is a few tenths of a MOhm on a ~1 MOhm level, comparable to what a 1-2% error in V0/Vx would produce.

**Standard practice.** Residuals with uncertainty and replicate samples (P-25, P-15).

**Strongest reading.** For one sample, the Eq. 5 quantity between 10 and 16 K is larger than a model with T-independent RS predicts, which is compatible with, but does not single out, a temperature-dependent roughness contribution.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. VI pp. 7-8
- **Would settle it:** residuals with uncertainties for all three samples, and the same deviation seen in an independent transport measurement (e.g. magnetoconductance).

### D-09: Not inconsistent with Sokolov et al.

**Check.** The statement is weak and carefully worded. [23, C-005] modelled roughness scattering on hydrogen and found mobility dominated by roughness above 5 K; the specific mu ~ T^-1 for l ~ 1e-8 m is not in the abstract and was not checked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05, D-06, D-07
- Registry changes made in this phase: none
