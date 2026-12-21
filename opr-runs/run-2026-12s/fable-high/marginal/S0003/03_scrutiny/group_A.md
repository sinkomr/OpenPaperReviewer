# Group A: Device and identification of the interlayer exciton

### A-01: Type-II alignment from the supercell calculation

**Claim (verbatim).** "the MoSe2/PEA heterostructure exhibits a type-II band alignment, with the valence band maximum originating from the Γ valley of PEA and the conduction band minimum located at the K valley of MoSe2" (p. 3; Fig. 1c)

**Internal evidence.** Fig. 1c shows what the sentence says: the lowest conduction state is MoSe2-projected, at "K", ≈ 1.38 eV; the highest valence state is PEA-projected, at Γ, ≈ −0.03 eV. The margin is small on the valence side: the highest MoSe2-projected valence state (at K, ≈ −0.13 eV) lies only ≈ 0.10 ± 0.03 eV below the PEA state (read from a 150-ppi raster). The Methods (p. 8) give PBE with DFT-D3 and mention no spin–orbit coupling, hybrid functional or strain check; from the lattice constants given there, the supercell strains the two layers by 0.4–4.4 % (my arithmetic). The plot is labelled Γ–K–M for a supercell of 17 MoSe2 cells; whether the bands were unfolded is not stated, and the "K valley" label depends on it.

**Literature.** None cited for the calculation. Earlier experimental work on these heterostructures reports interlayer emission [C-005, C-018], which fits a staggered alignment.

**Alternatives.** A 0.1 eV offset is within the usual spread of semilocal band alignments, so the order of the valence maxima could change with spin–orbit coupling, functional or strain; nothing in the paper tests this. The experiments support a staggered alignment independently of the calculation.

**Standard practice.** A statement of which k-points carry the band edges of a supercell needs band unfolding or a stated folding argument (P-2). Optional: a hybrid-functional or spin–orbit check.

**Strongest reading.** The PBE calculation, as plotted, gives a type-II alignment with a ≈ 0.1 eV valence offset; the experiments agree with a staggered alignment. That the transition is between Γ of PEA and K of MoSe2, and so momentum-indirect, rests on this calculation alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; paper: Methods p. 8
- **Would settle it:** the unfolded band structure with spin–orbit coupling, and the offset recomputed with a hybrid functional.
- **Summary:** PBE gives type-II with only ~0.1 eV valence offset; no spin–orbit, unfolding or robustness check, so the Γ–K (momentum-indirect) label rests on one semilocal calculation.

### A-02: A broad band near 1.45 eV in the heterostructure

**Check.** Fig. 1d shows the band, and the vector data of Fig. 2a put its peak at 1.433 eV with a FWHM of 148 meV at 4.47 μW, about 0.21 eV below the MoSe2 X0 line at 1.645 eV. The peak position depends on power (1.41–1.49 eV over 0.7–130 μW, Fig. 2b), so "around 1.45 eV" is a fair description.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted spectra show the band at 1.43–1.47 eV, about 0.2 eV below the MoSe2 exciton.

### A-03: Assignment of the band to an interlayer exciton

**Claim (verbatim).** "which is attributed to IX emission according to previous reports14, aligning with the calculation result in Fig. 1c" (p. 3)

**Internal evidence.** Several things shown in the paper point the same way. The band appears in the overlap region and not in monolayer MoSe2 (Fig. 1d, Fig. 2a), and lies below the emission of either layer. In the overlap region the MoSe2 neutral-exciton line is gone and only a weak 1.62 eV peak remains (254 counts against 795 for X0 on the bare monolayer, Fig. 2a), so the intralayer emission is quenched where the band appears. The decay is tens of nanoseconds (Fig. 1e, B-01), far slower than intralayer TMD emission. Across Fig. 4a the band energy follows both constituents: 1.39 eV for MoSe2/BA, 1.48 eV for WSe2/BA and WSe2/PEA, 1.53–1.54 eV for WSe2/EA and WSe2/HA, 1.80 eV for WS2/PEA. An emission whose energy moves with the TMD and with the perovskite involves both layers. The PLE evidence (A-04) is in Fig. S2, which I do not have.

The agreement with Fig. 1c is numerical only: the Kohn–Sham gap there is ≈ 1.38–1.41 eV. A semilocal gap is not an optical transition energy, and the paper's own Fig. 3d places the relaxed emission ≈ 0.47 eV below the unrelaxed excitation (E-03), so the match with 1.45 eV carries no weight either way.

**Literature.** The abstract of [14] reports that "the interlayer exciton emission is rather general among 2D perovskites and monolayer TMDs" and a blueshift with power [C-005]; [16] reports interlayer emission for WSe2 with (EA)2PbI4 and (PEA)2PbI4 [C-018]. Both were reached at abstract level only, and neither abstract names MoSe2/(PEA)2PbI4.

