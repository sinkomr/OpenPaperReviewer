# Group C: Localization of the experimental fluctuator

### C-01: The chemical-potential shift alone is underconstrained

**Check.** One scalar (the sensor shift) cannot fix a three-dimensional position, an orientation and a magnitude; Fig. 2(a) shows a very large allowed volume with all orientations and magnitudes, and Fig. 8 rows "Sensor" and "Sensor and P" show every orientation and dipole cell coloured (allowed) for the sensor alone. The statement holds for any reasonable tolerance. It does not depend on the unstated tolerance (A-05) except in degree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One observable against five unknowns; Fig. 2(a) and Fig. 8 show a very large allowed set.

### C-02: Detuning lever arms were critical

**Check.** Fig. 8 shows the progression: P alone allows all cells; P and T2 remove all but z (1 to 10 eÅ) and y at 2 eÅ; adding T1, S and SS2 leaves z at 3, 4 and 6 eÅ; adding the sensor leaves 3 and 4. Fig. 2(b) shows the allowed volume from the lever arms alone as a compact region in the oxide and top of the spacer. The statement holds as written. Note that T1, S and SS2 constrain by upper bounds (A-04), and the sensor, not a lever arm, removes the 6 eÅ solution (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2(b) and Fig. 8 show the lever arms cutting the allowed set far more than the sensor shift alone.

### C-03: Localization to a 1 x 31 x 4 nm region

**Claim (verbatim).** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)." (p. 4; Abstract 4; Conclusion)

**Internal evidence.** Fig. 2(c) shows a small cluster and the text gives the bounds. The bounds are the extent of the set of grid configurations that passed the overlap rule (B-07). The x extent of 1 nm is two adjacent planes of a 1 nm grid, so it is set by the grid, not by a measured positional uncertainty; the dipole step (1 Å) likewise sets "3 and 4". The synthetic test at tightened uncertainties (Fig. 3c, text p. 4) gives a vertical region from z = 16 to 38 nm and an in-plane region of 2 nm by 5 nm for a vertical 6 eÅ TLF, much larger vertically than the 4 nm reported here; the validation does not cover the real TLF's depth or uncertainties, and the assumed 0.1 µeV/mV is tighter than four of the five real lever-arm intervals (A-04: only SS2 is narrower), while the real sensor tolerance is not stated. The real region is therefore tighter than what the test suggests the method delivers at that tolerance, which is possible (the real TLF is close to the gates, where gradients are large) but is not demonstrated. The surviving set depends on inputs that are not fully specified or tested: sensor tolerance (A-05), interpolation error (B-05), model-form errors (B-06, A-01), sign convention and orientation sampling (Q-5), and the thermal-model scale of the lever arms (A-06). The conclusion itself says "Additional measurements in devices with higher gate densities, or experiments involving deliberately positioned defects, could provide further validation of the inferred locations": no independent confirmation of the position is offered.

**Literature.** Noise-correlation localization [3] (C-005) says that absolute localization depends on whether the TLF is a charge or a dipole, its distance to the 2DEG and screening metal, and the dipole's size and orientation; the paper claims a tighter result but relies on a forward-model assumption set of its own. Donor triangulation [14] (C-006) reports a probability density for the donor position and notes a "low resolving power" in the y direction, which it improves with an implantation-depth prior.

**Alternatives.** (i) A different true position that is compatible with all six observables once model-form errors and a wider tolerance are allowed; the paper shows none of this sensitivity. (ii) A source outside the search domain (outside the box, at the interfaces, above z = 0, or at a tilted orientation) that mimics a configuration inside it. (iii) Real lever arms with a different thermal scale.

**Standard practice.** A tier-3 localization claim needs a stated coverage, a validation on a known source, and tests that the region survives reasonable changes in the inputs (P-11, P-12, P-24, P-25). Only a same-simulator synthetic check and the 6-way intersection are given.

