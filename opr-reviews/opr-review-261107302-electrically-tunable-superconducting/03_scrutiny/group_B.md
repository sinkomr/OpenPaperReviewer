# Group B: Anisotropic transport

Re-read before this group: pp. 3–4; Fig. 2a–e (Fig. 2a and 2d–e cropped at 300 dpi).

### B-01: b-axis upturn, a-axis drop below 7 K

**Check.** Fig. 2a (Device 1, pristine): the 90° curve has a minimum near 65 K and rises to about 3.1 kΩ at the lowest temperature; the 0° curve shows a small upturn to about 1.0 kΩ near 10 K and then drops steeply below about 7 K to tens of ohms. The observation is shown as stated. Contact configuration is given only as an inset schematic and excitation current is not stated (P-28, P-31); these do not change the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: the stripe CDW suppresses transverse transport and allows superconductivity along the stripes

**Claim (verbatim).** "This indicates that the stripe CDW suppresses transport transverse to the stripes while allowing superconducting correlations to develop along them." (p. 3)

**Internal evidence.** The b-axis upturn begins near 65 K (Fig. 2a), close to the CDW disappearance bracketed at 52–78 K by STM (A-06), which supports a link in temperature. The geometry link depends on A-08 (axis assigned on another sample) and on the CDW being present in the transport devices, which was not measured there (P-67). At 200 K the two directions are within about 2% of each other (≈0.93 kΩ), so the 1T′ lattice anisotropy alone does not produce the effect.

**Literature.** In KTaO3(111) interfaces a resistance rise along one axis and a drop along the other, near the superconducting transition, was attributed to weakly Josephson-coupled superconducting regions arranged in stripes, not to a charge order [C-005]. In low-density exfoliated 1T′-MoTe2 monolayers, a metal–insulator transition below about 100 K followed by superconductivity near 7.5 K was attributed to a band gap of ~7.3 meV [C-002]; that study does not report directional dependence.

**Alternatives.** (i) Extrinsic line defects (cracks, folds, tears) along a — 1T′ crystals cleave preferentially along a chain axis — would block b-axis transport; the gate dependence (B-05) and the reproduction in Device 2 (B-07) argue against a single accidental defect but do not exclude a systematic one, and no AFM or optical image of the channel is shown (P-36). (ii) A density-dependent band gap [C-002] made anisotropic by the 1T′ band structure: not tested. (iii) Radial-contact geometry mixing ρa and ρb into each four-terminal resistance (P-29): would change magnitudes, not the sign of dR/dT along b, so it does not remove the dichotomy.

**Standard practice.** CDW and transport on the same device, and alternatives tested by measurement (P-9, P-67, P-76).

**Strongest reading.** Below ~65 K, transport in Device 1 becomes strongly direction-dependent, insulating along the direction assigned to b and superconducting below ~7 K along the one assigned to a; this coincides in temperature with the CDW seen on other samples. The causal attribution to the stripe CDW is plausible but not demonstrated on the same devices.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 1l, Fig. 1 caption (Sample M1, M2); C-002; C-005
- **Would settle it:** Raman (PA/PZ and polarization) on Device 1 itself, and R(T) along b through TCDW at finer temperature steps compared with the CDW onset on the same flake.

### B-03: the dichotomy explains earlier conflicting reports

**Claim (verbatim).** "This directional dichotomy provides a natural explanation for previous reports of both superconducting [31] and insulating [32] low-temperature behavior in monolayer MoTe2." (p. 3)

**Internal evidence.** No evidence is offered about the current directions or crystal axes in the earlier devices.

**Literature.** [31] reports monolayer Td-MoTe2 with Tc up to 7.6 K [C-001]. [32] does not report only insulating behaviour: it reports both, depending on carrier density — "At high carrier densities, samples behave metallic … and become superconducting below 7.5 K. For low density, samples undergo a metal-insulator transition" [C-002] — and explains the difference by a band gap and by density. [32] also attributes earlier contradictions to "Disorder and sample degradation" [C-002].

