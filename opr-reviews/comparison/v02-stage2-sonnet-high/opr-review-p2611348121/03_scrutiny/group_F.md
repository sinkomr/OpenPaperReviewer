# Group F: Context and significance

Sources opened for this group: C-001 (ref. [15]), C-002 (ref. [3]), C-004 (ref. [16]), C-006 (ref. [14]), C-007 (Connors et al. 2019, ref. [2]), C-008 (Paquelet Wuetz et al. 2023, ref. [9], abstract level).

### F-01: charge noise limits gate fidelities; locating individual fluctuators remains challenging

**Check.** C-001 opens by stating that "charge noise in Si quantum dots is a major obstacle limiting gate fidelities" and that "the locations of the TLFs are not known". C-002 concludes that "absolute localization thus remains elusive" without detailed knowledge of the assumptions. Ref. [1] (Yoneda et al.) was not opened, but the first half of the sentence is established by [2] and [15] as well.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** Two opened sources say charge noise limits fidelities and that TLF locations are unknown or hard to fix.

### F-02: noise correlations constrain TLFs but depend on assumptions [3]

**Check.** C-002 reports that cross-correlations of qubit energy noise give information on TLF positions ("the noise cross-correlations allow one to get information on the spatial location of such individual TLFs"; six candidate positions, four excluded by cross-PSD signs) and states that "extracted positions are sensitive to modeling assumptions. They depend on whether the TLF is an elementary charge or dipole, its distance to the 2DEG and screening metal, and the dipole's size and orientation." The paper's sentence ("orientation, magnitude and depth") is a faithful short form. The same caution applies to the paper under review (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The sentence closely follows what [3] states about modelling assumptions.

### F-03: earlier attempts focused on cross-correlations or chemical-potential shifts [3, 16]

**Check.** C-002 uses cross-correlations between qubits' noise spectra. C-004 computes the energy shift of a dot's ground state from point charges displaced at the oxide interface and compares the resulting noise amplitude with experiment, that is, a case of the "changes in a quantum dot's chemical potential induced by the TLF" that the sentence names, and a comparison of simulated defects with measured spectra. Neither claims a location for an individual TLF from the chemical-potential shift alone; the sentence says what each "focused on", which is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-004
- **Summary:** [3] uses cross-correlations and [16] simulates dot-energy shifts from displaced charges, as described.

### F-04: electrostatic triangulation of donors [14]

**Check.** C-006 (Extended Data Fig. 4 and the main text) triangulates the most likely location of a 123Sb donor "by combining the implantation depth profile with a modeling of the relative capacitive coupling between the donor and different pairs of control gates", with a probability density from a least-squares comparison of simulated and measured gate-to-donor couplings and 68 % and 95 % regions. This is a related electrostatic triangulation, as the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** [14] triangulates a donor from simulated and measured gate couplings.

### F-05: reduced charge noise linked to thinner dielectrics, better interfaces and thinner wells [2, 9]

**Check.** C-007 (ref. [2]) states "charge noise increases with aluminum oxide thickness" in Si/SiGe dots with overlapping gates (0, 15 and 46 nm oxides). C-008 (ref. [9], abstract) reports that in 5 nm Si wells "improvements in the scattering properties and uniformity of the two-dimensional electron gas ... correspond to a significant reduction in charge noise", addressing "the semiconductor-dielectric interface and the buried quantum well". The sentence matches. Ref. [2] has an erratum on its record (Phys. Rev. B 102, 039902), whose content could not be read; it is not known whether it concerns the thickness result. [2] also notes the noise may sit "at the SiO2/AlOx interface" or in the semiconductor and that the thickness trend may reflect screening, so it does not place TLFs in the oxide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Summary:** Both sources report the trends described (the second from its abstract; an erratum on [2] was not read).

### F-06: "a route to determining which materials and interfaces host active charge fluctuators"

**Claim (verbatim).** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices." (Abstract)

**Internal evidence.** The approach was applied to one experimental TLF, with no independent confirmation of the location, and to five synthetic cases; interfaces were excluded from the search grid (C-02). The conclusion says "Additional measurements in devices with higher gate densities, or experiments involving deliberately positioned defects, could provide further validation of the inferred locations". Inputs of the kind needed (time-domain traces at several gate settings, a charge sensor biased on a flank, lever arms for several gates) were obtained in [15] only for a few TLFs of that device (C-001, supplement). The word "route" is prospective, and the paper's own limitations paragraph says so.

**Literature.** C-001 shows the measurements are possible for individual TLFs in Si/SiGe and notes the heating issue.

**Alternatives.** Not applicable.

**Standard practice.** An outlook statement is acceptable when the limitations are stated; they are.

**Strongest reading.** The paper outlines a route that has been executed once, with the validation still to come.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, Conclusion p. 5, App. D; C-001
- **Would settle it:** a localization on a device with a defect of known position, or on the same TLF from a second device geometry
- **Summary:** A route is outlined and used once; the paper itself says validation is outstanding.

### F-07: "a methodology ... using measurements readily accessible in existing architectures"

**Claim (verbatim).** "We have developed a methodology for spatially localizing individual charge fluctuators in semiconductor quantum dot devices using measurements readily accessible in existing architectures." (Conclusion, p. 5)

**Internal evidence.** The methodology is developed (pp. 2 to 3, App. C). "Readily accessible" is a judgement: the experimental inputs need a charge sensor biased on a Coulomb-blockade flank with RF reflectometry, time traces long enough to give rates at many gate settings (34 minutes per setting in C-001), a model of sensor-induced heating to read the lever arms, and a high-resolution 3D simulation of the device with a good gate layout; the paper does not discuss these. It applies to devices that have a sensing dot near the fluctuator.

**Literature.** C-001 shows the measurement for one TLF per device (primary TLF in Device 1) and warns about heating and model validity (B-03).

**Alternatives.** Not applicable.

**Standard practice.** An accessibility claim is a minor wording point once the method is described.

**Strongest reading.** The method uses kinds of measurement that exist in current Si/SiGe devices with a charge sensor; its practical cost and conditions are not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion p. 5; C-001
- **Would settle it:** a statement of the measurement time, the number of gates and the device conditions required
- **Summary:** The measurement types exist in current devices; "readily accessible" leaves the cost and heating caveats unsaid.

## Group F summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
