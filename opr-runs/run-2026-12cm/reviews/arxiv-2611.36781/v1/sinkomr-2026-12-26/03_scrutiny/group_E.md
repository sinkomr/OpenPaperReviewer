# Phase 3: Group E, Topology

### E-01: Out-of-plane components from cross-sections

**Check.** The data are not supplied. The paper itself states that these images cannot determine the three-dimensional topology.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Fig. S9 with displacement uncertainties and depth positions.
- **Summary:** Fig. S9 is not available; the paper says ADF cannot fix the moiré-scale out-of-plane field.

### E-02: Choice of out-of-plane proxy

**Claim (verbatim).** "We instead use the displacement of each Nb atom relative to the midpoint of the neighboring Na sheets (uz) as a proxy for the out-of-plane polarization (36)." (p. 5)

**Internal evidence.** Fig. 4G has mean u_z of about -0.29 Å and Fig. 4H about +0.18 Å (digitized). A global shift of this size changes Q (E-04).

**Literature.** Ref. 36 is the unavailable supplement.

**Alternatives.** A different reference plane, cation set or oxygen contribution would change the zero of u_z. No comparison of proxies is given.

**Standard practice.** P-16 robustness is not shown.

**Strongest reading.** A reasonable first proxy for the model; not a test of the topology's robustness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4G-H
- **Would settle it:** Q recomputed with Born-effective-charge dipoles or a DFT polarization, and with other choices of the u_z zero.
- **Summary:** The proxy is defined but not validated, and the sign of u_z relative to zero controls the topological charge.

### E-03: Core-to-surround reversal

**Claim (verbatim).** "The polar textures therefore exhibit in-plane winding around a core alongside an out-of-plane component that reverses between the core and its surroundings, so that the vector field wraps the order-parameter sphere and carries a non-zero topological charge" (p. 5-6; Fig. 4G-H)

**Internal evidence.** Colours of Fig. 4G-H were converted to u_z with the panel's colour bar and sampled at vortex centres located from Fig. 4E-F (Å; assumes the panels share a field of view; scatter between sites 0.01-0.04):

| plane | CCW core | CW core | between like cores (antivortex) |
|---|---|---|---|
| upper (G) | +0.07 | -0.31 | -0.28 |
| lower (H) | +0.38 | -0.19 | +0.19 |

In the upper plane only CCW cores differ in sign from their surroundings; in the lower only CW cores. Fig. 5A shows the same: CCW and CW regions lie at opposite heights.

**Literature.** Meron-antimeron networks are predicted for twisted bilayers [C-008].

**Alternatives.** A square array of alternating half-charged textures (merons and antimerons) is the ordinary alternative. Here the u_z offset makes the net charge one per cell instead.

**Standard practice.** P-26: the antivortices at the cell corners are not discussed.

**Strongest reading.** As written the claim holds in the model for one vortex type in each plane (counterclockwise above, clockwise below), which matches the sense that dominates the experimental map of that plane. What is not shown is that it survives the choice of u_z zero: the upper core is only +0.07 Å, and moving the zero by -0.10 Å removes the charge (E-04).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E-H, 5A
- **Would settle it:** Release the model polar field, or tabulate u_z at all vortex and antivortex centres.
- **Summary:** The reversal is modelled, holds for one vortex type per plane, and depends on an untested zero of u_z (upper core only +0.07 Å).

### E-04: Topological charge per cell

**Claim (verbatim).** "In the top membrane, the two cores within the moiré cell contribute Q1 = +1.08 and Q2 = +0.92, giving a total of Q = +2. In the bottom membrane, the corresponding basins yield Q1 = −1.05 and Q2 = −0.95, giving Q = −2." (p. 6; fig. S11; Figs. 4, 5)

**Internal evidence.** For a periodic field with a CCW vortex, a CW vortex and two antivortices per cell, Q = (1/2) Σ w·s, where w = +1 (vortex) or -1 (antivortex) is the in-plane winding and s the sign of u_z at that point. |Q| = 2 needs both vortex cores of one sign and both antivortices of the other. Fig. 4G-H gives opposite signs at the two vortex cores (E-03):

upper: (1/2)[(+1) + (-1) - (-1) - (-1)] = +1; lower: (1/2)[(+1) + (-1) - (+1) - (+1)] = -1.

That the cell holds one vortex of each sense follows from the figure: vortices of one sense repeat every 80-85 pixels, about 4 arrow spacings of 21 pixels in Fig. 4C, and L/a = 3.8. So the 'two cores' of one moiré cell cannot both be of the same sense. A separate digitization in verification gave the same u_z values within 0.02 Å.