**Alternatives.** (a) Emission from in-gap states of the perovskite. (PEA)2PbI4 crystals can show an extrinsic broad band near 1.7 eV [C-001]. Here the band is at 1.45 eV, appears only with MoSe2 on top, and moves with the TMD, which argues against a perovskite-only origin; a spectrum of PEA alone under 633 nm in the 1.2–1.7 eV window is not shown (Fig. 1d plots PEA only above ≈ 2.2 eV). (b) Defect-bound emission of MoSe2: absent from the bare monolayer in Fig. 2a. Neither alternative accounts for the dependence on both layers.

**Standard practice.** The assignment uses the usual set of tests (P-12). A PEA-only spectrum under the same excitation would be a useful control (P-6) and is optional here. Whether the interlayer state is free, self-trapped or bound at the interface is a separate question, taken up in E-10.

**Strongest reading.** The band is emission from a state that involves both layers, with the hole side in the perovskite and the electron side in the TMD: an interlayer exciton in the broad sense. That is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1e, 2a, 4a; C-005; C-018
- **Summary:** Spatial coincidence, quenched MoSe2 emission, a tens-of-ns decay and a band energy that tracks both layers support an interlayer state; the agreement with the PBE gap adds nothing.

### A-04: PLE resonances of both layers

**Claim (verbatim).** "PLE spectrum (Fig. S2) shows that three resonance-enhanced peaks at approximately 1.6 eV, 1.85 eV, and 2.4 eV correspond to the A exciton and B exciton of the monolayer MoSe2 and the free exciton of PEA, respectively." (p. 3)

**Internal evidence.** The only evidence is Fig. S2, which was not supplied and is not on the arXiv record. The quoted energies agree with features elsewhere in the paper: X_A ≈ 1.63 eV and X_B ≈ 1.83 eV in Fig. 1f, and PEA emission at ≈ 2.35 eV in Fig. 1d.

**Literature.** [6] is cited for resonances of both layers being typical of interlayer emission; not opened.

**Alternatives.** Not assessable without the figure. A resonance at the PEA exciton would also appear for any MoSe2-side emission fed by transfer from the perovskite, so by itself it shows that excitation of PEA feeds the band, not which state emits.

**Standard practice.** PLE normalised to incident photon flux, with the detection window stated.

**Strongest reading.** The energies quoted are those of the layers' excitons as seen in other panels; what Fig. S2 shows cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (evidence only in Fig. S2, not available)
- **Would settle it:** Fig. S2 with its normalisation.
- **Summary:** The PLE spectrum is only in Fig. S2, which was not available.

### A-05: Uniform map taken to exclude defect-related emission

**Claim (verbatim).** "The PL mapping of IX (~1.45 eV) in Fig. 1b (right) indicates that IX emission is rather uniform across the entire heterostructure region, excluding defect-related localized emission as its origin." (p. 3; Fig. 1b)

**Internal evidence.** The map in Fig. 1b is smooth over an area of roughly 15 × 25 μm, on a normalised scale that is close to saturated over the bright area. The excitation spot is "approximately 1.2 μm" (p. 8), and the step size is not given. The map therefore shows uniformity averaged over about 1 μm².

**Literature.** For (PEA)2PbI4 crystals, broad sub-gap emission has been traced to in-gap states in the bulk, with intensity that varies from point to point and from flake to flake [C-001].

**Alternatives.** Emission from sparse, micrometre-scale features (wrinkles, bubbles, edges, isolated emitters) is excluded by the map. Emission from defect or in-gap states present at densities well above one per μm², in the perovskite or at the interface, would give the same smooth map; nothing in the map distinguishes it from intrinsic emission. A point in favour of an origin that does not depend on flake quality is elsewhere in the paper: all 34 devices emit, within a factor of 6.5 in reported PLQY (Fig. 2f), whereas the extrinsic band of [C-001] varied strongly between flakes.

**Standard practice.** Excluding defect emission normally takes a test whose outcome differs between the two cases, such as excitation-energy dependence or a comparison across crystals of different defect content (P-7, P-24). The paper needs this for E-10; here it is a caveat on one sentence.

**Strongest reading.** The emission is uniform on the micrometre scale, which excludes sparse localized emitters and nothing denser.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; paper: p. 8 (spot size); C-001
- **Would settle it:** PL of the band under excitation energies tuned through and below the layer resonances, or a comparison across perovskite crystals of deliberately different defect content.
- **Summary:** A map at ~1.2 μm resolution shows micrometre-scale uniformity; it cannot exclude defect or in-gap emitters denser than about one per μm².

### A-06: Blueshift with power

**Claim (verbatim).** "as the excitation power increases by nearly three orders of magnitude, the IX emission peak exhibits a continuous blueshift while maintaining its broadband emission (Fig. 2b)" (p. 4)

