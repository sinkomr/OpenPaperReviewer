# Group B: Experimental inputs taken from the earlier work

Source opened for this group: C-001 (Ye et al., Phys. Rev. B 110, 235305 (2024), ref. [15]; read as arXiv:2401.14541v2, main text and supplement). The published PRB version was not opened.

### B-01: plunger-gate lever arm

**Claim (verbatim).** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V." (p. 3)

**Internal evidence.** The value is used only to convert between the sensor chemical-potential shift and the gate-referred voltage shift (equation on p. 3). No uncertainty and no citation sit on the sentence. A voltage shift of 200 µV (App. A) times 0.053 eV/V is 10.6 µeV, which is the same order as the "few to about 10 µeV" step heights reported in [15].

**Literature.** C-001 states the method (a fit of the Coulomb-blockade peak shape at 500 mK assuming pure thermal broadening, Eq. S1, Fig. S1) and warns that the tunnel coupling was not tuned to minimise lifetime broadening. A numerical value for alpha does not appear in the text of [15] that was read; it may be in a figure or in the published version.

**Alternatives.** If lifetime broadening is present the thermal-broadening fit gives a lever arm that is too low; this would change the conversion between energy and voltage by an amount not stated.

**Standard practice.** A calibration constant carries an uncertainty and a source (P-3, P-5). Neither is given here.

**Strongest reading.** The value is plausible and of the right order, but it cannot be checked against the source that was read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3; C-001
- **Would settle it:** the value and uncertainty of alpha_P in the source, or the fitted peak
- **Summary:** The number is not found in the text of [15] that was read; it is plausible and affects only a unit conversion.

### B-02: the five detuning lever arms

**Check.** The five values and their asymmetric bounds were compared with Table I of C-001: lambda_P -5.6 [-6.0, -5.0], lambda_S -0.03 [-0.46, 0.72], lambda_SS 0.005 [-0.047, 0.053], lambda_T1 0.24 [-0.36, 1.09], lambda_T2 1.33 [1.15, 1.60] µeV/mV, "95% confidence intervals". Converting to plus and minus offsets gives exactly the values printed in the paper (P +0.6/-0.4; T2 +0.27/-0.18; T1 +0.85/-0.60; S +0.75/-0.43; SS2 +0.048/-0.052). Three of the five intervals include zero (T1, S, SS2); only P and T2 are clearly non-zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: p. 3
- **Summary:** All five values and bounds match Table I of the cited work (arXiv version).

### B-03: how the lever arms were obtained

**Claim (verbatim).** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset provided the detuning lever arm" (p. 3)

**Internal evidence.** The paper gives the detailed-balance relation, the form DeltaE = sqrt(t^2 + eps^2) "for small values of detuning", and the lever-arm definition. It names T_eff the "effective local temperature" without saying how it is obtained. No fit is shown.

**Literature.** C-001 describes something richer. The lever arms are components of a vector in a model fit with 12 parameters and 167 points to ln(Gamma_10/Gamma_01) against gate voltages and mixing-chamber temperature, in which the TLF temperature depends on a sensor-heating term (kappa) and an assumed thermal-conductivity exponent (beta = 3 fixed). The 95 % bounds come from the chi-squared rise at df = 12 for each parameter. Datasets taken months apart needed global bias offsets of "few to tens of mV". C-001 also states that "local heating ... complicates" measuring gate sensitivities, that other heating sources "may contribute to an effective TLF temperature", and that "further improvements would be necessary to have a high confidence in model validity". Within C-001, the fit of the full transition rates in the main text fixes the lever arms at (lambda_P, S, SS, T1, T2) = (-5.4, 1.2, 0, -0.8, 1.5) µeV/mV "to better control the optimization" and calls them "consistent with" the detailed-balance fits; the fixed values for S (1.2) and T1 (-0.8) lie outside the Table I intervals ([-0.46, 0.72] and [-0.36, 1.09]).

**Alternatives.** The lever-arm values for gates other than P and T2 carry a model-dependent spread beyond the stated intervals. The sign of every lever arm is only defined up to a global sign (swapping the labels of the two TLF states), which the paper does not discuss.

**Standard practice.** An extracted calibration should carry its model dependence and, where several gates are fitted together, their correlations (P-9, P-27). The paper transfers marginal intervals as if independent.

**Strongest reading.** The lever arms for P and T2 are well defined in [15]; the other three are small and consistent with zero, with a model-dependent spread that is not part of their stated intervals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 3
- **Would settle it:** the joint (correlated) confidence region of the five lever arms from [15], and the localization repeated with the fixed lever-arm values used in the full-rate fit of [15]
- **Summary:** The description simplifies a model-dependent fit; the full-rate fit in [15] fixes S and T1 outside their stated intervals.

### B-04: the measured sensor shift of 200 µV

**Claim (verbatim).** "the experimentally measured value of 200 µV[15]" (App. A, p. 7)

**Internal evidence.** This is the only place the paper gives the experimental gate-referred shift. The main text says the simulated shift is matched "to an experimentally determined ∆µ" but gives neither value nor interval for it, and Fig. 3 uses 20 and 50 µV only as assumed noise levels. How the 200 µV enters the acceptance rule (centre, interval, units) is not stated.

**Literature.** C-001 gives "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV", and shows (Fig. S14 to S16) that the measured dipole varies with gate voltage and temperature, which it ascribes to aliasing when the switching rate approaches the 60 Hz sampling rate and to thermal broadening of the sensor peak. So "approximately 200 µV" depends on the tuning at which it was measured.

**Alternatives.** The shift could be mis-estimated if aliasing or sensor-peak broadening occurred at the tuning used; the paper does not say which tuning the value belongs to.

**Standard practice.** A constraint used in an inversion needs a value and an uncertainty (P-3, P-28).

**Strongest reading.** The value of about 200 µV agrees with the source; its uncertainty and its role in the inversion are not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 3, p. 7
- **Would settle it:** the value, interval and tuning of the sensor-shift input to the inversion
- **Summary:** About 200 µV is what the source reports; the interval used in the inversion is not stated.

### B-05: "multiple high-confidence measurements"

**Claim (verbatim).** "Improvements in simulation methods, together with multiple high-confidence measurements of the same TLF, enabled the spatial triangulation scheme implemented here." (p. 2)

**Internal evidence.** Six datasets are used (sensor shift plus five lever arms). Of the five lever arms, three have intervals that include zero (B-02); the intervals on P (about 0.4 to 0.6) and T2 (about 0.2 to 0.3) are the only tight ones.

**Literature.** C-001 presents the TLF model as giving "qualitative agreement" and "plausible evidence", and states that confidence in the model would need further improvements. B-03 notes that the full-rate fit in [15] fixes S and T1 at values outside the stated intervals.

**Alternatives.** None needed for a scope statement.

**Standard practice.** "High confidence" should be matched to stated intervals and to the model dependence (P-13, P-27).

**Strongest reading.** One TLF was measured with six numbers, of which the sensor shift and the P and T2 lever arms are well determined; three lever arms are consistent with zero. "High-confidence" overstates the situation for the three.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** a statement of which of the six datasets carry the localization and which only exclude regions
- **Summary:** Three of the five lever arms are consistent with zero and model-dependent; "high-confidence" fits only some of the inputs.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04 (C-01, C-03, C-08, E-01)
- Registry changes made in this phase: none
