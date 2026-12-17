# Group B: Experimental inputs from [15]

### B-01: Plunger-gate lever arm

**Claim (verbatim).** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V." (p. 3)

**Internal evidence.** Asserted, with no uncertainty. It converts the reflectometry signal to a gate-referred shift, dV = d mu / alpha_P. The printed formula has "e alpha_P" in the denominator while alpha_P is in eV/V, which would double-count the charge (a unit slip; the intended ratio is mu in eV over alpha_P in eV/V). With 200 uV and 0.053 eV/V the chemical-potential shift is 10.6 ueV, which agrees with [15]'s "a few to about 10 ueV".

**Literature.** [15]'s supplement describes the lever-arm measurement: a fit of the Coulomb blockade peak shape at T_MC = 500 mK assuming T_e = T_MC (with Fig. S1 showing T_e a few mK above T_MC at 500 mK) [C-001]. I did not find the number 0.053 eV/V, or an uncertainty, in the text of [15] or its supplement.

**Alternatives.** The lever arm of the sensor plunger is a measured calibration; a systematic from the T_e assumption would scale all shifts.

**Standard practice.** Calibration constants carry an uncertainty and the way it enters the result (P-3, P-5). Not given.

**Strongest reading.** The method of calibration is established in [15]; the value and its uncertainty are not independently checkable from the sources I read, and no uncertainty is carried into the matching.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 3; C-001
- **Would settle it:** the value and uncertainty of alpha_P as measured in [15], and how it enters the simulated-shift comparison.
- **Summary:** Calibration method is in [15] but the value is not found there and no uncertainty is given, on an input the sensor constraint depends on.

### B-02: Measured gate-referred shift of 200 uV

**Claim (verbatim).** "an order of magnitude higher than the experimentally measured value of 200 µV[15]" (App. A, p. 7)

**Internal evidence.** The only place in the paper where the shift used for matching is stated; the main text (p. 3) says only that the simulation is "matched to an experimentally determined Δμ". No uncertainty is given, and the uncertainty assumed for real data in the matching is not stated (the synthetic tests assume 50 uV and 20 uV). Fig. 8 shows the five lever arms alone already leave only vertical (z) configurations at 3, 4 and 6 eÅ (row "P, T2, T1, S and SS2"); adding the sensor shift removes the 6 eÅ solution (row "Sensor, P, T2, T1, S and SS2"), and Fig. 2(b) against 2(c) shows it also shrinks the allowed region from the oxide and top of the spacer to z = 6 to 10 nm. So the final dipole magnitude and the localized region depend on this input.

**Literature.** [15]: "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV"; the supplement also says the measured TLF dipole varies with measurement settings through aliasing and thermal broadening of the sensor peak, and across datasets [C-001].

**Alternatives.** [15] says the measured amplitude varies with measurement settings (aliasing, thermal broadening); a different amplitude could change whether the 6 eÅ solution passes.

**Standard practice.** A headline input is quoted with an uncertainty (P-3, P-4).

**Strongest reading.** The value is approximately 200 uV according to [15]; its uncertainty is not stated in either paper, and how it was treated in the six-observable acceptance rule is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 7; Fig. 8; C-001
- **Would settle it:** the shift with its uncertainty and the interval used in the acceptance rule.
- **Summary:** [15] gives "approximately 200 uV"; no uncertainty or matching interval is stated, and the dipole result depends on this input.

### B-03: Detuning lever arms and 95% bounds

**Check.** The five values and bounds printed on p. 3 agree with Table I of [15]'s supplement (P: -5.6 [-6.0, -5.0]; T2: 1.33 [1.15, 1.60]; T1: 0.24 [-0.36, 1.09]; S: -0.03 [-0.46, 0.72]; SS2: 0.005 [-0.047, 0.053] ueV/mV) once the asymmetric +/- notation is converted [C-001]. Three of the five (T1, S, SS2) have intervals that include zero, and T2's is 0.45 ueV/mV wide. The caveats on how they were obtained are judged in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values and 95% bounds reproduce Table I of [15] exactly.

### B-04: How the lever arms were obtained

**Claim (verbatim).** "ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset provided the detuning lever arm" (p. 3)

**Internal evidence.** A two-sentence description. The detailed balance relation uses an "effective local temperature" T_eff and "ΔE = sqrt(t^2 + ϵ^2), where ϵ is detuning and t is tunnel coupling, for small values of detuning". T_eff and t are not given. Absolute lever arms scale with T_eff.

**Literature.** [15] did not do a plain linear fit of epsilon against voltage. It fitted ln(Gamma10/Gamma01) = -dE/kT globally across datasets with a TLF temperature that depends on mixing-chamber temperature and sensor heating (heating lever arms that vary "significantly across experiments"), a tunnel coupling t_c = 1.30 [0.00, 2.90] ueV, and bias offsets of up to a few ueV for datasets taken months apart or at tunings differing by "few to tens of mV" [C-001]. Its main text fixed the lever arms in the full rate-model fit at (P, S, SS, T1, T2) = (-5.4, 1.2, 0, -0.8, 1.5) ueV/mV, "consistent with" the separate detailed-balance fits; the S and T1 values lie outside the intervals the paper uses (S: -0.46 to 0.72; T1: -0.36 to 1.09) [C-001, checked in Phase 7]. It states that the full rate model has "relatively poor goodness of fit" and that other heating sources may raise the TLF temperature. Its conclusion says that more accurate TLF temperature measurement "may enable ... the possibility of triangulating TLF locations". The 95% bounds are from chi-squared with df = 12 (a joint criterion, so the individual bounds are conservative).

**Alternatives.** An error in the temperature model scales all five lever arms together and would shift the dipole magnitude and position that match; a tuning difference between the datasets and the simulated tuning (one tuning) would shift lever arms.

**Standard practice.** Lever arms with the assumptions behind them and the sensitivity to them carried into the use (P-5, P-8, P-26). Not done; deferred to [15].

**Strongest reading.** The lever arms are model-dependent fit parameters of [15] with their fit intervals, which the paper reproduces; the systematic from the temperature model and tuning offsets is not in the intervals and is not carried into the localization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** the lever arms re-fitted with T_eff and tuning offsets as free parameters, and the localization repeated with the widened intervals.
- **Summary:** The description simplifies [15]'s model-dependent fit; its systematics (temperature model, tuning offsets) are not in the intervals used.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 to B-04
- Registry changes made in this phase: none
