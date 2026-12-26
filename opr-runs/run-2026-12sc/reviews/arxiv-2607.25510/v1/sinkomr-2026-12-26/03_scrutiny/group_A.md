# Group A: Platform, controls and normal state

### A-01: Instability, contact and vortex motion excluded

**Claim (verbatim).** "Reference spectra, the exponential tip-height dependence of the junction conductance, and pre/post vortex maps exclude tip instability, contact formation, and vortex motion" (Sec. IV, p. 3)

**Internal evidence.** App. A describes Pb reference spectra, an exponential conductance–height law, topographs and vortex maps before and after. None is shown: no I(z) curve, map, reference spectrum or topograph, and Vset is not given, so the junction resistance at 50 nA cannot be computed.

**Literature.** No outside source is needed.

**Alternatives.** A vortex pulled or pushed by the close tip and returning afterwards would pass a before/after comparison. A vortex that leaves the tip position at high current would give a gap-like spectrum. At 20–50 nA the vortex spectra (Fig. 2(a)) become narrow dips with raised shoulders, unlike the broad dips at 8–10 nA; nothing excludes this.

**Standard practice.** A height series normally shows G·R_N or I(z), forward and reverse order, and position under load (P-13). Reversibility is not reported.

**Strongest reading.** The paper states that these controls were made; it does not show them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. A, pp. 7–8; Fig. 2(a)
- **Would settle it:** Show I(z), up-and-down setpoint series, and maps or line cuts taken at 20–50 nA.
- **Summary:** Controls are described but not shown, and reversible tip-induced vortex motion at high current is not tested.

### A-02: Superconductivity suppressed at 1 T

**Claim (verbatim).** "At B = 1 T, superconductivity is suppressed and the wide-bias spectra remain metallic and smooth over the full setpoint range" (Sec. IV, Fig. 1(b))

**Internal evidence.** Fig. 1(b) shows smooth, gapless spectra with a few-percent variation over ±5 mV. No gap-closing field sweep, Hc2 or position of the measurement is given.

**Literature.** Ref. [48], which the paper cites, reports in its abstract a surface superconducting state in bulk SrSn3 with Hc3/Hc2 ≈ 18 [C-005].

**Alternatives.** Residual surface or fluctuating superconductivity at 1 T would give a weak zero-bias depression like the one attributed to DCB.

**Standard practice.** A normal-state reference needs the critical field or a field series (P-4).

**Strongest reading.** No large superconducting gap is visible at 1 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-005
- **Would settle it:** Spectra at several fields above 1 T showing the anomaly unchanged.
- **Summary:** Spectra are smooth and gapless, but complete suppression of superconductivity is not shown.

### A-03: Valley deepens as the tip is lowered

**Claim (verbatim).** "a reproducible zero-bias valley becomes progressively deeper as the tip is lowered" (Sec. IV, Fig. 1(b))

**Internal evidence.** Read from Fig. 1(b) at 600 dpi (±0.003). At V = −1.4 mV, G/G(0) rises from about 1.005 (1 nA) to 1.04 (8 nA). At V = +1 mV the traces lie within about 1.015–1.03 with no ordering by setpoint. So the deepening is on the negative side only, and is partly a change of background tilt (at −4 mV, 0.98 to 1.04). One series is shown, so reproducibility is not demonstrated. The range is 1–8 nA against 0.1–50 nA for the other data.

**Literature.** Not needed.

**Alternatives.** A setpoint-dependent background (tip density of states, the constant-current setpoint condition, barrier asymmetry) changes the tilt without any DCB change. A DCB factor G_env is nearly even in V.

**Standard practice.** Symmetrized or background-divided spectra and a repeat series would be expected (P-7, P-11).

**Strongest reading.** A weak zero-bias minimum of a few percent is present at all setpoints; its depth grows on the negative-bias side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 6
- **Would settle it:** Repeat series over 0.1–50 nA with background removed and both bias sides shown.
- **Summary:** The deepening is one-sided, mixed with background tilt, and reproducibility is not shown.

### A-04: Normal-state spectra establish an Ohmic environment

**Claim (verbatim).** "normal-state spectra establish an Ohmic dissipative environment" (Abstract)

**Internal evidence.** The evidence is the anomaly of Fig. 1(b) (depth 1–5%) and the fit of Fig. 6. In Fig. 6 the model curves stay nearly parallel and ordered; at −4 mV the data span about 0.98–1.04 and the curves about 0.97–0.99, with a different shape. The fit's background line is taken from the lowest-setpoint spectrum, which itself contains the anomaly (the central region is excluded).

**Literature.** DCB from a resistive environment gives dI/dV ∝ V^(2r) at low bias in P(E) theory [C-004]. A single weak minimum does not by itself fix that law.

**Alternatives.** Residual superconductivity at 1 T (A-02); disorder-induced (Altshuler–Aronov) suppression of the film density of states; tip or substrate states. None is tested; no power law over a range of bias or temperature, and no temperature series, is shown.

**Standard practice.** DCB is usually identified by a power law over a decade in bias or temperature, on a reference where the sample density of states is flat (P-5, P-15). Both are absent.

**Strongest reading.** The data are compatible with weak DCB with r near 0.2 under the fit model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 6; C-004; C-005
- **Would settle it:** Temperature and field series of the normal-state anomaly showing V^(2r) or T^(2r) scaling with one r.
- **Summary:** A few-percent, one-sided anomaly fitted imperfectly is compatible with Ohmic DCB but does not establish it.

### A-05: High-field fitted r

**Claim (verbatim).** "with a fitted dissipation strength rHF ≈ 0.22" (Sec. IV, App. F)

**Internal evidence.** Table I gives 0.22222 with Teff = 0.834 K at a 0.4 K bath. No uncertainty or goodness of fit is given. Fig. 6 shows the model missing the setpoint dependence of the data. With a dip of a few percent, r, TB and Teff are likely to be strongly correlated (not quantified in the paper).

**Literature.** Not needed.

**Alternatives.** A different background (B-05 product form, linear DOS) would change r by an unknown amount.

**Standard practice.** Uncertainty and correlation of fit parameters are expected (P-2, P-7).

**Strongest reading.** The chosen model returns r ≈ 0.22 for these spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 6
- **Would settle it:** Confidence intervals and a χ² profile in r with Teff fixed at the calibrated value.
- **Summary:** The number is model output without uncertainty from a fit that does not follow the data's setpoint dependence.

## Group A summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
