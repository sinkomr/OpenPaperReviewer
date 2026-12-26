# Group D: Gate dependence and dephasing

Re-read for this group: Sec. III pp. 7-8, Eqs. (5) and (8), Fig. 5 (rendered page 14). References [24] and [26] were read in full before the verdicts (04_references/ref_24.md, ref_26.md); [23] likewise (ref_23.md).

Values read from Fig. 5(d): sigma_xx about 0.049 mS at Vg = 0 and about 0.097 mS at Vg = 4 V; e^2/h = 0.03874 mS, so g = sigma h/e^2 = 1.26 to 2.50.

### D-01: WL tuned by a top gate

**Claim (verbatim).** "The WL feature can further be tuned by a top gate." (Abstract; Fig. 5a)

**Internal evidence.** Fig. 5(a) shows Delta sigma^a at 4 T rising monotonically from about 0.68 (0 V) to about 1.35 e^2/(pi h) (4 V), with six distinct, well-separated curves. The device is "a separate device" from the Hall bar of Figs. 2-4.

**Literature.** Not needed for the observation.

**Alternatives.** Gate leakage, or drift and hysteresis between gate steps, could change the channel; neither is shown (P-21, P-22). The change is monotonic in Vg and accompanies the conductance change of Fig. 5(d), which argues against leakage artefacts. Carrier density vs Vg is not given (P-20).

**Standard practice.** Gate leakage and n(Vg) would be expected; their absence is a note here.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)

### D-02: Lphi from 48.05 to 67.54 nm with gate

**Check.** Fig. 5(b) values agree with the text. Here B_phi = 0.071 T (0 V) to 0.036 T (4 V), closer to the fit window (from 0.12 T) than at 1.7 K in the Hall bar, though still below it. The same fit-model caveats as in B-05 apply to the absolute values. The increase itself follows from the visibly growing curves. The Lphi at Vg = 0 (48 nm) differs from the Hall bar's 112 nm at the same temperature; the gated device is also about 2.6 times more resistive (0.049 vs about 0.13 mS). The paper does not discuss the difference (P-31).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: tau_phi nearly gate-independent, average 12.6 ps

**Claim (verbatim).** "The extracted phase-coherence time τφ shows a weak gate dependence between 0 and 4 V, with an average value of 12.6 ps (Fig. 5(c))." (Sec. III p. 7)

**Internal evidence.** tau_phi = Lphi^2/D needs D, which comes from Supplementary Note 3 (not supplied). The relative constancy can be checked. (Lphi(4 V)/Lphi(0 V))^2 = (67.54/48.05)^2 = 1.976, and sigma(4 V)/sigma(0 V) = 1.98. So tau_phi is constant if D is proportional to sigma, as expected for a 2D gas with constant density of states. The implied D is 1.83 cm^2/s at 0 V. A 2D Einstein-relation estimate with m* = 0.3 m_e gives 2.4 cm^2/s, the same order. The absolute 12.6 ps cannot be checked.

**Literature.** n/a.

**Alternatives.** If D were obtained differently (e.g. 3D density of states, or n from a gate capacitance), the absolute values would shift.

**Standard practice.** State D and its source in the main text (P-4, P-13).

**Strongest reading.** tau_phi is constant to within about 3% across the gate range, provided D is proportional to the conductance. Its absolute value rests on the missing Note 3.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b-d); Eq. (5)
- **Would settle it:** The D values and their derivation (Supplementary Note 3).

### D-04: Increase of Lphi is due to increased D

**Check.** With tau_phi constant (D-03), Lphi = sqrt(D tau_phi) grows only through D. This follows from Eq. (5), and the numbers agree: Lphi ratio 1.406 against sqrt(1.98) = 1.407.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Constant tau_phi implies electron-electron dephasing

**Claim (verbatim).** "implying that electron-electron scattering is the main phase-relaxation mechanism." (Sec. III p. 8)

**Internal evidence.** The inference runs the wrong way. For e-e dephasing with small energy transfer (AAK), the dephasing rate depends on conductance. As ref. [26] states it, hbar/tau_phi = kB T ln(sigma/sigma_q)/(sigma/sigma_q) [C-003], so tau_phi = hbar g/(kB T ln g). With the paper's own g = 1.26-2.50 at 1.7 K, this gives tau_phi of about 24 ps at 0 V and about 12 ps at 4 V. The calculation, with hbar = 1.055e-34 J s and kB T = 2.35e-23 J: 1.055e-34 x 1.265/(2.35e-23 x 0.235) = 2.42e-11 s; 1.055e-34 x 2.504/(2.35e-23 x 0.918) = 1.22e-11 s. AAK thus predicts that tau_phi changes by a factor of about 2 over the measured range. A tau_phi that is constant to 3% while sigma doubles (D-03) is evidence for a dephasing rate that does not depend on conductance, which is not the AAK e-e signature.

**Literature.** [C-003] (formula above, opened in full). In ref. [24], the cited analogue, the e-e assignment rests on the T-dependence exponent and on L_phi vs sigma, not on a constant tau_phi [C-004].

**Alternatives.** A conductance-independent dephasing rate points to e-ph scattering, magnetic (spin-flip) impurities, or saturation by an extrinsic source, as well as e-e dephasing outside the AAK regime. With g of about 1-2.5, the condition sigma >> e^2/h of AAK theory is not met, so the AAK formula may simply not apply.

**Standard practice.** Compare the measured tau_phi(sigma) with the AAK functional form (P-37).

