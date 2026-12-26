# Group D: Gap spectra and multichannel analysis

### D-01: Small-gap peaks suppressed on lowering the tip

**Check.** Fig. 3(a): coherence peaks at about ±1.1 mV for 0.1–0.5 nA fade by about 1 nA, before peaks near ±1.7 mV grow. The observation is direct; that DCB causes it is judged in D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** Visible in Fig. 3(a).

### D-02: Fitted r, Δ1, Δ2

**Claim (verbatim).** "The fit gives rSC ≃ 0.21, ∆1 ≃ 0.76 meV and ∆2 ≃ 1.44 meV." (Sec. VI, p. 5)

**Internal evidence.** Table I: r = 0.206, Δ1 = 0.756, Γ1 = 0.320, Δ2 = 1.435, Γ2 = 0.286 meV, Teff = 0.51 K. No uncertainties. Against Fig. 3(a), the model G(0) is about 0.19 at 50 nA where the data give 0.04, rises again at high setpoint where the data fall, and shows inner shoulders near ±1 mV that the data lack (read ±0.01). Data peaks sit at ±1.1 and ±1.7 mV.

**Literature.** Ref. [49] reports two-gap behaviour in bulk SrSn3 (abstract) [C-006].

**Alternatives.** DCB and a product ansatz shift apparent peak positions; a convolution (B-05) would change Δ and Γ. Γ1/Δ1 ≈ 0.42 is a very broad Dynes gap.

**Standard practice.** Uncertainties and sensitivity to the model are expected (P-2, P-7).

**Strongest reading.** Two energy scales, roughly 1 meV and 1.5 meV, appear in the gap data; the fit's values are model parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 3; C-006; B-05 calculation
- **Would settle it:** Refit by convolution with uncertainties; an independent gap measurement at large tip height and lower temperature.
- **Summary:** Values come without uncertainty from a model that misses the data in places.

### D-03: Consistent dissipation strengths

**Claim (verbatim).** "a common boundary-RG/thermodynamic-Bethe-ansatz analysis of the superconducting-gap and vortex-center spectra yields consistent dissipation strengths within the r < 1/2 Majorana-filter regime" (Abstract)

**Internal evidence.** Table I: 0.206 (gap), 0.193 and 0.181 (vortex), 0.222 (1 T); spread 0.041, about 20% of the mean. No uncertainties, so agreement cannot be tested. The fits are not equally constrained: Teff is free and takes 0.51, 0.93, 1.89 and 0.83 K, 1.3 to 4.7 times the 0.4 K bath; ω0 changes from 0.34 to 0.51 meV between two fits of the same vortex data; weights differ per fit (Fig. 7); the normal-state fit uses a different background treatment.

**Literature.** The same product ansatz underlies all four (B-05, [C-004]).

**Alternatives.** A shared model error would give consistent but biased r. r and Teff may trade off; no correlation analysis is shown.

**Standard practice.** One r and one calibrated temperature fitted globally, with intervals, would be the test (P-2, P-10, P-15).

**Strongest reading.** Within the chosen model and weights, the four fits return r between 0.18 and 0.22, all below 0.5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 7, Sec. IV (T = 400 mK)
- **Would settle it:** A joint fit of all data sets with one r and Teff fixed by calibration, with confidence intervals.
- **Summary:** Fitted r values are close, but uncertainties are absent and effective temperature varies 3.7-fold.

### D-04: The flow resolves two-gap superconductivity

**Claim (verbatim).** "The same flow selectively suppresses the strongly tip-coupled channel, resolving the two-gap superconductivity." (Abstract)

**Internal evidence.** Fig. 3(a) shows peaks near ±1.1 mV at low setpoint and ±1.7 mV at high setpoint. That is a real change with setpoint. The channel explanation needs λ1 rising and λ2 falling, which is imposed (D-05) and rests on the overcoupled assignment (B-04).

