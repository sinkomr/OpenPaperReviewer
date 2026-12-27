# Group D: Bias-dependent thermal response

Re-read before judging: pp. 9-10 (bias method), pp. 20-22 (Fig. 6), Fig. 4 for comparison; fit curves evaluated numerically.

### D-01: Biased τ = 71.7 s

**Check.** The sigmoid with the printed parameters reproduces Fig. 6 (21.8 °C at t = 0; ≈ 56 °C at 200 s). The fit and τ are as stated; no uncertainty is given (P-20).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Forward bias gives a faster thermal response

**Claim (verbatim).** "The decreased characteristic time indicated a faster transient thermal response in the presence of forward electrical bias." (p. 21)

**Internal evidence.** The comparison is one biased run-set (Fig. 6) against the unbiased Si-to-Al run-set (Fig. 4): τ = 71.7 s vs 77.0 s, a 7% difference with no stated uncertainty on either. The two curves differ in more than τ: the upper asymptote is 59.3 °C biased vs 70.3 °C unbiased, and at every time after the start the biased rear plate is cooler (fits: 42.5 vs 47.9 °C at 100 s; 56.0 vs 65.7 °C at 200 s). In absolute terms the rear side heats more slowly with bias; τ is shorter because the curve saturates lower. A lower plateau with the same nominal heater power points to different heat input, losses or contact conditions between the runs, which by itself can shift τ by several percent. The forward current is not stated, so the Joule power (I × V, with V falling from ~280 to ~150 mV) and any Peltier/thermionic heat at the junction cannot be estimated.

**Literature.** Pompidou et al. report that current through a Ti/n-Si contact raises its interfacial thermal conductance by 40% [C-002]; but interfacial conductances of metal/Si are 50-360 MW m⁻² K⁻¹ [C-002], i.e. resistances ≤ 2 × 10⁻⁸ m² K/W, against ≈ 3.5-4.6 × 10⁻⁶ m² K/W for 0.46 mm of Si [C-001]. A 40% change of the Mo/Si interface would change the specimen's resistance by < 0.2%, and the specimen's resistance is itself a small part of what τ measures (C-02).

**Alternatives.** Run-to-run variation of contacts after remounting (not quantified for τ); different heat input; Joule heating in the specimen and contacts; electrical heating of the plates. None is excluded by a measurement (P-8, P-34).

**Standard practice.** A bias effect is shown by alternating bias on/off without remounting, at several currents and both polarities, with Joule power stated and a symmetric (non-rectifying) control specimen under the same current (P-7, P-27, P-34).

**Strongest reading.** One biased run-set had a 7% shorter sigmoid τ and a lower plateau than the unbiased run-set in the same orientation; whether bias caused either is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 and Fig. 6 fit parameters; pp. 9-10 (current not stated); C-002; C-001
- **Would settle it:** bias on/off cycling within a single mounting, at several stated currents and both polarities, with the Joule power and a control specimen.

### D-03: Unbiased Al-to-Si D about 20% below forward-biased Si-to-Al

**Claim (verbatim).** "the apparent thermal diffusivity for the unbiased Al-to-Si direction (which was ~ 15% lower than that of the unbiased Si-to-Al direction in Figure 4) was about 20% lower than that measured for the forward-biased Si-to-Al condition." (p. 21; Abstract)

**Internal evidence.** 71.7/90.1 = 0.796, so "about 20%" holds arithmetically. The comparison changes two things at once, the direction and the bias; most of the 20% (0.855) is the unbiased directional difference already reported, and the part attributable to bias is 71.7/77.0 = 0.93, i.e. the 7% of D-02. As a diffusivity, the quantity inherits C-02.

**Strongest reading.** The fitted rise time of the unbiased Al-to-Si run-set is 1.26 times that of the biased Si-to-Al run-set; about 7 of the 20 percentage points involve the biased run at all.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Figs. 4, 6; Abstract
- **Would settle it:** report biased and unbiased results for the same direction (and biased results for both directions), with uncertainties.

### D-04: Voltage falls from ~280 to ~150 mV

**Check.** Fig. 6 (red triangles) shows ≈ 285 mV at t = 0 falling to ≈ 155 mV at 270 s, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Voltage decrease not attributable only to the junction

**Check.** The paper's hedged reading is appropriate: a forward-biased diode's voltage at constant current falls with temperature, and the series resistance of Si and contacts also changes. No stronger claim is made.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (F-02, F-03), D-03 (F-02)
- Registry changes made in this phase: none
