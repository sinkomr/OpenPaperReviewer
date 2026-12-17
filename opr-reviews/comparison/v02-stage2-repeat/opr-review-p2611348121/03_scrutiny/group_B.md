# Group B: Experimental inputs and simulation setup

### B-01: "The exact device" is simulated

**Claim (verbatim).** "We simulated the exact device used in recent experimental characterization of a single TLF [15]" (Simulation framework, p.2)

**Internal evidence.** The layer stack is given (Fig. 1(a); 8 nm well, 50 nm SiGe, 2 nm cap, 15 nm ALD oxide) and the gate layout is shown in plan (Fig. 2(d), Fig. 1(c) SEM). Fig. 1(a) draws one "Gate" layer on top of the oxide, and the localization is reported relative to a single plane z = 0 where the gates meet the oxide. Nothing states gate thickness, the number of gate layers, or inter-gate oxide.

**Literature.** [15] (C-001) gives the same stack (8 nm natural-Si well, 15 nm ALD Al2O3, 2 nm cap, well about 50 nm below the surface) and adds that Device 1 has "four (three) layers of overlapping aluminum gates", with a thermally formed oxide between layers.

**Alternatives.** If gates sit at different heights, the electrostatics near gate edges, where the TLF is placed (about 3 nm inside the P edge, Fig. 2(d) zoom), differ from a single-plane model, and so does the z coordinate relative to each gate. Nothing in the paper excludes this or shows it was handled.

**Standard practice.** A simulation claimed to be of the exact device normally gives the gate stack heights and thicknesses, the source of the geometry (design, SEM) and the material parameters (P-2, P-26). Here only ε_r of the oxide is given (Appendix B).

**Strongest reading.** The paper simulates a device with the same heterostructure as [15] and the same plan-view gate layout; whether the gate stack is the real one is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a), Fig. 2(d), p.2; C-001
- **Would settle it:** a statement of the simulated gate stack (layers, heights, thicknesses, inter-gate oxide) and its source, with the localization repeated if gates are at different heights.
- **Summary:** Stack and layout match [15]; the multi-layer gate structure of the real device is not described in the model.

### B-02: Occupations tuned "for consistency with experiment"

**Check.** The paper has 1 electron under P3 and 0 under P4. [15] (C-001) says "dots 3 and 4 are tuned to the (0, 1) charge configuration, with 0 (1) electron in dot 3 (4)", the reverse if dot k sits under Pk. Fig. 1(c) labels the plunger gates in a layout (P1, P4 above P2, P3) that does not make the numbering obvious, so a different numbering is possible. The 18 electrons under the sensing dot are not in [15] and the source of the estimate is not given; Appendix B varies it to 16 and 20 and Fig. 6 shows only a small effect on one linecut. "Consistency with experiment" is asserted, not shown. The effect on the localization is probably small because the TLF is far from the qubit dots.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, Fig. 1(c), Fig. 6; C-001
- **Would settle it:** a statement of which dot sits under which gate in [15], and the origin of the 18-electron estimate.
- **Summary:** Occupation labels may be reversed relative to [15], and the sensor count has no stated source; likely a small effect.

### B-03: Point-charge monopole model

**Check.** The paper states the approximation openly ("may not physically correspond to a single charge moving ... approximated to that of a monopole moving"). [16] (C-005) models a TLF as a point charge at two nearby positions (δr ≤ 1 nm) and [17] (C-006) describes a TLS as a tunnelling charge with a well separation 2p/q, so the cited precedent exists. Whether the dipole-only, point-charge approximation is adequate for a real defect (quadrupole terms, local-field corrections) is a model assumption the paper cannot test; it enters D-07 and D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Appendix C p.7; C-005; C-006
- **Summary:** A stated approximation with the cited precedents; its adequacy is a separate question.

### B-04: The five detuning lever arms

**Check.** Compared with Table I of [15]'s supplement (C-001): P −5.6 [−6.0, −5.0]; T2 1.33 [1.15, 1.60]; T1 0.24 [−0.36, 1.09]; S −0.03 [−0.46, 0.72]; SS2 0.005 [−0.047, 0.053]. The paper's asymmetric errors give the same bounds (for S: −0.03 + 0.75 = 0.72 and −0.03 − 0.43 = −0.46). All five match and the "95%" label matches [15]. Note [15]'s main-text rate model uses a different, fixed set (−5.4, 1.2, 0, −0.8, 1.5), with S and T1 outside the Table I bounds; the paper uses the Table I values (see D-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.3; C-001
- **Summary:** All five values and bounds match [15].

### B-05: αP = 0.053 eV/V

**Check.** The value has no uncertainty and no source. [15] (C-001) describes how a plunger lever arm is found (a Coulomb-peak fit at 500 mK assuming Te = T_MC) but I found no number in the text I read. It converts the simulated chemical-potential shift to the gate-referred shift (200 µV is 10.6 µeV with this value), so its error scales that constraint. Nothing available to me shows the number; this is not a judgement that it is wrong.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3; C-001
- **Would settle it:** the αP measurement from [15]'s data with its uncertainty.
- **Summary:** The number is stated without source or uncertainty and I could not find it in [15].

### B-06: Spline interpolation keeps the accuracy needed

**Claim (verbatim).** "we used higher-order spline interpolation to efficiently sample the large parameter space while retaining the accuracy needed to resolve angstrom-scale charge motion." (Appendix C, p.8)

**Internal evidence.** The claim rests on smoothness ("the simulated observables varied smoothly as a function of TLF position"). The grid on which the simulation was run, the spline order, and the interpolation error are not given. Fig. 6 shows observables along one linecut with sharp steps at layer interfaces (near 60 to 70 nm) and sizeable changes near the surface; the search grid is 1 nm, and the final region is 1 nm wide in x. A mesh-refinement test (3% and 0.1%, p.7) concerns the mesh, not the interpolation.

**Literature.** None relevant.

**Alternatives.** Interpolation error near gate edges, where fields vary on the scale of the grid, could move a region boundary by about a grid step. Nothing in the paper rules this out.

**Standard practice.** An interpolation scheme is normally accompanied by a held-out test against direct solutions (P-8, P-10, P-26). None is shown.

**Strongest reading.** The observables are smooth enough that interpolation was used; its accuracy at the 1 nm scale of the reported region is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix C p.8, Fig. 6, p.7
- **Would settle it:** direct (non-interpolated) solutions at a sample of points inside and around the final region, with the interpolation error quoted.
- **Summary:** Accuracy of the interpolation is asserted with no test or number.

### B-07: The searched dipole range is "consistent with" measurements [18]

**Check.** [18] (C-002, full text) measures projected dipoles of TLSs in alumina: polycrystalline mean 0.54 eÅ; amorphous mean 0.96 eÅ with a range of 0.5 to 16 D (0.1 to 3.3 eÅ; 1 D = 0.208 eÅ). The searched range is 1 to 10 eÅ. It overlaps [18]'s upper end but extends to three times its maximum. The paper then infers 3 to 4 eÅ (14 to 19 D), at or beyond the top of [18]'s range, without comment. [18] is superconducting-resonator work, not Si/SiGe, and the paper's "dipole" is e times a displacement, not necessarily a projected physical dipole.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** a statement of how the 1 to 10 eÅ range was chosen and a comparison of the inferred value with [18] and with microscopic candidates.
- **Summary:** [18] covers the lower third of the range and tops out near 3.3 eÅ.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04, B-05, B-06 (D-04, D-05, F-01)
- Registry changes made in this phase: none
