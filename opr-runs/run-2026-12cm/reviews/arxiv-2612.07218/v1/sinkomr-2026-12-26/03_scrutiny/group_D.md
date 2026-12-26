# Phase 3: Group D, Locked domain walls at remanence

### D-01: Geometry said to favour locking

**Claim (verbatim).** "we use this preparation protocol in combination with geometrical parameters of the double helix that favour the stabilisation of locked domain walls" (p. 8)

**Internal evidence.** No simulation of the measured structure or of any wall state is shown.

**Literature.** Donnelly et al. [C-001] found locking in a helix of radius 66 nm, pitch 1.35 µm, wire diameter 80–85 nm, and attribute it to the higher torsion:curvature ratio of 'higher helix pitch and lower helix radius'. Their other helix (73 nm, 1.14 µm) did not lock. The ratio (pitch/2π)/radius is about 3.3 (locked), 2.5 (not locked) and here 1.7; the gap between strand surfaces is 2×170 − 110 = 230 nm here against their 50–70 nm.

**Alternatives.** Radius '170 nm' might be a different quantity; the paper states it as the helical radius. Thicker wires change the balance.

**Standard practice.** A design statement of this kind is normally backed by a calculation (P-16). Morales-Fernández et al. [23] was read as abstract only [C-005] and may report this geometry.

**Strongest reading.** The geometry was intended to host locked walls; whether it does rests on D-03.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 13; C-001
- **Would settle it:** Micromagnetic relaxation of the measured geometry, comparing locked and unlocked energies.
- **Summary:** No simulation of this geometry; its ratios lie outside the cited locked example.

### D-02: Three equivalent states by rotating the initialising field

**Check.** For a helix, a rotation about the axis is equivalent to a shift along it, so initialising at different azimuths places walls at rotated positions. The three images are of three separately prepared states, which the text calls effectively equivalent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f–h
- **Summary:** Screw symmetry makes azimuth equivalent to axial shift.

### D-03: Locked walls identified from contrast polarity

**Claim (verbatim).** "Its polarity and spatial distribution are compatible with the expected response of locked domain wall pairs, supporting their identification in these measurements." (p. 8)

**Internal evidence.** Bright contrast appears for one initialising direction and dark for the other (Fig. 3f,g), localised and near ±1°. The reading as locked walls uses only the direction of the cores (Fig. 3e). A head-to-head or tail-to-tail wall also carries net charge ±2 Ms A, set by which way the sample was initialised and not by the core. In Fig. 3f the upper wall is head-to-head (positive charge, field upward, expected dark for a tip moment upward) and the core points down (opposite sign). The observed bright contrast therefore needs the core term to outweigh the net charge at the tip.

The tail-to-tail wall in the lower strand, about three times farther from the tip, adds only a few per cent. Order of magnitude, with wire radius R = 55 nm, A = πR² = 9.5×10⁻¹⁵ m², Ms = 8×10⁵ A/m (paper's simulation value), assumed wall length Δ = 120 nm and tip-pole to core distance d = 200 nm: Q = 2 Ms A = 1.5×10⁻⁸ A·m; m = Ms A Δ = 9×10⁻¹⁶ A·m². For a pole-like nanorod tip the force gradient goes as ∂B/∂z, and dipole/monopole = 3m/(Q d) ≈ 0.9. Halving or doubling Δ or d moves the ratio from about 0.45 to 1.8, so the predicted sign is not fixed by the argument given.

**Literature.** Locked walls were imaged by X-ray tomography in a thinner, tighter double helix [C-001]; that does not fix this sample.

**Alternatives.** Unlocked walls add the two terms and would give dark in Fig. 3f, so with the stated tip polarity they are disfavoured. A single wall in one strand, other wall types (vortex or hybrid walls are said to be favoured in cylindrical wires [C-002]) or a defect-pinned texture are not examined.

**Standard practice.** A forward calculation of the MFM signal for the candidate states (P-13).

**Defence.** The sentence is worded tentatively, and bright contrast does argue against unlocked transverse walls. The Conclusions (p. 13) go further ("we demonstrate that the locked domain wall state can be nucleated"), which needs the other candidates excluded.

**Strongest reading.** A localised texture whose stray field follows the initialising field, with a polarity that unlocked transverse walls would not give; locked walls are a candidate not yet shown to reproduce it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e–g; C-001
- **Would settle it:** Compute the lifted MFM image for locked, unlocked and single-wall states of the measured geometry and tip.
- **Summary:** The sign argument omits the net wall charge; no stray-field forward model.

### D-04: Caption: bright for tip parallel to the walls

**Claim (verbatim).** "A bright MFM contrast is observed when the tip magnetization is parallel to the magnetization of the locked domain walls." (Fig. 3 caption (f, g))

**Internal evidence.** In Fig. 3f the tip moment points up, the green wall cores point down, the header reads 'Antiparallel' and the contrast is bright; 3g is the reverse. The caption of Fig. 3d and the formula text agree with the panels. The f and g sentences of the caption are swapped.

**Literature.** None.

**Alternatives.** The caption might refer to the initialising field, which is parallel in f; it says magnetization of the locked walls.

**Standard practice.** P-9.

**Strongest reading.** Bright for cores antiparallel to the tip.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f,g and p. 8
- **Would settle it:** Correct the caption of Fig. 3f and 3g.
- **Summary:** Panel 3f draws the cores opposite to the tip moment.

### D-05: Bipolar contrast from flux closure

**Claim (verbatim).** "This bipolar contrast originates from the stray field associated with magnetic flux closure in the locked configuration and is reminiscent of a magnetic dipole." (p. 8)

**Internal evidence.** Fig. 3h shows a bright and dark pair. Seen from the side, the positive and negative charges of the head-to-head and tail-to-tail walls on opposite strands give such a pair whether or not the cores are reversed.

**Literature.** None specific.

**Alternatives.** Net wall charges, as above.

**Standard practice.** P-13.

**Strongest reading.** A dipole-like pair consistent with two oppositely charged walls; it does not by itself show locking or flux closure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h
- **Would settle it:** Forward MFM images of locked and unlocked walls in this orientation.
- **Summary:** Bipolar image is seen; its origin in flux closure is not isolated.

### D-06: Dipole-like three-dimensional stray field

**Claim (verbatim).** "We harness the rotational symmetry of the helix to probe the three-dimensional stray field surrounding this bound state, identifying its dipole-like structure." (Abstract)

**Internal evidence.** The three azimuths give bright, dark and two-lobed images, the pattern of a transverse dipole seen from two ends and from the side.

**Literature.** Not needed.

**Alternatives.** The dipole character does not say which wall state produces it (D-03).

**Standard practice.** One lift height and three separately prepared states give a qualitative map, not a field reconstruction.

**Strongest reading.** As written, qualitatively ('dipole-like').

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f–h
- **Summary:** Bright, dark and bipolar views are what a dipole gives.

### D-07: Flux channelling and topological textures

**Check.** Donnelly et al. report vortices in the magnetization and antivortices in free space for locked walls, from simulation consistent with tomography [C-001]. Nothing in the present paper measures it, and the sentence does not say it does.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited work reports this for its structures.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
