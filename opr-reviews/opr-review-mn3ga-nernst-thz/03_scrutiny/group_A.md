# Group A: Samples and set-up

### A-01: Film growth and composition

**Claim (verbatim).** "Epitaxial Mn3−x Ga thin films with a thickness of 30 nm and x = 0.14 ... were grown on double-side-polished MgO(110) substrates (0.5 mm) by ultrahigh-vacuum magnetron sputtering, with the composition determined using inductively coupled plasma spectroscopy." (p1R-p2L)

**Internal evidence.** The statement describes what was done, and nothing in the paper contradicts it. No growth temperature, rate, pressure or anneal is given; how the 30-nm thickness was determined is not stated; x = 0.14 carries no uncertainty and it is not said whether the ICP was done on this film or on a companion film (P-24, P-25, P-26, P-32, P-33). The composition matters to the interpretation: Mn-rich Mn3-xGa (small x) is the range where a low-temperature magnetoelastic instability is strongest [C-008], and the paper invokes such an instability for its 190 K kink (E-07).

**Literature.** Not needed for a method statement.

**Alternatives.** Not applicable.

**Standard practice.** A thin-film paper normally gives growth conditions, thickness calibration (X-ray reflectivity or similar) and the composition with its uncertainty, measured on the film. These are reporting gaps; they do not make the description wrong.

**Strongest reading.** The films were sputtered on MgO(110) and their composition measured by ICP as stated; details needed to reproduce them are missing.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p1R-p2L

### A-02: Out-of-plane kagome orientation from XRD

**Claim (verbatim).** "Room-temperature X-ray diffraction confirms the hexagonal D019 phase with a predominant (022̄0) reflection alongside the MgO substrate features (Fig. 1b), which indicates an out-of-plane kagome orientation with the (0001) planes normal to the substrate surface [29]." (p2L; Fig. 1b)

**Internal evidence.** Fig. 1b shows a 2θ scan (log scale) with film peaks labelled (01-10), (02-20), (02-23) and (04-40) next to the MgO substrate pattern. The (h0-h0)-type series is what a film with (0001) planes perpendicular to the surface gives in a symmetric scan, so the out-of-plane orientation is shown. The (02-23) peak shows a minority of tilted grains, which the paper itself acknowledges (C-09); its fraction is not estimated (P-30). No φ scan, rocking curve or reciprocal-space map is shown, so "epitaxial" and, importantly for Figs. 2-3, the in-plane direction of the c axis are not established by a structural measurement (P-31). The magnetic anisotropy in Fig. 2 (hysteretic easy-plane vs linear hard-axis response) does act as an indirect marker of a single in-plane c-axis direction.

**Literature.** Raju et al. [C-005] grew Mn3Ga on MgO(110) (with a W buffer) and report ab-axis oriented films with the kagome plane normal to the film, the epitaxial relation MgO(110)[001]||W(211)[011]||Mn3Ga(01-10)[0001] from φ scans and TEM. This supports the orientation as plausible for the substrate; it is not a measurement of these films, which have no W buffer.

**Alternatives.** A mixture of in-plane c-axis variants (twinning) would give the same 2θ scan; the clean two-fold anisotropy of Fig. 2 argues against a large second variant, but nothing quantifies it.

**Standard practice.** For an oriented film, a φ scan or pole figure normally accompanies the 2θ scan to establish epitaxy and in-plane alignment (P-31). Its absence narrows what XRD alone establishes; it is a gap rather than a contradiction.

**Strongest reading.** The film is predominantly oriented with (0001) planes normal to the substrate, with some tilted minority grains; in-plane epitaxy and a single c-axis direction are not shown by XRD.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-005

### A-03: THz emission set-up

**Check.** A standard transmission-geometry THz emission set-up (800 nm, 35 fs, 1 kHz, 0.25 mJ/cm2, ZnTe EO sampling, wire-grid polarizers). Spot size, absorbed fluence and the cross-calibration of the Ex and Ey channels are not stated (P-5, P-46); this does not affect the description.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Thickness exceeds penetration depth

**Claim (verbatim).** "the 30-nm thickness of Mn3 Ga exceeds the typical optical penetration depth of hexagonal Mn3 X metals at 800 nm [37]" (p2R)

**Internal evidence.** No optical constants of the film are given.

**Literature.** Matsuda et al. [C-002] give 22 nm for the pump penetration depth (1.55 eV, i.e. 800 nm) in sputtered Mn3Sn. 30 nm > 22 nm, so the statement is literally correct, but the margin is small (30/22 ≈ 1.4), and the value is for Mn3Sn, not Mn3Ga.

**Alternatives.** Not applicable to a numerical comparison.

**Standard practice.** A measured absorption profile or optical constants of the film would be normal where the argument rests on the ratio; see B-09 for why the margin matters.

**Strongest reading.** The film is about 1.4 times the penetration depth reported for Mn3Sn at 800 nm.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (B-01), A-04 (B-09)
- Registry changes made in this phase: none
