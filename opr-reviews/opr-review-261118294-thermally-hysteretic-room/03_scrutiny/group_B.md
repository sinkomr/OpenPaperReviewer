# Group B: Second-harmonic signals, symmetry and artifacts

Passages re-read: pp. 2-3; Fig. 2 (rendered at 250 dpi); Fig. 3(a,b); SI Notes 1, 4-7 (Figs. S1-S4).

### B-01: Quadratic V2ω at 100 K and 300 K

**Check.** In Fig. 2(a,b) every component at 100 K and 300 K follows the quadratic fit from 0 to 5 mA with small scatter (except a few low-current points of V_aaa at 100 K near 1 mA). Quadratic scaling establishes a response second order in current; it does not by itself separate a bulk nonlinear conductivity from other I^2 mechanisms, which is judged under B-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Symmetry selection at 300 K

**Claim (verbatim).** "Crucially, the V2ω components follow the symmetry constraints at 300 K. ... (|V_abb^2ω| ≫ |V_bbb^2ω|). ... |V_aaa^2ω| ≫ |V_baa^2ω|" (p. 2)

**Internal evidence.** Read at 5 mA from Fig. 2(a,b): sample 1, V_abb ≈ -3.5 µV and V_bbb ≈ -0.8 µV (ratio ≈ 4); sample 2, V_aaa ≈ -7.7 µV and V_baa ≈ -0.8 µV (ratio ≈ 10). The allowed components are larger, in the direction the C2v analysis predicts. But the same 300 K warming V_baa is shown as about +2.8 µV at 25 mA^2 in Fig. 3(b) and about -3.4 µV in Fig. 3(d) (and Fig. S1(d), 13.7 Hz). With those values the a-axis ratio is 2-3, not 10 (Q-1). The other three components agree between Figs. 2 and 3 (V_abb ≈ -3.6, V_bbb ≈ -0.8, V_aaa ≈ -7.7 µV), so only V_baa is inconsistent. At 100 K the forbidden components are comparable to the allowed ones (V_bbb ≈ -15 µV vs V_abb ≈ +27 µV; V_baa ≈ -4.9 µV vs V_aaa ≈ -8 µV), which the paper does not claim to satisfy the rule. Ratios of 4 and 10 are "larger", not clearly "≫". The comparison is between two different devices with unknown, different geometries (l/w enters V_bbb/V_abb), which the paper does not correct for.

**Literature.** The polar axis along a [C-001] makes χabb and χaaa allowed and χbbb, χbaa forbidden, so the expected pattern is right.

**Alternatives.** A longitudinal 2ω signal of thermal origin (B-04) would add to V_aaa and V_bbb, not only to the allowed components; misalignment pickup (B-03) mixes components.

**Standard practice.** An angular dependence on a disc or multi-terminal sample (current at several angles to a) is the usual demonstration of the symmetry pattern (P-26); here only two directions on two devices are shown.

**Strongest reading.** At 300 K, with the values of Fig. 2, the symmetry-allowed components exceed the forbidden ones by factors of about 4 (I ∥ b) and 10 (I ∥ a), consistent in direction with C2v; the a-axis factor depends on which of three inconsistent V_baa values is right.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,b), Fig. 3(b,d), Fig. S1(d); C-001
- **Would settle it:** angle-resolved V2ω on one disc-shaped or star-contacted crystal at 300 K, with the V_baa discrepancy between Figs. 2(b) and 3(b,d) resolved.

### B-03: Forbidden signals from misalignment or domains

**Claim (verbatim).** "The residual symmetry-forbidden signals (e.g., V_bbb^2ω and V_baa^2ω) likely originate from slight contact misalignments or CDW domains." (p. 2)

**Internal evidence.** Eqs. (S8)-(S9) show a misalignment angle δ gives a forbidden current linear in δ, V_bbb/V_abb ≈ δ(1 + 2χbba/χabb)(l/w). With l/w and χbba unknown, no δ can be inferred, and the paper does not estimate one. The forbidden-to-allowed ratio changes from ≈ 0.23 (300 K) to ≈ 0.55 (100 K) and exceeds 1 near 200 K (Fig. 3(c)); V_bbb also keeps its sign when V_abb reverses. A fixed geometric δ can explain this only if χbba is not small, in which case the forbidden signals are not "residual". The alignment accuracy of the goniometer is not stated (P-29). "CDW domains" is not tested.