**Literature.** Two-gap superconductivity in bulk SrSn3 is reported from Hc2 and specific heat [C-006]; Ref. [48] reports surface superconductivity [C-005]. Neither gives a tunneling channel assignment.

**Alternatives.** DCB multiplying a single broadened gap also pushes the apparent peak outward; tip-induced band bending, a change in orbital matrix elements with distance, or a tip-induced change of the local state could move weight between scales. None is tested.

**Standard practice.** Two gaps in STS are usually shown in high-resolution spectra at weak coupling, lower temperature or several positions (P-5, P-8).

**Strongest reading.** The gap spectra evolve from a smaller to a larger apparent gap with setpoint, compatible with two components.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Sec. VI; C-005; C-006
- **Would settle it:** Show both gaps in one weak-coupling spectrum or with a second tip, and test a single-gap DCB model.
- **Summary:** The evolution is observed; assigning it to DCB channel selection of two gaps is not established.

### D-05: First channel overcoupled, second undercoupled

**Claim (verbatim).** "these trends correspond to an overcoupled first channel, Γt,1 > Γe,1 , and an undercoupled second channel, Γt,2 < Γe,2" (Sec. VI, p. 5)

**Internal evidence.** The paper says openly that the directions are imposed (Sec. VI) and the regimes assumed (App. E), so the sentence restates the constraint; it is rated Major because the abstract and Sec. VI go on to present the channel contrast as resolved by the flow. No fit with other directions is reported, and λ values are not shown. Undercoupling of channel 2 at all setpoints means its current rises with Γt while channel 1 saturates (B-04), so channel 2 would dominate at high setpoint.

**Literature.** Mapping as in Ref. [37], near-symmetric regime [C-003].

**Alternatives.** Other constraint choices may fit as well.

**Standard practice.** Unconstrained or alternative-constraint fits are expected (P-7).

**Strongest reading.** The model can be run with these directions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VI, App. E; C-003
- **Would settle it:** Fit without monotonicity constraints and compare residuals; report λ1,i and λ2,i.
- **Summary:** The stated coupling regimes are the constraints put into the fit.

### D-06: Near-surface and bulk channels

**Claim (verbatim).** "the small-gap component is associated with a near-surface channel that is more strongly accessed by the tip, whereas the larger-gap component originates from a more weakly accessed bulk superconducting channel" (Sec. VI, p. 5)

**Internal evidence.** Offered as 'a natural microscopic assignment'; no measurement bears on it. The film thickness is not stated.

**Literature.** Ref. [48] reports surface superconductivity in bulk crystals [C-005]; its abstract does not give surface and bulk gap values.

**Alternatives.** Multiband gaps, proximity to the Si interface, or one gap distorted by DCB.

**Standard practice.** Thickness, momentum or position dependence would be needed (P-5).

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; C-005
- **Would settle it:** Thickness-dependent gap spectroscopy.
- **Summary:** A labelled suggestion with no evidence.

### D-07: Shoulder is residual superconducting weight

**Claim (verbatim).** "This consistency supports interpreting the emerging shoulder as residual superconducting spectral weight." (Sec. VII, p. 5)

**Internal evidence.** Adding a Dynes term with Δ = 0.91, Γ = 0.53 meV lets the fit make a shoulder at high setpoint (Fig. 4(b)). 'Lying within the range' 0.76–1.44 meV is a weak test. Teff rises to 1.89 K in this fit. Data shoulders at 50 nA are near +2.3 mV, asymmetric, and not reproduced.

**Literature.** Not needed.

**Alternatives.** Higher CdGM states, or a partial gap because the vortex moved (A-01).

**Standard practice.** A comparison with a CdGM-only multi-peak model is expected (P-7).

**Strongest reading.** A two-component ansatz can produce a shoulder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Table I
- **Would settle it:** Spectra against radius at high setpoint.
- **Summary:** The ansatz can make a shoulder; its origin is not identified.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