**Strongest reading.** With the stated forward model, on a 1 nm grid with three axis-aligned orientations, and with an unstated sensor tolerance, the only configurations that satisfy all six interval-overlap tests lie within a 1 x 31 x 4 nm region (x = -157 to -156, y = 230 to 261, z = 6 to 10 nm) with a vertical dipole of 3 to 4 eÅ. It is not shown that the physical TLF lies in that region at that precision.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 and Fig. 2(c); paper: p. 3 acceptance rule; paper: Conclusion "could provide further validation"; C-001; C-005
- **Would settle it:** show that the region survives (a) a stated joint tolerance including the sensor tolerance and the full model-form budget and (b) a validation in which the synthetic data come from a different model or mesh than the inversion at the real TLF's depth and uncertainties
- **Summary:** The 1 x 31 x 4 nm region is the surviving set of one model on a 1 nm grid; physical localization at that precision is not shown.

### C-04: Vertical orientation with a 3 to 4 eÅ dipole

**Claim (verbatim).** "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å." (p. 4; Abstract 5; Fig. 8)

**Internal evidence.** Fig. 8's last row leaves only the z-oriented cells at 3 and 4 eÅ. The abstract wording is "consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ", which is hedged; the Results sentence "was determined to be vertically oriented" is not. Only three axis-aligned orientations were sampled, with magnitudes in 1 Å steps; whether the sign of the displacement (+z and -z) was sampled and how the experimental lever-arm signs, which depend on the arbitrary A/B labelling of the TLF states in [15], were matched is not stated (Q-5). The dipole scale follows from the lever-arm scale, which depends on the thermal model (A-06), and the removal of the 6 eÅ solution depends on the unstated sensor tolerance (A-05). Fig. 4 and the text show that vertical dipoles give larger sensor shifts, which is consistent with the sensor signal of about 200 µV being produced by a vertical dipole, but it is a statement about relative detectability, not a likelihood for the observed value (D-03). The 3 to 4 eÅ range is at or beyond the upper end of the dipole projections reported for amorphous alumina (E-03).

**Literature.** [18] reports projected dipoles of 0.5 to 16 D (0.1 to 3.3 eÅ) in a-AlOx (C-002).

**Alternatives.** Tilted dipoles, a smaller dipole at different position, or a different sign convention could satisfy the same observables; none of these was tested.

**Standard practice.** An orientation claim from three sampled axes should say so; a magnitude claim should give the grid step and the tolerance dependence (P-3, P-11, P-15).

**Strongest reading.** Among axis-aligned point-charge dipoles in 1 Å steps, only the vertical ones with 3 or 4 Å displacement satisfy all six tests.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: p. 2 (three orientations, 1 to 10 Å); C-001; C-002
- **Would settle it:** sample tilted orientations and both signs, state the sign convention, and show the surviving dipole range against the sensor tolerance and the thermal-model scale
- **Summary:** Vertical, 3 to 4 eÅ is the only surviving axis-aligned grid case; tilt, sign and tolerance dependence are untested.

### C-05: The TLF is in the ALD aluminum oxide

**Claim (verbatim).** "we determine that the TLF is located in the ALD aluminum oxide." (p. 4; Abstract 4)

**Internal evidence.** The region has z = 6 to 10 nm and the oxide spans z = 0 to 15 nm (Fig. 1a), so the region lies 5 nm or more from the Si cap interface and 6 nm from the gate interface. The inference is as good as the vertical position (C-03) and the layer model (A-01). The five lever arms alone (Fig. 2b) leave "the oxide and top of the SiGe spacer"; adding the sensor shift, with its unstated tolerance, singles out the oxide. The search domain covers z = 0 to 79 nm: it contains no gate metal, no thermally grown inter-gate oxide above z = 0, and excludes the interfaces. [15] describes aluminum gates in overlapping layers separated by a thermal oxide (C-001), so other aluminum-oxide hosts exist outside the searched domain.

**Literature.** [2] (C-007) found charge noise rising with oxide thickness in three devices (0, 15 and 46 nm) and suggests TLSs near the surface, which makes an oxide host plausible; it does not locate an individual TLF. [18] reports TLS in alumina (C-002), consistent with alumina hosting defects.

**Alternatives.** (i) A model-form shift of the vertical position by 5 nm or more; the validation does not test that size of shift. (ii) A TLF in gate-side material (thermal AlOx, metal grain boundary) or at an interface, which the search cannot return by construction. (iii) A different tolerance for the sensor shift.

