# Review of "Unraveling hidden structures in embedded nanoparticle Moiré patterns using multislice electron ptychography"

| | |
|---|---|
| Paper | arXiv:2612.25580, v1 |
| Notices on the paper | none found (arXiv abstract page, read 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's acknowledgments say Claude (Anthropic) helped with its analysis code, figures and debugging; this review was produced by an Anthropic model.

## 1. Summary

The paper uses multislice electron ptychography (MEP) on SiC nanoparticles buried in a silicon film, and reports depth-resolved particle structure, defects, particle strain and matrix strain, plus a size-dependent picture of how the lattice mismatch is taken up. The depth separation holds: particles that a single on-focus image does not separate appear at different depths, and planar faults are visible after the two lattices are separated. The quantitative and finest-scale results are weaker. The identification of single antisites and vacancies, a headline claim, does not stand: the marked contrast reversal also occurs at unmarked neighbouring sites. The strain values carry no uncertainties, the matrix radial signal is close to the stated noise floor, and the size rule conflicts with the paper's own small particle that has two polytypes. The single most important reason for these doubts is that features of order one column or a few tenths of a percent are read from filtered or referenced data without a matched control. The supplementary material, which holds several of those controls, was not available.

**In plain language.** The method really can tell apart tiny particles stacked one behind another inside silicon. It is much less clear that it can, in these data, pick out single missing or swapped atoms, or measure small stretching of the crystal reliably. Some of the supporting material was not available to check.

## 2. What the paper establishes

- Bright particles are distributed in the Si layer, more densely toward the lower interface (A-01).
- MEP separates four regions of overlapping lattice at different depths within a 20 nm volume that one HAADF image does not separate (C-01). The two surface regions rest on somewhat weaker ground than the two interior ones.
- The second particle examined shows extra modulation at about 7-10 nm depth (C-03), and a simulated ideal particle gives a similar, regular moiré (C-04).
- A composite particle shows subdomains divided by planar boundaries that run through many columns and depths (D-05).
- The larger particle is nearly aligned with the matrix, to about 2.7 degrees (E-02).
- Good practice: the strain method was tested on simulated strained and unstrained structures, the text says where azimuthal strain departs from the analytic field, and the specimen preparation used for each figure is stated.

## 3. Main problems

### 3.1 Critical

#### I-1: Single antisites and vacancies are not demonstrated (D-04)

The identification rests on Fig. 3e and one line profile (Fig. 3f). In that profile the marked dumbbell has its brightness order reversed (about 0.054 and 0.075 rad), but so do the next two, more strongly (0.025 and 0.101; 0.032 and 0.079), and neither is flagged. The marked site is therefore not distinguished from its neighbours. Calculation: with a 2 nm depth window (about 6 atoms of one species per column) and phase proportional to Z^0.68, one carbon on a silicon site changes a column by about 7%, and reversing a dumbbell needs more than half the atoms exchanged. A simulation study without any overlapping matrix [C-003] finds carbon antisites in SiC hard to distinguish from defect-free variation; single-projection depth resolution is 2-3 nm [C-008, abstract]. A local polarity reversal would explain adjacent reversed dumbbells and is not excluded. The vacancy has no profile. What the figure shows is irregular column contrast; that is not a weaker form of the identification. Matched simulations with and without one defect, at the experimental dose, thickness and filter, and site statistics from defect-free columns would decide it.

### 3.2 Major

#### I-2: No available control for the Fourier separation, and polarity is not quantified (D-01, D-06)

The statement that filtering does not create the features rests on Figure S5 and Supplementary Note 2, which were not supplied. A slice above the particle would in any case not test what masking does to faults and point defects inside an overlapped lattice. Inversion domain boundaries require the Si-C polarity on each side; Fig. 4b,c mark ring shapes but give no per-site asymmetry with noise, and all three rings drawn are five-membered (of different drawn size). A filtering test on a simulated particle with planted defects, and a quantified polarity map, would resolve this.

#### I-3: The size-dependent picture rests on single examples and conflicts with Fig. 5 (E-01, E-08)

The text states that particles below about 5 nm are single crystalline. The particle of Fig. 5, about 4.3 nm across by its dashed circle, is captioned as having "stacking disorder that produces 3C and 4H domains", and Fig. 3e shows a small particle with a disordered core. The contrast "small particles rotate and strain, large ones form defects" rests on one particle of each kind, and no count of particles is given. A table of particles with size, orientation, strain and defects would settle it.

#### I-4: Particle strains have no uncertainty and are hard to reconcile with the matrix (E-06, E-07)

The values +1%, -1%, +4% and -0.2% come from broad Fourier spots with no fit errors. Re-measuring the published panels gave {111} spacing strains of about -1 to +3% (Fig. 3c) and -4 to +2% (Fig. 3d), so the figures cannot check values at the 1% level (this does not show they are wrong). Calculation, assuming a spherical isotropic elastic inclusion and textbook moduli recalled from memory (Si shear 68 GPa, SiC bulk 225 GPa): the reported -0.5% interface radial strain corresponds to about 0.7 GPa on the particle, or about 0.1% particle strain (0.4% if the 1.1% azimuthal value is used), whereas a mean of 2% would need about 13 GPa. The matrix strain was measured on a different particle, which is the main weakness of this comparison. Fit uncertainties and a matrix-and-particle measurement on the same particle would settle it. What stands: the particle spacings are within several percent of relaxed 3C-SiC.

#### I-5: The matrix strain is near the noise floor and depends on the reference (F-03, F-07, F-09)

A radial compressive signal of about 0.3-0.5% appears near one particle below mid-depth. The quoted average, -0.1%, compares with a simulation-based validation RMS of 0.064-0.083% (maximum 0.33%), and both the 6 nm and 10 nm profiles share a -0.23% feature away from the particle. The -0.46% boundary value in Fig. 5f is a difference of two slices, about a third of it from the positive value of the 6 nm slice. Azimuthal profiles are not plotted; of the quoted 1.1%, 0.8% persists far away. Because the reference is taken from near-surface slices, any depth-varying strain must fade toward them, so that fading does not by itself point to the particle (F-09, Minor). Repeating the analysis with other references and particles, with uncertainties, would resolve it.

#### I-6: The concluding statement is broader than what is shown (G-01)

"MEP resolves the atomic structure" holds for depth separation, lattices and planar faults, not yet for single point defects or particle strain (I-1, I-4). Comparison with "conventional imaging" is with single HAADF images and simulations that were not available; through-focal or tilt methods were not compared.

## 4. Minor and cosmetic points

- Fig. 3b labels the lines {110}, but their 45 degree relative angle fits {111} traces, not {110}; read that way the spacings match to about 6% along the interface (E-04). The reflections of Fig. 3d are collinear as the text says (E-03, supported); the condition would be clearer if written as a spacing match.
- The text cites "dashed black arrows" in Fig. 2f; only solid ones are visible (D-02).
- "Resolved Si-C column pairs" are not identifiable in the unfiltered crops of Fig. 1d-g (C-02).
- "6 nm from the particle" can only mean from its centre; the plotted range ends about 3.5 nm from its surface (F-04, Cosmetic).
- The exponent 2.3 is not robust: refitting the plotted points gives 0.8 to 3.7 with offset and range; no fit curve is drawn although the caption mentions one (F-08).
- The single-nucleus and growth-rate explanations are not tested (D-07, E-05).
- The vacancy cluster and 4H assignment are possible but not shown (D-03, E-09).
- Principal-strain directions are asserted, not shown (F-02); the above-below anisotropy may come from the reference (F-05); the azimuthal deviation is a systematic error of the strain measurement even if not of the reconstruction (F-10); the validation error is quoted against slice-averaged truth (F-01).
- The thermal-vibration limit is not demonstrated for these data (C-05).
- EELS and depth simulations could not be checked (A-02, A-03, B-01, B-02, B-03, F-06).
- The beam zone axis is not stated in the text (the axes of Fig. 4a indicate [110]); acquisition parameters are only in Table S1.
- Ref. 35 supports emission, not coherence, in its abstract (G-02); ref. 36 concerns surfaces, not broken bonds at faults (G-03).
- The arrows in Fig. 3c,d should say whether they show reciprocal-space shifts or real-space strain.

## 6. References

Records of the references checked by identifier match. Ref. 26 supports the method's capability, under its own conditions. Ref. 36 and ref. 12 (abstract) support narrower statements than the text attaches to them, as does ref. 35 (abstract). Ref. 27 could not be read beyond its abstract, which concerns silicon impurities in graphene rather than SiC. Two uncited works bear directly on the claims: a simulation study of point-defect sensitivity in SiC [C-003] and earlier depth-resolved strain mapping by MEP [C-004].

## 7. Methods

The method suits the problem and the depth separation is its clear strength. Gaps: dose and depth resolution are not in the main text; the Fourier separation is not validated in the available material; strain has no uncertainty, an internal depth-dependent reference and a noise-free validation; particle trends lack a count; data are on request only and the supplement was not available.

## 8. What would settle the open questions

In order of weight (the first two bear on the one Critical finding, I-1):

1. Matched simulations (dose, thickness, overlap, filter) with planted antisites, vacancies, faults and inversion boundaries, processed identically.
2. Site-contrast and polarity maps with noise from defect-free columns.
3. Strain with uncertainties, more than one reference, and particle and matrix strain on the same particle.
4. A table of all particles examined: size, depth, orientation, defects, strain, preparation.
5. The supplementary figures, Table S1 and raw 4D-STEM data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: four particles separated in depth | established |
| D-04: antisites and vacancies identified | not established |
| D-05: subdomains and stacking faults | established |
| F-03: matrix strain values around the particle | established in part |
| F-07: difference isolates a particle strain | established in part |
| G-01: MEP resolves structure conventional imaging cannot | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Particle distribution map | 1 | Supported | none | High |
| A-02 | Carbon at particle positions | 1 | Cannot Evaluate | Minor | High |
| A-03 | Si L2,3 peak matches SiC | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Depth suppresses moiré in simulated HAADF | 1 | Cannot Evaluate | Minor | High |
| B-02 | iDPC shows the same suppression | 1 | Cannot Evaluate | Minor | High |
| B-03 | Depth alone can hide a particle | 1 | Cannot Evaluate | Minor | High |
| C-01 | Four particles at different depths | 2 | Supported | none | Medium |
| C-02 | Resolved Si-C pairs in each particle | 2 | Partially Supported | Minor | Medium |
| C-03 | Depth range of the Fig. 2 particle | 1 | Supported | none | High |
| C-04 | Simulation reproduces overlap contrast | 1 | Supported | none | Medium |
| C-05 | Thermal-vibration-limited resolution | 2 | Partially Supported | Minor | Medium |
| D-01 | Filtering control above the particle | 2 | Cannot Evaluate | Major | High |
| D-02 | Stacking faults in the Fig. 2f particle | 2 | Partially Supported | Minor | Medium |
| D-03 | Possible vacancy cluster | 2 | Partially Supported | Minor | Medium |
| D-04 | Antisites and vacancies identified | 2 | Unsupported | Critical | Medium |
| D-05 | Subdomains and stacking faults in Fig. 4 | 2 | Supported | none | Medium |
| D-06 | Inversion domain boundaries and distorted rings | 2 | Partially Supported | Major | Medium |
| D-07 | Single nucleus rather than coalescence | 2 | Unsupported | Minor | Medium |
| E-01 | Larger particles composite, smaller single crystalline | 2 | Contradicted | Major | Medium |
| E-02 | 2.7 degree rotation of larger particle | 1 | Supported | none | Medium |
| E-03 | 24.3 degree rotation and collinear reflections | 2 | Supported | none | Medium |
| E-04 | Rotation matches spacings along the interface | 2 | Partially Supported | Minor | Medium |
| E-05 | Growth-rate explanation of shape and size | 2 | Unsupported | Minor | Medium |
| E-06 | Larger particle strain +1% / -1% | 2 | Partially Supported | Major | Medium |
| E-07 | Smaller particle strain +4% / -0.2% | 2 | Unsupported | Major | Medium |
| E-08 | Size-dependent mismatch accommodation | 2 | Unsupported | Major | Medium |
| E-09 | 3C and 4H domains | 2 | Partially Supported | Minor | Low |
| F-01 | Simulated strain recovery below 0.1% | 2 | Partially Supported | Minor | Medium |
| F-02 | Principal directions are radial and azimuthal | 2 | Unsupported | Minor | Medium |
| F-03 | Matrix strain values around the particle | 2 | Partially Supported | Major | Medium |
| F-04 | Decay 6 nm from the particle | 1 | Partially Supported | Cosmetic | High |
| F-05 | Above-below anisotropy from crystallography | 2 | Unsupported | Minor | Medium |
| F-06 | Far strain is preparation bending | 2 | Cannot Evaluate | Minor | High |
| F-07 | Difference isolates a particle strain | 2 | Partially Supported | Major | Medium |
| F-08 | Decay exponent 2.3 | 2 | Partially Supported | Minor | High |
| F-09 | Decay toward reference attributes strain to particle | 2 | Unsupported | Minor | High |
| F-10 | Azimuthal deviations are not reconstruction errors | 1 | Partially Supported | Minor | Medium |
| G-01 | MEP recovers what conventional imaging cannot | 2 | Partially Supported | Major | Medium |
| G-02 | Stacking faults enhance coherence and emissivity | 1 | Partially Supported | Minor | Medium |
| G-03 | Broken bonds may degrade properties | 2 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., Phys. Rev. Lett. 109, 206803 (2012) | abstract | unverified |
| C-002 | Chen et al., Science 372, 826 (2021); read as arXiv:2101.00465 | full_text | confirmed |
| C-003 | Bhat et al., arXiv:2409.07663 | full_text | confirmed |
| C-004 | Ribet et al., arXiv:2402.10084 | full_text | confirmed |
| C-005 | Lee et al., Nano Lett. 21, 9187 (2021) | abstract | confirmed |
| C-006 | Zhu, Yu, Galli, Nano Lett. 23, 11453 (2023); submitted version | full_text | confirmed |
| C-007 | Castelletto et al., ACS Nano 8, 7938 (2014) | abstract | confirmed |
| C-008 | Dong et al., Nat. Commun. 16, 1219 (2025), doi:10.1038/s41467-025-56499-1 | abstract | confirmed |

## Appendix C: Limits of this review

- Figures S1-S6, Table S1 and Supplementary Notes 1-2 were not available (no arXiv ancillary files; no published version found). Claims resting on them are Cannot Evaluate.
- Raw data and code were not available. Values read or re-measured from figures use the published raster images.
- Refs. 27, 35 and 12 were read as abstracts only; ref. 27 could not be judged. Refs. 37, 38, 54, 55 and the background references were not opened.
- The elastic-moduli and lattice-constant values in the calculations are textbook values recalled from memory, not checked against a source.
- Sources read as preprints or submitted versions: refs. 26 and 36.