**Internal evidence.** Fig. 2b shows the shift. Tracing the centre of the upper contours of the vector plot, the band moves from 1.410 eV at 0.7 μW to 1.493 eV at 130 μW, a shift of about 83 ± 8 meV, and stays broad. The power axis runs from 0.6 to 140 μW, a factor of about 220 or 2.3 decades, which is not "nearly three orders of magnitude".

**Literature.** Not needed.

**Alternatives.** None for the observation.

**Standard practice.** Met: the series is shown.

**Strongest reading.** A continuous blueshift of about 80 meV over 2.3 decades of power, with the band staying broad.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** correcting the stated range to the plotted one.
- **Summary:** The blueshift (~83 meV) and persistent width are shown; the power range plotted is 2.3 decades, not nearly three.

### A-07: Blueshift assigned to dipole–dipole repulsion

**Claim (verbatim).** "which is attributed to the dipole-dipole repulsion resulting from the permanent vertical dipole moment of the IX19 (Fig. S3)" (p. 3)

**Internal evidence.** The sign of the shift fits. So does its size: a parallel-plate estimate, ΔE = n e² d / (ε0 εr) with d = 1.0 nm and εr = 5, gives 36 meV per 10¹² cm⁻², so 83 meV needs n ≈ 2 × 10¹² cm⁻²; a steady-state estimate at 139 μW (absorbed fraction 1–5 %, lifetime 9–43 ns, spot area 1.1 × 10⁻⁸ cm²) gives 4 × 10¹² to 8 × 10¹³ cm⁻² before diffusion. The dependence on power fits less well. Repulsion gives a shift proportional to density. From Fig. 2b, 59 % of the total shift (49 of 83 meV) occurs between 0.7 and 12.5 μW. A shift proportional to power would put 9 % there; one proportional to the emitted intensity, which follows P^0.71 by Fig. 2c, about 17 %; one proportional to log P, 55 %. The shift is close to logarithmic in power. Fig. S3 is not available.

**Literature.** [19] is cited for dipolar repulsion of interlayer excitons in TMD bilayers; not opened. The abstract of [14] also attributes the blueshift in these heterostructures to "the repulsive dipole-dipole interaction" [C-005].

**Alternatives.** Progressive filling of a distribution of localized or tail states, or pair-type recombination, gives a blueshift that is logarithmic in power. Nothing in the main text separates this from repulsion; the two could act together.

**Standard practice.** A shift plotted against a density estimate, with the expected linear slope (P-7). The density is not estimated in the paper.

**Strongest reading.** The blueshift has the sign and the magnitude that dipolar repulsion can produce. Its near-logarithmic power dependence is not what repulsion alone gives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** peak energy against exciton density (from absorbed power and measured lifetime at each power), compared with the linear law.
- **Summary:** Sign and size fit dipolar repulsion, but 59 % of the shift occurs below 12.5 μW, a near-logarithmic dependence that state filling also gives; no density analysis is shown.

### A-08: Emission regardless of twist angle

**Claim (verbatim).** "Regardless of the twist-angle, stable IX emission can be achieved in dry-transferred 2D perovskite/monolayer TMD heterostructures, which is verified by excitation power-dependent photoluminescence (PL), photoluminescence excitation (PLE), time-resolved PL (TRPL), and transient absorption (TA) studies." (pp. 2–3)

**Internal evidence.** The four techniques listed characterise the emission of individual devices. None of them varies or measures a twist angle, and no twist angle is reported for any device. What the paper does show is that all 34 MoSe2/PEA devices emit (Fig. 2f), against 9 of 27 WSe2/MoSe2 devices (p. 5). If the 34 were stacked without alignment, that would be indirect support, but the paper does not say how they were oriented.

**Literature.** The abstract of [14] says the emission occurs "without the need of thermal annealing or specific geometric arrangements" [C-005].

**Alternatives.** Not applicable.

**Standard practice.** A claim of independence from a parameter needs the parameter measured across the samples (P-19).

**Strongest reading.** Interlayer emission was found in every one of 34 dry-transferred devices; independence of twist angle is taken from earlier work, not shown here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2–3; paper: Fig. 2f; C-005
- **Would settle it:** the twist angle of each device (for example from the flake edges or second-harmonic generation) plotted against its PLQY.
- **Summary:** All 34 devices emit, but no twist angle is measured or varied, and the techniques listed do not test it.

### A-09: Earlier reports of robust interlayer emission

**Check.** The abstract of [14] supports the sentence at the level I could read: "the interlayer exciton emission is rather general among 2D perovskites and monolayer TMDs" and occurs "without the need of thermal annealing or specific geometric arrangements" [C-005]. The abstract does not use the words "momentum-indirect" or "twist angle"; the full text was not reachable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The abstract of ref. 14 reports general interlayer emission without annealing or specific geometric arrangement; full text not read.

## Group A summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03 (E-10), A-05 (E-10), A-06 (A-07)
- Registry changes made in this phase: none
