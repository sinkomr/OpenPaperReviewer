# Phase 3: Group D, REBCO tape and ambient field

### D-01: REBCO signal size

**Claim (verbatim).** "the remnant supercurrent produced a magnetic field of approximately 5.5 nT" (p. 12, Fig. 5c)

**Internal evidence.** Two traces give about 5.7 nT; the annotation reads 5560 pT.

**Literature.** A dynamic range of ±5 nT is quoted for QZFM Gen-2 units [C-002]; third-generation units were measured linear within 2% only up to 2 nT peak to peak [C-001].

**Alternatives.** Compression of a zero-field sensor near saturation.

**Standard practice.** Stay in range or correct (P-27).

**Strongest reading.** A step of several nT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; C-001; C-002
- **Would settle it:** Repeat farther from the sensor, or calibrate linearity at 6 nT.
- **Summary:** The step is clear but lies beyond the ±5 nT range quoted for this sensor family, so its size is uncertain.

### D-02: Order of magnitude

**Claim (verbatim).** "more than an order of magnitude larger than that measured from the YBCO microcrystals" (p. 12)

**Internal evidence.** 5560/290 = 19 and 5560/170 = 33, but 5560/630 = 8.8 (Fig. 6d). Fields and distances differ between these.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Like-for-like comparison (P-16).

**Strongest reading.** The tape piece gives roughly 9 to 40 times larger signals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5c, 6d
- **Would settle it:** State which YBCO measurement is compared.
- **Summary:** 5560/630 = 8.8 against the largest YBCO value in the paper.

### D-03: Earth-field supercurrents

**Claim (verbatim).** "this technique detects pico-Tesla magnetic fields from supercurrents induced by the ambient Earth’s magnetic field in a millimeter-sized REBCO square disk" (Abstract)

**Internal evidence.** Three traces show a down-step of about 20 pT near 9 s on a rising background, opposite in sign to the 4 mT run. The size is plausible: linear scaling of 5.56 nT at 4 mT to 50 µT gives about 70 pT (an estimate assuming linearity, the same geometry and normal incidence).

**Literature.** Superconducting thin films cooled in ambient fields up to 60 µT trap vortices [C-003].

**Alternatives.** Stray field of the NdFeB magnets or other laboratory sources at the cooling position; magnetic material on the piece or holder. Neither is tested (P-6).

**Standard practice.** Vary or null the supposed cause (P-8).

**Strongest reading.** Cooling without a deliberately applied magnet leaves a small step, consistent in size with trapped ambient flux.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-d; C-003
- **Would settle it:** Cool in a measured, nulled field and with the piece flipped or the lab field reversed; the step should vanish or change sign.
- **Summary:** A reproducible 20 pT step is seen without an applied magnet, but the cooling field was neither measured nor varied.

### D-04: First observation

**Claim (verbatim).** "which marks the first observation of supercurrent induced by the ambient magnetic field" (p. 12)

**Internal evidence.** No survey is given.

**Literature.** Kapur et al. (June 2026) image vortices, which are circulating supercurrents, in circuits field-cooled at ambient-scale fields, and treat such trapping as a long-standing problem [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Priority claims need the prior literature (P-12).

**Strongest reading.** An OPM detection of it in a tape piece; no earlier report of that specific readout was found or excluded.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Remove the priority statement or restrict it to what is new.
- **Summary:** Flux trapped on cooling in ambient field has been imaged before and is a known design problem.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
