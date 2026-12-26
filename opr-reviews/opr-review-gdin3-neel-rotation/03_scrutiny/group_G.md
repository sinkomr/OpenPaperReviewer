# Group G: Literature context and significance

Registry change: the original G-02 ("Neutron diffraction measurements on powder samples identified a C-type AFM structure with propagation vector k = (0, 1/2, 1/2) [17].") bundled the structure (which holds) with the technique and sample form (which do not). It was split into G-02 (structure) and G-06 (technique and sample form), and `02_claims_registry.md` was updated.

### G-01: Earlier studies were on polycrystalline GdIn3

**Claim (verbatim).** "Earlier studies on polycrystalline GdIn3 established antiferromagnetic (AFM) ordering below a Néel temperature TN ≈ 46 K [15–17]" (Sec. I, p. 2)

**Internal evidence.** The paper itself cites [15], [16], [19], [20] for single-crystal flux growth (Sec. II A), and the reference list gives [16] as "Physical Properties of Antiferromagnetic Single Crystal GdIn3", [18] "Resistivity of the GdIn3 single crystal", [19] "Magnetization of NdIn3, GdIn3 and DyIn3 single crystals".

**Literature.** Malachias et al. [17] (C-006, abstract): "A resonant x-ray magnetic diffraction study was performed for pure and (Cd,Ga)-doped GdIn3 single crystals", with bulk TN ≈ 44 K and single-crystal specific heat and susceptibility. Silva et al. [16] (C-009) record title confirms a single-crystal study (content not read).

**Alternatives.** None.

**Standard practice.** Describe prior work accurately, particularly where novelty is implied (A-01: "We report the synthesis of high-quality GdIn3 single crystals").

**Strongest reading.** Earlier studies, including on single crystals, established AFM order with TN ≈ 44-46 K.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A, reference list [16], [18], [19]; C-006
- **Would settle it:** a corrected description of [15]-[19].

### G-02: Ref. [17] identified a C-type structure with k = (0, 1/2, 1/2)

**Check.** C-006 (abstract) reports "propagation vector τ = [1/2, 1/2, 0]", "parallel spin propagation along the c direction ... and antiparallel propagation along a and b": a C-type structure, equivalent to (0, 1/2, 1/2) under cubic symmetry. Supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006

### G-06: The structure was found by neutron diffraction on powder

**Claim (verbatim).** "Neutron diffraction measurements on powder samples identified a C-type AFM structure" (Sec. I, p. 2)

**Internal evidence.** The paper itself notes later that neutron diffraction on natural Gd compounds is "experimentally challenging owing to the large neutron absorption cross section".

**Literature.** C-006 (abstract): the structure was determined by resonant x-ray magnetic diffraction on single crystals.

**Alternatives.** Another neutron powder study might exist, but [17] is the one cited and it is not one.

**Standard practice.** Correct attribution of method.

**Strongest reading.** Resonant x-ray magnetic diffraction on single crystals identified the C-type structure [17].

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; paper: Sec. III C p. 7
- **Would settle it:** correcting the sentence.

### G-03: GdIn3 is not an altermagnet candidate

**Check.** In a collinear C-type state with k = (0, 1/2, 1/2) on a Bravais lattice of Gd, opposite-spin sites are connected by a lattice translation combined with time reversal, which excludes altermagnetism in the sense of [35]; the argument in the paper is correct. Yin et al. (C-007) describe the AFM state as a type-IV magnetic space group; the paper's "type-II antiferromagnet" is non-standard wording but does not affect the conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### G-04: C/E-type coexistence favours skyrmion nucleation

**Claim (verbatim).** "Importantly, the coexistence of competing C-type and E-type antiferromagnetic phases in the vicinity of the spin-flop transition field, combined with the inherent exchange frustration of the cubic lattice, creates conditions potentially favorable for the nucleation of topologically non-trivial spin textures." (Sec. III C, p. 7)

**Internal evidence.** The premise is not established: the E-type state is described two paragraphs earlier as "a possible magnetic configuration rather than an experimentally established magnetic structure" (D-07), and no coexistence is measured. Frustration is modest (C-03). No calculation of the C/E free-energy degeneracy is given.

**Literature.** The cited skyrmion works [37]-[50] concern other systems; not read (not needed: the premise fails inside the paper).

**Alternatives.** Not applicable.

**Standard practice.** A proposal is fine as a proposal; here it is stated as following from a coexistence that was not observed.

**Strongest reading.** Lorentz TEM, SANS or topological Hall measurements near Bsf would be of interest; nothing in the paper indicates skyrmions.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-07, C-03
- **Basis:** paper: Sec. III C pp. 6-7
- **Would settle it:** field-dependent magnetic diffraction showing a second phase near Bsf.

### G-05: GdIn3 as a platform

**Claim (verbatim).** "Overall, GdIn3 provides a useful platform for investigating competing exchange interactions, effective magnetic anisotropy, field-induced magnetic reorientation, and low-energy magnetic excitations in cubic rare-earth intermetallic compounds." (Sec. IV)

**Internal evidence.** The field-induced reorientation (D-05) and the multi-shell exchange description (E-05) stand; the anisotropy and low-energy-excitation parts rest on the 28 K gap, which does not (F-08).

**Strongest reading.** GdIn3 single crystals show a low-field Néel-vector reorientation and can be described by competing multi-shell exchange; their low-energy excitations remain to be measured.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** a direct measurement of the magnon spectrum.

## Group G summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-02 (E-05, G-03)
- Registry changes made in this phase: G-02 split into G-02 and G-06
