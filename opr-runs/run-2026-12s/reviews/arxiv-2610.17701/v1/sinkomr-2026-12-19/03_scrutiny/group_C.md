# Group C: Low-energy bound states, the zero mode and the stacked core

### C-01: Zero-bias conductance peak: width and height

**Check.** A single peak at the core is present in Fig. 2I (black) and in the waterfalls of Fig. 3C and 3E. Read from the 300 dpi crop of Fig. 2I (conductance +/-0.03, energy +/-0.05 meV): the peak sits at -0.19 +/- 0.05 meV with height 1.14; the conductance outside the gap (|V| = 6-10 meV) is 0.65-0.86 (arbitrary units), so the ratio is 1.3-1.75, not "approximately twice"; FWHM above the neighbouring in-gap level (0.36) is 1.0 +/- 0.15 meV, twice the stated "about 0.5 meV". Relative to the zero baseline the peak is about 1.5 times the outside-gap conductance. The spectrum in Fig. 2I may not be the one the numbers come from; the text does not say. Conductance is in arbitrary units, so no comparison with 2e^2/h is possible. Instrumental resolution is quoted as 0.37 meV, so a 1.0 meV FWHM is resolved; 0.5 meV would be near the resolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I, Fig. 3C, 3E, p. 5
- **Would settle it:** the spectrum and fit that give "0.5 meV" and "twice", with uncertainties.
- **Summary:** A single ZBCP is shown; its width (about 1.0 meV) and height (about 1.5 times) in Fig. 2I do not match the quoted 0.5 meV and "twice".

### C-02: ZBCP unsplit along different directions

**Claim (verbatim).** "whereas the ZBCP remains unsplit along different directions from the core center." (p. 5)

**Internal evidence.** Fig. 3B-E show line cuts along two roughly perpendicular directions (white and orange arrows, Fig. 3A) through one vortex. In both, a single zero-bias feature runs from the core to about 5 nm away and fades; it does not split while visible. Fig. 3E shows additional features near +/-1 meV and between 22 and 26 nm that look like branches, which the text does not discuss. The tunnelling set point (1 nA) and temperature for these cuts are given partly (1 nA; T not stated for Fig. 3).

**Literature.** Kong et al. [C-001]: "a ZBCP that does not split across the vortex core is regarded as a strong indication of MZM and topological nature" but "the observation of ZBCP alone is not enough to prove it". The unsplit property is the expected one for an MZM, and for a trivial CdGM state it would also persist if the splitting is below resolution.

**Alternatives.** The ZBCP splitting of a trivial vortex in the quantum limit is about Delta^2/E_F = 0.97 meV for the paper's parameters, comparable to the resolution of 0.37 meV; so a trivial state would split visibly, which supports the observation as a discriminator. A magnetic-impurity bound state would not split but would not be core-centred.

**Standard practice.** The observation as stated needs two cuts in one vortex, which is shown.

**Strongest reading.** In one vortex, a single zero-energy peak persists from the core outward to where it fades, along two directions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B-E; C-001
- **Summary:** Two line cuts through one vortex show a single zero-bias peak that fades without splitting.

### C-03: Five bound-state energies and an "integer quantized sequence"

**Claim (verbatim).** "we extract five discrete states at −2.1 ± 0.13 meV (L-2), −0.93 ± 0.14 meV (L-1), 0.003 ± 0.11 meV (L0), 0.79 ± 0.17 meV (L1), and 1.96 ± 0.22 meV (L2) from the spectra by multi-peak fitting" (p. 5; sequence "approximately integer", Fig. 3G)

**Internal evidence.** Reading Fig. 3G from the 300 dpi crop (energy axis from tick labels, +/-0.05 meV): L0 -0.02, L+1 +0.75, L-1 -1.02, L+2 +2.0, L-2 -2.35 (Phase 7 re-measurement of the marker centres: means over 21 points per level, L-2 mean -2.35, median -2.39, dashed guide near -2.37; L-1 -0.98, L+1 +0.80, L0 0.00). L+2, L+1, L-1 and L0 agree with the text within 0.1 meV; L-2 does not: about -2.35 to -2.4 in the figure against -2.1 +/- 0.13 in the text, a 0.25-0.3 meV difference (about 2 times the stated error), though the L-2 markers sit at the left axis limit (-2.5 meV) with their centres at -2.4 and may be clipped. From the text values the level ratios are |L2|/|L1| = 2.26 +/- 0.37 (negative side) and 2.48 +/- 0.60 (positive side); from the plot 2.4 and 2.7. An integer sequence gives 2, a half-odd one gives 3. On the negative side the ratio is 0.7 sigma from 2 and 2.0 sigma from 3; on the positive side it is 0.8 and 0.9 sigma, so the ratios alone cannot exclude the half-odd sequence on the positive side and only mildly favour the integer one on the negative side. The discriminating feature is a level at zero (L0), which is present, together with the near-equal spacing about zero; that is the point on which the claim stands. With the paper's own parameters in Fig. 3H-I (Delta = 4.4 meV, E_F = 20 meV) the spacing is Delta^2/E_F = 0.97 meV, so the predicted integer levels 0, +/-0.97, +/-1.94 meV match the text (0, +/-0.86 mean, +/-2.03 mean) within the errors; but Delta = 4.4 meV is the "dip" energy and not the coherence-peak energy (1.85 or 2.92 meV): for 2.92 meV the spacing would be 0.43 meV, and for 1.85 meV 0.17 meV, which does not match. The levels are barely resolved (spacing 0.8-1.0 meV, resolution 0.37 meV).

