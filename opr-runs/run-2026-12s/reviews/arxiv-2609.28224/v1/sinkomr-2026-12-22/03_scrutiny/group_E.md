# Group E: Interpretation, comparison and significance

### E-01: Active speed control

**Check.** The delay of the fringes moves with V_L by many ps (Fig. 3b,c right), a direct observation that does not use v_p2D or Eq. (9). The two segments (10 and 30 µm) form a 40 µm channel. What is controlled is a collective charge (plasmon) pulse.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-003
- **Summary:** Gate voltage visibly delays the gate-sensitive fringes, independent of the velocity model.

### E-02: 4 ps duration in waveguide

**Claim (verbatim).** "a temporal duration as short as 4 ps in a quasi-one-dimensional electron waveguide" (Abstract)

**Internal evidence.** The duration (4.3 ps) is extrapolated for the pulse in the coplanar waveguide before the ohmic contact, on an identical sample at 300 K. The text says it 'is expected to remain the same' on cooling. No width is measured after injection through the contact or along the 2DEG; the derivative maps show ridges several ps to about 10 ps wide, which are not a calibrated pulse width.

**Literature.** In a closely similar circuit, a 1.5 ps input emerged about 9 ps wide after a 73 µm 2DEG, attributed mainly to plasmon dispersion [C-001].

**Alternatives.** Contact capacitance and dispersion can lengthen the pulse; nothing shown excludes it.

**Strongest reading.** Plasmons are launched by a pulse of about 4 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.2; paper: SI II.D; C-001
- **Would settle it:** Time-resolved transmitted pulse width at 4 K after the 2DEG, or a sampling point inside the mesa.
- **Summary:** About 4 ps is measured for the launch pulse in the CPW at 300 K, not in the waveguide.

### E-03: Injection

**Check.** The launch pulse is short (A-05) and part of it traverses the device (B-01, B-03). The electron number per pulse is not given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: Fig. S13
- **Summary:** Short pulses are launched and a gate-sensitive signal traverses the device.

### E-04: Platform

**Check.** Figs. 3 and S13 show on-chip generation and sampling of a gate-controlled signal through the split-gate channel.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. S13
- **Summary:** Generation, gate-defined guidance and detection are all shown.

### E-05: 1D propagation signatures

**Check.** The channel (about 300 nm) is much narrower than the plasmon wavelength (several µm), where 1D dispersion is linear [C-005], and delays respond to the gate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-005
- **Summary:** Gate-tunable delays in a sub-wavelength-wide channel fit 1D plasmon propagation.

### E-06: Wavepacket shorter than device

**Check.** Calculation: v·t_FWHM = 7 µm in the 1D channel (1.7×10^6 m/s, 4.3 ps) and 56 µm in the ungated 2DEG (1.3×10^7 m/s); broadened as in [C-001] (9 ps) it would be about 15 and 115 µm. So it is established for the narrow segments only approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; C-001
- **Would settle it:** Measure the width after propagation.
- **Summary:** True for the 100 µm mesa only if dispersion stays modest; extent in the 2DEG is not measured.

### E-07: Fifteen times shorter

**Check.** 70/4.3 = 16.3 but 52/4.3 = 12.1. The Fig. 4 inset also places this work near 300 GHz, which is 1/3.4 ps (the source pulse), not 1/4.3 ps = 233 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** Correct the factor and the inset abscissa.
- **Summary:** 52/4.3 is 12; only the 70 ps comparison exceeds 15.

### E-08: Pulse width raises velocity

**Claim (verbatim).** "This strong reduction in pulse width leads to a significantly higher plasmon velocity in our device compared to earlier measurements." (p.4)

**Internal evidence.** The inset compares v/vF across three devices with different G (10, 20, >20), depth and gate geometry. Pulse width is not varied here.

**Literature.** The earlier studies differ in wire geometry and density [C-002, C-003]. One of them remarks that speed tends to fall for longer pulses in its cavity device [C-002], which is not a controlled test of this comparison.

**Alternatives.** Gate capacitance, width, density and the borrowed v_p2D each affect v/vF and none is controlled. The earlier devices had more channels (G = 20 and >20), which would favour higher speed there, so channel number alone does not explain the difference; that does not isolate pulse width.

**Strongest reading.** The extracted v/vF is higher than in two earlier devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 inset; C-002; C-003
- **Would settle it:** Vary the pulse duration on this device at fixed gates.
- **Summary:** Different devices and channel numbers are compared; pulse width is never varied.

### E-09: Screening argument

**Claim (verbatim).** "at higher frequencies the plasmonic excitation is less efficiently screened by the electrostatic gates, resulting in velocities approaching 1 × 107 m s−1" (p.4-5)

**Internal evidence.** Calculation with Eq. (8), d = 100 nm: at 230 GHz and v = 1.7×10^6 m/s, k = 8.5×10^5 m^-1 and kd = 0.085; at 19 GHz kd = 0.007. The velocity at 230 GHz is about 4% below the kd → 0 value: screening is still essentially complete and the small correction lowers v. The measured velocities are also 6 times below 1×10^7 m/s.

**Literature.** One of the two cited works [C-006] concerns quantum Hall edge magnetoplasmons, not zero-field 1D plasmons; the other's abstract does not state such a velocity [C-005].

**Strongest reading.** Plasmons much faster than here exist without gates, which is not this regime. Eq. (8) is a top-gate formula and the channel here lies in the gap of a split gate, so the size of the screening is approximate.

**Severity.** The argument is offered only to rationalise E-08 (p.4-5: "This can be rationalised through two complementary arguments"). The Abstract, Fig. 4 velocities and Discussion (p.5) do not use it; removing it changes no result. The weakness of the comparison itself is E-08.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. (2), (8); C-006
- **Would settle it:** Evaluate the dispersion at the experimental k and d.
- **Summary:** The paper's own gated dispersion changes by about 4% at these frequencies, and downward.

### E-10: Order-of-magnitude bandwidth

**Check.** 52-70 ps against 4.3 ps at launch is a factor 12-16; the bandwidth inside the waveguide is not measured (E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4; C-002
- **Summary:** Launch pulses are 12 to 16 times shorter than the cited GHz work.

### E-11: First device

**Check.** A short search found earlier 2D (not 1D) integrated circuits [C-001] and GHz 1D work without integrated sources [C-003], and no earlier integrated 1D device. That is not an exhaustive search.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction
- **Would settle it:** Systematic literature survey.
- **Summary:** Priority cannot be established from a limited search.

### E-12: Interferometry capability

**Check.** The source provides short launch pulses; duration and coherence at the device are not measured (E-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2
- **Would settle it:** Pulse width inside the device and an interference measurement.
- **Summary:** A few-ps source is integrated; few-ps excitations inside the device are not shown.

### E-13: Route to flying qubits

**Check.** The speed control is a step. Coherence, single-electron excitation, duration in the device and ballistic transport at these energies are not examined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4
- **Would settle it:** Coherence and single-electron measurements.
- **Summary:** Speed control is shown; coherence, charge number and ballisticity at THz are not.

### E-14: Data deposit

**Check.** No record can be located from 'XXXXXXXX'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data availability
- **Would settle it:** Give the DOI and include the raw I(τ, V) data.
- **Summary:** The accession code is a placeholder.

## Group E summary

- Verdicts: 5 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
