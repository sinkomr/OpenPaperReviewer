# Group A: Samples, pressure and methods

### A-01: Sample purity and composition

**Claim (verbatim).** "Phase purity was confirmed by powder x-ray diffraction, and the chemical composition was verified by energy-dispersive x-ray spectroscopy (SEM/EDX) and scanning transmission electron microscopy (STEM/EDX)" (Methods, Sample synthesis)

**Internal evidence.** Asserted. No diffraction pattern, no impurity phases, no measured Fe:Ba:S ratio and no Fe-excess value are given. The nominal charge is Fe-rich (1:2.05:3) and the paper itself cites a study of Fe excess in BaFe2S3 growth [37].

**Literature.** The characterization is delegated to the authors' earlier paper [23]. Only its abstract was reached (C-010); it describes structure and magnetism, and I could not read whether it contains the EDX data.

**Alternatives.** Not an interpretive claim. A reader needs the measured composition because the ground state of BaFe2S3 depends on synthesis (Takahashi et al. state that its electronic properties "depend on the manner in which the samples are synthesized" [C-001]).

**Standard practice.** A one-line composition and a purity statement per batch (P-1, P-3). A pointer to a prior paper is acceptable if the pointer can be read.

**Strongest reading.** The paper states that purity and composition were checked, with the evidence located elsewhere.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Methods; C-010
- **Would settle it:** the EDX ratios and powder pattern from ref 23 or a supplementary table.

### A-02: Same-batch samples make the probes comparable

**Claim (verbatim).** "To ensure the validity of the comparison between local probes and macroscopic properties, electrical transport measurements were performed on crystals from the same synthesis batch" (Results, Transport and superconductivity)

**Internal evidence.** Same-batch provenance is stated for all measurements (Methods). The four probes used different pieces: ground powder (neutrons), several crystals in a DAC (XES, XRD), a crystal with Pt leads (transport). Different pressure media were used (He, ethanol-methanol, Daphne 7373). Ambient-pressure ρ(T) or TN were not measured on the pieces actually pressurized.

**Literature.** The sensitivity of BaFe2S3 properties to synthesis is documented [C-001]; a batch is not a sample.

**Alternatives.** Piece-to-piece variation in Fe content or vacancies; different pressure scales and media (see A-03, A-04).

**Standard practice.** An independent check on each pressurized piece (ambient TN, or ρ at ambient pressure) (P-20, P-26).

**Strongest reading.** All specimens came from one growth batch; this narrows, but does not remove, sample-to-sample variation, and it does not make the probes comparable in pressure.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods; Results, Transport; C-001
- **Would settle it:** ambient-pressure resistivity and magnetic transition for each piece used.

### A-03: Pressure uncertainty below 0.3 GPa

**Claim (verbatim).** "The pressure uncertainty for each data point is smaller than 0.3 GPa" (Results, Persistence of long-range magnetic order; SI Note 2)

**Internal evidence.** The value is the quoted uncertainty of the Pb marker for neutron points (2, 5.5 GPa ±0.3; 7.7, 9.9 GPa ±0.2). The pressure-gauge equation of state is calibrated to 8.9 GPa [C-008], so the 9.9 GPa point is an extrapolation. I compared lattice parameters from the two diffraction experiments (Tables S1 and S2, helium and ethanol-methanol media; both at 10-20 K): the neutron cell volume at "5.5 GPa" (468.3 Å3) matches the x-ray volume at about 3.9 GPa, and at "7.7 GPa" (447.8 Å3) at about 6.2 GPa, i.e. 1.5-1.6 GPa lower; the a, b and c axes give inconsistent equivalents (c: 2.4 and 3.6 GPa; b: 4.5 and 8.2 GPa), which points to non-hydrostatic strain in the powder cell or poor lattice constants (the neutron a, b, c at 2 and 5.5 GPa carry errors of 0.03-0.04 Å). The x-ray pressures are only good to ~5% (ruby).

**Literature.** C-008 gives the calibrated range.

**Alternatives.** Offsets between cells and media of 1-2 GPa are common; these would change the overlap argument in F-01.

**Standard practice.** Cross-calibrate pressure between probes, state a gauge-independent comparison (P-26, P-5).

**Strongest reading.** Each neutron pressure is determined to about 0.3 GPa on the Pb scale for 2-7.7 GPa; comparisons of pressure between probes carry a larger uncertainty, about 1.5 GPa on the evidence of the cell volumes, and the 9.9 GPa value is outside the gauge's calibrated range.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Tables S1, S2; C-008
- **Would settle it:** a common pressure scale (ruby in the neutron cell or a joint x-ray run) for the neutron and transport samples.

### A-04: Daphne 7373 as a quasi-hydrostatic medium

**Claim (verbatim).** "Although Daphne 7373 undergoes a liquid-to-solid transition near 2.2 GPa at room temperature, it maintains a quasi-hydrostatic environment well into the GPa range." (Methods, Electrical resistivity under pressure)

**Internal evidence.** Asserted. The abstract of the cited work lists 11 fluids that do not include Daphne 7373; it lists Daphne 7474 (C-009). No ruby line width or pressure gradient for the transport cell is reported.

**Literature.** Takahashi et al. note that non-hydrostatic conditions in a DAC with a solid medium limit the superconducting signal (no zero resistance in the DAC) [C-001].

**Alternatives.** At 7.5 and 8.2 GPa, the medium is solid; a pressure gradient across a quasi-one-dimensional crystal can broaden or suppress a transition.

**Standard practice.** Report a pressure gradient (ruby widths) at each point (P-26).

**Strongest reading.** The cited source does not cover the medium used; the quality of hydrostaticity at 7.5-8.2 GPa is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; paper: Methods
- **Would settle it:** a reference measuring Daphne 7373, or ruby line widths from the transport cell.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03 (F-01), A-02 (F-01)
- Registry changes made in this phase: none
