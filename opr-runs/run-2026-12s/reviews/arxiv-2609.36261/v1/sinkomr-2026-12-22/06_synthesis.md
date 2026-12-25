# Review of "Unveiling Three-Dimensional Skyrmion Transitions Through Vortices and Monopoles"

| | |
|---|---|
| Paper | arXiv:2609.36261v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reconstructs the three-dimensional magnetization of a bulk Co8Zn8Mn4 crystal from multi-angle small-angle neutron scattering (SANS) and reports skyrmioniums (ring textures with zero topological charge), bound meron pairs, and topology changes mediated by vortices, merons and monopoles. The reconstructed model does contain such textures, and vortices and antivortices appear in every slice shown. What is not shown is that the sample contains them. The main reason: a voxel field with about 1.7e7 unknowns is fitted to scattering averaged over a volume about a billion times larger, with a physics prior, and no test shows which individual features the data determine. The authors' own method paper says no portion of the sample looks exactly like such a reconstruction. The angular range also implies a depth resolution of hundreds of nanometres, coarser than the structures discussed.

**In plain language.** Neutrons scattered by a magnetic crystal were used to build a 3D computer model of its magnetic swirls. The model contains some unusual shapes. The scattering data average over an enormous number of swirls, so one shape in the model is not proof that it exists in the crystal. Tests that could show this are not reported.

## 2. What the paper establishes

