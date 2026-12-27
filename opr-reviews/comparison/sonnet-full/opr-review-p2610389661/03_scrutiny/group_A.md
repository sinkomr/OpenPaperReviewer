# Group A: Sample, pressure and measurement conditions

### A-01: one synthesis batch for every measurement

**Claim (verbatim).** "All measurements reported here were performed on samples from the same synthesis batch." (Methods, p. 6)

**Internal evidence.** A statement of provenance only. No ambient-pressure characterization (TN, resistivity, phase purity, composition) is shown for the specific crystals used in XES, transport or neutron work; the paper points to ref. 23. The charge has 2.05 Fe per formula unit (BaS:Fe:S = 1:2.05:3). The neutron and XRD samples are ground crystals or "several small crystals"; the number of crystals per run is not given (P-13, P-41).

**Literature.** Takahashi et al. [C-001] found that superconductivity varied between batches (one Fe-deficient batch did not superconduct) and that resistance and Tc differed between samples; Sun et al. [C-006] report high-quality BaFe2S3 samples that "fail to become superconducting under pressure". Sample-specific details matter in this compound.

**Alternatives.** Crystals from one batch can still differ in Fe stoichiometry or S vacancies. Nothing in the paper shows that the crystals in the transport cell and in the neutron cell have the same TN or ambient resistivity.

**Standard practice.** A paper comparing results across techniques normally reports the same ambient characterization (for example TN and ambient resistivity) on the specimen of each measurement (P-40, P-41).

**Strongest reading.** All specimens come from one growth run, as stated; whether they are equivalent is not shown.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 6; C-001; C-006
- **Would settle it:** the ambient-pressure TN and resistivity (and composition) of the actual crystals loaded in each cell.

### A-02: pressure determined to better than 0.3 GPa

**Claim (verbatim).** "The pressure uncertainty for each data point is smaller than 0.3 GPa (see Supplementary Information)." (Results, p. 2)

**Internal evidence.** SI Note 2 lists 2 ± 0.3, 5.5 ± 0.3, 7.7 ± 0.2 and 9.9 ± 0.2 GPa from the refined Pb lattice parameter. The sample's own cell volume gives a check against the XRD equation of state of the same paper (Table S1; helium medium, 15 K). Volume from Table S2 lattice parameters: 2 GPa, 493.3 Å^3; 5.5 GPa, 468.3 Å^3; 7.7 GPa, 447.8 Å^3; 9.9 GPa, 429.8 Å^3. Table S1 gives 495.2 Å^3 at 1.5 GPa, 451.0 at 5.5, 431.1 at 10. Interpolating Table S1, the neutron volumes correspond to about 2 GPa, 3.9 GPa, 6.2 GPa and 10 GPa. The 5.5 and 7.7 GPa neutron points are therefore 1.6 and 1.5 GPa larger in volume than the nominal pressure implies (the 5.5 GPa lattice parameters carry uncertainties of 0.5%, 0.3% and 0.5%, which give a volume uncertainty of 3.7 Å^3 in quadrature or 6 Å^3 summed linearly, so that point is 2.8 to 4.7 sigma from the XRD value of 451.0 Å^3). The XRD pressures themselves carry about 5% ruby uncertainty. The EOS paper for Pb [C-010], seen at title level, states a range up to 8.9 GPa; 9.9 GPa lies outside it.

**Literature.** Not applicable beyond C-010 (not opened).

**Alternatives.** Different media (ethanol-methanol against helium) and powder against single crystal can shift cell volumes; the data do not show which scale is right.

**Standard practice.** Cross-checking two pressure scales on the same material and stating the pressure at the temperature of measurement (P-28, P-38).

**Strongest reading.** The Pb-based statistical uncertainty is plausibly about 0.3 GPa; a systematic offset of up to about 1.5 GPa between the neutron and XRD pressure scales at 5.5 and 7.7 GPa is not excluded by the paper's own data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Table S2; SI Note 2; C-010 (metadata only)
- **Would settle it:** the Pb lattice parameters and a gauge-independent cell volume (or ruby) at each neutron pressure.

### A-03: Daphne 7373 for hydrostaticity

**Claim (verbatim).** "Daphne 7373 was used as the pressure-transmitting medium to ensure the highest possible degree of hydrostaticity" (Methods, p. 7)

**Internal evidence.** The paper itself states that the medium solidifies near 2.2 GPa at room temperature and says it "maintains a quasi-hydrostatic environment well into the GPa range". No pressure gradient across the sample (ruby linewidths, several ruby chips), pressure at low temperature, or sample-to-chamber size is given; pressure is read at ambient temperature (P-28, P-29). The measured pressures (7.5 and 8.2 GPa) are well above the freezing point.

**Literature.** Klotz et al. (ref. 44) was reached at title level only; no claim about its content is used. The paper itself notes that non-hydrostaticity suppresses superconductivity in this compound [C-001 reports the same for NaCl].

**Alternatives.** A solid medium gives pressure gradients and shear, and pressure changes on cooling are not tracked.

**Standard practice.** Report the pressure at low temperature and the gradient (P-28, P-29).

**Strongest reading.** Daphne 7373 is a reasonable medium choice; hydrostaticity at 7 to 9 GPa and at low temperature is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 7; C-001
- **Would settle it:** ruby (or equivalent) readings at several positions and at low temperature for each transport pressure.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02 (C-02, E-03, F-01), A-03 (E-01, E-02), A-01 (F-01)
- Registry changes made in this phase: none
