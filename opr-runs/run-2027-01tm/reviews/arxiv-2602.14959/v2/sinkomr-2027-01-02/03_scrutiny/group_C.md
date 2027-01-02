# Group C: Device A at 635 nm

### C-01: Raman axis assignment

**Check.** Fig. 2B shows a two-lobed pattern along a; Liu et al. assign the zigzag a-axis from the maxima of the 148 cm-1 A1 mode [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2B; C-011
- **Summary:** The 147 cm-1 polar plot has its maxima along the marked a-axis, which is the assignment rule of Ref. [32].

### C-02: Edge photocurrent independent of polarization

**Check.** Maps in Fig. 2E and F match in sign, extent and magnitude by eye, and reflection profiles coincide (Fig. S4D). Only two polarizations were taken; a ratio with uncertainty would be better.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E-F, S4
- **Summary:** The two maps and reflection profiles agree; no numerical ratio or uncertainty is given.

### C-03: Simulation agrees with maps

**Check.** The model reproduces negative current on the top contact and off-axis edge, positive on the bottom contact, none on the a-axis edge. The measured broad positive region inboard of the off-axis edge appears only as a small spot, and I(P1)/I(P2) is -1.03 against -1.26. No absolute current is predicted. The agreement is qualitative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2E-H, S7
- **Would settle it:** Absolute, beam-convolved simulation with line cuts over the data.
- **Summary:** Signs and edge locations agree; magnitudes are arbitrary units, the interior lobe differs and the edge-to-contact ratio is 18 % low.

### C-04: Roll-off indicates thermal diffusion limit

**Claim (verbatim).** "the device exhibits signal roll-off with increasing chopping frequency at the edge and electrode interface (Figure 2K-L) indicating that the temperature gradient cannot be maintained when the modulation speed exceeds the thermal diffusion time of the material." (Sec. C, pp. 6-7)

**Internal evidence.** Fits over 1-4 kHz give τ = 32 ± 1.6 and 31 ± 5.0 µs (Fig. 2K-L). For a film on a heat sink, τ ≤ ρ Cp t / G = 9450 × 170 × 130e-9 / 7.37e6 = 28 ns (Table S2). Adding 285 nm of SiO2 in series (κ ≈ 1.4 W/(m K), recalled value) gives about 70 ns. Lateral spreading only shortens it; the lateral healing length sqrt(κt/G) is 0.3-0.5 µm. A 32 µs vertical time would need G ≈ 7e3 W/(m² K), a thousandth of the tabulated value.

**Literature.** Lai et al. report a 27 µs response for TaIrTe4 at 10.6 µm [C-007]; agreement between two devices does not show that the time is thermal.

**Alternatives.** A bandwidth limit of the current input, preamplifier or cabling would give the same roll-off at both positions and both wavelengths, as observed (32 and 31 µs; 30 and 26 µs, Fig. S5). The paper states no input gain, bandwidth or reference measurement.

**Standard practice.** P-4, P-13: the instrument response is normally measured with a fast reference, and the time compared with the thermal model.

**Strongest reading.** The signal rolls off with a fitted system time constant near 30 µs. This is not evidence for or against a thermal origin. Minor because the 635 nm mechanism is concluded from edge selectivity, polarization independence and the model before this argument is added (Sec. C, p. 6; C-06), so deleting it leaves that conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2, Fig. 2K-L
- **Would settle it:** Repeat the sweep with a fast reference photodiode through the same electronics, and extend it beyond 10 kHz.
- **Summary:** The paper's own thermal parameters give a time constant of tens of nanoseconds, hundreds of times shorter than the fitted 32 µs.

### C-05: Fitted response times

**Check.** The single-pole fits follow the points (2πfτ reaches about 0.8 at 4 kHz). No instrument response was removed and no laser power is given for these sweeps; their I0 (288 pA at the contact) exceeds the map values of Fig. 2E-F at that contact (about 65-100 pA), unexplained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2K-L; Methods C
- **Would settle it:** Instrument response calibration.
- **Summary:** The fits are as shown, but they are uncorrected system time constants over a range where the signal falls only about 20 %.

### C-06: Dominant mechanism at 635 nm

**Claim (verbatim).** "These observations confirm that the dominant photocurrent mechanism is a transverse PTE effect." (Sec. C, p. 6)

**Internal evidence.** Current appears on the off-axis edge and not on the a-axis edge, independent of polarization at equal reflectance, as the anisotropic thermoelectric model predicts.

**Literature.** Wang et al. established this mechanism in TaIrTe4 at visible wavelength with current imaging and power dependence [C-008].

**Alternatives.** A second-order edge current would in general depend on polarization. Contact or doping thermoelectricity would not select the off-axis edge in this way.

**Standard practice.** P-12: no power dependence here; the prior work supplies it for other devices.

**Strongest reading.** As written for 635 nm; 'confirm' leans partly on earlier work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-008
- **Summary:** Edge selectivity by crystal orientation, polarization independence and the model together make a thermoelectric edge current the best account at 635 nm.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
