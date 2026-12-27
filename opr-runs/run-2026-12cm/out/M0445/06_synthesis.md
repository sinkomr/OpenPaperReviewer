# Review of "Ballistic propagation-mediated super-resolution light-element imaging: in-situ tracking dynamic hydrogen migration"

| | |
|---|---|
| Paper | arXiv:2611.29563v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that conventional aberration-corrected TEM images hydrogen columns with a resolution down to 14 pm and about 24% contrast, because electrons travel "ballistically" along light-atom columns and bypass the objective lens, and it uses this to report hydrogen clustering, migration and tunneling in H-LaAlO3. The specimens show independent signs of hydrogen uptake, and heavy-atom images are reproduced by image simulation. The central results are not established. The proposed mechanism conflicts with the wave optics shown by the paper's fitted depth oscillation and its own schematic of image formation through the objective lens; the narrow "propagation" widths come from a calculation inside the specimen with no lens in it. The single most important reason is that nothing shows the small intensity maxima labelled as hydrogen are hydrogen rather than noise: there is no null test, their spacings are far below what the images can resolve, and the paper's own wave simulations give hydrogen features about two to three times wider.

**In plain language.** The authors say their microscope can see and follow individual hydrogen atoms, much more finely than its stated resolution. The paper does not show that the faint spots it marks are really hydrogen. The explanation offered for the extra sharpness is not consistent with how this kind of microscope forms images. The reported jumps and "tunneling" of hydrogen therefore cannot be relied on.

## 2. What the paper establishes

- Multislice simulations with fitted imaging parameters reproduce the typical widths of heavy-atom columns (C-01).
- A simple depth-oscillation formula describes the simulated intensity along a light column inside the specimen (C-04).
- In narrower form: the TiHx specimen took up hydrogen, seen as a plasmon shift (B-02); the gated sample shows more SIMS hydrogen signal than pristine LaAlO3 (D-01).
- In narrower form: O columns are elongated as expected for octahedral tilt (A-03); apparent cation and apical-oxygen offsets change once during the time series (E-06); single TEM frames are quicker and have higher signal-to-noise than the STEM frames recorded here (E-01, F-03).

Acquiring ABF, DPC, ptychography and TEM data on the same material is a useful design, and the propagation, image and density-functional calculations are reported with their main settings.

## 3. Main problems

### 3.1 Critical

#### I-1: The "ballistic particle" mechanism is not tenable as presented (C-02, C-03, C-05, F-05)

The argument is that λ/d << 1 makes electrons particle-like (p. 9). The same specimens at the same wavelength give diffraction spots and Young's fringes, which are interference effects. The paper's reply that heavy atoms behave as waves and light atoms as particles cannot follow from λ/d, which is the same for both. The "ballistic propagation" maps are a Dr. Probe STEM-mode wave calculation of intensity inside the specimen (p. 20). No objective lens, envelope or detector enters it, so it cannot show that the lens is bypassed; in the experiment the image is formed by the lens from the exit wave. Eq. (1), A sin²(πz/Λ) + B sin(2πz/Λ) + C, is periodic in depth, which is what interference between the direct wave and a channelling state gives (derivation in C-05). The cited ref. 28 is a wave-optics study [C-003]. What would resolve it: a single multislice plus lens calculation of the H-containing structure that yields the observed narrow spots.

#### I-2: The maxima labelled hydrogen are not shown to be hydrogen (B-03, B-04, D-07)

No criterion for circling a maximum is given and the procedure is not run on H-free data (Fig. 2d shows structure between Ti rows too). The paper's wave simulations give H widths of about 84-112 pm (Figs. 3a, S3f, S9d) against 37-39 pm measured; S3 was run at Cs = df = 0 and S9 does not state its forward model, but no lens-inclusive simulation is shown to give narrow H. The match in Fig. 4e is obtained by adding a separately computed H intensity to the simulated image with positions and amounts tuned to the data (pp. 20-21), so it cannot test the assignment. The 23.6% contrast is measured on maxima already assumed to be H. What would resolve it: blind picking on H-free and noisy simulated images, and full-physics simulation.

#### I-3: Spacings and "resolution" of 14-33 pm exceed what the data can show (B-06, D-05, D-06, F-04)