**Standard practice.** A material assignment from a position needs a position uncertainty that is smaller than the layer margin and tested hypotheses on both sides of it (P-8, P-12).

**Strongest reading.** Within the searched domain (z >= 0, interfaces excluded, three orientations), the surviving configurations lie in the oxide's depth range. That the TLF is in ALD alumina, as against gate-side or interface material outside the domain, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2 (search domain); paper: Fig. 1(a), Fig. 2(c); C-001; C-007
- **Would settle it:** extend the search to the gate-level materials and to interface planes and show the oxide assignment survives, with the model-form budget
- **Summary:** Surviving depth 6 to 10 nm sits inside the oxide, but gate-side hosts and interfaces were not searchable.

### C-06: "Within the bulk"

**Claim (verbatim).** "within the bulk of the atomic layer deposited aluminum oxide" (Abstract 4)

**Internal evidence.** The paper excludes "the interfaces between layers" from the search (p. 2). A search that cannot return an interface site cannot show that the TLF is not at an interface. The reported depth (6 to 10 nm) is 5 to 6 nm from each boundary, so "bulk" follows only if the vertical position is correct to a few nanometres (C-03, B-06). No interface TLF was simulated as a synthetic test (D-01); the paper's own conclusion lists "which materials and interfaces" as the target.

**Literature.** Charge noise has been linked to semiconductor-dielectric interfaces and thin dielectrics ([2], [9]; C-007, C-008), which is why the bulk-versus-interface distinction matters.

**Alternatives.** An interface TLF whose true position the model misplaces by a few nm; for such a source the search returns the nearest admissible bulk points.

**Standard practice.** A "bulk, not interface" claim needs interface hypotheses in the search or in the synthetic validation (P-8).

**Strongest reading.** In the model, the best-matching admissible positions are at least 5 nm from any boundary; an interface site was not an available answer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2 ("excluding ... the interfaces between layers"); paper: Fig. 2(c)
- **Would settle it:** a synthetic fluctuator placed on an interface, run through the same procedure, showing what the method returns
- **Summary:** Interface sites were excluded by construction, so bulk rather than interface was not tested.

### C-07: A demonstrated triangulation method

**Claim (verbatim).** "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot." (Abstract 2; Introduction; Conclusion)

**Internal evidence.** The method is described and applied once to data from [15], and to five synthetic fluctuators. It combines six constraints on a 3D grid, and Fig. 8 shows each added observable narrowing the allowed set. That it works as a localization method rests on: validation with a known source (D-01 to D-04), the acceptance rule (B-07), the forward model (A-01), and the uncertainty budget (B-06). The synthetic checks use the same simulator for data and inversion, include no model mismatch (an "inverse crime" in the sense of C-012: "the same (or very nearly the same) theoretical ingredients are employed to synthesize as well as to invert data"), and for three of five fluctuators the allowed volume remains large. The method has not been applied to a source of known position. Novelty relative to earlier work holds: the paper cites [3] (noise correlations) and [16] (noise spectra) and donor triangulation [14], and none of them combines gate-dependent detuning with the sensor shift (C-004, C-005, C-006).

**Literature.** [14] triangulated a donor by fitting simulated gate-to-donor couplings to measured ones, a closely related electrostatic approach (C-006).

**Alternatives.** None apply to the existence of the method; the open question is its accuracy (C-03).

**Standard practice.** A new inversion method is normally validated with data generated differently from the inversion model, at the noise level of the real data, and on a known source (P-6, P-24, C-012 (abstract only)).

**Strongest reading.** The paper demonstrates a computationally explicit procedure that combines the six observables and shows, on simulated data from the same model, that vertical fluctuators are narrowed more than horizontal ones. It does not demonstrate that the procedure localizes a real defect to the stated precision.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7, Appendix D; paper: Conclusion "could provide further validation"; C-006; C-012
- **Would settle it:** validation with data that differ from the inversion model in geometry, permittivity and mesh, and ideally a known-position defect
- **Summary:** The procedure is explicit and new, but validated only against its own simulator and unapplied to a known source.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: none
