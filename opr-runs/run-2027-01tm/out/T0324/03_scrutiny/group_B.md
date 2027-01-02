# Phase 3: Group B: Transport and impedance measurements

### B-01: exceptional scattering

**Claim (verbatim).** "These devices exhibit exceptionally strong domain wall scattering" (Abstract)

**Internal evidence.** Deposited data: 1.64 uOhm cm of 31.45 uOhm cm at B = 0, 5.2 % [C-012]. That part is solid.

**Literature.** The comparison with conventional ferromagnets rests on Supplementary Note 11.

**Alternatives.** None needed for the measured value.

**Standard practice.** A comparison table with conditions; not visible here. (P-6)

**Strongest reading.** DW-related resistivity of about 5 % of the total.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; p. 5
- **Would settle it:** Supplementary Note 11.
- **Summary:** The 5 % wall resistivity is shown; the comparison that makes it exceptional is in Supplementary Note 11, not seen.

### B-02: wall resistivity

**Check.** Deposited data [C-012] give 1.64 uOhm cm above the background at B = 0 on 31.45 uOhm cm (5.2 %). The B^2 background and fit window carry no uncertainty (P-2); curves are symmetrised between sweeps, unstated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e; C-012
- **Summary:** Recomputed from the deposited data: 1.64 of 31.45 uOhm cm.

### B-03: out-of-phase anomaly

**Claim (verbatim).** "A bell-shaped anomaly below Bd , as well as the absence of the signal above TC" (p. 5, Fig. 2f)

**Internal evidence.** Deposited data [C-012]: Im = -0.168 uOhm cm at B = 0, -0.006 at 0.13 T; 8 K trace zero within 0.004 uOhm cm. Fig. 3f repeats the shape at three tilt angles. This is the signal the abstract calls pronounced.

**Literature.** No outside source needed.

**Alternatives.** Origin is judged in B-04.

**Standard practice.** 8 K and high-field nulls are the right controls (P-3). One device; 'up' and 'down' curves are symmetrised. (P-3)

**Strongest reading.** An out-of-phase 1f signal exists at 3.7 K where wall resistance exists.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f; C-012
- **Summary:** Deposited data show -0.17 uOhm cm at zero field and null within noise at 8 K and above Bd.

### B-04: EEF from wall motion

**Claim (verbatim).** "we demonstrate that the dissipative motion of domain walls under oscillatory current excitation generates an emergent electric field." (Abstract)

**Internal evidence.** Im follows the wall resistivity as field and tilt change (Figs. 3e,f, 4), vanishes at 8 K and above Bd (Fig. 2f). The wall imaging is at 2 K on a thicker device; transport is at an estimated 3.7 K, where bulk NdAlSi is in a 145 nm modulated incommensurate state [C-001], so the texture carrying the signal is not the imaged one by demonstration.

**Literature.** Im proportional to -omega with finite Re does not by itself imply an inductive response; it is also the form of a resistor-capacitor circuit [C-003]. Time-varying Joule heating can give apparent current-nonlinear out-of-phase signals in such measurements [C-004]; how much of the reported signals it explains is disputed [C-013, C-014]. Theory for spiral magnets allows either sign depending on pinning [C-010].

**Alternatives.** (a) Stray or contact capacitance: a field-independent phase was subtracted; a wall-dependent one is not bounded. (b) Heating: addressed in Supplementary Note 9, not seen. (c) Spin-orbit torque: ED Fig. 3, not seen. (d) Incommensurate-modulation dynamics at 3.7 K: not discussed.

**Standard practice.** Frequency and current dependence of Im in the same device, and a second device, would be expected. ED Fig. 4 is said to show the sign over a range; its image was not seen. (P-4, P-6, P-10, P-11)

**Strongest reading.** An out-of-phase voltage that tracks the domain-wall resistance, consistent with an emergent field from pinned walls.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, p. 20; C-001; C-003; C-004
- **Would settle it:** Im rho(f, j) and the 3f voltage of the transport device at T < 3.3 K, with a dummy device.
- **Summary:** A wall-correlated out-of-phase signal is shown; its origin as an emergent field from dissipative wall motion is not isolated from heating or circuit effects.

### B-05: resistivity as wall measure

**Check.** Fig. 3d (2 K, MFM device) and Fig. 3e (transport device) share the bell shape and vanish near Bd. The proportionality is assumed, not calibrated, and the two devices differ; adequate for a qualitative proxy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Summary:** Wall length and wall resistivity have the same bell shape and vanishing field.

### B-06: Cole-Cole analysis

**Claim (verbatim).** "The dissipative nature of this response is demonstrated by Cole-Cole analysis in Supplementary Fig. 2 and Supplementary Note 5" (p. 7)

**Internal evidence.** Nothing in v1's main text shows frequency dependence of Im.

**Literature.** A Cole-Cole shape needs care: a Debye-type dispersion is also what an RC circuit gives [C-003], and Joule heating gives a dissipative-looking trajectory of its own, which [C-004] tells apart by its form and the third harmonic.

**Alternatives.** As in B-04.

**Standard practice.** Data shown in the main text for the key mechanism. (P-10)

**Strongest reading.** No statement possible.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Supplementary Note 5 and Fig. 2 with the frequency data.
- **Summary:** The model-independent evidence for dissipation is in supplementary material not obtained.

### B-07: sign over f and j

**Check.** The published caption [C-011] says the sign is negative over all explored frequencies and currents on Device C. The data and ranges were not seen, and the deposited source data do not include this figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; C-011
- **Would settle it:** Extended Data Fig. 4 with its ranges.
- **Summary:** The figure is not in v1 and its image was not obtained; only a published caption was read.

### B-08: heating excluded

**Claim (verbatim).** "We exclude contributions to Im ρxx from temperature oscillations in Supplementary Fig. 3 and Supplementary Note 9 [24, 37]." (p. 6)

**Internal evidence.** Main text gives no 3f data, current dependence or thermal estimate.

**Literature.** Heating-induced apparent AC impedance is a recognised concern [C-004], and its weight in earlier emergent-inductance data is disputed [C-013, C-014].

**Alternatives.** Not excluded by anything visible, though the 17 Hz drive and small thermal time constants of a FIB lamella make a large thermal phase lag unlikely (judgement).

**Standard practice.** 3f voltage and current dependence are the usual tests. (P-11)

**Strongest reading.** No statement possible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6; C-004
- **Would settle it:** Supplementary Note 9; 3f and current-dependent data.
- **Summary:** The heating exclusion is entirely in unseen supplementary material.

### B-09: spin-orbit torque control

**Check.** The published caption [C-011] reports similar Im in a geometry where spin-orbit torque vanishes. The data were not seen. If as described, it is a useful control.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 21-22; C-011
- **Would settle it:** Extended Data Fig. 3.
- **Summary:** The control-device data are not in v1 and were not obtained.

### B-10: scattering theory

**Check.** [C-009] reports a large domain-wall magnetoresistance in ferromagnetic Weyl semimetals from helicity mismatch (numerics, idealised system). The claim asserts only consistency, not a quantitative test, and is acceptable as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-009
- **Summary:** Theory predicts large wall magnetoresistance in Weyl semimetals; only consistency is claimed.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07
- Registry changes made in this phase: none