Calculation: two equal peaks of full width w show two maxima only if they are more than 0.849 w apart. With the reported H widths of 37.3 and 39.3 pm that is 32-33 pm; the dimers are quoted at 20.8-26.3 pm and the minimum at 14 pm. The diffractograms set information limits of 45-56 pm. The inset profile of Fig. 4d does show shallow maxima 14 pm apart, but with no noise level or repeat. Estimated zero-point motion (12 pm rms at 140 meV) would by itself blur two nuclei 14 pm apart into one. The 14 pm is the smallest entry of a histogram of fitted positions, not a resolution measured on a known separation. What would resolve it: a separability test on known pairs at the recorded dose.

#### I-4: Migration, tunneling and a tunneling-induced polarization surge are not shown (E-02, E-03, E-07)

Frames are compared at 12 s intervals; H atoms cannot be followed from one to the next. Estimate (static nucleus, McKinley-Feshbach, [C-006]): a 300 keV electron can give an H nucleus up to 845 eV, and at the stated dose rate each H atom would be displaced 0.11-2.4 times per 12 s for thresholds of 20-1 eV, if the beam stayed on. No dose-rate, temperature or isotope test separates tunneling from beam-driven motion, hopping or noise. What would resolve it: dose-rate series with consecutive frames, then H/D and temperature dependence.

### 3.2 Major

#### I-5: The resolution arguments from diffractograms and O splitting (A-03, A-04, B-07, B-08)

Two-maximum O splittings of 26-31 pm meet the same width problem as I-3. No test shows that split O columns set the limit. The statement that randomly oriented separations cannot appear in a diffractogram (p. 7) is the direct reply offered to the resolution objection, and it is not right: non-periodic detail appears as diffuse Fourier power. One diffractogram per material cannot attribute a higher limit to light atoms.

#### I-6: The ptychography comparison does not match the published source (B-05, F-02)

The published main text of ref. 25 (supplement not read) gives (7.4 ± 1.9)% for TiHx at 1.77 H/M [C-002]; the 3.0 and 4.8% values are for a TiZrHfMoNb hydride. "~5 times" becomes about 3 times, and the two numbers are different quantities at different H contents.

#### I-7: Advantage over STEM methods (F-03)

The frames are shorter and less noisy, but detection of H was not validated in any of the four methods, and ABF widths (36.8 pm) slightly below the probe's diffraction-limited width (about 42 pm) give reason to test whether such widths are noise.

#### I-8: Occupancy, charge-state and "bond length" interpretations (E-04, E-05, E-06, E-08)

Charge states are assigned from position; projected distances of about 80 pm are called La-H bonds, although La-O in this lattice is about 270 pm; occupancy changes may follow imaging changes. The polarization numbers do follow from the fitted offsets (recomputed: 36 → 64 µC cm^-2 for Px) but are apparent values without a tilt or aberration control.

#### I-9: The oxide specimen and its structure (D-01, D-02, D-03)

Methods mention NdNiO3/LaAlO3 films and also LaAlO3 crystals. The only reference for the polar phase is a study of Pb(Zr,Ti)O3 domain walls [C-004]. The DFT "confirmation" compares no numbers, neither displacements nor projected H positions.

#### I-10: Simulation-derived thickness limits and O-O resolution (C-06, C-07, D-08)

The wave/particle ratio is undefined; a 45 pm "resolution" is read from intensity inside the specimen; thickness limits come from the added-layer model.

## 4. Minor and cosmetic points

- A-02: whether Young's-fringe resolution is always the poorer number cannot be judged from what was read; ref. 19's abstract [C-001] gives no direction.
- E-01: frames of 0.6 s are shorter than the STEM frames, but the dynamics are sampled every 12 s.
- F-02: the published ref. 25 gives 7.4% for TiHx, not at most 5% [C-002]; the 63.6 pm width was not found in its main text.
- A-01: detection of single H atoms by conventional TEM was reported in 2008 [C-005].
- A-05: the stated formula and Cs give 62 pm, not 55 pm.
- A-06: the V-shaped pattern is not general.
- B-01: Fig. 2b spacings change by +1.4% and -1.0%; the 5.4% is not derived.
- B-02: the value of x has no uncertainty.
- D-04: the La M-edge differences are within acquisition effects.
- E-09: LaHx stripping is one compatible explanation, not identified.
- F-01: Table 1 SNR ratios are 23 and 59, not two orders of magnitude.
- 1/21.85 nm^-1 is 45.8 pm, printed as 44.8 pm (p. 11).
- Fig. S1 caption gives dFH-O = 42.6 pm; the text gives 56 pm.
- Fig. 5g labels the 17.2 pm shift Oe; text and Fig. S12 say Oa. Fig. S12d legend says Oa for Oe.
- Fig. 1 caption has a-a-c+ and the text a-a-a+.
- "Tetragonal" indexing of hexagonal α-Ti; Fig. 2a says "vacuum" for an H2 anneal; probe size is a radius on p. 9 and a diameter on p. 20.
- Reference numbering in the DFT and polarization methods is offset (ref. 43 is not a source of Born charges).

