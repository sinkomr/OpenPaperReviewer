# Group A: Samples, cells and pressure

### A-01: All data from one synthesis batch

**Check.** A statement of procedure. It is plausible and nothing in the paper contradicts it, but neither the Fe:S composition of this batch nor any Fe-excess value is given (P-51), although Fe excess is known to matter in this compound (ref. [37] title). Which crystals went into which cell is not stated (P-52).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Phase purity and composition checked

**Claim (verbatim).** "Phase purity was confirmed by powder x-ray diffraction, and the chemical composition was verified by … (SEM/EDX) and … (STEM/EDX)23 ." (Methods, p. 6)

**Internal evidence.** No pattern, composition value or detection limit is shown in this paper; the evidence is delegated to ref. [23] (Frontiers of Physics 2026), whose record exists but which was not opened in this run.

**Literature.** Ref. [23] not read. No other source checked.

**Alternatives.** Not applicable to a statement of what was done; what matters is whether a minority phase could carry the resistive drops of E-03 (P-29), and nothing in this paper addresses that.

**Standard practice.** Composition with uncertainty and impurity limits on the batch measured (P-51). Optional here except insofar as E-03 depends on it.

**Strongest reading.** The authors state that phase purity and composition were checked; the data are not in this paper.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 6
- **Would settle it:** the powder XRD pattern with Rietveld phase limits and EDX composition (Fe:S) for this batch, in the SI.

### A-03: He medium gives quasi-hydrostatic XRD conditions

**Check.** Helium is the standard best medium for DAC work in this range (it is among the media whose hydrostatic limits C-009 studies). Table S1 refinements (R ≈ 0.035–0.074, S ≈ 1.0) and the sharp spots in Fig. 1 are consistent with good hydrostaticity.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Neutron pressure uncertainty below 0.3 GPa

**Claim (verbatim).** "The pressure uncertainty for each data point is smaller than 0.3 GPa (see Supplementary Information)." (p. 2)

**Internal evidence.** SI Note 2 gives 2 ± 0.3, 5.5 ± 0.3, 7.7 ± 0.2 and 9.9 ± 0.2 GPa from the refined Pb lattice parameter. ("Smaller than 0.3" vs "± 0.3" is a wording point.) These are precisions of the Pb gauge in one cell. Comparing the sample's own unit-cell volume in the two diffraction experiments, both at low temperature, tests the accuracy of the pressure axis across cells. From Table S2 (neutron): V = 493.3, 468.3, 447.8, 429.8 Å3 at 2, 5.5, 7.7, 9.9 GPa. From Table S1 (XRD, 15 K): 495.2 Å3 at 1.5 GPa, 451.0 at 5.5 GPa, 431.1 at 10 GPa. Interpolating linearly in Table S1, the neutron volumes correspond to XRD-scale pressures of 1.7, 3.9, 6.2 and 10.2 GPa. So the neutron "5.5" and "7.7 GPa" points match the XRD volume at about 1.5–1.6 GPa lower pressure, five to eight times the stated uncertainty, while the 2 and 9.9 GPa points agree. Linear interpolation on a convex P–V curve, if anything, overestimates the equivalent pressure, so the offset is not an interpolation artefact. Either the pressure scales differ, or the powder in the Paris–Edinburgh cell (ethanol–methanol, frozen at low temperature) was compressed differently; at the nominal 5.5 GPa all three neutron lattice parameters exceed the XRD values (a by 0.9%, b by 1.3%, c by 1.6%).

**Literature.** The Pb EOS used [40] is titled "up to 8.9 GPa" (metadata only, C-015), so 9.9 GPa is a mild extrapolation.

**Alternatives.** Different samples (powder vs crystal) with different compressibility; non-hydrostatic stress in the PE cell; gauge error. Nothing in the paper distinguishes them.

**Standard practice.** P-23, P-37, P-40, P-50: with four cells and three gauges, a cross-check of the pressure scale (here available for free from the lattice parameters) is expected before data from different cells are placed on one axis.

**Strongest reading.** The Pb gauge precision in the neutron cell is about 0.2–0.3 GPa; the accuracy of its pressures relative to the XRD cell is not established and appears to be off by about 1.5 GPa at 5.5–7.7 GPa.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Table S2; paper: SI Note 2
- **Would settle it:** a comparison of the sample's lattice parameters (or the Pb and ruby readings) across all four cells, with the pressure of each data set placed on one calibrated scale.

### A-05: Daphne 7373 stays quasi-hydrostatic in the GPa range

**Claim (verbatim).** "Although Daphne 7373 undergoes a liquid-to-solid transition near 2.2 GPa at room temperature44 , it maintains a quasi-hydrostatic environment well into the GPa range." (Methods, p. 7)

**Internal evidence.** No pressure-gradient measurement (several rubies, ruby linewidth) is reported. The SC data are at 7.5–8.2 GPa, well above the solidification pressure the paper gives.

**Literature.** The cited source studies eleven media listed in its abstract, which do not include Daphne 7373 [C-009]: the citation does not support the statement (abstract-level). Takahashi et al. report that SC in this compound is "very sensitive to external stress" and that zero resistance was not reached with a solid medium [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-39, P-40: state the medium's hydrostatic limit from a source that measured it, and measure the pressure distribution at the working pressure.

**Strongest reading.** The medium is liquid only below about 2.2 GPa (as the paper states); its behaviour at 7–12 GPa is not documented here.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 7; C-009; C-001
- **Would settle it:** the ruby linewidth or a multi-ruby pressure gradient in the transport cell at each pressure, or a correct source for Daphne 7373 above its solidification pressure.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04 (F-01), A-05 (E-03 context)
- Registry changes made in this phase: none
