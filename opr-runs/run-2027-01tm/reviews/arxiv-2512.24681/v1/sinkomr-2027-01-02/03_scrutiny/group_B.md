# Group B: Berry curvature dipole modulation in TDBG

### B-01: Mixed-frequency signals observed

**Check.** Signals at ω_m, ω_m±ω_c and ω_m+2ω_c are visible in maps and line cuts in two devices, with systematic drive, frequency and current dependences. This establishes that voltages appear when the piezo is driven, not their origin.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The signals are shown in two devices.

### B-02: Sideband antisymmetry in D

**Check.** In Fig. 3a the ω_m+2ω_c signal near the CNP is negative for D>0 and positive for D<0, and Layek et al. report a BCD that flips with D in AB-AB TDBG at 1.4° [C-013]. The statement is only of consistency: other second-order mechanisms can also be odd in D, and at ν = ±4 the sign does not reverse in the same way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sideband reverses with D near neutrality, as the cited BCD does.

### B-03: ω_m map read as BCD sign change

**Claim (verbatim).** "Both signals exhibit antisymmetric behavior under D-field reversal, consistent with the sign-change of the BCD in ABAB TDBG." (Fig. 3 caption, p.9)

**Internal evidence.** Fig. 3b (ω_m, 98 nA) looks the same as Ext. Fig. 2b (ω_m, zero current) in sign, position and colour scale. Fig. 3h shows the current-dependent part is about +2 µV at 40 nA against a -15 µV zero-current value. The paper's own decomposition assigns the zero-current part to the pseudo-field, not to BCD modulation.

**Literature.** BCD sign reversal with D is reported [C-013], but it does not bear on a signal that persists without current.

**Alternatives.** For the zero-current part: the paper's own pseudo-field mechanism, which would also reverse with D, or an electrical coupling from the drive (B-10). At ν = ±4 both maps keep one sign across D = 0.

**Standard practice.** The BCD part would be shown as the difference map, V(I) - V(0) (P-8).

**Strongest reading.** The antisymmetry is visible near neutrality in both maps, as the main text says (the caption omits the restriction). It bears on the BCD for the sideband; for ω_m, which is mostly current-free, it cannot single out the BCD.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 3h, Ext. Fig. 2b
- **Would settle it:** A map of ΔV^(ω_m) = V(98 nA) - V(0) with its D symmetry.
- **Summary:** Odd in D near neutrality only; the ω_m map is mostly current-free, so it is not a BCD signature.

### B-04: Linear in strain drive

**Check.** Fig. 3c,d are linear in the piezo voltage over 0-10 V. The text cites panels 3c and 3e where 3c and 3d are meant. Fig. 3d has an intercept of about +1 µV at zero drive, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear dependence on drive voltage is shown; a zero-drive offset is not explained.

### B-05: Linear in ω_m

**Check.** Both rise linearly from 170 to 400 Hz and extrapolate close to zero (intercepts within about 0.3 and 1.5 µV, read from the plot). The current used is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The linear frequency dependence is clearly shown.

### B-06: ω_m scaling as evidence for BCD modulation

**Claim (verbatim).** "These results are in agreement with equation (2) and (3), and offer compelling experimental evidence for the dynamic modulation of the BCD under strain." (p.10)

**Internal evidence.** In eq. (1) the second-order current uses the instantaneous Λ. If Λ follows strain, δΛ_m = (∂Λ/∂u)(∂u/∂V)V_m, with no ω_m. Eq. (3) has an extra factor ω_m δt with δt undefined ('a small time interval'), so the ω_m proportionality is put in rather than derived. SI section III (published version, eqs. 22-29) shows where the factor comes from: it writes the drive V = V_m sin ω_m t, then sets ΔV = (dV/dt) t, giving u_m(t) = (du/dV) V_m ω_m cos(ω_m t) t and an 'amplitude' δΛ_m that grows with time t. The strain is (du/dV)V(t), with no factor ω_m. A lag correction of relative order ω_m τ, about 10^3 s^-1 × 10^-12 s = 10^-9, cannot give a signal proportional to ω_m either.

**Literature.** A rate-of-change term ∂A/∂t is the pseudo-electric field, which the paper treats separately and which is odd between valleys; it is not a BCD modulation.

**Alternatives.** Capacitive or inductive coupling from the drive is proportional to ω V; Duan et al. use frequency independence of a nonlinear Hall signal to exclude capacitive coupling [C-002].

**Standard practice.** A Berry-dipole signal modulated quasi-statically should be flat in ω_m (P-10).

