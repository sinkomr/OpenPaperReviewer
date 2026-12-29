# Phase 3: Group B

### B-01: vortical DPC contrast

**Check.** Figs. 1d,e (Talos, segmented detector) and Fig. S4.1 (4D STEM) show periodic vortices with the network period. The scan–detector rotation calibration is not reported (P-8), which bears on the vortex versus radial character; see D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d,e, S4.1
- **Summary:** Periodic vortical centre-of-mass contrast is seen on two microscopes.

### B-02: bright and dark field senses opposite

**Check.** Fig. S4.1b,d shows anticlockwise (bright field) and clockwise (annular dark field) arrays. The suggested reading through [35] is hedged; only the abstract of [35] was read [C-007]. The observation also means that a DPC sense does not map to a structural handedness without a model of the detector (see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4.1
- **Summary:** Both apertures show periodic vortices of opposite sense.

### B-03: vorticity superposes on rotation

**Claim (verbatim).** "the vorticity contrast seen in both DPC and 4D STEM superposes onto localised rotational strain. Vorticity and elastic torsional strain hence spatially coexist." (p.5; Fig. 2a, S5.1)

**Internal evidence.** Fig. 2a overlays arrows on a lattice-rotation map with the same period. Enlarged to 600 dpi, the arrows are still long at the rotation maxima (pointing up); the circulation centres sit to one side, by roughly 1–2 nm on the 5 nm scale bar (my visual reading, about a fifth to a quarter of the period). The colour bar has no units. Fig. S5.1 shows ε_xx and ε_xy with large negative means, which a periodic elastic field should not have; this suggests a reference or scan-distortion offset.

**Literature.** Rotation maps from 4D STEM in relaxed twisted bilayers place the extrema at the cell centres [C-002].

**Alternatives.** A registration error between two acquisitions (S6 says 4D STEM; S5's title says HRTEM) would explain the offset; nothing states how they were aligned (P-11).

**Standard practice.** Strain mapping states its method, reference lattice and registration.

**Strongest reading.** Vortical contrast and lattice-rotation modulation share a period and occupy the same cells; concentric, point-by-point coincidence is not shown. The structural helices do not rest on this overlay, because p.5 rests them on the ptychography, so every conclusion stands with this caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. S5.1
- **Would settle it:** Register the two maps on a common fiducial (the dislocation network), state the strain method, and report the offset between vortex centres and rotation extrema.
- **Summary:** Periods match, but the vortex centres are offset from the rotation maxima and the strain method is not described.

### B-04: elastic model agrees with measured rotation

**Claim (verbatim).** "consistent with the local lattice rotation of approximately 2-3° extracted from 4D STEM strain analysis of the atomic-column images in fig. 2(a) of the main text." (S6, p.24)

**Internal evidence.** u_t = (√3/12π)(5 nm)(0.0698) = 16 pm; with q_m = 4π/(√3·5 nm) = 1.45 nm⁻¹, ω_max = 3q_m u_t/2 = 2.0°, or 2.5° for 20 pm. Fig. 2a's colour bar reaches about +3 and −2. Summing my readings of Fig. S7.4 above the noise floor gives a cumulative displacement of a few tens of pm, the same order.

**Alternatives.** The amplitude is set by assuming complete local compensation, so this is a consistency check, not an independent prediction. A projection through both crystals is not obviously equal to one crystal's rotation.

**Strongest reading.** Model and map agree in order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6, Fig. 2a
- **Summary:** The arithmetic reproduces, and 2° to 2.5° per crystal is of the order read in Fig. 2a.

### B-05: images rationalised by electron-path model

**Claim (verbatim).** "Such images have been successfully rationalised by modelling the trajectory of electrons that channel along helical pathways as they traverse the interface" (Abstract)

**Internal evidence.** S8 computes the steady current driven by a small voltage between probes through a single-orbital, nearest-neighbour-scaled (R⁻⁴) tight-binding lattice with AA-stacked hexagonal layers, at a chosen Fermi energy, with 35° total twist over about three interfaces. The measurements use 200 keV electrons with a focused probe on LiNbO3 with a 56°-type twist network. No image, centre-of-mass map, sign, magnitude or period is computed or compared with Figs. 1 or S4.1.

**Literature.** Fast-electron propagation in a crystal is computed by multislice or Bloch-wave methods, as the paper itself does in reverse for ptychography and as done for a twisted oxide bilayer [C-004].

**Alternatives.** Other accounts of the vortical contrast: tilted atomic columns under channelling (the authors' picture, untested by a suitable calculation), transverse fields from polarisation or charge, superposed-lattice dynamical diffraction, and a scan–detector rotation offset. The calculation separates none of these.

**Standard practice.** Image simulation with the experimental parameters (P-12). The model cannot reproduce the opposite bright-field and dark-field senses (B-02), since it has no scattering angle.

**Strongest reading.** In a toy lattice with twisted bonds, currents circulate. That illustrates that bond tilt can steer a current; it does not rationalise the images. The caption's warning that Fig. 2c is indicative only concerns the exaggerated strain, not the choice of model.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: S8, pp.29–30; Methods p.9
- **Would settle it:** Multislice or Bloch-wave simulation of the DPC and 4D STEM signals for relaxed and unrelaxed bicrystals at the experimental voltage, convergence angle and thickness.
- **Summary:** A tight-binding conduction-current model does not describe how fast electrons form these images.

### B-06: electrons channel along tilted bonds

**Claim (verbatim).** "Such modelling reveals that electrons channel along pathways in the material with high electron density such that, within the interfacial region, currents track the helical locus of the tilted bonds" (p.5)

**Internal evidence.** Fig. 2c shows helical streamlines for one parameter set (q = 4, 35° twist, one Fermi energy not stated). S8 asserts that the qualitative features are independent of model details; no variation is shown.

**Alternatives.** As for B-05: conduction electrons near a Fermi energy are not beam electrons; "pathways with high electron density" is a bound-state notion.

**Standard practice.** Parameter variation and, for STEM, wave-propagation simulation (P-12).

**Strongest reading.** Streamlines follow tilted bonds in this tight-binding lattice.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S8, p.30
- **Would settle it:** The same fast-electron simulation as for B-05.
- **Summary:** The stated independence from model details and the transfer to STEM electrons are asserted, not shown.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
