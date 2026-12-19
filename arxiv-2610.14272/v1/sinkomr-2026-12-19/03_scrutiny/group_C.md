# Group C: Leakage and breakdown (Fig. 2)

### C-01: 18 devices, 11–83 nm

**Check.** Fig. 2d, read from the 300 dpi crop, shows 18 markers in the E_LC panel from 11 to 82.5 nm (17 distinguishable markers in the E_BD panel; one probably overlaps another at 82.5 nm). The ε_eff and ε×E_LC figures (3c, 4a, 4b) show 11 and 10 points; which devices these are, and why 7–8 have none, is not stated (Q-1, P-21). Yield, failed devices, device area and gate-region geometry are not given. The count itself is supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2d shows 18 devices over 11–83 nm; coverage in later figures is partial and unexplained.

### C-02: Leakage below 10 pA, then rise and divergence

**Check.** Fig. 2c (one device, t ≈ 80 nm by the inset and the ~61 V breakdown): flat at the floor to ≈ 44 V, a smooth rise to ≈ 25 nA near 58 V, and a vertical rise near 61 V. The "<10 pA" is the instrument floor of one device with no stated area, so it is not a current density. As an observation about one representative device, it is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2c shows a floor-level current, then a rise and a breakdown divergence for one device.

### C-03: E_LC and E_BD decrease with thickness

**Internal evidence.** Fig. 2d (±0.03 V/nm reading): E_BD ≈ 1.52 V/nm at 11 nm, 1.0–1.5 at 18–35 nm, 0.72 at 44 nm, 0.72–0.94 at 63–83 nm. E_LC ≈ 1.06 at 11 nm, 0.55–1.0 at 18–35 nm, 0.61 at 44 nm, 0.46–0.62 at 63–83 nm. The end values in the text (1.06 → 0.46; 1.52 → 0.72) match the plot. The decrease is clear between 11 and 44 nm; from 44 to 83 nm both fields are close to flat (E_BD 0.72 at both 44 nm and 83 nm). Scatter at fixed thickness is large (E_LC from 0.55 to 1.0 within 24–35 nm). There is no fit, no error bar and no device between 45 and 62 nm. **Standard practice.** E_LC and E_BD are defined only verbally ("the field at which I_TG starts increasing"; "the field at which the current diverges"); no threshold, sweep rate or compliance, device area or number of sweeps is given, and E is nominal V/t with AFM thickness, so a dead layer (see D-03) puts more of the voltage in the interface regions than V/t assumes. All data were taken at 1.5 K (P-26). **Strongest reading.** In 18 devices at 1.5 K, E_LC and E_BD fall as thickness grows from 11 to ~45 nm and are roughly constant, with scatter, from ~45 to 83 nm. That is a "systematic decrease" in the sense of the abstract, with the stated caveats.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 4
- **Summary:** Fig. 2d shows a clear decrease of both fields with thickness, mostly below ~45 nm, with large scatter.

### C-04: Defect-mediated, volume-scaling breakdown

**Check.** The claim is worded as "consistent with". A weakest-link picture predicts a specific scaling: the breakdown probability grows with the stressed volume (area × thickness), and E_BD follows a Weibull distribution whose scale decreases as (area × thickness)^(−1/β). The paper gives no device areas, no Weibull statistics and no fit to such a law, and E_BD is flat above ~45 nm where a volume law would continue to fall. Alternatives not excluded: thickness-dependent flake quality, wrinkles or bubbles from the transfer, mechanical stress (hBN breakdown is stress-sensitive [C-004]), a field distortion by interface layers, and a thickness-dependent electrode contact. Refs [25]–[27] were not opened (C-011, C-010, C-009). Strongest reading: the direction of the trend (thicker, weaker) is what a volume-scaling mechanism gives; the data do not test the mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 4
- **Would settle it:** E_BD distributions (Weibull) for several areas and thicknesses, with areas stated.
- **Summary:** The trend has the sign a volume-scaling model predicts; no scaling test is shown.

### C-05: Three leakage regimes

**Check.** Fig. 2c shows an I–V curve with a floor, a rise and a divergence, which is what is described. The inset plots log(I/E) against √E and colours three zones. In the "operating" zone (purple, √E < 0.68) the trace falls from ≈ 60 to ≈ 0.1 nA nm/V with increasing √E, then is noise-limited near 0.1 nA nm/V; a Poole–Frenkel law would rise with √E. The green zone has log(I/E) rising with √E, steeply and not clearly linearly. The text says the plot was made "to identify the underlying leakage mechanisms" but no mechanism is named; the colour boundaries have no stated rule. The regimes are therefore visible in one device; their boundaries (and so E_LC) depend on an undefined criterion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset, p. 4
- **Would settle it:** the stated numerical criterion for each boundary, applied to I–V curves for several devices, plus a temperature series to test Poole–Frenkel behaviour.
- **Summary:** The three regions are visible in one device; no rule defines them and no mechanism is identified.

### C-06: Low leakage current

**Check.** The evidence is Fig. 2c, one device. The current is below the 10 pA floor in the operating regime (floor not area-normalised); device area is not stated, so no current density can be given and no comparison with other dielectrics or a leakage target is possible. Earlier work reports < 10⁻⁴ A cm⁻² [C-001] and calculations give much smaller values [C-002]. The claim "low" is plausible and not quantified. A leakage floor is also not a leakage value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, p. 4
- **Would settle it:** leakage current density against field for several devices with areas stated.
- **Summary:** The example device leaks below the instrument floor; "low" is not quantified.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: none
