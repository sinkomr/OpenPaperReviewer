# Group E: MJR and interlayer coupling

### E-01: MJR of 43% at 225 K

**Claim (verbatim).** "the MJR reaches a maximum value of 43% at 225 K on the YIG(40)/GGG(5)/Pt(1)/YIG(30) sample" (p. 15; Abstract: "A clear magnon junction effect is observed with a 43% MJR achieved.")

**Internal evidence.** Fig. 6a (300 dpi crop): V_P ≈ 14 µV, V_AP read at the two markers: +5.5 ± 0.5 µV at −0.7 mT and −6 ± 0.5 µV at +0.8 mT. (14 − 5.5)/(14 + 5.5) = 0.44, so the stated 43% follows from the upper marker. The verifier's own reading of the 300 dpi crop (axis calibrated on its ticks) is V_AP = +5.6 ± 0.2 µV at −0.71 mT and −6.05 ± 0.2 µV at +0.78 mT, V_P = ±14.0 ± 0.2 µV: the upper marker gives 43% (42.9-43.6%), the lower marker (14 − 6.05)/(14 + 6.05) = 40%, and their mean 41%. The paper gives one value. What the number rests on: the V(H) loop at 225 K is a single smooth sigmoid with no plateau; the V_AP marker sits on its steep part, where the slope is ≈ 9-10 µV/mT (from ≈ 12 µV at 0 mT to 5.6 µV at −0.7 mT). With dη/dV_AP = −2V_P/(V_P + V_AP)² = −0.074 per µV, a shift of the chosen field by 0.3 mT changes V_AP by about 3 µV and η by about 20 percentage points (calculation; the marker position itself is at a shallow minimum of a noisy derivative, whose dip depth is about 0.3 a.u. against peaks of 1.5 a.u.). The derivative shows the inner (≈ −0.5 mT) and outer (≈ −1.4 mT) switching peaks overlapping, so at the marker the layers are probably both partly switched and V_AP is not a clean AP-state value. There is no uncertainty on any MJR (P-3, P-21), and the figure is the maximum over temperature and "among all fabricated samples" (number not stated, P-20, P-22). One temperature step away (250 K) the same device gives 23%, and at 300 K the three devices give 21%, 29% and 26% (Fig. 6b, ±1 point). V_P is taken at saturation (14 µV) as the paper's rule states (p. 14), while the P-state value near 0 field is about 12 µV (Fig. 6a upper branch); with V_P = 12 µV and V_AP = 5.5 µV η would be (12 − 5.5)/(12 + 5.5) = 37%, about 6-7 points lower.

**Literature.** The definition follows [16] [C-001] (opened) in which MJR = (J↑↑ − J↑↓)/(J↑↑ + J↑↓) for the output magnon current. In the experiment the detected signal is J_T ± a·J_B ([8], Eq. 1, C-002), so the paper's η equals a·J_B/J_T (calculation from that relation), not the ratio of a transmitted current as in the simulation of [16].

