# Phase 3: Group A, Growth and mechanism

### A-01: Growth happens at the interface

**Claim (verbatim).** "The growth of monolayer SC happens in the van der Waals gap between the 2D template layer and the 3D amorphous SiO2 substrate." (Fig. 1a caption, p. 5)

**Internal evidence.** Cross-section STEM and EDS show Nb and Se between hBN and SiO2 (Fig. 1e, f). After cryogenic pick-up the NbSe2 stays on SiO2 and the lifted hBN shows no NbSe2 Raman signal (ED Fig. 2). For graphene templates the evidence is indirect: Raman survives two weeks in air (ED Fig. 6d).

**Literature.** Growth of NbSe2 monolayers under graphene and hBN on SiO2 has also been reported independently with cross-section STEM and EELS [C-006].

**Alternatives.** Growth on top of the template is excluded for hBN by ED Fig. 2; transfer-induced redistribution is unlikely with as-grown cross sections.

**Standard practice.** Cross section plus a lift-off test is a sound demonstration (P-4, P-5). A cross section of a graphene sample would be a useful addition.

**Strongest reading.** NbSe2 forms at the 2D/SiO2 interface, shown directly for hBN and indirectly for graphene.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e, f; paper: ED Fig. 2; C-006
- **Summary:** STEM, EDS and a pick-up test place the NbSe2 beneath hBN.

### A-02: Alignment with graphene

**Check.** Twelve SAED patterns (ED Fig. 7) and Fig. 2b show NbSe2 and graphene hexagons at the same azimuth, which supports registry on graphene. The sampled film was partly grown, which does not affect the alignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: ED Fig. 7
- **Summary:** Aligned diffraction patterns at many places support registry with graphene.

### A-03: Graphene or hBN as epitaxial template

**Claim (verbatim).** "a 2D encapsulation layer, such as graphene or hexagonal boron nitride (hBN), pre-deposited on a 3D substrate (e.g., SiO2, Si3N4) can act both as a template for the epitaxial growth" (Abstract)

**Internal evidence.** Alignment is shown only for graphene (Fig. 2b, ED Fig. 7). For hBN the paper shows a cross section and Raman (Fig. 1e, ED Fig. 10) but no azimuthal registry.

**Literature.** The uncited confinement study reports growth under both hBN and graphene [C-006]; it was not used to judge hBN registry.

**Alternatives.** NbSe2 under hBN may be polycrystalline with random in-plane orientation and still give the same cross section and Raman.

**Standard practice.** Plan-view diffraction of an hBN-grown sample would normally be shown (P-8).

**Strongest reading.** Graphene and hBN both allow interface growth; epitaxy is shown for graphene.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: ED Fig. 7
- **Would settle it:** Plan-view SAED of hBN/NbSe2.
- **Summary:** Epitaxial alignment is shown for graphene only.

### A-04: No growth on exposed 2D surface

**Claim (verbatim).** "On the exposed 2D surface, no growth of 1L-SC is observed, as evidenced by Raman characterization" (p. 4, ED Fig. 2)

**Internal evidence.** ED Fig. 2e, f shows one picked-up hBN flake and one Raman spot with no NbSe2 signal. No equivalent test on the top face of graphene is shown; Fig. 1b labels light areas 'Bare graphene' from optical contrast.

**Literature.** No reference is cited.

**Alternatives.** Thin or patchy material below the Raman detection limit, or oxidized in air, would give the same null.

**Standard practice.** A surface-sensitive map (AFM, SEM or XPS) of exposed template regions would normally accompany this (P-4, P-12).

**Strongest reading.** No detectable NbSe2 on the top of the examined hBN flake.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2e, f
- **Would settle it:** AFM and Raman maps of exposed graphene and hBN areas after growth.
- **Summary:** One Raman spot on one hBN flake stands for both templates.

### A-05: Thick flakes on bare 3D surface

**Check.** ED Fig. 1c-h shows thick flakes on SiO2 and sapphire; the AFM profile spans a few hundred nm. The paper states this was under metal-rich flux and that low flux suppresses it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 1
- **Summary:** Optical and AFM data show thick islands on bare oxide.

### A-06: DFT barriers and energies

**Claim (verbatim).** "On the exposed SiO2 surface, DFT calculations reveal a high diffusion barrier for NbSe2 adatoms (Ediff ≈ 1.0 eV)" (p. 4, ED Fig. 3)

**Internal evidence.** ED Fig. 3 gives NEB paths: 0.3 eV on graphene and about 1.0 eV on H-passivated SiO2. The adsorbate is an NbSe2 unit. Supercell, k-points, cutoff and dispersion correction are not stated.

**Literature.** No external benchmark for this adsorbate was checked.

**Alternatives.** Amorphous SiO2 has a distribution of sites and barriers; one H-passivated model surface and one path need not represent it. The growing species may not be an NbSe2 unit.

**Standard practice.** Convergence settings and structures would be given (P-1).

**Strongest reading.** For the model surface and adsorbate chosen, the computed barrier is about 1.0 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3b; paper: Methods p. 18
- **Would settle it:** Full DFT settings and barriers on several amorphous SiO2 sites with and without hydroxyls.
- **Summary:** A single passivated model surface stands for amorphous SiO2, with settings unstated.