A lattice (Berg-Lüscher) calculation on a smooth field built from the digitized values gives Q = +1.00 and -1.00, with basin contributions 1.00 and 0.00. The result does not depend on the in-plane amplitude. It depends on the zero of u_z: shifting the upper plane by -0.10 Å gives Q = 0, and removing its panel mean gives -1.

**Literature.** The Q integral is standard [C-004].

**Alternatives.** The text's basins may come from a differently averaged field, or a cell twice the moiré cell could hold Q = ±2; neither is stated, and Q1, Q2 are given as the two cores of one moiré cell.

**Standard practice.** No uncertainty or convergence test for Q.

**Strongest reading.** Net charges of opposite sign and magnitude one per moiré cell, if the plotted u_z zero is right. Assumes Fig. 4G-H is the field integrated. Headline: no, because the title and abstract need opposite non-zero charges (E-07), not the magnitude 2; the value appears in the results and conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E-H, Fig. 5A
- **Would settle it:** Publish the moiré-averaged P field and basin masks and recompute Q over a whole periodic cell.
- **Summary:** The plotted fields imply |Q| = 1 per cell (about 1 and 0 for the two cores), with opposite sign in the two planes, not ±2.

### E-05: Skyrmion lattices revealed

**Claim (verbatim).** "Using depth-resolved atomic-scale electron microscopy and machine-learning atomistic modeling, we reveal spatially registered polar skyrmion lattices in twisted NaNbO3 membranes." (Abstract; p. 7)

**Internal evidence.** Measured: in-plane vortex lattices (D-01) and their reversal (D-02). Modelled: u_z (Fig. 4G-H) and Q. The text says ADF cannot give the moiré-scale out-of-plane field. The abstract names modelling, but p. 6 and the conclusion call the experimental patterns signatures of skyrmion lattices.

**Literature.** Vortex arrays in twisted BaTiO3 [C-001] and SrTiO3 [C-002] have similar in-plane structure; meron-antimeron networks are predicted [C-008].

**Alternatives.** Vortex-antivortex array without net charge; meron-antimeron lattice; skyrmion lattice. These differ only in u_z, which is not measured on the moiré scale, and the model's u_z zero is untested (E-02).

**Standard practice.** A single twist angle, one potential, no first-principles check of the polar field in the main text.

**Strongest reading.** Experimental in-plane vortex lattices, consistent with a model whose net charge per cell is ±1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4; C-008
- **Would settle it:** Depth-resolved measurement of the moiré-scale out-of-plane component, for example from slice-resolved ptychography or tilted-beam data.
- **Summary:** Experiment shows in-plane vortex lattices; the out-of-plane part and hence the skyrmion class come from the model alone.

### E-06: Handedness preserved

**Check.** P·(∇×P) is quadratic and Q is odd in P, so the statement follows. At the vortex cores, sign(u_z)·sign(ω_z) is positive in both planes (digitized Fig. 4). Only the z-z part of the product was checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Under P to -P the product is even and Q odd; plotted signs agree.

### E-07: Opposite charges

**Claim (verbatim).** "The lattices carry opposite topological charges, forming a topologically compensated pair" (Abstract)

**Internal evidence.** The digitized fields give Q = +1 upper and -1 lower (E-04), so the pair compensates even though the magnitude differs from the text. This is a model result (E-05).

**Literature.** An opposite-u_z, same-handedness skyrmion bilayer was predicted for 36.87° twisted SrTiO3 [C-004]; the paper cites that work only for large-angle skyrmions.

**Alternatives.** Charge is set by the u_z zero in each plane (E-02).

**Standard practice.** Only the two planes next to the interface are evaluated; the charge of the whole membrane is not.

**Strongest reading.** In the model, the two interfacial planes carry opposite net charge.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4E-H
- **Summary:** The plotted model fields give net charges of equal size and opposite sign (+1 and -1).

### E-08: A synthetic anti-polar skyrmion pair

**Claim (verbatim).** "The resulting state may therefore be regarded as a “synthetic anti-polar skyrmion pair”." (p. 6)

**Internal evidence.** The paper draws the analogy to synthetic antiferromagnets.

**Literature.** Ref. 26 reports, for twisted SrTiO3, two layers with opposite out-of-plane polarization, both right-handed, likened to antiferromagnetically coupled skyrmions and named a polar bilayer-skyrmion [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Prior prediction of the same structure should be credited where it is introduced.

**Strongest reading.** The name is apt; the concept is not new, while its experimental setting is different.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** State how this differs from the predicted polar bilayer-skyrmion of ref. 26.
- **Summary:** The configuration was already predicted as a 'polar bilayer-skyrmion' in a cited work, which the paper does not say here.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