**Alternatives.** Density differences between devices ([C-002]'s own explanation) and sample degradation explain the same reports without invoking direction.

**Strongest reading.** Direction-dependent transport is one possible contributor to the spread of earlier results; the paper does not test it against the density explanation given in [32] itself.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001; C-002
- **Would settle it:** The crystal-axis orientation of the current path in the devices of [31] and [32], or density-matched comparisons along a and b.

### B-04: bilayer is metallic and superconducting in all directions

**Check.** Evidence is only in Fig. S6, not supplied. This is the main control that the anisotropy needs the monolayer CDW (P-7).

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6 cited, not supplied
- **Would settle it:** Fig. S6 (bilayer R(T) along several directions, with the same contact geometry).

### B-05: doping suppresses the b-axis insulating response more than the a-axis resistance

**Check.** Fig. 2b (90°, scale 0–4500 Ω) shows a high-resistance diagonal band along the charge-neutral line that falls towards zero on both n- and p-doped sides; Fig. 2c (0°, scale 0–90 Ω) varies only over tens of ohms. As stated. Gate leakage, hysteresis and density calibration are not given (P-32–P-34) and do not affect the qualitative observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: at highest hole doping both directions are metallic and superconducting

**Check.** Fig. 2a dotted lines: both 0° and 90° are metallic from 200 K down to ~10 K (≈0.52 and ≈0.29 kΩ) and drop to near zero below ~7 K. This supports the observation and that the extreme anisotropy is a feature of the undoped state. Whether the CDW survives at this doping is not measured; the claim does not need it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Device 2 reproduces the behaviour; R90/R0 > 200 at 2 K

**Claim (verbatim).** "Device 2, measured using a different contact configuration, reproduces the same behavior … with R90◦/R0◦ exceeding 200 at 2 K (Figs. 2d–e)." (p. 4)

**Internal evidence.** Read from Fig. 2e (log scale) at 2 K: R(90°) ≈ 36 kΩ, R(0°) ≈ 0.16 kΩ, ratio ≈ 225 (> 200, agrees). Fig. 2d shows 90°/270° and 45°/225° rising on cooling to ~30–35 kΩ and 0° dropping below ~5 K, as in Device 1. The ratio carries no uncertainty (P-18), and R(0°) at 2 K is a residual in a partially superconducting state, so the ratio mixes an insulating and a partly superconducting resistance; it is a resistance ratio in a radial geometry, not a resistivity ratio (P-29).

**Literature.** For comparison of how such anisotropy is normally measured, [C-006] used both van der Pauw and Hall-bar configurations and checked that the anisotropy did not depend on configuration or current (P-76). Device 2 is one more configuration; a Hall bar (Fig. S9) exists but its directional data are not in the PDF.

**Alternatives.** Geometric amplification of anisotropy in a non-Hall-bar geometry would change the ratio's magnitude, not its existence.

**Strongest reading.** A second device shows the same qualitative behaviour, and its four-terminal resistance ratio between the 90° and 0° configurations exceeds 200 at 2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d–e

### B-08: "clear two-fold symmetry"

**Claim (verbatim).** "… and exhibits a clear two-fold symmetry …" (p. 4)

**Internal evidence.** Read from Fig. 2e at 2 K: 45° ≈ 30 kΩ vs 225° ≈ 31 kΩ and 90° ≈ 36 kΩ vs 270° ≈ 34 kΩ (pairs agree), but 0° ≈ 0.16 kΩ vs 180° ≈ 0.85 kΩ (×5) and 135° ≈ 5.5 kΩ vs 315° ≈ 0.045 kΩ (×120). At 200 K, 135° ≈ 0.68 kΩ vs 315° ≈ 1.4 kΩ (×2). Fig. 2d shows the same: 135° (solid red) stays at ~5–6 kΩ while 315° (dashed red) falls to ~0.04 kΩ. So two of four 180°-related pairs agree and two do not, at every temperature shown. The paper does not state which four contacts are used for each angle (P-28). In a radial eight-contact layout, a configuration rotated by 180° can use the same four contacts with current and voltage leads exchanged, in which case equal resistances follow from reciprocity at zero field and would not test crystal symmetry; whether that applies here cannot be told without the contact list (unverified judgement, no source opened).

**Alternatives.** Non-uniform current paths or inhomogeneity (P-30), or non-linear response at the measuring current near the superconducting transition (P-31), could break the 180° equivalence.

**Strongest reading.** The high-resistance directions (45–90° and 225–270°) form a two-fold pattern; the low-resistance directions do not.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d–e
- **Would settle it:** The contact assignment for each angle in Fig. 2d, and an explanation of the 135°/315° and 0°/180° differences (e.g. current dependence, or data in reciprocal configurations).

### B-09: another device (Fig. S7)

**Check.** Evidence only in Fig. S7, not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7 cited, not supplied
- **Would settle it:** Fig. S7.

### B-10: stripe simulations reproduce the transport

**Check.** Evidence only in Supplementary Note 1, not supplied; the model, its parameters and the quality of agreement cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Note 1 cited, not supplied
- **Would settle it:** Supplementary Note 1 with the resistor-network model, parameters and comparison to Fig. 2d–e.

### B-11: the anisotropy is intrinsic to the stripe-ordered monolayer

**Claim (verbatim).** "Several checks confirm that this anisotropy is intrinsic to the stripe-ordered monolayer." (p. 3)

**Internal evidence.** The checks shown in the PDF are: gate suppression of the b-axis insulating response (B-05), isotropic metallic and superconducting behaviour at high hole doping (B-06), and reproduction in Device 2 (B-07). The bilayer control (B-04, S6), the third device (B-09, S7) and the Hall bar (C-08, S9) are not available. None of the checks measures the CDW on the transport devices (P-67), and no device image locating folds or cracks in the channel is shown beyond the optical image in which the monolayer "is invisible due to its low contrast" (Fig. 2a caption; P-36). Number of devices made and measured is not stated (P-65).

**Literature.** [C-005] interpreted a similar, smaller anisotropy as stripe-like superconducting regions without charge order; [C-002] attributes discrepant monolayer results partly to "Disorder and sample degradation".

**Alternatives.** Systematic extrinsic structure along a (tears, strain wrinkles, degradation along chains) would survive the shown checks if it is gate-tunable as a barrier; a band-gap MIT [C-002] with anisotropic band masses would also be suppressed by doping. Neither is tested.

**Strongest reading.** The anisotropy is reproducible in two devices, is gate-tunable and disappears at high hole doping, which makes an accidental, single-defect origin unlikely; that it is caused by the stripe order is consistent with the timing but not shown on the same devices.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a–e; Figs. S6, S7 not supplied; C-002; C-005
- **Would settle it:** Raman (PA, PZ) and AFM of Devices 1 and 2, plus Fig. S6 bilayer data in the same geometry.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-02, B-07, B-11
- Registry changes made in this phase: none
