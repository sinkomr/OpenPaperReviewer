# Group G

### G-01: Control of the field-free SDE

**Claim (verbatim).** "we demonstrate precise control of the field-free superconducting diode effect in epitaxial [111]-oriented A1-CoPt/Nb heterostructures" (Abstract)

**Internal evidence.** Orientation and magnetization choose the sign and presence of the zero-set-field diode (C-05, E-05). In Fig. 2 the zero-field value sits on an Ic(H) pattern centred near -4 Oe (C-04), after a +1 T initialization. Fig. 5c,e answer the obvious worry for the 0° device: after room-temperature current writing with no applied field, ΔIc is +1.23, +1.31, +1.32, +0.89 mA (mean +1.19) and -0.92, -1.05, -1.03, -1.20 mA (mean -1.05). The part that does not reverse is (1.19 - 1.05)/2 = 0.07 mA against a reversing part of 1.12 mA.

**Literature.** Remanent fields of superconducting magnets are history dependent and can matter near zero [C-007].

**Alternatives.** Magnet remanence or trapped flux. Neither follows the write current, and warming to 300 K releases trapped flux, so neither produces the Fig. 5e reversal.

**Standard practice.** A zero-field calibration would still be expected (P-8). The single trace of Fig. 5c gives about +1.6 and -0.65 mA, less symmetric than Fig. 5e, and current writing is shown only at 0°. "Precise" is not quantified.

**Strongest reading.** A diode is observed with no field applied, whose sign follows orientation and, for the 0° device, the current-written magnetization.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a-h, 5c,e; C-007
- **Summary:** Orientation and current-written magnetization control a diode with no applied field; field calibration remains a caveat.

### G-02: Magnetic point group relation

**Check.** Figs. 2 and 5c,e give the three behaviours listed: finite on low-symmetry axes, small on mirror axes, reversal by 60° and by magnetization (C-05, E-03, E-05). Amplitudes are not equal within the pattern, without stated uncertainties.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated sign and zero relations are observed.

### G-03: Common crystallographic origin with SOT switching

**Check.** Figs. 1e and 2i share zeros and signs. A shared symmetry is required of any two responses of this point group, so this shows a common symmetry origin, which is what is claimed, not a common mechanism [C-002].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matching sign patterns are shown.

### G-04: Symmetry as a design degree of freedom

**Check.** The orientation dependence (C-05, C-07) shows that Hall-bar direction selects the diode in this bilayer. Generality to other materials is outlook.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Orientation selects the effect in the system studied.

### G-05: Scalability and CMOS compatibility

**Check.** No demonstration: epitaxy on single-crystal MgO(111) at 325 °C, orientation-specific patterning, writing at 300 K and reading at 5.4 K. The wording 'potential' hedges but no evidence is offered. Marked not headline: the abstract's central results do not depend on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods; p. 18
- **Would settle it:** Growth on a CMOS-compatible substrate with a buffer and uniformity data.
- **Summary:** No evidence of integration or scaling is presented.

## Group G summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