## 6. References

Read for this review: the main text of ref. 25 gives a different contrast from the one attributed to it [C-002]. Ref. 29 does not support the sentence it is attached to [C-004]. Ref. 28 supports a wave description of column contrast, not a particle one [C-003]. Ref. 19 (abstract) does not give the direction of the discrepancy the paper states [C-001]. Ref. 34 (abstract) reports dose-rate-independent contrast for bulk atoms of MgO, Ge and Au [C-009], which does not extend to hydrogen dynamics. Ref. 13 was read as a preprint, which does not contain the ~4% value [C-008, unverified]. Not cited but relevant: Meyer et al. [C-005], Chang et al. [C-007].

## 7. Methods

Host-lattice simulation with MTF and parameter search is sound. Independent uptake checks (EELS, SIMS) are a strength. Gaps: no detection criterion or null test for H; two different forward models for lattice and H; no pixel size, filtering statement or specimen thickness; no beam-damage analysis; undefined comparison metrics; no raw data or code.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3):

1. Blind, identical H picking on H-free Ti and LaAlO3, on hydrogenated specimens and on noisy simulations without H, from released raw frames.
2. One full multislice plus lens, MTF and noise simulation of the H-containing cells, with zero-point motion.
3. A dose-rate series with consecutive frames, reporting the frame-to-frame change rate.
4. H versus D and temperature dependence of any jump rate.
5. Pixel size, noise power spectra and specimen thickness for every analysed image.
6. Matched-dose comparison of the four imaging modes on a specimen of known H content.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: H contrast seen in TiHx images | not established |
| B-04: H contrast 23.6% | not established |
| B-06: H-H dimers at 21-26 pm | not established |
| C-02: particle nature matters because λ/d << 1 | not established |
| C-03: propagation bypasses the lens CTF | contradicted |
| C-05: ballistic propagation governs contrast | contradicted |
| D-05: hydrogen polymers | not established |
| D-06: minimum spacing 14 pm | not established |
| D-07: simulation reproduces H-LaAlO3 image | not established |
| E-02: migration and rotation | not established |
| E-03: tunneling over 1.54 nm | not established |
| E-06: polarization about doubles | established in part |
| E-07: tunneling-induced surge | not established |
| F-03: unparalleled advantage for H dynamics | established in part |
| F-04: 14 pm resolution and 24% contrast | not established |
| F-05: ballistic propagation enables super-resolution | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Hydrogen resolving by TEM "not yet validated" | 2 | Partially Supported | Minor | Medium |
| A-02 | Young's fringe resolution is poorer than the information limit | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | O-O separations below dinfo clearly resolved | 2 | Partially Supported | Major | Medium |
| A-04 | Super-resolution of oxygen sets dinfo | 3 | Unsupported | Major | Medium |
| A-05 | Scherzer resolution of 55 pm | 1 | Contradicted | Minor | High |
| A-06 | V-shaped extinction prevails | 2 | Partially Supported | Minor | Medium |
| B-01 | Lattice expansion of 5.4% | 1 | Unsupported | Minor | Medium |
| B-02 | Hydrogen content x ≈ 0.6 | 1 | Partially Supported | Minor | Medium |
| B-03 | Hydrogen contrast observed in TiHx images | 2 | Unsupported | Critical | Medium |
| B-04 | Effective H contrast of 23.6 ± 6.8% | 2 | Unsupported | Critical | Medium |
| B-05 | Five times the ptychography contrast in TiH2 | 2 | Contradicted | Major | Medium |
| B-06 | H-H dimers at 20.8-26.3 pm | 3 | Unsupported | Critical | High |
| B-07 | Random separations do not appear in diffractograms | 3 | Unsupported | Major | High |
| B-08 | Light atoms raise the information limit | 3 | Unsupported | Major | High |
| C-01 | Heavy-column widths reproduced by multislice | 1 | Supported | none | Medium |
| C-02 | λ/d << 1 makes particle nature matter | 3 | Unsupported | Critical | High |
| C-03 | Particle propagation bypasses the CTF | 3 | Contradicted | Critical | High |
| C-04 | Depth dependence follows Eq. (1) | 1 | Supported | none | High |
| C-05 | Ballistic propagation governs amplitude contrast | 3 | Contradicted | Critical | High |
| C-06 | Wave-particle ratio | 3 | Unsupported | Major | High |
| C-07 | O-O resolution of about 45 pm | 2 | Unsupported | Major | High |
| D-01 | Protons introduced by ionic liquid gating | 2 | Partially Supported | Major | Medium |
| D-02 | Transition to a polar monoclinic phase | 2 | Partially Supported | Major | Medium |
| D-03 | DFT confirms the structure | 2 | Unsupported | Major | High |
| D-04 | La valence slightly reduced | 2 | Unsupported | Minor | Medium |
| D-05 | Dimers, trimers and polymers of hydrogen | 3 | Unsupported | Critical | High |
| D-06 | Minimum spacing 14 pm and modal values | 3 | Unsupported | Critical | High |
| D-07 | Wave plus particle simulation reproduces the image | 3 | Unsupported | Critical | High |
| D-08 | Thickness limits of 25 and 15 nm | 2 | Unsupported | Major | High |
| E-01 | Exceptional temporal resolution | 2 | Partially Supported | Minor | High |
| E-02 | Migration and rotation of hydrogen | 3 | Unsupported | Critical | High |
| E-03 | Tunneling over four unit cells | 3 | Unsupported | Critical | High |
| E-04 | Charge states H-, H+, H0 | 3 | Unsupported | Major | High |
| E-05 | Abrupt shift of H occupancy at 24 s | 2 | Unsupported | Major | Medium |
| E-06 | Polarization roughly doubles | 3 | Partially Supported | Major | Medium |
| E-07 | Tunneling-induced polarization surge | 3 | Unsupported | Critical | High |
| E-08 | La-H and O-H bond lengths change | 3 | Unsupported | Major | High |
| E-09 | La contrast change from LaHx stripping | 2 | Unsupported | Minor | Medium |
| F-01 | SNR two orders of magnitude higher | 2 | Contradicted | Minor | High |
| F-02 | Ptychography of TiH2 gave at most 5% and 63.6 pm | 1 | Contradicted | Minor | Medium |
| F-03 | Unparalleled advantages for hydrogen dynamics | 3 | Partially Supported | Major | High |
| F-04 | Resolution of 14 pm and contrast of ~24% | 3 | Unsupported | Critical | High |
| F-05 | Ballistic propagation enables super-resolution of light atoms | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Barthel & Thust 2008 | abstract | confirmed |
| C-002 | Li et al. 2026 | full_text | confirmed |
| C-003 | Lentzen 2004 | abstract | confirmed |
| C-004 | Wei et al. 2016 | abstract | confirmed |
| C-005 | Meyer et al. 2008 | full_text | confirmed |
| C-006 | Susi, Meyer, Kotakoski 2019 | full_text | corrected |
| C-007 | Chang et al. 2019 | full_text | confirmed |
| C-008 | Shi et al. 2025 | full_text (preprint) | unverified |
| C-009 | Barthel, Thust, Lentzen 2017 | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 19, 28, 29 and 34 were read as abstracts only; several hosts with open copies were not reachable from the session. Ref. 25's supplement was not read. Ref. 13 was read only as a preprint.
- Most other references were not checked.
- No raw images were available; findings about noise maxima rest on the published figures and first-principles estimates. The review does not show that no spot is hydrogen.
- Which forward model the simulated H-LaAlO3 image of Fig. S9 uses is not stated.
- The knock-on, zero-point and two-peak estimates are this review's calculations with assumed thresholds, vibration energies and Gaussian peak shapes.
- DFT calculations were not reproduced.
