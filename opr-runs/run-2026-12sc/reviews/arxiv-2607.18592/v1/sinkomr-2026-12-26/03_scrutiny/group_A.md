# Group A: Devices and calibration

### A-01: Ti adhesion layer is not superconducting

**Check.** 1 nm Ti under 10 nm Au. In a thin-bilayer (Cooper-limit) estimate the Ti pairing is diluted by about d_Ti/(d_Ti+d_Au) = 1/11, which puts its Tc far below the 17 mK measurement (order-of-magnitude argument, assuming transparent interface and similar densities of states). [42] is on Ti/Au sensors [C-019] (title confirmed by record only; not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 1 nm Ti layer under 10 nm Au is not expected to superconduct at 17 mK.

### A-02: Array transition depends on spacing

**Check.** Fig. 1a shows zero resistance below about 0.7 K. Spacing dependence is established for these arrays [C-012]; this paper shows one spacing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; C-012
- **Summary:** Fig. 1a shows the array transition; spacing dependence is prior work.

### A-03: Currents stay below the critical currents

**Check.** The ~100 µA and ~20 µA values are attributed to [29]. The arXiv version of [29] [C-001], searched in full, gives neither, and its devices differ (390–540 nm spacing, 125 nm islands, against 490 nm and 70 nm). The published version was not opened, so the numbers may be there. No measurement of this device critical current is shown (P-18).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3; C-001
- **Would settle it:** Critical current of the measured device at the working temperature.
- **Summary:** The quoted critical currents are not in the preprint of [29], whose devices also differ.

### A-04: Field to filling conversion

**Claim (verbatim).** "The maximum magnetic field used was 8.5 mT, which corresponds to a filling factor of f = 0.525." (Results, p.4)

**Internal evidence.** Recomputed. Island lattice parameter a = 260 + 490 = 750 nm (stated). Area of one triangular plaquette: (√3/4)a² = 0.4330 × (7.5×10⁻⁷ m)² = 2.436×10⁻¹³ m². Field for one flux quantum: B1 = Φ0/A = 2.068×10⁻¹⁵ Wb / 2.436×10⁻¹³ m² = 8.49 mT. So 8.5 mT gives f = 1.00, not 0.525. Per two-triangle unit cell it gives f = 2.0. f = 0.525 at 8.5 mT needs a plaquette of 1.28×10⁻¹³ m², that is a ≈ 543 nm, close to the 550 nm supplementary device.

**Literature.** [29] [C-001] states f = 1 at 115 G for a 390 nm edge-to-edge array (a = 650 nm). The per-plaquette formula gives 11.3 mT, which matches, so that convention is the one in use.

**Alternatives.** The value 8.5 mT may be the f = 1 field (then the maximum was about 4.5 mT), or the figures may come from a different device. The dips at f ≈ 0.50 and 0.26 (Fig. 1c) indicate that the plotted f axis itself is roughly right for a triangular array, which favours a wrong field value in the text.

**Standard practice.** Geometry, field calibration and offset should be stated (P-5, P-19). Low-current dips sit at 0.262 and 0.175 rather than 0.250 and 0.167, while the 0.5 dip is at 0.50; no calibration or offset is described.

**Strongest reading.** The f axis is consistent with its own commensurability dips to about 0.01; the stated 8.5 mT is not consistent with f = 0.525 for the stated geometry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp.2 and 4 (geometry and field); C-001
- **Would settle it:** The applied field at f = 0.5 and the measured island spacing of the main device.
- **Summary:** For a 750 nm lattice 8.5 mT is f = 1.0, not 0.525.

### A-05: Prior imaging by Φ0-MFM

**Check.** Naibert et al. [C-007], read as arXiv:1705.08956, images and controls vortices in triangular Nb-island arrays on Au and probes the response to a bias current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** [20] reports Φ0-MFM imaging of vortex dynamics in such arrays.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
