# Phase 3: group C, Critical current density

### C-01: exponential Jc(d)

**Claim (verbatim).** "Jc increased exponentially with decreasing dAlN and was fitted by Jc = K exp(−9.84dAlN /(nm))" (Sec. 3; Fig. 3)

**Internal evidence.** Digitizing Fig. 3 (ten points) and fitting ln Jc against d gives a slope of −9.84 ± 0.22 per nm, reproducing the paper. Points scatter by factors of 0.68 to 1.39 about the line. No uncertainty is quoted.

**Literature.** Exponential dependence is the standard tunnelling result [39].

**Alternatives.** None relevant.

**Standard practice.** P-3: quote the slope uncertainty.

**Strongest reading.** Jc falls exponentially with nominal thickness with slope 9.84 ± 0.22 nm⁻¹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The fit reproduces from the plotted points.

### C-02: barrier height about 1 eV

**Claim (verbatim).** "The barrier height estimated using the Simmons model [39] was approximately 1.0 eV, comparable to previously reported values for NbN/AlN/NbN junctions fabricated on MgO substrates" (Sec. 3, p. 4)

**Internal evidence.** For a rectangular barrier with slope 2√(2mφ)/ħ, 9.84 nm⁻¹ gives φ = (ħ × 4.92e9 m⁻¹)²/(2m) = 0.92 eV with the free-electron mass. With m* = 0.3–0.4 m_e it would be 2.3–3.1 eV. The paper states no mass; thickness is nominal (rate × time).

**Literature.** The comparison cites ref 22, whose abstract gives no barrier height [C-001]; its full text was not reached.

**Alternatives.** The number is an effective value that depends on the assumed mass.

**Standard practice.** State the mass.

**Strongest reading.** About 0.9–1.0 eV if the free-electron mass is used; the agreement with earlier values could not be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, mass not stated; C-001
- **Would settle it:** The effective mass used and the value and method of the cited work.
- **Summary:** Value follows with the free-electron mass; the cited comparison could not be read.

### C-03: range of Jc and precise control

**Claim (verbatim).** "Jc was controlled over a wide range from 0.3 to 104 A/cm2 by precisely adjusting the AlN barrier thickness." (Sec. 3, p. 4)

**Internal evidence.** Fig. 3 spans 0.29 to 1.1e4 A/cm², so the range is shown. "Precisely" is less secure: the point at 1.27 nm reads 3.7e3 A/cm², while junction a, labelled 1.27 nm, has 1.21 kA/cm² (a factor 3.0, far above the ±3 % reading uncertainty; 1.21k is close to the 1.41 nm point, 1.13e3). At 1.77 nm Fig. 3 reads 16 A/cm² against 21.7 (junction c). The paper does not say what each point is.

**Literature.** None.

**Alternatives.** A mislabelled thickness in Fig. 2a/junction a, or junctions from another run with a factor-3 spread.

**Standard practice.** P-10: number of junctions and spread per thickness.

**Strongest reading.** Jc was varied from about 0.3 to 1.1e4 A/cm² through the AlN time; reproducibility at fixed nominal thickness is not established and one pair of values differs threefold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. 2a and Table 1 row a
- **Would settle it:** A table of every Fig. 3 point with junction, chip and thickness, and repeat runs; explain the 1.27 nm values.
- **Summary:** Range shown; "precise" control is undercut by a threefold mismatch at 1.27 nm.

### C-04: high quality over the whole range

**Claim (verbatim).** "high-quality junctions were fabricated over a wide range of critical current densities Jc , from 0.3 to 104 A/cm2" (Abstract; Sec. 4)

**Internal evidence.** I-V curves and Rsg/RN are given for Jc = 1.13, 21.7, 232 and 1.21k A/cm² only. No curve or quality figure is shown at 0.3 or 10^4 A/cm², or anywhere above 1.21k.

**Literature.** Ref 22 shows Rsg/RN above 10 at 25 kA/cm² [C-001], so high-Jc quality is plausible for this material, but it is not shown for this process.

**Alternatives.** Barrier pinholes would first appear in the thinnest barriers, which are the ones not shown.

**Standard practice.** P-12.

**Strongest reading.** Good-quality junctions are shown from 1.13 to 1.21k A/cm²; Jc values from 0.3 to 1.1e4 A/cm² were obtained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, Table 1, Fig. 3
- **Would settle it:** I-V curves and Rsg/RN at the 0.3 and 1e4 A/cm² ends.
- **Summary:** Quality is documented only from 1.13 to 1.21k A/cm², about three of the four and a half decades.

### C-05: transmon Jc cited to Koch et al.

**Claim (verbatim).** "Conventional transmon qubits are typically designed with Jc of several tens of A/cm2 [1]" (Sec. 3, p. 4)

**Internal evidence.** No derivation in the paper.

**Literature.** Ref 1 (read as arXiv:cond-mat/0703002v2) treats EJ/EC and charge dispersion; a search of its text found no critical current density [C-006].

**Alternatives.** Not applicable.

**Standard practice.** A source giving junction Jc values is needed.

**Strongest reading.** The statement may well describe common practice, but ref 1 does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Cite a fabrication source that states transmon Jc.
- **Summary:** Ref 1 gives no critical current density in the preprint read.

### C-06: applicability to various qubits

**Claim (verbatim).** "The wide tunability of Jc demonstrated in this work, together with the low subgap leakage of the fabricated junctions, indicates the potential applicability of these junctions to various types of superconducting qubits." (Sec. 3, p. 4)

**Internal evidence.** Jc range (C-03) and leakage (B-02) are the basis. Junction areas are 9–314 µm²; no sub-µm² junction is shown.

**Literature.** Transmon junctions in ref 40 are 0.56 µm², already described there as larger than usual [C-004]; ref 30 uses about 1 µm diameter NbN junctions [C-005]; ref 29 makes NbN junctions down to 0.27 µm [C-002]. Ref 41 and 42 concern merged-element devices [C-012, C-013].

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** The Jc values are in the range various qubits need; qubit-size junctions remain to be shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 areas; C-004; C-005
- **Would settle it:** Sub-µm² junctions from this process with measured Ic spread.
- **Summary:** Jc range is relevant; no qubit-scale junction is demonstrated.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
