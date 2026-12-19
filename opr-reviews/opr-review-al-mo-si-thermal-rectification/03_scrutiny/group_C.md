# Group C: Unbiased thermal measurements and their analysis

Re-read before judging: pp. 6-9 (apparatus, Eqs. 1-4), pp. 16-20 (Figs. 4, 5), pp. 31-32 (Fig. S2). Figures viewed at 80-200 dpi; fit curves evaluated numerically from the printed parameters.

### C-01: No-specimen calibration check

**Check.** With no specimen the two plates read nearly the same temperature, so the thermocouples have no large relative offset. This is a check of the thermometers only; it does not test whether the apparatus itself (hot plate vs cold plate, contact faces) is direction-symmetric, which would need a symmetric specimen flipped in the same way (P-7, P-22). Accepted as stated; no data shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: τ as a measure of the specimen's diffusivity (D ∝ L²/τ)

**Claim (verbatim).** "Based on the characteristic diffusion-time scaling of one-dimensional heat conduction, the apparent thermal diffusivity is taken to be proportional to L²/τ, where L is the specimen thickness." (p. 8)

**Internal evidence.** The specimen is 0.46 mm thick (Table 1), of which more than 99% is Si (3 μm Al, ~0.3 μm Mo). The fitted τ values are 77.0 s and 90.1 s (Fig. 4) and 71.7 s (Fig. 6). The paper reports no absolute diffusivity, so it never compares L²/τ with a known value.

**Literature.** Single-crystal Si at 300 K has κ = 101-132 W m⁻¹ K⁻¹ (doped to undoped) and C = 714 J kg⁻¹ K⁻¹ [C-001]; with ρ = 2.33 g/cm³ (from the 5.0 × 10²² cm⁻³ atomic density quoted in C-001), D = κ/(ρC) ≈ 6-8 × 10⁻⁵ m²/s. The diffusion time of the specimen is then L²/D ≈ (4.6 × 10⁻⁴ m)² / 7 × 10⁻⁵ m²/s ≈ 3 ms. The fitted τ is about 2-3 × 10⁴ times longer. The Al and Mo layers add only ~10⁻⁸ m² K/W of resistance against ~3.5 × 10⁻⁶ m² K/W for the Si and cannot lengthen this time materially.

**Alternatives.** A rise time of 70-90 s is what the heater, the two Cu plates (their heat capacity) and the specimen-plate contact resistances produce together; the specimen itself equilibrates within milliseconds of any change at its faces. The ratio of τ values for the two directions therefore measures the direction dependence of that whole assembly, including how each remount set the contacts.

**Standard practice.** Transient diffusivity methods (laser flash and similar) work only when the specimen's own diffusion time dominates the response and the boundary conditions are known; the paper's Eq. (2) is stated to hold "assuming comparable effective boundary conditions", which the magnitudes above show are what τ actually measures (P-12, P-28, P-33).

**Strongest reading.** τ is an empirical rise time of the heater-plate-contact-specimen assembly. Its scaling with L²/D of the specimen does not hold here.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (1)-(2), p. 8; Fig. 4 (τ = 77.0, 90.1 s); Table 1 (L = 0.46 mm); C-001
- **Would settle it:** measuring τ for specimens of different thickness (or a bare Si piece and a Cu blank of the same size) in the same apparatus, to show whether τ depends on the specimen at all.

### C-03: Equal heat flow in both directions (Eq. 4)

**Claim (verbatim).** "Since the same specimen geometry and applied heating conditions were used for both directions, the ratio of apparent thermal conductivities was estimated from the inverse ratio of the fitted steady-state temperature differences" (p. 9)

**Internal evidence.** Eq. (4) requires the same heat flow Q through the specimen in both directions. Q is not measured, the heater power is not stated, and the test runs in air under quartz wool and alumina powder, with losses that depend on plate temperatures (P-23). The printed fits imply different temperature histories: at t = 200 s the hot side (rear + ΔT) is ≈ 100.6 °C for Si-to-Al but ≈ 86.4 °C for Al-to-Si, and the cold side ≈ 65.7 °C vs ≈ 48.0 °C (Figs. 4-5 fits). Equal heater power does not, under these conditions, mean equal Q through the specimen.

**Literature.** Not needed beyond C-02's estimate: the specimen's own resistance is ≈ (3.5-4.6) × 10⁻⁶ m² K/W ÷ 22.8 mm² ≈ 0.15-0.20 K/W [C-001], so a 36-43 K difference across the plates would need ~180-290 W if it fell across the specimen; ΔT is therefore almost entirely across the two dry contacts (see F-01).

**Alternatives.** Different losses and contact resistances in the two mountings; asymmetry of hot and cold plates.

**Standard practice.** Steady-state methods measure Q (a heat-flux meter or reference bar) and place thermometers on the specimen (P-23).

**Strongest reading.** The ratio of ΔT∞ between two mountings is measured; that it equals the inverse ratio of specimen conductivities is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (4), p. 9; Figs. 4-5 fit parameters; p. 7 (air, insulation, no heat-flow measurement)
- **Would settle it:** a reference bar or heat-flux sensor in series to measure Q in each direction.