**Strongest reading.** The signals are proportional to ω_m. The authors could say this agrees with eq. (3) as printed; it does not agree with eq. (1) and the expansion of SI eq. (21) with the strain following the voltage. A delivered strain that itself grew with ω_m would reconcile them, but none is shown and it is not expected far below mechanical resonance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: eqs. (1)-(3), Fig. 3e,f; SI eqs. (22)-(29); C-002
- **Would settle it:** A derivation in which δΛ scales with ω_m, or a measurement of the delivered strain against ω_m showing it rises linearly.
- **Summary:** The paper's own model gives no ω_m dependence without an unexplained factor.

### B-07: Quadratic in current

**Check.** Both signals change linearly in I² up to about 40 nA, with a slope ratio near -2. This shows a second-order-in-current dependence; it does not select a microscopic mechanism.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear in I² within the scatter.

### B-08: -1/2 overlay

**Check.** The two sets overlap within their scatter of about ±0.15 µV up to 1.6×10³ nA². Some systematic separation at low current is within that scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio -2 is reproduced.

### B-09: Overlay confirms BCD origin

**Claim (verbatim).** "It closely overlaps with the independently measured Vxyωm +2ωc signal (blue triangles), confirming the strain-modulated BCD origin of the response." (Fig. 3 caption, p.9)

**Internal evidence.** The -1/2 ratio follows from sin²ω_c t = (1 - cos 2ω_c t)/2 multiplied by any quantity modulated at ω_m.

**Literature.** Disorder-induced terms also give second-order Hall voltages [C-004].

**Alternatives.** Strain-modulated extrinsic nonlinear Hall; contact or heating nonlinearity modulated by strain; a pickup current at ω_m mixing in a nonlinear I-V. Each gives the same -2.

**Standard practice.** The test needs a quantity that differs between mechanisms (P-4).

**Strongest reading.** A second-order-in-current voltage is modulated at ω_m.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: eq. (2), Fig. 3i; C-004
- **Would settle it:** The test listed for B-10.
- **Summary:** The ratio is a trigonometric identity, not a BCD signature.

### B-10: Dynamic modulation of Berry curvature and moments

**Claim (verbatim).** "Here, we demonstrate the dynamic modulation of Berry curvature and its moments, as well as the generation of a pseudo-electric field and their coupling." (Abstract; conclusion p.15)

**Internal evidence.** Shown: sidebands linear in drive voltage and ω_m, linear in I², D-odd near neutrality, in TDBG and BLG. Not shown: any measurement of Berry curvature itself or a run with the sample driven electrically but not strained. The main text shows no static V^(2ω_c); the SI contents list it (section XI, Figs. S8 and S13, with static-strain dependence), but those pages were not recovered.

**Literature.** Nonlinear Hall voltages have extrinsic parts that need scaling analysis to separate [C-004]; a dynamic-strain BCD effect was predicted [C-006].

**Alternatives.** Electrical mixing. Take a current I_p ∝ ω_m V_piezo from pickup and V = R1 I + R3 I³ (resistance changing with current), with I = I_p sin ω_m t + I0 sin ω_c t. To first order in I_p, V(ω_m) has amplitude I_p (R1 + 3 R3 I0²/2) and V(ω_m±2ω_c) has -1/2 of its current-dependent part: finite at zero current, linear in V_piezo and ω_m, linear in I0². The 15.3 to 13.3 µV change at 40 nA needs a 13 % fall of the cycle-averaged differential resistance. This simplest form does not explain why near neutrality the signals reverse with D, since a transverse voltage set by resistance need not. Pickup on a gate line would: it modulates the static second-harmonic Hall coefficient, which can be odd in D, and gives the same -1/2. Neither route is shown to occur; neither is excluded by the main text or the recovered SI pages (section X.3 was not recovered).

**Standard practice.** Needed: frequency-independence or a dummy-load test (P-10), a piezo-drive control without strain transmission (P-3), extrinsic separation (P-12).

**Strongest reading.** Driving the piezo produces voltages combining with a second-order current response, odd in D near neutrality. Their growth with ω_m is not what quasi-static BCD modulation gives (B-06), and electrical mixing is not tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,e,f,h, Ext. Fig. 2b, eqs. (1)-(3); C-002
- **Would settle it:** Repeat with the same drive voltage on the leads and no strain reaching the device; compare the sidebands with static dR/dI and with the gate derivative of the static second-harmonic voltage.
- **Summary:** The ω_m scaling does not fit quasi-static BCD modulation, and electrical mixing is not excluded.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-10, C-02
- Registry changes made in this phase: none