**Strongest reading.** tau_phi is independent of conductance across the gate range. This does not single out e-e dephasing and contradicts the AAK conductance dependence.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c,d), Eq. (8); C-003
- **Would settle it:** tau_phi(T) at several fixed Vg (giving the exponent at each conductance), compared with the AAK prediction tau_phi proportional to g/(T ln g).

### D-06: Similar trends in MoS2 and tellurium

**Claim (verbatim).** "Similar gate-dependent trends have been reported in other 2D semiconductors such as MoS2 23 and n-type tellurium24, where gate-dependent coherence was interpreted as electron-electron-interaction-induced dephasing." (Sec. III p. 8)

**Internal evidence.** Citation claim.

**Literature.** Tellurium [C-004]: Lphi increases with back-gate voltage, "implying that electron-electron scattering is the main phase-relaxation mechanism", supported by L_phi vs sigma and gamma close to 0.5. This supports the claim. Bilayer MoS2 [C-006]: Lphi increases with density and is attributed to the increase in D, but tau_phi also increases ("from about 0.8 to about 2 ps"). The e-e assignment rests on the temperature exponent ("Such values of alpha imply dephasing due to electron-electron scattering"), not on the gate dependence. So the trend in Lphi is similar, but in MoS2 the gate-dependent coherence itself was not what was interpreted as e-e dephasing.

**Alternatives.** n/a.

**Standard practice.** n/a.

**Strongest reading.** Gate-enhanced Lphi has been reported in both systems; e-e dephasing was inferred in both, from gate and temperature data in Te and from temperature data in MoS2.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-006
- **Would settle it:** Rewording to state that in MoS2 the e-e assignment rests on the temperature dependence.

### D-07: Linear Lphi-sigma relation fitted by AAK shows e-e dephasing

**Claim (verbatim).** "The linear dependence between Lφ and σxx fitted by the AAK theory indicates that the electron-electron interaction is the dominant phase-relaxation mechanism in La-doped SSO films under different gate voltages at 1.7 K24." (Sec. III p. 8)

**Internal evidence.** Eq. (8) gives Lphi proportional to sigma divided by sqrt(ln(sigma h/e^2)). Over the measured range, ln g goes from 0.235 to 0.918, and the predicted ratio is Lphi(4 V)/Lphi(0 V) = 1.98 x sqrt(0.235/0.918) = 1.98 x 0.506 = 1.00. Eq. (8) thus predicts an essentially flat Lphi (it has a minimum at ln g = 1/2, i.e. g = 1.65, inside the range). The measured ratio is 1.41, which equals sqrt(sigma ratio) = 1.407 (D-04): Lphi is proportional to sigma^(1/2), not to sigma. The line in Fig. 5(d) runs from about (0.049 mS, 49 nm) to (0.097 mS, 68 nm), i.e. slope about 400 nm/mS and intercept about 29 nm. A straight line with a large positive intercept is not the AAK form, which has no intercept. Magnitudes: with m* = 0.2-0.4 m_e, Eq. (8) as printed gives 190-270 nm at both ends. Ref. [26]'s own Eq. (3), cited as the source, has a prefactor 4 times smaller [C-003] and gives about 47-67 nm, again essentially flat across the range. Either way the observed slope is not the AAK prediction.

**Literature.** Ref. [26] applies the formula in the regime "conductivity significantly exceeds sigma_q" [C-003]. Here g is 1.3-2.5, where ln g is small and the formula is outside its stated regime. Ref. [24] uses the same Eq. (2) and argument [C-004], in tellurium with much larger Lphi (about 600 nm).

**Alternatives.** A linear fit with free slope and intercept over a factor-2 range cannot distinguish sigma^(1/2), sigma^1 or many other forms.

**Standard practice.** Fit the actual AAK functional form with m* fixed from independent data, and show that it describes both trend and magnitude (P-37).

**Strongest reading.** Lphi increases with sheet conductance at 1.7 K, as sigma^(1/2). The AAK expression the paper cites predicts no such increase over this range.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (8), Fig. 5(d), Fig. 5(b); C-003
- **Would settle it:** A fit of Eq. (8) itself (no free intercept, m* fixed) to Lphi(sigma), with the residuals shown, or a statement of which AAK form and which free parameters were used for the line in Fig. 5(d).

### D-08: Headline: e-e interaction dominant at 1.7 K, from the gate dependence

**Claim (verbatim).** "By systematically analyzing the gate dependence of the phase-coherence length, the electron-electron interaction is the dominant phase-relaxation mechanism at 1.7 K." (Abstract)

**Internal evidence.** The gate-dependence arguments (D-05, D-07) do not establish e-e dephasing, and both are inconsistent with the AAK conductance dependence. Independent support comes only from the temperature exponent (B-06, p of about 1.2-1.36), which is compatible with e-e dephasing in 2D-3D and with mixtures (B-07).

**Literature.** In La:SSO, ref. [13] assigned dephasing to 3D EEI from p = 1.36 [C-001].

**Alternatives.** Conductance-independent dephasing (D-05); mixed e-e/e-ph (B-07).

**Standard practice.** Gate-resolved temperature exponents (P-7, P-37).

**Strongest reading.** e-e dephasing is a plausible dominant mechanism given the temperature exponent and prior work in the same material [C-001]. The gate analysis the sentence names does not establish it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Fig. 5(c,d); C-001; C-003
- **Would settle it:** Lphi(T) at several fixed gate voltages, giving p(Vg) and tau_phi(sigma, T) for comparison with AAK.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (tau_phi used in E-04), D-08 (F-04)
- Registry changes made in this phase: none