**Alternatives.** A longitudinal thermoelectric 2ω voltage (B-04) needs no misalignment.

**Standard practice.** Estimated δ from the contact geometry, or a measurement of V_bbb when the voltage pair is swapped or the device is rotated.

**Strongest reading.** Misalignment and domains are possible sources; neither is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. (S8)-(S9); Fig. 2(a); Fig. 3(c)
- **Would settle it:** a measured or bounded misalignment angle with l/w, compared with the observed ratio at several temperatures.

### B-04: Frequency check rules out thermal and capacitive artifacts

**Claim (verbatim).** "Furthermore, while the nonlinear signals exhibit some variation with frequency, their temperature-dependent behavior remains consistent across different frequencies [Supplemental Note 4]. This rules out artifacts such as thermal effects and parasitic capacitive coupling." (p. 3)

**Internal evidence.** Fig. S1 shows V_abb nearly frequency independent from 13.7 to 1377.7 Hz, while V_aaa changes by up to about 40% (e.g. at 300 K warming ≈ -7.7 µV at 13.7 Hz and ≈ -4.4 µV at 537.7 Hz), non-monotonically in frequency. SI Note 4 itself explains the V_aaa dependence by saying "Joule heating (∝ (I ω)2) primarily generates longitudinal thermal gradients, which produce a significant 2ω thermoelectric voltage along the primary current path." The paper's own SI therefore concedes a thermal contribution to V_aaa, the component behind the 4.9 ratio and χaaa (Fig. S5). For V_abb, frequency independence cannot exclude Joule-heating thermoelectric signals: a 2ω temperature oscillation is frequency independent below the thermal cutoff of the sample-stage system, which the paper does not estimate. Each current contact (~150 Ω, A-06) dissipates about 4 mW at 5 mA. No out-of-phase (Y) component, no measurement with the sample replaced by a resistor, no current-pair swap and no frequency used for the main figures are reported (P-19, P-20, P-21). Capacitive coupling would give a strongly frequency-dependent (largely quadrature) signal; the near-constancy of V_abb does argue against it.

**Literature.** CL-TOPOLOGICAL-SEMIMETALS item 6 and T-LOW-NOISE-ELECTRONICS item 7 list frequency independence as necessary, not sufficient, and require heating to be excluded separately.

**Alternatives.** (1) Joule-heating-induced thermoelectric 2ω voltages from asymmetric contact or bulk heating; nothing excludes them for V_abb, and SI Note 4 concedes them for V_aaa. (2) Contact rectification; partly argued against by ohmic Rc at 60-140 K (A-06), not shown at 200-400 K. (3) Capacitive coupling; argued against for V_abb by its frequency independence.

**Standard practice.** Phase-resolved (X and Y) data, a bound on heating (sample temperature rise at 5 mA), reversal or swapping of current and voltage leads, and a control sample (P-5, P-6).

**Strongest reading.** The frequency check makes capacitive pickup an unlikely origin of V_abb; it does not exclude thermal effects for either channel, and for V_aaa the paper concedes them.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; SI Note 4 and Fig. S1(a,c); Fig. S3(d)
- **Would settle it:** an estimate or measurement of the 2ω temperature oscillation and of the thermoelectric voltage it produces (e.g. a 2ω measurement on a centrosymmetric reference crystal of similar resistance and contacts, or with swapped current leads), together with the X and Y lock-in components.

### B-05: NLHE persists up to 400 K

**Claim (verbatim).** "The nonlinear voltage signal robustly persists up to 400 K, and the measured V2ω can be well fitted by a quadratic curve against Iω across the entire range [Supplemental Note 5]." (p. 3); abstract: "we report a NLHE in bulk EuTe4 single crystals, which persists up to 400 K"