### C-04: τ = 77.0 s and 90.1 s

**Check.** The printed sigmoid parameters reproduce the plotted curves (e.g., at t = 0 they give 22.5 °C and 25.3 °C, matching the first points near 24 °C). The Si-to-Al data stop at ~210 s, before the plateau, so its τ depends on an extrapolated upper asymptote (70.3 °C, while the highest point is ~66 °C) (P-29). No parameter uncertainties are given (P-20, P-30). The observation that the rear side responds more slowly in the Al-to-Si mounting is plain in Fig. 4.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Apparent diffusivity 15% lower for Al-to-Si

**Claim (verbatim).** "the apparent diffusivity ratio was estimated as 77.0/90.1≈0.85, which means that the apparent thermal diffusivity for heat flow from Al to Si is about 15% lower than that for heat flow from Si to Al." (p. 17; Abstract)

**Internal evidence.** 77.0/90.1 = 0.855, as stated. Uncertainties of τ and of the ratio are not given; error bars in Fig. 4 are SDs of ≥3 remounted trials and are small (~1-2 °C), so the difference of the averaged curves is larger than the trial-to-trial scatter.

**Literature / Alternatives.** As in C-02: τ is set by the heater/plates/contacts, not the specimen's diffusivity, so the ratio is a property of the two mountings.

**Standard practice.** P-17, P-20, P-21: a ratio should carry an uncertainty from fits on individual trials.

**Strongest reading.** The rise time of the rear plate is ~15% shorter when the Si face is on the hot plate, reproducibly over remounts of one specimen. It is not a diffusivity of the heterostructure.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4; Eq. (2); C-001
- **Would settle it:** see C-02; and per-trial τ values with their spread.

### C-06: ΔT∞ = 42.6 °C and 36.3 °C

**Check.** The fits reproduce Fig. 5; the Si-to-Al data stop at ~210 s at about 35 °C, so ΔT∞ = 36.3 °C is a short extrapolation (fit gives 35.1 °C at 210 s). Error bars are 1-2 °C, against a 6 °C difference.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Apparent conductivity 15% lower for Al-to-Si

**Claim (verbatim).** "the apparent steady-state thermal conductivity for the Al-to-Si direction was estimated from Equation 4 to be approximately 36.3/42.6≈0.85 times that for the Si-to-Al direction, corresponding to a reduction of about 15%." (p. 18)

**Internal evidence.** 36.3/42.6 = 0.852, as stated. Fig. S2 gives ≈ 0.8 under other conditions (C-08). The paper itself says (p. 19) that the asymmetry "may reflect contributions from both the intrinsic thermal response of the heterostructure and the external thermal contacts".

**Alternatives.** (i) Contact resistances: ΔT is almost all across the dry contacts (C-03, F-01), whose values change with every remount and with temperature; (ii) a hot/cold plate asymmetry; (iii) unequal Q (C-03). None is tested by a measurement (P-7, P-8).

**Strongest reading.** For one specimen, the steady plate-to-plate ΔT is ~15% smaller with the Si face on the hot plate, reproducibly over remounts.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 5; Eq. (4); p. 19
- **Would settle it:** the same protocol on a symmetric control specimen (e.g., bare Si of the same size, or the device with both faces metallized), and Q measured in each direction.

### C-08: Same trend in Fig. S2

**Check.** Fig. S2 plateaus read ≈ 19.5 °C (Al-to-Si) and ≈ 15.5 °C (Si-to-Al), ratio ≈ 0.79, consistent with "≈ 0.8". The direction of the asymmetry repeats. These ΔT values, with a hotter hot side (~150 °C), are less than half those of Fig. 5, which shows how strongly ΔT depends on the (unstated) heating and contact conditions (P-6); the paper does not explain the difference. Error bars in S2 are standard errors, in Fig. 5 standard deviations (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Reproducibility over repeated trials

**Check.** Error bars (SD of ≥3 trials with remounting) are small compared with the directional difference, so the asymmetry is reproducible for this specimen in this apparatus. The number of specimens measured thermally is not stated, and excluded runs are not counted (P-16, P-18, P-35, P-36). The claim is reproducibility of the response, which holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-10: 15% in both D and κ consistent with D = κ/(ρC)

**Claim (verbatim).** "The comparable ~15% directional differences in apparent thermal diffusivity and thermal conductivity are consistent with the relationship D = κ/(ρm Cp)" (p. 19)

**Internal evidence.** Both ratios come from the same runs (p. 8) and both are set by the assembly (C-02, C-03), so their agreement is not an independent check of D = κ/(ρC) for the specimen (P-10).

**Strongest reading.** The rise-time ratio and the ΔT∞ ratio of the same runs agree.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: p. 8 (same temperature histories), p. 19
- **Would settle it:** an independent diffusivity measurement (e.g., laser flash) in both orientations.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (D-03, C-05, C-10), C-03 (C-07), C-05 and C-07 (F-01)
- Registry changes made in this phase: none
