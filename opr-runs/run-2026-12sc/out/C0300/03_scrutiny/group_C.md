# Phase 3: Group C, Out-of-plane hysteresis

### C-01: Magnetic history controls state

**Claim (verbatim).** "the superconducting state is strongly influenced by the magnetic history of the nickel contacts" (Abstract)

**Internal evidence.** Zero-field-crossing shift of ±45 mT in all devices (Figs. 1e, 2); the fitted minimum moves monotonically with the set field and saturates beyond about 0.4 T (Figs. 4b, S3).

**Literature.** LAO-STO alone shows magnetic hysteresis with superconductivity, at much smaller fields of order 0.01-0.02 T in the reports opened [C-005], [C-006].

**Alternatives.** Remanence of the superconducting magnet is not addressed; no reference measurement is shown. Its usual size is a few mT (recalled, not checked), far below 45 mT. Intrinsic interface magnetism is not excluded as a contributor.

**Standard practice.** A sister device with non-magnetic electrodes in the same magnet (P-5) would be the direct control; here it is a strong note rather than a condition of the verdict.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4b, S3; C-005; C-006
- **Summary:** The history dependence is large, repeats in three devices and follows the turning field up to a saturation near 0.4 T, as a magnet on the chip would.

### C-02: Minima at ±45 mT

**Claim (verbatim).** "the resistance minimum does not occur at zero magnetic field but instead at finite fields of ±45 mT for all three devices" (Results, p. 3)

**Internal evidence.** Fig. 1e minima of devices 2 and 3 sit on the ±45 mT lines; device 1's flat bottom spans about −70 to −20 mT.

**Literature.** No outside value applies.

**Alternatives.** Magnet offset (see C-01).

**Standard practice.** An uncertainty per device (note).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 2
- **Summary:** Seen directly in the data for all three devices, though no uncertainty is given and device 1 has a broad flat minimum.

### C-03: Why the T drop is smaller

**Claim (verbatim).** "This also explains why the decrease in resistance upon lowering the temperature with Bz = 0, as shown in figure 1(d), is less pronounced than the resistance variation observed as a function of magnetic field" (Results, p. 3)

**Internal evidence.** Field variation versus thermal drop: device 1 0.12 vs 0.11 kΩ (equal within reading error); device 2 1.1 vs 0.055 kΩ; device 3 0.55 vs 0.30 kΩ. For device 2 even the zero-field points of Fig. 1e lie about 0.4 kΩ below normal, seven times the thermal drop. The magnetic history of the Fig. 1d cooldown is not stated.

**Literature.** Not applicable.

**Alternatives.** Different cooldowns or excitation levels; Fig. S2 minima (1.18, 0.94 kΩ) also differ from Fig. 1e (1.5, 1.05 kΩ).

**Standard practice.** State histories and cooldowns.

**Strongest reading.** Devices 2 and 3 show a larger field than thermal variation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. 1e
- **Would settle it:** R(T) at the compensation field and at zero field after stated histories.
- **Summary:** The inequality fails for device 1 and the size of the mismatch for device 2 is not explained by a remanent field.

### C-04: Same field, two states

**Claim (verbatim).** "For the same magnetic field of -45 mT, superconductivity can be present with a clear switching current" (Results, p. 3)

**Internal evidence.** Fig. S2 shows overlapping traces for up −45 mT and down +45 mT and a distinct trace for down −45 mT in devices 2 and 3; the Fig. 2a maps agree for device 1. Fig. 2d's legend is wrong (C-05).

**Literature.** Not applicable.

**Alternatives.** None beyond C-01.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, S2
- **Summary:** Fig. 2a and Fig. S2 show the two states and the mirror-image equivalence directly.

### C-05: Fig. 2d legend and caption

**Claim (verbatim).** "The blue and black curve show that drastically different superconducting states can be achieved at the same field, but with different sweeping directions. The blue and orange curve show that the same switching current" (Fig. 2 caption)

**Internal evidence.** Fig. 2d legend: black = down sweep at −45 mT, blue = down sweep at +45 mT. As labelled this says there is no history dependence at −45 mT, the opposite of the text. The dashed-line colours of Fig. 2a give black = +45 mT and blue = −45 mT.

**Literature.** Not applicable.

**Alternatives.** Legend swap.

**Standard practice.** Legends that match the text.

**Strongest reading.** The intended result is visible in Figs. 2a and S2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; paper: Fig. 2a
- **Would settle it:** A corrected legend and caption.
- **Summary:** As plotted, red and black coincide, blue is flat and there is no orange curve; the black and blue legend entries appear swapped.

### C-06: Map symmetry as written

**Claim (verbatim).** "The differential resistance maps reflect the symmetry R(Ibias, Bz) = R(Ibias, −Bz)" (Fig. 2 caption)

**Internal evidence.** The maps have their minimum at one sign of Bz.

**Literature.** Not applicable.

**Alternatives.** Omitted sweep-direction labels.

**Standard practice.** Correct notation.

**Strongest reading.** R_up(I, Bz) ≈ R_down(I, −Bz).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 2a-c
- **Would settle it:** A corrected caption.
- **Summary:** Each map is strongly asymmetric in Bz; the symmetry holds only between opposite sweep directions.

### C-07: Ic modulation from inhomogeneity

**Claim (verbatim).** "We attribute these modulations to the intrinsic inhomogeneities in the LAO-STO 2DEG" (Results, p. 3)

**Internal evidence.** Side lobes are periodic-looking in devices 2 and 3 (Fig. 5c especially); no period analysis.

**Literature.** [31] abstract does not address modulation [C-004]; full text not opened; [35] is not a work.

**Alternatives.** Interference between parallel paths, Fraunhofer-type interference in a junction, or domain stray fields.

**Standard practice.** A period-versus-geometry analysis.

**Strongest reading.** The modulation is observed; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b,c; C-004
- **Would settle it:** Field periods compared with flake and gap areas for each field axis.
- **Summary:** No measurement here tests the attribution, and one of the two references is a placeholder for unpublished analysis.

### C-08: Irregular switching from domains

**Claim (verbatim).** "Experimentally, this behavior is consistent with the irregular switching current as function of Bz observed for device 1" (Results, p. 3)

**Internal evidence.** Irregular structure is visible in Fig. 2a.

**Literature.** Domain-wall stray fields suppress Tc in Nb/Ni stripes [C-007], a different superconductor and geometry.

**Alternatives.** Flake inhomogeneity, which the paper itself invokes for devices 2 and 3.

**Standard practice.** Magnetic imaging would be needed to assert the cause.

**Strongest reading.** Compatible with, not evidence for, domain walls.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 2a; C-007
- **Summary:** As a statement of consistency it holds, though it does not single out domain walls.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