### A-07: Three orders in diffusivity

**Claim (verbatim).** "with a diffusion coefficient over three orders-of-magnitude higher than on SiO2" (p. 4)

**Internal evidence.** Recomputed with D0 = 1e-3 cm2/s, T = 1223 K: D(graphene)/D(SiO2) = 5.8e-5 / 7.6e-8 = 763, which is 2.9 orders of magnitude.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Arithmetic check (P-10).

**Strongest reading.** The ratio is just under three orders.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 1 and Methods p. 18
- **Would settle it:** State the ratio as about 760.
- **Summary:** The ratio from the paper's own values is 763, not over 1000.

### A-08: Mechanism of monolayer growth

**Claim (verbatim).** "Encapsulation epitaxy overcomes these limitations via a 2D–3D hybrid substrate design, which combines the high adsorption energy of the 3D substrate surface" (p. 4)

**Internal evidence.** The paper's numbers give the same diffusion length before desorption on both exposed surfaces: sqrt(D tau) = sqrt(7.6e-8 x 5.2e-3) cm = 2.0e-5 cm on SiO2 and sqrt(5.8e-5 x 6.8e-6) cm = 2.0e-5 cm on graphene, because Eads - Ediff = 1.6 eV on both. No calculation treats the confined interface: adsorption from SiO2 and diffusion barrier from graphene are combined by assertion (Fig. 1c region is labelled a qualitative guide). D0 and the attempt frequency are assumed equal on both.

**Literature.** The cited nucleation reviews give the kinetic framework, not this combination. The confinement study computes a confined geometry and attributes monolayer selection to edge intercalation and directional diffusion [C-006].

**Alternatives.** Limited precursor flux through the gap; steric restriction of a second layer by the clamped cover; nucleation at wrinkles and edges (stated on p. 18-19); vapour-pressure and temperature effects. None is separated from the proposed mechanism. The authors' best reply is that only the hybrid pairs graphene's D with the SiO2 residence time (5.5 µm, 28 times longer); that pairing is exactly what was not computed for a confined adatom.

**Standard practice.** A mechanism claim would compute the barrier and binding in the sandwiched geometry, or vary temperature and flux and test the predicted scaling (P-5).

**Strongest reading.** The data show that monolayers form at the interface; the energetic explanation is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 and Methods p. 18
- **Would settle it:** NEB and binding energies for NbSe2 units inside a graphene/SiO2 gap, and nucleation density against temperature and flux.
- **Summary:** Stated D and tau give equal diffusion lengths on both surfaces, and the confined geometry was not computed.

### A-09: Works on Si3N4, not HfO2 or Al2O3

**Check.** ED Fig. 4 shows a uniform film with the three NbSe2 Raman features on graphene/Si3N4 and thick flakes and dark deposits on HfO2 and Al2O3. The claim concerns the conditions tried; run count is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4
- **Summary:** Optical, SEM and Raman data show the stated contrast between substrates.

### A-10: Selective-area growth

**Check.** ED Fig. 8 shows NbSe2 and graphene Raman signal confined to the patterned squares.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 8
- **Summary:** Raman maps follow the graphene pattern.

### A-11: Extension to other TMDs

**Claim (verbatim).** "this approach can also be extended to the growth of other high-melting-point TMD materials" (p. 7, ED Fig. 9)

**Internal evidence.** ED Fig. 9 gives single-spot Raman spectra and optical images for NbS2, VS2 and VSe2. Interface location and layer number are not tested; VSe2 appears as isolated patches.

**Literature.** The cited Raman assignments were not opened.

**Alternatives.** Growth on top of graphene or few-layer material would give similar spectra.

**Standard practice.** Thickness and interface checks as used for NbSe2 (P-7).

**Strongest reading.** Raman-identifiable NbS2, VS2 and VSe2 form on graphene-covered SiO2 under some conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 9
- **Would settle it:** Cross-section STEM or pick-up test and AFM thickness for each compound.
- **Summary:** Raman identification only; neither monolayer nor interface growth is shown.

### A-12: Typical-value citation for D0

**Claim (verbatim).** "The prefactor D0 was taken to be 1×10−3 cm2/s, a typical value for surface diffusion of adatoms on solid surfaces28." (Methods p. 18)

**Internal evidence.** Methods cites ref. 28 for D0; refs. 26, 27 and 54 for the attempt frequency.

**Literature.** Ref. 28 is a study of modulation doping of graphene by alpha-RuCl3 [C-011]; its full text (arXiv version) has nothing on surface diffusion pre-factors.

**Alternatives.** Reference numbering may have shifted during editing.

**Standard practice.** Cite a diffusion reference such as ref. 24 (P-10).

**Strongest reading.** The value is a common order of magnitude, with the wrong reference attached.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Methods p. 18; C-011
- **Would settle it:** Correct the citation numbering.
- **Summary:** The cited work concerns charge-transfer doping, not diffusion pre-factors.

## Group A summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