**Literature.** Kong et al. [C-001] report levels 0, 0.65, 1.37 and 1.93 meV (ratio 0:1:2:3) for one vortex (Extended Data Fig. 1d), summarise the ratios of seven vortices with a zero mode, and find a half-odd sequence in vortices without one. Chen et al. [C-008], cited here for "integer quantized" levels, report peaks at +0.45, +1.2 and +1.9 meV (ratio 1:2.7:4.2) and assign them to half-odd CdGM states mu = 1/2, 3/2, 5/2 ("not so far from the ideal case of 1:3:5"); ref 50 therefore reports the half-odd sequence and does not support "integer quantized" by itself. The ratio found here (2.3-2.7) is close to Chen et al.'s 2.7, but Chen et al. see no peak at zero, which the paper does.

**Alternatives.** An ordinary half-odd CdGM sequence with an additional near-zero state from disorder or a magnetic impurity; the ratio test alone cannot separate them.

**Standard practice.** Several vortices, levels with fitted uncertainties for both signs, and the Delta and E_F taken from independent data (P-25). One vortex, with Delta set to the dip energy, is shown.

**Strongest reading.** A zero-energy peak flanked by roughly equally spaced levels at about 0.8-1.0 meV (one vortex), whose integer versus half-odd character is not decided by the ratios and rests on the presence of the zero level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3G, p. 5; C-001, C-008
- **Would settle it:** level fits for several vortices with the same analysis, the level spacing against independent Delta and E_F, and a corrected L-2.
- **Summary:** Levels are roughly equally spaced, but the L-2 value in the text differs from Fig. 3G, ratios of 2.3-2.7 cannot separate integer from half-odd, and ref 50 reports the half-odd sequence.

### C-04: ZBCP decay length is isotropic

**Check.** The two profiles (Fig. 3H, 3I) give xi_1 = 10.68 and 11.32 nm along two directions: a 6% difference, with no uncertainty on either; the model curves are cusped at the centre while the data are rounded (Fig. 3I) and both curves are normalised to 1, so the fit quality is qualitative. Fig. 3B suggests the ZBCP is visible only within about +/-5 nm, yet the profile in Fig. 3H falls to 0.5 at 5 nm and to about 0.15 at 20 nm, a tail that may include non-ZBCP weight from the multi-Lorentzian fit. The model parameters (E_F = 20 meV, Delta = 4.4 meV) are those discussed in C-03, and the E_F differs from the Bi2Te3-branch value of 300 meV, which fits the paper's picture of two layers but is not independently shown. Two perpendicular line cuts support "similar along two directions"; the contrast with the star-shaped branch is clear in Fig. 3A.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3H-I, Fig. 3A
- **Would settle it:** the profile as an angular map of the ZBCP intensity, with fit uncertainties.
- **Summary:** Two directions give 10.7 and 11.3 nm with no uncertainties; isotropy holds to about 6% along two cuts.

### C-05: "Compelling spectroscopic evidence" for Majorana zero modes

**Claim (verbatim).** "These observations provide compelling spectroscopic evidence for the presence of Majorana zero modes." (p. 5-6)

**Internal evidence.** What is shown: a single ZBCP at the core of one vortex (Fig. 2I, 3), unsplit along two cuts (C-02), with equally spaced finer levels (C-03). What is not shown: a tunnel-barrier series or conductance plateau, temperature or field dependence of the peak, absolute conductance, spectra in more than one vortex (C-08), and a topological band structure for the layer that carries the peak (E-02, E-03; the ARPES is in unsupplied figures and on Te-annealed films). The paper itself says the origin "is puzzling" and gives a hedged scenario (p. 6).

**Literature.** Kong et al. [C-001]: for the same material class, "several pieces of evidence including spatial profile, tunneling barrier dependence, magnetic field dependence and temperature evolution" are listed and "the observation of ZBCP alone is not enough"; Zhu et al. [C-006] describe the 2e^2/h plateau against tunnel coupling as the hallmark. Machida et al. [C-002] find the zero state in a fraction of vortices (about 80% at 1 T, about 40% at 3 T). Refs 34 and 35, cited for "consistent with Majorana zero modes", are by their titles the 1964 CdGM paper [C-017] and a quantum-limit theory paper [C-018] (not opened), so they are unlikely to be the evidence that identifies an MZM; this is a judgement from titles only.