- Multi-projection SANS was collected on a bulk Co8Zn8Mn4 sample in several field states with sample and field co-rotating; the voxel grid and volume follow from the stated parameters (A-05, A-06).
- Vortex and antivortex patterns are present in all reconstructed slices shown, as expected for skyrmion-like lattices (D-01).
- The ring-like object in the reconstruction has Q = 0 within 0.006 and a width about twice the quoted skyrmion size (B-03, B-04). These describe the model.
- Site disorder in this alloy and the ability of chiral-magnet models to host skyrmioniums are supported by the cited work (F-04, F-06).
- The background on skyrmions and strings is standard (G-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Objects in one regularized reconstruction are reported as objects in the sample (B-01, B-08, C-01, C-02, G-02, A-01)

The reconstruction fits about 1.7e7 unknowns (128 x 128 x 512 voxels, two angles each) to at most about 3.8e6 SANS pixels, using an exchange, DMI and Zeeman prior (methods topic 2). The beam samples of order 40 mm³ (taking the roughly 3 mm cube of [21]); the model volume is 27 µm³. The method paper, read as a preprint, states that "there is no portion of the sample which looks exactly like a MSFR" and that many solutions fit; in its phantom tests the recovered defect densities differ from the true ones by factors up to about 4 at the field weight nearest the target magnetization, and about 10 across all weights tried, although it judges the agreement reasonable for two of three phantoms [C-001]. The present paper shows no fit to data, no second reconstruction, no phantom and no occurrence count. So the skyrmioniums, the meron pair, the four-tube merging sequence, the monopole-meron coupling and the priority claim for observing them are not established. Depth resolution adds to this: ±10° and ±5° correspond to depth periods near 0.7 and 1.4 µm, against a 72 nm object height in Fig. 2a and defect pairs a few voxels apart; even at the detector edge the period is about 170 nm (topic 1). The description of this method as giving "uninhibited" three-dimensional access (A-01, Major) is stronger than its own source.

The strongest reply is that [21] says such a reconstruction may be read as containing the types of structures common within the sample, and that its limited-projection phantoms test this [C-001]. Those phantoms are scored on branching and segmentation densities, not on skyrmioniums or meron pairs, and this paper gives no count showing that either is common.

What the data may support: textures of these kinds appear in a model consistent with the chosen prior. Resolution: phantom tests at the experimental angles and ensembles of reconstructions with fit residuals.

#### I-2: Mediation of topological transitions by vortices is inferred from static, separate states (D-04)

Vortices coexist with skyrmion-like textures in every state, which is required for almost any such lattice (D-01). No region is followed through a change in field or time, and no energies are computed. Coexistence does not show mediation. The paper also means changes along the depth of a string (Fig. 3, Supp. Fig. 2), but those depth sequences are not shown to be determined by the data (I-1), and pp.4-5 go further, to field-induced transitions. Resolution: field-resolved reconstructions with validated tracking, or energy-barrier calculations.

#### I-3: Metastability (F-01)

It rests on objects that are not established and on their absence after an ordering sequence, for which no survey is shown; the supporting simulation of field-driven removal is not shown either.

#### I-4: Device outlook (G-03)

The premise, realized bulk Q = 0 quasiparticles and meron-mediated dynamics, is not established, and no motion, control or transport was measured.

### 3.2 Major

#### I-5: Depth shape of the skyrmionium (B-02)

The nested contours exist in the model, but their variation over tens of nanometres lies below the resolution the angles allow.

#### I-6: Trend of vortex charge with order (D-02, D-03)

Q is integrated over a few hand-marked regions in one slice per state, a quantity that depends on the region. At 0.025 T the chosen regions do differ in the stated direction (disordered 0.03 to 0.33, ordered 0 to 0.07). The ordered 0.035 T slice reaches 0.32 and 0.38, which p.15 attributes to its distance from the field of maximal skyrmion formation. The values describe selected regions, not the states. The stated inverse relationship with total charge cannot be formed because no total charge is reported.

#### I-7: Energy mechanism (D-05)

Lowered nucleation barriers at vortex cores are stated without any barrier or energy calculation.

#### I-8: Simulation support (E-01, E-02)

The Monte Carlo figure shows ring-like domains opening and closing, but no fractional charges or monopoles; the field-driven removal of structures has no figure. The parameters (Ms = 1e6 A/m, D = 3.93 mJ/m²) differ from the sample's (151 kA/m; about 0.53 mJ/m² [C-005]). The reduced field is of comparable size (estimate 0.18 against 0.14), so rescaling may apply, but the paper does not say so.

## 4. Minor and cosmetic points

- A-02: wavelength 8 Å (p.3) against 10 Å (p.11).
- A-03: stability over the rotation sequence is not shown.
- A-04: rocking curves not shown.
- B-05, B-06: Fig. 2c has no energy unit or magnetization overlay; the profile is not evidently symmetric; the energy is also the fit's prior.
- B-07: uniqueness to the 0.025 T disordered state has no counts.
- C-03: no argument that merons enforce charge conservation.
- E-03: cubic anisotropy is listed in the main text and not in the supplement.
- F-02: [67] studies a Néel-type layered magnet, not a bulk-DMI one [C-003].
- F-03: [58] is not a first proposal and credits the meron confinement idea to earlier work [C-004].
- F-05: the horizontal-tube hypothesis is untested here.
- G-01: bulk SANS tomography of skyrmions already existed in the authors' cited work [C-001].
- Fig. 4 caption cites panels b-g; the figure has b-e. Figs. 3-5 lack scale bars. The sign convention of ⟨mz⟩ against the figures is not stated.

## 6. References

[21] supports a statistically representative reconstruction, not access to actual structures. [51] demonstrates scalar tomography of periodic gratings at about 300 nm. [67] supports disorder-induced skyrmioniums in a different kind of magnet. [58] does not support the priority statement. [57] supports the meron-pair definition only (abstract read). [65], [66] and [68] support their uses. Publisher versions of [21], [65], [66] and [68] were not read; preprints were. A correction notice exists on [39]; no claim here leans on it.

## 7. Methods

Sound: a physics-regularized fit of bulk SANS is a reasonable route to statistical information, the geometry and protocol are largely stated, and several field states are reconstructed. Gaps: resolution is not stated (topic 1); no validation for these data (topic 2); prior-imposed features are not separated from data-required ones (topic 3); region charges and defects lack rules and uncertainties (topic 4); no counts or controls (topic 5); simulation parameters are incomplete (topic 6); no data or code statement (topic 7).

## 8. What would settle the open questions

The first two items are the smallest set that bears on the Critical findings about structure.

1. Digital phantoms with and without skyrmioniums, meron pairs and known mergers, forward-simulated at the experimental angles and noise and reconstructed identically; report recovery and false-positive rates and resolution per axis.
2. Many reconstructions with independent seeds and prior weights; show fit residuals and the frequency of each object.
3. Per-state counts, saturation, total Q and defect densities with spread.
4. For mediation: field-resolved data with a validated tracking method, or minimum-energy-path calculations.
5. For metastability: occurrence before and after the ordering sequence, and repeats.
6. A wider angular range about two axes, or an independent real-space probe of a thinned piece (with the caveat that thinning changes the energetics).
7. Deposit SANS data, reconstructions and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: disordered states reveal skyrmioniums | not established |
| B-08: bound meron-antimeron pairs, new to 3D | not established |
| C-01: four skyrmions merge into a skyrmionium | not established |
| C-02: merons coupled to monopole pairs at transitions | not established |
| D-01: vortex-antivortex structures in the skyrmion phase | established |
| D-04: vortex lattices mediate topology changes | not established |
| F-01: the Q = 0 objects are metastable | not established |
| G-02: first 3D visualization of Q = 0 structures | not established |
| G-03: route to spintronic architectures | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | True uninhibited three-dimensional access to bulk skyrmion systems was… | 2 | Partially Supported | Major | High |
| A-02 | for a wavelength of 8 Å.… | 1 | Contradicted | Minor | High |
| A-03 | This procedure preserved the magnetic field orientation across tomogra… | 1 | Partially Supported | Minor | Medium |
| A-04 | These ranges were chosen to capture the entire rocking curve peak and … | 1 | Cannot Evaluate | Minor | High |
| A-05 | The selected values of h were chosen such that the average magnetizati… | 1 | Supported | none | Medium |
| A-06 | this yielded a reconstruction volume of 1.9 µm x 1.9 µm x 7.6 µm.… | 1 | Supported | none | High |
| B-01 | Disordered skyrmion states reveal metastable skyrmioniums… | 3 | Unsupported | Critical | Medium |
| B-02 | skyrmioniums manifest in three dimensions as double-core cylindrical m… | 2 | Partially Supported | Major | Medium |
| B-03 | The total net topological charge over the skyrmionium’s entire diamete… | 1 | Supported | none | High |
| B-04 | the entire width of the skyrmionium to be roughly two times that of a … | 1 | Supported | none | Medium |
| B-05 | Local minima coincide with locations where the skyrmion polarity is re… | 2 | Partially Supported | Minor | Medium |
| B-06 | Symmetric double-peak structures characterize the transition between o… | 1 | Partially Supported | Minor | Medium |
| B-07 | the unique observation of exotic Q = 0 skyrmion bundles within the dis… | 2 | Unsupported | Minor | Medium |
| B-08 | bound meron-antimeron pairs (Supplementary Fig. 2)—structures which ha… | 3 | Unsupported | Critical | Medium |
| C-01 | The skyrmion-skyrmionium transition is revealed to occur via the mergi… | 3 | Unsupported | Critical | Medium |
| C-02 | anti-vortex locations that develop polarity at merging and separation … | 3 | Unsupported | Critical | Medium |
| C-03 | the coupling of merons and monopoles enforces global topological conse… | 2 | Unsupported | Minor | Medium |
| D-01 | Universal to these reconstructions is the presence of vortex-antivorte… | 2 | Supported | none | Medium |
| D-02 | ordered states with higher topological charge saturation (Fig. 5b) … t… | 2 | Partially Supported | Major | Medium |
| D-03 | we note an inverse relationship between the total topological charge o… | 2 | Unsupported | Major | High |
| D-04 | Vortex-antivortex lattices mediate changes in topology… | 3 | Unsupported | Critical | High |
| D-05 | the vortex cores provide regions of elevated exchange energy and stron… | 2 | Unsupported | Major | High |
| E-01 | Monte Carlo simulations of the disordered skyrmion state revealed skyr… | 2 | Partially Supported | Major | Medium |
| E-02 | Field-induced perturbations, through in-plane ordering processes, were… | 2 | Unsupported | Major | High |
| E-03 | a randomly varying exchange field was incorporated to mimic the site d… | 1 | Partially Supported | Minor | Medium |
| F-01 | the unique observation of exotic Q = 0 skyrmion bundles … highlights t… | 2 | Unsupported | Critical | Medium |
| F-02 | the introduction of random spin disorder was also proposed as a possib… | 1 | Contradicted | Minor | High |
| F-03 | The coupling of merons and monopoles was first proposed to explain con… | 1 | Unsupported | Minor | Medium |
| F-04 | Co8Zn8Mn4 constitutes a bulk cubic chiral magnet where a similar spin … | 1 | Supported | none | High |
| F-05 | it is possible that our observed composite vortex and skyrmion structu… | 2 | Unsupported | Minor | Medium |
| F-06 | Existing studies of skyrmion systems hosting bulk-type DMI’s have been… | 1 | Supported | none | High |
| G-01 | Unfortunately, a lack of bulk probes has failed to realize such higher… | 2 | Partially Supported | Minor | Medium |
| G-02 | we report the first experimental visualization of three-dimensional to… | 3 | Unsupported | Critical | Medium |
| G-03 | The present realization of bulk Q = 0 quasiparticles and meron-mediate… | 2 | Unsupported | Critical | Medium |
| G-04 | Magnetic skyrmions represent vortex-like spin configurations … their e… | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. E. Henderson et al., Three-Dimensional Neutron Far-Field Tomography of a Bulk Skyrmion Lattice, arXiv:2208.00023v1 (2022); published in Nature Physics (2023) | full_text | confirmed |
| C-002 | B. Heacock et al., Neutron sub-micrometre tomography from scattering data, IUCrJ 7, 893 (2020) | full_text | confirmed |
| C-003 | H. Zhang et al., Spin disorder control of topological spin texture, Nature Communications 15, 3828 (2024) | full_text | confirmed |
| C-004 | A. Montero and J. W. Negele, Monopole and vortex content of a meron pair, Physics Letters B 533, 322 (2002) | full_text | confirmed |
| C-005 | K. Karube et al., Metastable skyrmion lattices governed by magnetic disorder and anisotropy in β-Mn-type chiral magnets, Physical Review B 102, 064408 (2020) | full_text | confirmed |
| C-006 | D. Wolf et al., Holographic Vector Field Electron Tomography of Three-Dimensional Nanomagnets, arXiv:1910.03430 | full_text | confirmed |
| C-007 | X. Yu et al., Spontaneous Vortex-Antivortex Pairs and Their Topological Transitions in a Chiral-Lattice Magnet, Advanced Materials 36, 2306441 (2024) | abstract | confirmed |
| C-008 | F. Zheng et al., Magnetic particle-antiparticle creation and annihilation, arXiv:2112.04942; Nature Physics 18, 863 (2022) | full_text | confirmed |
| C-009 | F. N. Rybakov and N. S. Kiselev, Chiral magnetic skyrmions with arbitrary topological charge, Physical Review B 99, 064437 (2019) | full_text | confirmed |
| C-010 | F. Zheng et al., Hopfion rings in a cubic chiral magnet, Nature 623, 718 (2023) | full_text | confirmed |
| C-011 | A. O. Leonov, C. Pappas, I. I. Smalyukh, Field-driven metamorphoses of isolated skyrmions within the conical state of cubic helimagnets, Physical Review B 104, 064432 (2021) | abstract | confirmed |
| C-012 | M. Henderson et al., Quantum advancements in neutron scattering reshape spintronic devices (2024) | abstract | confirmed |
| C-013 | J. Tang et al., Magnetic skyrmion bundles and their current-driven dynamics, Nature Nanotechnology 16, 1086 (2021) | abstract | confirmed |
| C-014 | M. E. Henderson et al., Characterization of a disordered above room temperature skyrmion material Co8Zn8Mn4, Materials 14, 4689 (2021) | abstract | confirmed |
| C-015 | M. Henderson et al., Skyrmion alignment and pinning effects in the disordered multiphase skyrmion material Co8Zn8Mn4, Physical Review B 106, 094435 (2022) | abstract | confirmed |
| C-016 | F. Zheng et al., Direct imaging of a zero-field target skyrmion and its polarity switch in a chiral magnetic nanodisk, Physical Review Letters 119, 197205 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- The SANS data and reconstructed volumes are not available; no reconstruction was rerun.
- The published version of [21] was not read; its method or phantom results may differ from the preprint.
- The resolution estimate is a first-order calculation, not a simulation.
- [43], [69], [70] and most background references were not checked for content, and no statement here rests on them; [30], [36], [39], [45], [55], [56] and [57] were read at abstract level only.
- No exhaustive priority search was made.
