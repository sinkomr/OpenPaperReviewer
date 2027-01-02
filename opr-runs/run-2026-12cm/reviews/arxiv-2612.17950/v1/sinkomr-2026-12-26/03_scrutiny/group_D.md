# Phase 3: Group D

### D-01: Radiation resistance explains only part

**Claim (verbatim).** "The higher photovoltage of the slot-coupled structure is due only in part to its high radiation resistance." (Abstract)

**Internal evidence.** Using Fig. 3A and Eq. (1) at 170 GHz, q ratios are 1.9 (#1/#3) and 1.2 (#2/#3), against measured 37 and 8.8; at 160 GHz q(#2/#3) is 0.75.

**Literature.** No outside source needed.

**Alternatives.** Device-to-device differences in rectification may account for much of the rest (A-04).

**Standard practice.** Separating the factors needs matched rectifiers (P-5).

**Strongest reading.** Within the simulated impedances, impedance matching cannot account for more than a factor of about 2 of the measured ratios.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 3A, Fig. 2C
- **Summary:** Simulated mismatch factors are far smaller than the measured ratios.

### D-02: Directivity as the cause at equal resistance ratio

**Claim (verbatim).** "Even at the same ratio of rectifier resistance to antenna resistance, the slot-coupled detector has a higher response because the slot antenna has greater directivity toward the substrate." (Abstract; p. 2; conclusion p. 4–5)

**Internal evidence.** No device pair has the same ratio: 4.8 and 6.3 at 170 GHz for the pair compared. The conclusion says "nearly equal", which is fair for this pair in that their q values differ by only 1.2. The comparison rests on the model, where at 170 GHz q ratio 1.21 times D ratio 3.1 gives 3.8, against 8.8 measured; at 160 GHz 1.2 against 10; below about 145–157 GHz the model says the bow-tie wins while the slot wins in the data (C-09).

**Literature.** [C-005] finds residual carrier density, a rectifier property, decisive for graphene PTE detector performance.

**Alternatives.** Rectifier differences (A-04): same-antenna devices #1 and #2 differ 3–6×. Gate voltage, lens alignment and substrate leakage in #1 are also not excluded.

**Standard practice.** An experimental test would hold the rectifier fixed and match R/ReZ_A (P-5, P-6).

**Strongest reading.** In simulation the slot's larger D toward the substrate raises the coupling of #2 over #3 by about 3 near 170 GHz. That directivity causes the measured advantage is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2C, 3B, 3C; C-005
- **Would settle it:** Identical rectifiers on the two antennas at equal R/ReZ_A, with calibrated responsivity.
- **Summary:** The model favours the slot by directivity near 170 GHz but explains under half of the measured ratio and fails elsewhere.

### D-03: Experimental validation of the slot design

**Claim (verbatim).** "we have proposed and experimentally validated a high-impedance slot antenna design for graphene sub-terahertz detectors." (Conclusion, p. 4)

**Internal evidence.** Two slot devices and one bow-tie device show higher slot photovoltage above about 115 GHz. No antenna impedance or pattern is measured, no responsivity is given, and simulation and data disagree (C-09). The design is not validated against its own model.

**Literature.** The Fig. 1 caption says the slot chip carries the metal sections used in the earlier study [C-001], whose slot layout looks the same. That study shows the responsivity largest at about 130–150 GHz and a calculated input resistance peaking near 130 GHz, against a simulated resonance at 170 GHz here; the paper does not explain this. (The measured spectra are not like for like: this paper's are photovoltages not divided by source power. Whether the device or dimensions are identical is not stated.)

**Alternatives.** Better rectifiers on the slot chips could give the same result (A-04).

**Standard practice.** Validation would compare measured and predicted response spectra, with replicates (P-7, P-12).

**Strongest reading.** Rectifiers in this slot layout gave 10–40 times the photovoltage of one bow-tie device near 150–200 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C, 3C; C-001
- **Would settle it:** Matched rectifiers, several devices, and a model that reproduces the slot spectrum.
- **Summary:** A high-response slot device is shown; the antenna design itself is not validated.

### D-04: Photothermoelectric mechanism

**Claim (verbatim).** "It relies on asymmetric carrier heating by the radiation producing zero-bias photovoltage through the photothermoelectric effect." (p. 1; p. 2)

**Internal evidence.** A zero-bias voltage with fixed sign is shown. No gate, power or temperature dependence tests the mechanism.

**Literature.** [C-007] shows PTE from contact asymmetry in another device; [C-001] models PTE at the toothed contact.

**Alternatives.** Resistive self-mixing, contact-junction rectification and, for #1, rectification through the damaged oxide give a zero-bias voltage too.

**Standard practice.** Gate-dependence against thermopower (P-16).

**Strongest reading.** PTE is the expected mechanism from earlier work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1–2; C-007; C-001
- **Would settle it:** Photovoltage against gate voltage and power, compared with dR/dVg-based thermopower.
- **Summary:** Mechanism is assumed, not tested; antenna comparison does not depend on it.

### D-05: Applicability to other materials

**Claim (verbatim).** "The proposed antenna design can also be applied to other two-dimensional and thin-film materials with high sheet resistance" (p. 5)

**Internal evidence.** No measurement or calculation on another material.

**Literature.** The cited works concern those materials, not this antenna on them.

**Alternatives.** Not applicable.

**Standard practice.** Present as an outlook.

**Strongest reading.** It is a reasonable prospect for loads of similar impedance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** A design calculation for one such material.
- **Summary:** Outlook without test.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