**Internal evidence.** Figs. 2(c) and S2 show V_abb quadratic in I at 300, 340, 380 and 400 K on warming, about -1 µV at 400 K and 5 mA, well above the visible scatter; Fig. S4(a) shows the same on cooling. 400 K is the top of the instrument range (SI Note 3), so "up to" means "at least to". The quadratic, transverse 2ω voltage is clearly present at 300-400 K. What is established is a second-order transverse voltage; its identification as a bulk nonlinear Hall conductivity is limited by B-04 (thermal contributions not excluded) and B-02 (symmetry pattern only partly shown). One device per direction, cut from one crystal (P-15).

**Literature.** A room-temperature NLHE in a CDW polar material is plausible given the polar order of [C-001].

**Alternatives.** As in B-04.

**Standard practice.** Second device from an independent growth (P-15); heating control (P-6).

**Strongest reading.** A transverse second-harmonic voltage quadratic in current is observed in one bulk EuTe4 device from 100 K to 400 K; that it is wholly a nonlinear Hall effect of the crystal, rather than partly thermoelectric, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2(c), Fig. S2, Fig. S4(a); SI Note 4
- **Would settle it:** the heating control described under B-04, repeated at 300-400 K on a second crystal.

### B-06: Sign reversal of V_abb between 180 and 220 K

**Check.** Fig. 2(c) shows V_abb positive at 100, 140, 180 K and negative from 220 K, and V_aaa (Fig. 2(d)) negative throughout; Fig. S1(a,c) agree at all four frequencies. Routine and shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Sign change from polarisation reorientation

**Claim (verbatim).** "This sign change suggests a temperature-driven reorientation of the polarization direction in certain layers ... or the evolution of intra- and interlayer domains, consistent with synchrotron X-ray diffraction experiments on interlayer CDW stacking [39, 40] and theoretical predictions ... [42]." (p. 3)

**Internal evidence.** No structural, SHG or domain measurement on these samples is shown. The sign change is in the transverse channel only.

**Literature.** [39], [40] and [42] were checked as records only (C-006, C-007, C-008, metadata): their titles concern stacking metastability, moiré superstructure and layer-selective polar CDWs in EuTe4, but whether they report a reorientation in the 180-220 K window was not read.

**Alternatives.** [C-002] shows that competition between intrinsic, side-jump and skew-scattering terms alone can reverse the sign as σ changes; a change of the dominant carriers (thermally activated vs boundary conduction) would do the same. Nothing in the paper separates these.

**Standard practice.** Temperature-dependent SHG or diffraction on the measured crystal across 180-220 K.

**Strongest reading.** A hedged hypothesis, consistent with but not tested by the data.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2(c); C-002
- **Would settle it:** SHG polarimetry or X-ray diffraction on the same crystal through 180-220 K.

### B-08: Low-temperature deviation from contacts

**Claim (verbatim).** "It is noted that below T < 100 K, the V2ω clearly deviates from the expected quadratic behavior against Iω. This deviation is likely attributable to capacitive effects induced by Schottky barriers or a drastic increase in contact resistance (Rc), which exhibits a pronounced current dependence at low temperatures [Supplemental Note 6]." (p. 3)

**Internal evidence.** Fig. S3(a,b) and S4(c,d) show non-quadratic V2ω at 3-80 K. Fig. S3(c) shows Rc rising to ~2.4 kΩ with strong current dependence at 3 K and ~0.8 kΩ at 20 K, but Rc at 40-80 K is ~150-200 Ω and nearly current independent, while V_abb at 60 K already deviates from the quadratic fit (Fig. S3(b)). So the contact explanation covers ≤ 20 K, not the 40-80 K deviation. Rc is measured on sample 2 (I ∥ a) while the V_abb data are from sample 1.

**Alternatives.** Higher-order (non-perturbative) nonlinearity as resistivity rises, or self-heating at high resistance.

**Strongest reading.** Non-ohmic contacts plausibly explain the deviation at ≤ 20 K; between 40 and 100 K the cause is open.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(a-d), Fig. S4(c,d)
- **Would settle it:** Rc(I) of sample 1 at 40-100 K and a fit including a quartic term.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-03, E-01), B-04 (B-05, C-04, C-05, C-06), B-05 (E-06, E-09)
- Registry changes made in this phase: none
