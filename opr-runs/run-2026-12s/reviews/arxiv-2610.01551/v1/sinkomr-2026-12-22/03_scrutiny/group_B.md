# Phase 3: Group B, Magnetometry

### B-01: Antiferromagnetic order near 20 K

**Check.** All curves in Fig. 2a and 2b peak near 20 K; the 2011 study found antiferromagnetic order at about 20 K in susceptibility, heat capacity and resistivity [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cusp at 20 K at all angles and fields, matching the 2011 report [C-001].

### B-02: Reproducible anomaly at a tilted orientation

**Claim (verbatim).** "we uncover a reproducible magnetic anomaly at a tilted field orientation near room temperature" (Summary, p. 9)

**Internal evidence.** Fig. 2 shows a hysteretic step at 45° (FC midpoint ≈ 304 K, ZFCW ≈ 314 K at 1 kOe). Fig. S2a shows a step after remounting, with the VSM run stepping near 298 K and the MPMS3 run near 305 K, baselines differing by about 0.003 emu Oe⁻¹ mol⁻¹.

**Literature.** The 2011 susceptibility of UIr4Al15 single crystals at 0.1 T, 2–350 K, shows no step [C-001]; its field orientation is not stated, so this does not by itself contradict a 45°-only feature.

**Alternatives.** A small ferromagnetic second phase or surface inclusion with a transition near 310 K, or a holder or varnish contribution, would give a step that survives remounting the same crystal. Nothing shown excludes either (see B-03).

**Standard practice.** One crystal, one mount geometry; no empty-holder run, no mass, no second growth (P-12, P-14, P-15). Items: P-4, P-12, P-15.

**Strongest reading.** A step-like moment near room temperature was recorded twice with this one crystal in the tilted mounting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S2; C-001
- **Would settle it:** Repeat on several crystals of known mass, from separate growths, on a measured low-background holder.
- **Summary:** A step near 300–314 K recurs on one crystal in two instruments; it is not shown to be a property of bulk UIr4Al15.

### B-03: Anomaly only near 45° as intrinsic anisotropy

**Claim (verbatim).** "A second anomaly, denoted T’, emerges near 310 K only for fields applied close to θ = 45(5)°, indicating a highly anisotropic magnetic response." (Results, p. 5; Fig. 2a)

**Internal evidence.** Linear response with tetragonal symmetry gives χ(θ) = χa sin²θ + χc cos²θ, so any tilted value lies between χc (0°) and χa (90°), whatever the true angle. Read from Fig. 2a (±0.0002 emu Oe⁻¹ mol⁻¹): at 200 K, 0° = 0.0071 and 90° = 0.0051, so 45° should be 0.0061; it is 0.0088. At 350 K, 0° = 0.0033 and 90° = 0.0037, so 45° should be 0.0035; it is 0.0020. Offset-independent form: χ(45°) = (χa + χc)/2, so a step at 45° needs a step in χa or χc; the 0° and 90° curves show none (Fig. 2a inset; Fig. S2a, 1 kOe). The 20 K peaks alone are not diagnostic (0.029 fits θ ≈ 40°). M(H) at 300 K is linear to within its scatter (Fig. S2b). The reading assumes Fig. 2a is at 1 kOe (its 45° curve coincides with the 1 kOe curve; the field is not stated).

**Literature.** No source is needed: this is the rank-2 tensor rule. The paper itself states there is no symmetry breaking, so no off-diagonal term is allowed.

**Alternatives.** (i) An added moment of about 2.7 emu mol⁻¹ (5×10⁻⁴ µB per formula unit) below T′, nearly independent of field and temperature (1 kOe minus 10 kOe at 20 K: 3.3 emu mol⁻¹), as from a ferromagnetic inclusion. (ii) Mount-dependent holder signal or normalization error, in the 45° data or in the principal-axis data: the 2011 χ(350 K) ≈ 0.0021 [C-001] is nearer the 45° value, so the offsets do not show which set is wrong. Neither is excluded.

**Standard practice.** No background measurement, no mass, no second crystal (P-14, P-15). The five angles were not all mounted the same way (p. 16). Items: P-5, P-9, P-16.

**Strongest reading.** The tilted mounting carries an extra signal with a step near 310 K. The step is not an anisotropy the UIr4Al15 lattice can have.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b, S2a
- **Would settle it:** Full angular rotation at 1 and 10 kOe above and below T′ on a weighed crystal with holder background measured.
- **Summary:** In a tetragonal crystal χ(45°) is the mean of χa and χc, yet it steps while neither does, and the 1 kOe data lie outside their range.

### B-04: Thermal hysteresis as evidence for the transition type

**Claim (verbatim).** "this anomaly exhibits a clear thermal hysteresis between the ZFCW and FC measurements, suggestive of a magnetoelastic or electronically driven transition." (Results, p. 5)

**Internal evidence.** ZFCW and FC midpoints differ by about 10 K. The VSM ran at 2 K min⁻¹; the stabilized MPMS3 repeat in Fig. S2a shows only the FC branch.

**Literature.** None cited.

**Alternatives.** Hysteresis accompanies any first-order change, including in a second phase; thermal lag adds to it in swept mode. Neither is excluded.

**Standard practice.** Sweep-rate dependence and stabilized branches in both directions are missing. Items: P-5.

**Strongest reading.** The step is hysteretic in the swept measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2a; p. 16
- **Would settle it:** Stabilized-temperature loops in both directions, at several sweep rates.
- **Summary:** A 10 K hysteresis in a swept run does not discriminate these mechanisms from a first-order impurity or thermal lag.

### B-05: Magnetization step roughly field independent

**Check.** ΔM = Δ(M/H) × (M/H) × H: 1.3 × 0.0028 × 1000 = 3.6; 0.2 × 0.0032 × 10⁴ = 6.4; 0.1 × 0.0032 × 2×10⁴ = 6.4 emu mol⁻¹. The paper states the baseline limitation. A moment that does not scale with H is what a saturated ferromagnetic component would give. (Items: P-3.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Extract ΔM with one baseline procedure and give uncertainties.
- **Summary:** The inset values give 3.6, 6.4 and 6.4 emu/mol at 1, 10 and 20 kOe: same order, not constant within a factor of about 1.8.

### B-06: Remounted repeat on two platforms

**Check.** Fig. S2a shows both drops. The SI states the agreement is qualitative only. What the reproduction does not show is addressed in B-02 and B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both platforms show a drop in M/H near 300 K at the tilted mounting; absolute values differ, as the SI states.

### B-07: Reference curves without offsets or subtraction

**Claim (verbatim).** "Reference measurements near the principal directions are also shown. No vertical offsets or background subtraction were applied." (SI, Fig. S2 caption)

**Internal evidence.** At 1 kOe FC, Fig. S2a shows 0° ≈ −0.0003 and 90° ≈ 0.0005–0.001 emu Oe⁻¹ mol⁻¹ from 250 to 350 K. Fig. 2a shows 0.003–0.006 for 0° and 90° over the same range, and Fig. 2b and 2c show ≥0.002 at every field. The VSM 45° curve is also ≈ 0 above 305 K against 0.002 for MPMS3 and Fig. 2.

**Literature.** Not applicable.

**Alternatives.** An unsubtracted, mount-dependent holder signal (which would leave the statement true), a different normalization, or an applied offset. The paper does not say which; masses and raw moments are not given.

**Standard practice.** A control needs to agree with the primary data it is compared with (P-4). Items: P-4, P-10.

**Strongest reading.** Whether offsets were applied cannot be checked; the runs do show a step at the tilted mounting only. The disagreement means these curves cannot serve as quantitative controls.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a against Figs. 2a, 2b
- **Would settle it:** Release raw moments, masses and holder data for every curve, and state the field of Fig. 2a.
- **Summary:** Whether no offsets were applied cannot be checked; the near-zero 0° and 90° curves disagree with Fig. 2a (0.003–0.006), so they are not quantitative controls.

### B-08: Step suppressed with field

**Check.** Fig. 2b inset: about 128, 20 and 10% at 1, 10 and 20 kOe. This is the relative step in M/H; the absolute step in M does not fall (B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The relative step falls from about 128% to 10% between 1 and 20 kOe.

### B-09: T′ rises linearly with field

**Claim (verbatim).** "T’ increases nearly linearly with magnetic field." (Results, p. 5)

**Internal evidence.** T′ = 314.5±4.5, 317±4.7, 321.5±5.5 K at 1, 10, 20 kOe. A constant of about 317 K is inside all three bars. How T′ and its error are defined is not stated.

**Literature.** None cited.

**Alternatives.** Loss of contrast as the step shrinks against the paramagnetic signal can bias an extracted midpoint.

**Standard practice.** Uncertainty-weighted comparison with a constant is needed. Items: P-3, P-13.

**Strongest reading.** The central values increase with field; the increase is not resolved. The field-sensitivity argument (p. 5) rests on the size of the step, and neither the abstract nor the summary uses the shift.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b inset
- **Would settle it:** T′ at five or more fields, including 50 kOe, with a stated definition and uncertainty.
- **Summary:** Three points spanning 7 K with error bars of ±4.5–5.5 K cannot establish a shift or its linearity.

### B-10: Field sensitivity implies lattice coupling

**Claim (verbatim).** "Such strong field sensitivity suggests an intimate coupling between magnetic anisotropy and the underlying lattice or bonding environment." (Results, p. 5)

**Internal evidence.** The suppression is of Δ(M/H). With ΔM roughly constant in H (B-05), Δ(M/H) falls as ΔM/H without any change in the lattice.

**Literature.** None cited.

**Alternatives.** Saturated ferromagnetic second phase: predicts exactly a near-constant ΔM. Not excluded.

**Standard practice.** No measurement links the lattice to the field. Items: P-5, P-7.

**Strongest reading.** The relative anomaly is large only at low field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2b; B-05
- **Would settle it:** Show that the step in ΔM scales with field in a way an inclusion cannot.
- **Summary:** A fixed extra moment divided by a growing field gives the same suppression, with no lattice coupling.

### B-11: Curie–Weiss parameters

**Claim (verbatim).** "fitting the ZFCW data over the temperature range 36-316 K yields an effective magnetic moment, µeff = (3.2 ± 0.1) µB and a Weiss temperature, -25.8(2) K" (Results, pp. 5–6; Fig. 2c)

**Internal evidence.** At 200 K, C = µeff²/8 = 1.28 and θ = −25.8 K give C/(T−θ) = 0.0057; with χ0 = +5.4×10⁻⁴ the sum is 0.0062, but the plotted fit is 0.0053. With −5.4×10⁻⁴ it is 0.0051–0.0053 and matches at 100, 150 and 300 K too. The data are one tilted orientation at 10 kOe, and the window reaches into the step (10 kOe T′ ≈ 317 K).

**Literature.** The 2011 study reports µeff = 2.65 µB and θ = −54 K at 0.1 T [C-001]; the difference is not discussed.

**Alternatives.** Holder background would enter χ0 and, through correlation, µeff and θ.

**Standard practice.** The stated ±0.2 K on θ does not include the fixed χ0. Items: P-3, P-6, P-10.

**Strongest reading.** A moment of about 3.2 µB with negative θ describes the 36–300 K data at 10 kOe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001
- **Would settle it:** Correct the sign of χ0 or the curve, and report the fit for a principal direction or a powder average.
- **Summary:** The moment is reproduced, but the plotted fit corresponds to χ0 = −5.4×10⁻⁴, not the printed positive value.

### B-12: Antiferromagnetic exchange scale

**Check.** θ = −25.8 K against TN ≈ 20 K. The sign and order of magnitude agree with θ = −54 K in [C-001]; crystal-field contributions to θ are not separated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Negative θ of tens of kelvin and TN of 20 K agree, also with the 2011 fit [C-001].

### B-13: Moment falls when fits include T′

**Check.** Values 3.21–3.26 µB for windows centred below 220 K, 2.88 at 296 K and 2.35 at 345 K. They depend on the fixed χ0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2d shows 3.2 µB at low windows and 2.35 µB at the highest; this is a property of the fits, not necessarily of U.

### B-14: Moment change as hybridization change

**Claim (verbatim).** "This behavior suggests that the anomaly near 310 K is closely linked to changes in magnetic correlations and electronic hybridization, consistent with the proposed bond-driven magnetoelastic coupling" (Results, p. 6)

**Internal evidence.** The 320–400 K fit gives µeff = 2.2 µB and θ = +150 K, and the data curve the opposite way from the fit (inset). That is not a Curie–Weiss regime. At 45° above T′ the signal lies below both principal directions (B-03).

**Literature.** None cited for the inference.

**Alternatives.** Background or negative offset in the tilted mount; loss of an extra moment at T′.

**Standard practice.** No independent electronic probe; resistivity shows no feature (C-04). Items: P-5, P-6.

**Strongest reading.** Fit parameters change when the window includes the step.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2c inset
- **Would settle it:** Above-T′ susceptibility along a and c on a background-corrected crystal, plus a spectroscopic probe of U 5f.
- **Summary:** A Curie–Weiss fit across and above a step, with θ jumping to +150 K and visible misfit, does not measure hybridization.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
