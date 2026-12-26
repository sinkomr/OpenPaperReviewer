# Phase 3: Group A

### A-01: No parasitic capacitance

**Claim (verbatim).** "The rectifier is free of parasitic capacitances" (p. 1)

**Internal evidence.** Nothing is measured or calculated. Every contact lies over a 300 nm-class oxide on a conducting Si back gate (p. 2), and in the slot samples one contact is a metal pad about 1 mm across (Fig. 1B). Estimate, assuming SiO2 thickness 300 nm (not stated here; stated for the same layout in C-001) and a 1 mm² pad: C = ε0·εr·A/d = 8.85e-12 F/m × 3.9 × 1e-6 m² / 3e-7 m ≈ 1e-10 F, about 0.1 nF to the substrate. Its effect depends on the substrate return path.

**Literature.** The cited earlier study [C-001] notes that parasitic effects can degrade response and that a too conductive substrate can shunt the line.

**Alternatives.** Pad-to-substrate capacitance, choke-line capacitance and contact-to-contact capacitance are not excluded by anything shown.

**Standard practice.** An S-parameter measurement or a simulated equivalent circuit would be expected (P-6).

**Strongest reading.** There is no gate-induced p–n junction or split-gate capacitor in series with the rectifier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-001
- **Would settle it:** A simulated or measured capacitance between the two contacts including the pads and back gate.
- **Summary:** Asserted only; large metal pads sit over a conducting back gate.

### A-02: H-shaped slot design

**Check.** Fig. 1B shows the pad with slots and the rectifier at the centre.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 1B.

### A-03: Sample stack

**Check.** Description is consistent with Fig. 1. The substrate resistivity (60 Ω·cm) differs from the about 100 Ω·cm stated for the similar layout in [C-001]; whether the chips are the same is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated and consistent with the figures.

### A-04: Antennas as the only difference

**Claim (verbatim).** "The antennas are the only intentional difference between the detectors." (p. 2)

**Internal evidence.** The paper's own Fig. 1 caption says sample #1 has multiple wedges and #2, #3 a single wedge; the micrographs show different channel shapes and sizes. #1 has a broken gate oxide and cannot be gated (p. 3). #2 and #3 have different resistances (2.1–2.7 against 0.3–0.65 kΩ) and separately optimized gate voltages.

**Literature.** No source needed.

**Alternatives.** The word "intentional" does not remove the difference: the contact geometry of #1 was evidently chosen. Each of these differences can change photovoltage per absorbed watt. The two slot devices, with the same antenna, differ by a measured factor of about 3–6 across 100–250 GHz (digitized #1/#2), against 1.1–2.4 in the model over 100–200 GHz (1.5–1.8 from 160 to 200 GHz).

**Standard practice.** A controlled comparison uses nominally identical rectifiers, several per antenna (P-5, P-12).

**Strongest reading.** The three devices share material type, lens, housing and optical setup, and #2 and #3, the pair on which the equal-ratio argument rests, both have a single wedge (Fig. 1 caption). For that pair the antennas are the only evident difference in design; their resistances and channels still differ. For #1 the contact design differs as well.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1A caption; p. 3; Fig. 2A, 2B
- **Would settle it:** Identical rectifiers on both antennas, at matched resistance, several of each.
- **Summary:** Holds at most for #2 against #3 by design; #1 has different contacts, and resistance and oxide state differ.

### A-05: Bow-tie dimensions

**Check.** Stated, consistent with Fig. 1B and its scale bar (end-to-end length about 1 mm from the 200 µm bar).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the micrograph.

### A-06: 50 Ω readout line

**Claim (verbatim).** "Together, the contacts form a transmission line designed to have an impedance of 50 Ω for readout of modulated signals, as discussed previously" (p. 2)

**Internal evidence.** No simulation or measurement of the line is shown here.

**Literature.** The main text of [C-001] describes a coplanar line with choke sections on this kind of slot antenna but states no 50 Ω line design.

**Alternatives.** Not applicable.

**Standard practice.** The impedance would be calculated or measured in one of the two papers.

**Strongest reading.** The contacts form a coplanar readout line, as in the earlier study.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The line design or an S-parameter measurement.
- **Summary:** Cited preprint shows the line but states no 50 Ω design in its main text.

### A-07: Sample #1 resistance

**Check.** Fig. 2A shows 1 kΩ as a dashed line; the breakdown is stated. The line is not a measured gate sweep.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated value, shown as a constant.

### A-08: Sample #2 resistance

**Check.** Read from Fig. 2A: 2.05–2.72 kΩ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plot.

### A-09: Sample #3 resistance

**Check.** Read from Fig. 2A: 0.33–0.67 kΩ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plot.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