**Alternatives.** (i) A trivial near-zero bound state (disorder, magnetic Fe interstitials, which the paper's own Fe-rich FeTe may contain) , (ii) a conventional CdGM level shifted by the strong electron-hole asymmetry, (iii) the Majorana assignment on a layer that is not shown to be topological. The paper excludes none of these by a measurement.

**Standard practice.** Compared with C-001 and C-006, the barrier, temperature, field and multi-vortex tests are missing (P-24 to P-26).

**Strongest reading.** One vortex shows an unsplit zero-bias peak with roughly equally spaced further levels, consistent with a Majorana zero mode; the evidence offered does not exclude trivial states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I, Fig. 3, p. 5-6; C-001, C-006, C-002
- **Would settle it:** the ZBCP conductance against tunnel coupling (plateau near 2e^2/h) and its temperature and field dependence, in several vortices.
- **Summary:** A consistent unsplit ZBCP in one vortex; "compelling" overstates, since barrier, temperature, field and multi-vortex tests are absent.

### C-06: The second branch comes from the FeTe layer

**Check.** The text calls this "a natural assignment", by analogy with MZM signatures in iron-based superconductors. The supporting facts are that the branch is isotropic and shorter-ranged than the star-shaped one (C-04) and sits at the same in-plane position. The same properties would arise from a second band in the same layer or from interface-hybridised states. No depth-dependent measurement (tip-height or bias dependence) separates the layers. The paper's own supplementary scenarios are not supplied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** a calculation of the vortex bound states of the bilayer with the quoted parameters, or a layer-selective measurement.
- **Summary:** Two spectral families with different symmetry are shown; assigning the second to the FeTe layer is an assumption.

### C-07: A "stacked-core" vortex with two layer-derived branches

**Claim (verbatim).** "Magnetic vortices exhibit a stacked-core structure with two layer-derived bound-state branches" (abstract; p. 6-7)

**Internal evidence.** The measurements are of the top surface only; Fig. 3 shows both spectral families at one in-plane position (the vortex centres "are aligned"). The "stacked core" and the "layer-derived" labels are drawn in the schematic Fig. 4A, which is not data. The layer origin of each family is not measured (B-06, C-06). The word "vortices" is plural, but spectra of two families are shown for one vortex.

**Literature.** Refs 52 (Kopnin et al.) and 53 (Stolyarov et al.) concern proximity-coupled metals with multiple cores or core expansion; not opened. Xu et al. [C-007] find that 1-3 QL Bi2Te3 on NbSe2 shows conventional splitting.

**Alternatives.** Two bands or two pairing channels within the same layer (anisotropic Dirac-like and isotropic parabolic bands) give two bound-state families without any stacking; vortex-core states hybridised between layers are still one vortex.

**Standard practice.** A bilayer calculation reproducing the two families and a measurement that distinguishes layers (P-27).

**Strongest reading.** At one vortex two classes of bound states coexist, with different anisotropy, range and energy scale; whether they belong to different layers is inferred.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4A (schematic), p. 6
- **Would settle it:** a bilayer BdG calculation with the stated band parameters, and tunnelling at varied tip height or bias to separate the layers.
- **Summary:** Two coexisting spectral families at one vortex are shown; their layer origin and the "stacked-core" structure are drawn in a schematic and not measured.

### C-08: MZMs in all measured vortices

**Claim (verbatim).** "Notably, MZMs are observed in all measured vortices" (abstract)

**Internal evidence.** Spectra at a vortex core are shown for one vortex (Fig. 2I and Fig. 3; the text does not say whether they are the same vortex). The 1.5 T and 2.0 T maps (Fig. 4C-D) show zero-energy maps without spectra. The number of vortices measured is never stated, and the sentence in the abstract has no figure. The word "all" is not tested by any count.

**Literature.** In the comparable iron-based system, Machida et al. [C-002] found "about 80 % and 40 % of vortices host the ZVBS ... at B = 1 T and 3 T", and Kong et al. [C-001] counted seven vortices with a zero mode and also found vortices without one. This is no contradiction, since a different material, but "all" is unusual and needs a count.

**Alternatives.** The claim could be true; no data shown establish it.

**Strongest reading.** A zero-bias peak is shown for one vortex.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2I, 3, 4B-D; C-002
- **Would settle it:** spectra at the centre of each vortex in Fig. 4B-D and a table of all vortices measured.
- **Summary:** Spectra are shown for one vortex; "all measured vortices" has no count or data behind it.

## Group C summary

- Verdicts: 1 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (D-01, D-03, D-04), C-08 (D-01, D-03, F-01)
- Registry changes made in this phase: none