**Alternatives.** The apparent value is sensitive to the selection of the reading field and to partial reversal; neither is excluded by repeated devices or an uncertainty estimate. The paper does state its rule (V_AP at the differential minimum between the two peaks, V_P at saturation, p. 14), says that 43% is the maximum "among all fabricated samples" (p. 15) and plots every device and temperature in Fig. 6b, so the selection is disclosed; the dip of the derivative that fixes the marker is about 0.25 mT wide in Fig. 6a, so a placement uncertainty of about ±0.1 mT (the verifier's estimate) corresponds to about ±7 points.

**Standard practice.** An MJR with an uncertainty from repeated sweeps and several devices, with a stated rule for the reading field applied automatically (P-7, P-11).

**Strongest reading.** Under the paper's stated rule the 5 nm device gives η ≈ 43% at 225 K (40-44% from the two markers of Fig. 6a); no uncertainty is given, the sensitivity is about 20 points per 0.3 mT of reading field, and a value of order 20-30% at 300 K is what all three devices give. The number is a readout at a point where switching is still in progress (no plateau), so it is an extraction under a rule and not the value of a clean AP state.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, 6b; Fig. 4b; C-001; C-002
- **Summary:** 43% reproduces from the upper marker (40% from the lower) under the stated rule; no uncertainty, one device, no AP plateau.

### E-02: Definition and meaning of the MJR

**Claim (verbatim).** "this definition is non-divergent, with values closer to 100% indicating a more complete switching-off of magnon transport, which facilitates performance comparison." (p. 14)

**Check.** η = (V_P − V_AP)/(V_P + V_AP) is bounded between 0 and 100% for 0 ≤ V_AP ≤ V_P, but diverges when V_AP → −V_P (complete reversal of the net signal), which is the case [8] observes when the bottom layer dominates (η_mv < 0 in their Fig. 6c). Since V_P = J_T + aJ_B and V_AP = J_T − aJ_B, η = aJ_B/J_T: η = 100% means that the two layer contributions are equal and cancel, not that the magnon transport through the spacer is switched off. Because η depends on J_T (the top layer's own SSE), a higher-quality T-YIG with larger J_T lowers η at fixed spacer transmission. [16] defines MJR on the output magnon current of a simulated junction (J↑↑, J↑↓), not on a voltage that sums two layers' separate SSE contributions. The definition is usable as a readout ratio; the statement about "switching-off of magnon transport" and "performance comparison" does not follow for this geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-001; C-002
- **Summary:** η = aJ_B/J_T is a readout ratio of two SSE contributions, not a measure of transport switch-off.

### E-03: Coercivity increases monotonically on cooling

**Check.** Fig. S4c, d (opened, p. 25): the standalone GGG//YIG(40) film has μ0Hc ≈ 0.01 mT (300 K) rising to ≈ 0.16 mT (50 K), and GGG//GGG(5)/Pt(1)/YIG(30) ≈ 3.3 mT rising to ≈ 6.8 mT; both increase monotonically. Ref. [31] concerns sol-gel YIG films of grain size < 12 nm on quartz (title and record; its content was not opened, only a search listing was seen), so it does not describe epitaxial films, though the trend is the usual expectation. The paper's own data for two films support the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4c, d; C-007
- **Summary:** Fig. S4 shows monotonic Hc(T) for two standalone films; [31] is a different material class and unverified.

### E-04: T-YIG coercivity rises, falls, rises in the 5 and 6 nm devices

**Check.** Fig. 6b open symbols (±0.05 mT): 5 nm: 1.8 (325 K), 1.85, 1.9, 1.85 (250 K), 1.45 (225 K), 0.5 (200 K), 0.35 (175 K), 0.45 (150-125 K), ≈ 0.8 (50 K). The initial rise (+0.1 mT) is within the reading error; the fall and the later rise are clear. 6 nm: 1.4 (325, 300 K), 1.75 (250-200 K), 1.4 (175 K), 1.05 (150 K), 0.6 (125-100 K), 1.0 (10 K); all three steps are clear. The values come from peak positions of noisy derivatives; in the "decreasing" range the identification of the remaining peaks with the T-YIG (and not B-YIG, whose standalone Hc rises on cooling, Fig. S4c) is by assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** The rise-fall-rise is clear for 6 nm and the initial rise is not resolved for 5 nm; peak assignment at low T is assumed.

### E-05: The anomaly means coupling grows on cooling

**Claim (verbatim).** "This anomalous behavior suggests that the coupling between the two YIG layers becomes stronger as temperature decreases." (p. 13)

**Internal evidence.** No coupling strength is measured. The inference is from a non-monotonic Hc(T) of the peak assigned to the T-YIG (E-04). The reference trend (S4d) is a standalone film with Hc = 3.3 mT at 300 K, while the 5 and 6 nm devices have 1.85 and 1.4 mT at 300 K (ratios 0.56 and 0.42 of S4d), and the 7 nm device 2.1 mT (0.64); at 50 K the 7 nm device is 4.5 mT against 6.8 (0.66). The device Hc is therefore lower than the standalone value at all temperatures, so S4d is not a baseline for the T-YIG in the device (it may differ in strain, defect density, edges), and the claimed room-temperature "weak coupling" (E-06) is not established.

**Alternatives.** (1) Peak mis-assignment: the lower-field peak that remains at low T may be the B-YIG switching, whose standalone Hc rises on cooling (Fig. S4c) while the T-YIG peak broadens or merges. (2) Temperature-dependent anisotropy of two films of different thickness and quality. (3) Magnetostatic or domain-wall coupling from the finite device edges. (4) The paramagnetic susceptibility of GGG, which grows on cooling (Curie-Weiss; speculation, not tested), polarised by the garnet layers' fields. No measurement in the paper separates these from "interlayer coupling" in the sense of a coupling field.

**Strongest reading.** The T-YIG switching field in the 5 and 6 nm devices deviates from a monotonic trend between about 225 and 100 K and the AP window closes; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 5d, e; Fig. 6b; Fig. S4d
- **Would settle it:** Minor-loop (exchange-bias-like) shift of the B-YIG loop with the T-YIG saturated, or FMR mode splitting, as a function of temperature on a device, with a layer-resolved Hc.
- **Summary:** An Hc anomaly is observed; a coupling field is not measured and layer assignment and baseline are uncertain.

### E-06: Weak coupling at room temperature

**Check.** "At room temperature, the coupling is weak" is an assertion without a measurement. The device Hc is 0.4-0.65 times the standalone T-YIG film's Hc at 300 K (E-05), which is not what weak coupling to a lower-Hc layer would show unless the baseline differs. Fig. 5f and Fig. 2b show an AP-like state at 300 K, which is the only evidence offered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Would settle it:** The coupling-field measurement named under E-05 at 300 K.
- **Summary:** "Weak" is asserted from the persistence of an AP state; no coupling strength is measured.

### E-07: MJR first decreases, then increases on cooling (5 and 6 nm)

**Check.** Fig. 6b solid symbols (±1 point): 6 nm: 29, 29 (325, 300 K), 23, 18.5, 17 (225 K), 20.5, 21.5, 34 (150 K): clear. 5 nm: 23, 21, 20, 23, then 43 (225 K): the "decrease" is about 3 points (within about 3 reading errors) and the rise is clear. There are no uncertainties; every point is from one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Non-monotonic for 6 nm; for 5 nm the initial decrease is within about 3 points.

### E-08: MJR rise coincides with the Hc drop

**Check.** 5 nm: MJR 23 → 43% between 250 and 225 K while Hc 1.85 → 1.45 mT; 6 nm: MJR 21.5 → 34% between 175 and 150 K while Hc 1.4 → 1.05 mT. The temperature ranges coincide as stated. Three MJR points per two devices carry the statement, and MJR is undefined below the temperature where the AP window closes, so the later part of the Hc decrease has no MJR value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In both devices the MJR increase occurs where Hc falls; only three points support it.

### E-09: Interlayer coupling enhances the MJR

**Claim (verbatim).** "The interlayer coupling between the two ferrimagnetic insulators is found to enhance the MJR." (Abstract; also p. 15, "This correlation indicates that the interlayer magnetic coupling can enhance the magnon junction effect.")

**Internal evidence.** The evidence is the coincidence in E-08 (three MJR points in two devices) plus the monotonic 7 nm curve (E-10). Coupling itself is not measured (E-05). Since η = aJ_B/J_T (E-02), a temperature dependence of η arises from the two layers' different SSE temperature dependence alone: the 7 nm device, which the paper takes as uncoupled, already falls from 29% (325 K) to 12% (50 K), a change by 2.4×; the extra values in the 5 and 6 nm devices (43% at 225 K, 34% at 150 K, against 17.6% and 15.5% for the 7 nm device at the same temperatures, so about 2× the baseline) occur only at the last temperature before the AP window closes, where V_AP is read at the narrowest window and in a state in which both layers are partly reversed (E-01). Different devices have different J_T and a (one device per thickness). The relation is a conditional correlation: MJR is undefined when coupling is strong.

**Literature.** No source predicts an enhancement of the junction ratio by interlayer coupling; [16] simulates an uncoupled junction. [8] shows η varying with temperature through the relative magnitude of J_T and J_B (Fig. 6c), consistent with the alternative above.

**Alternatives.** (1) Temperature-dependent ratio J_B/J_T; (2) extraction at a closing AP window with partial reversal; (3) sample-to-sample differences (spacer thickness, Pt particle coverage). None is excluded. The authors can reply that the MJR rise occurs at different temperatures in the two devices (225 K and 150 K), each at the device's own Hc fall, and that the AP window closes in the same range (p. 13); this removes a J_B/J_T(T) common to all devices, but alternatives (2) and (3) are device-specific and stay open, and the coupling mechanism the paper gives (the B-YIG, switching first, exerts a field on the T-YIG, p. 13) is stated and not measured.

**Standard practice.** A causal claim needs a measured coupling strength and a series of devices in which coupling is varied independently (P-12, P-13).

**Strongest reading.** In the 5 and 6 nm devices the extracted MJR is larger in the temperature interval in which the switching field of the T-YIG falls; a causal role for the coupling is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 5d, e, Fig. 6b; C-002
- **Would settle it:** MJR(T) from several devices with a measured coupling field, and a model of J_B/J_T versus temperature from SSE on single-layer references.
- **Summary:** MJR is higher where Hc falls in two devices (three points); coupling is not measured and J_B/J_T(T) and the extraction explain it as well.

### E-10: In the 7 nm device the coupling stays weak and the MJR falls monotonically

**Check.** The MJR values read for 7 nm fall from 28.8% (325 K) through 25.8, 22.7, 19.3, 17.6, 16.7, 16.4, ≈ 15.5 (150-75 K) to 12.4% (50 K) (±1 point): monotonically non-increasing on cooling, as stated. That the coupling "remains weak always" rests on Fig. 5f, where the AP window persists to 50 K; the ratio of Hc(50 K)/Hc(300 K) of this device is 2.1, the same as the standalone film's 2.1 (6.8/3.3), consistent with no extra effect. "Weak" is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Summary:** MJR is monotonic for 7 nm; "weak coupling" is inferred from the AP state persisting.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
