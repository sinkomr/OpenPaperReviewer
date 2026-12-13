# Group A: Films and strain

Re-read: p.2 right column, p.3 left column top, Fig. 2(a)–(d) and caption (page rendered at 250 dpi).

### A-01: atomic-scale image shows ordered lattice

**Check.** Fig. 2(a) shows a periodic atomic-column contrast over a few nanometres with an overlaid Cr/Sb model; the imaging technique (presumably STEM), the region imaged and whether it is from a "pristine" or "strained" film are not stated (P-30). As a statement that the imaged region is crystalline and well ordered it is supported; "high structural quality of the epitaxial films" in general rests on one small field of view.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: streaky RHEED

**Check.** Fig. 2(b) shows three sharp streaks, as stated; it is an ordinary indication of a flat, epitaxial surface. Diffraction conditions and which film it belongs to are not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: (0002) peak shifts from 32.13° to 31.35°

**Check.** Fig. 2(c) shows the black (pristine) CrSb(0002) peak near 32.1° and the red (strained) one near 31.35°, while the Al2O3(0006) peak sits at the same angle (≈ 41.7°) in both scans, which suggests the angular scales agree (P-29). The peaks are broad, as expected for 10 nm films.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: c-axis lattice constant 0.2784 → 0.2851 nm, 2.4% expansion

**Claim (verbatim).** "This peak shift indicates that the lattice constant along the c-axis increases from ∼ 0.2784 nm to ∼ 0.2851 nm calculated using Bragg's law, leading to a relatively strong lattice expansion of δc/cinitial ≈ 2.4%." (p.2 right)

**Internal evidence.** With Cu Kα1 (λ = 0.15406 nm, not stated in the paper), d = λ/(2 sin θ) gives 0.2784 nm at 2θ = 32.13° and 0.2851 nm at 31.35°: the numbers reproduce. These are the (0002) spacings, d(0002) = c/2, so the c lattice constants are ≈ 0.557 and 0.570 nm. The ratio, 0.2851/0.2784 = 1.024, is correct either way, so the 2.4% relative change stands.

**Literature.** Bulk CrSb has c = 5.47 Å [C-006, quoting the published structure], giving d(0002) = 0.2735 nm and 2θ ≈ 32.7°. The film called "pristine" is therefore already expanded by ≈ 1.8% along c, and the "strained" one by ≈ 4.2%, relative to bulk. Other CrSb films grown elsewhere show c = 5.58 Å [C-006], close to this paper's "pristine" film.

**Alternatives.** A c-axis expansion can come from epitaxial strain, but also from off-stoichiometry (excess Cr in interstitial sites expands NiAs-type lattices), defects or a different phase. No composition measurement is given (P-28), and only a symmetric θ–2θ scan is shown (P-27).

**Standard practice.** Strain claims normally rest on in-plane and out-of-plane parameters (reciprocal-space maps), and on the bulk reference value (P-27). Neither is given.

**Strongest reading.** The (0002) spacing of the "strained" film exceeds that of the "pristine" film by 2.4%. The quoted values are d(0002), not the c lattice constant, and the "pristine" film is not at the bulk lattice parameter.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2 right, Fig. 2(c); C-006
- **Would settle it:** a reciprocal-space map of both films with the bulk reference, and a composition measurement

### A-05: substrate mismatch introduces uniform, substantial strain

**Claim (verbatim).** "Besides, we further investigate CrSb films grown on Al2 O3 substrates, where lattice mismatch between them introduces a uniform yet substantial strain into the CrSb lattice." (p.2 right)

**Internal evidence.** Both the "pristine" and the "strained" films are described as grown by MBE on Al2O3 (p.2) and both are 10 nm thick (Fig. 2 caption). The paper does not say what was different in the growth of the two (substrate cut, temperature, rate, flux ratio, buffer, annealing). If lattice mismatch with the same substrate produced the strain, it should be present in both. Uniformity is asserted, but only one broad out-of-plane peak is shown, with no in-plane data or depth information.

**Literature.** Not needed for the logic of the gap.

