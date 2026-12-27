# Group C: Magnetic state and DFT

### C-01: Out-of-plane Néel vector below the edge

**Claim (verbatim).** "excitation below the ligand-to-metal charge transfer (LMCT) gap preserves an out-of-plane Néel vector in CrPS4" (Abstract; p. 8)

**Internal evidence.** No measurement of the magnetic structure is reported; the orientation is inferred from the XA helicity difference it is then used to explain.

**Literature.** Equilibrium CrPS4 is out-of-plane A-type (C-017), so the dark state is plausible. But [6], cited for the light-induced change, reports that below-edge excitation stabilizes a spin-spiral or skyrmion texture (C-003), not an unchanged collinear state; the paper does not mention this. [6] used CW light at 1.8 K.

**Alternatives.** The preparation under pulsed light is unknown; surface domains and layer parity are not stated.

**Standard practice.** Magneto-optical or other direct magnetometry under each pulse condition (P-12).

**Strongest reading.** In equilibrium, A-type CrPS4 is out-of-plane (p. 4; p. 10, "In the absence of doping, the easy axis is near c axis"; C-017), and below-edge light is not expected to photodope it much. That the state is preserved under these pulses was not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 10; C-017; C-003
- **Would settle it:** Magnetic readout (field-dependent XM polarization or NV/MOKE) under the same pulsed excitation.
- **Summary:** Out-of-plane order is the established equilibrium state; its preservation under 695 nm pulses is not measured, and the companion work describes added spin textures.

### C-02: In-plane rotation above the edge

**Claim (verbatim).** "Excitation above the LMCT gap extinguishes the polarization gap, indicating a rotation of the Néel vector to in-plane." (Abstract; p. 8)

**Internal evidence.** Only the absence of the helicity difference at 4.2 K, plus DFT. Density estimate: per pulse at 532 nm, fluence F = 0.66 pJ / (3.73×10^-19 J) / 3.66×10^-9 cm^2 = 4.8×10^14 cm^-2; n(Cr) = 4 / 486 Å^3 = 8.2×10^21 cm^-3. Upper bound δ = F·α/n(Cr), with every absorbed photon leaving one electron: α = 10^4, 10^5, 5×10^5, 10^6 cm^-1 give δ = 6×10^-4, 6×10^-3, 0.03, 0.06 e/Cr. The DFT turn is at 0.13; reaching it needs α ≈ 2×10^6 cm^-1. α is not given. The 26 ns pulse spacing exceeds the measured XM decay (< 4 ns), arguing against build-up, unless long-lived traps exist.

**Literature.** [23] predicts reorientation near 0.17 e/f.u. with Li intercalation (C-007). [6] suggests in-plane rotation from a vanishing polarization in field data (C-003).

**Alternatives.** Loss of valley preparation at high excess energy (C-014); paramagnetic-like heating; any loss of the XA contrast.

**Standard practice.** A vanished signal does not fix a direction (P-12). The DFT treats added electrons, not electron–hole pairs.

**Strongest reading.** DFT shows that sufficient electron doping would favour an in-plane axis; the experiment does not show that it happens.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3; Methods p. 16
- **Would settle it:** Direct magnetometry under 532 nm pulses, and the absorbed carrier density from the flake absorption.
- **Summary:** A vanished contrast does not show reorientation, and the estimated carrier density falls short of the calculated threshold.

### C-03: LMCT alters magnetic interactions

**Check.** [17] (preprint) studies ligand covalency in field-driven transitions with X-ray spectroscopy and calculations, not photo-excitation (C-004). The abstract of [22] reports spin–phonon coupling by Raman (C-006). Neither source, as read, shows photo-induced change of the interactions; [6] claims it (C-003).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-006
- **Would settle it:** Cite a direct time-resolved magnetic measurement on CrPS4.
- **Summary:** [17] and [22] support ligand-mediated magnetism, not its change by light.

### C-04: Companion report of rotation

**Check.** The preprint of [6] states that the loss of spin-polarized transfer suggests photo-doping rotates the Néel vector in-plane (C-003). It is by overlapping authors and is itself an inference, not independent confirmation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cited work does propose this rotation, as an inference.

### C-05: DFT easy-axis change

**Check.** Fig. 3a shows Ea−Ec falling from +40 µeV/Cr to zero near δ = 0.13 and negative beyond; [23] finds a consistent trend (C-007). The U dependence (Fig. S5) was not seen. The result concerns rigid doping at fixed structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-007
- **Summary:** Shown by the calculation as stated, within its rigid-doping model.

### C-06: DFT interlayer coupling

**Check.** Fig. 3b shows EAFM−EFM negative (about −1.8 meV/Cr near δ = 0.15) at the turnover.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Follows directly from the plotted calculation.

### C-07: Gap comparison for U

**Check.** [28] (arXiv) reports a 0.86 eV tunneling gap in the magnetic state (C-008); it also notes this is below the optical gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Matches the cited measurement.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