**Alternatives.** Different growth conditions, stoichiometry or relaxation state could each produce the difference between the two films; nothing in the paper separates them.

**Standard practice.** P-28 (growth conditions that distinguish the samples) and P-27 (in-plane and out-of-plane strain) are not met.

**Strongest reading.** Two films on Al2O3 differ in their (0002) spacing. Their origin and the uniformity of the strain are not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.2 right; Fig. 2 caption
- **Would settle it:** the growth parameters of each film, and an RSM showing in-plane and out-of-plane lattice constants

### A-06: AHE absent in pristine, hysteretic in strained

**Check.** Fig. 2(d) shows a hysteretic loop of ≈ ±0.35 Ω with coercive field ≈ 0.1–0.2 T for the strained film and a flat trace at ≈ 0 for the pristine one, as stated. The measurement temperature, geometry and whether the ordinary Hall slope and offsets were removed are not given (P-26); the flat pristine trace with no visible ordinary Hall slope suggests a background was subtracted. As a description of the plotted data the claim holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: AHE implies lateral strain and the emergence of SOC

**Claim (verbatim).** "Since the lattice strain along c-axis solely prohibits this anomalous Hall effect [21], the non-vanishing Rxy thus indicates the existence of lateral lattice strain and also the emergence of spin-orbit coupling." (p.3 left)

**Internal evidence.** The only evidence is Fig. 2(d). No in-plane lattice parameter is measured, so "lateral lattice strain" is inferred, not observed. Spin-orbit coupling does not "emerge": it is present in CrSb regardless (Sb is heavy); what a symmetry change can do is make an anomalous Hall response allowed. A hysteretic, spontaneous AHE also implies a field-switchable net magnetization or Hall vector, which sits uneasily with the paper's framing of "zero net magnetization" for the device film.

**Literature.** [21] reports, in its abstract, that in CrSb films crystal-symmetry manipulation reconstructs the order "from a collinear Néel vector to a canted one" and "generates a room-temperature spontaneous anomalous Hall effect" [C-004]. That supports a symmetry-lowering origin of AHE, accompanied by canting, for films of the orientations studied there; whether [21] states that c-axis strain alone forbids the AHE could not be checked (abstract only). The general link between AHE and SOC is standard [35].

**Alternatives.** A small ferromagnetic secondary phase or Cr-rich regions; an interfacial moment; canting of the Néel vector by DMI (as in [21]) without in-plane strain. None is excluded.

**Standard practice.** In-plane XRD or RSM (P-27); magnetometry to bound a net moment; phase-purity check (P-13).

**Strongest reading.** The strained film shows a hysteretic Hall signal, which indicates lowered magnetic symmetry and a switchable net Hall vector (probably canting). Lateral strain and an "emergence" of SOC are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3 left, Fig. 2(d); C-004
- **Would settle it:** in-plane lattice parameters of the strained film and a magnetometry measurement of its net moment

### A-08: strain modifies symmetry while preserving compensated order [21]

**Claim (verbatim).** "This strain engineering provides an effective approach to modify the crystal symmetry and spin-dependent electronic structure of CrSb while preserving its compensated antiferromagnetic order [21]." (p.2 right)

**Internal evidence.** No measurement in this paper addresses whether the order stays compensated; Fig. 2(d) shows a spontaneous hysteretic AHE in the strained film.

**Literature.** The abstract of [21] describes reconstruction of the altermagnetic order to a canted Néel vector [C-004]. Canting implies the order is no longer fully compensated, so [21] supports "modify the crystal symmetry" but only in part "preserving its compensated antiferromagnetic order".

**Alternatives.** Not applicable.

**Standard practice.** A magnetometry or XMCD bound on net moment would test preservation.

**Strongest reading.** [21] shows crystal-symmetry manipulation of CrSb films that changes the magnetic order (canting) and yields an AHE; full compensation is not shown here or in [21]'s abstract.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2 right, Fig. 2(d); C-004
- **Would settle it:** a measured upper bound on the net magnetization of the strained films

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-07 (for C-04, E-02, F-01, F-03)
- Registry changes made in this phase: none (headline flags for A-04 and A-06 set to no in Phase 2)
