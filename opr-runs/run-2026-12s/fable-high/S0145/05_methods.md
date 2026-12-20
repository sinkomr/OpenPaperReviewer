# Phase 5: Methods deep-dive

## Topic 1: How strain was applied, and to which samples

**What the paper does.** Two methods (p. 2; SM S2, Fig. S1, Table S1). Method 1: the stack is deposited on flat polyimide and the sample is then fixed on convex or concave molds; used for SEM, AFM and all MOKE data. Method 2: the stack is deposited on polyimide fixed on a curved mold, then released and flattened; used for all SQUID data. Strain is computed from the mold radius as ε = ±t/(2R+T), which for a 25 µm substrate gives radii of about 5, 10 and 42 mm for 0.25, 0.12 and 0.03 %. Full transfer of strain to the film is assumed.

**What standard practice requires.** A strain dependence is cleanest when one film is taken through all strain states, including both signs and the flat state, as in the paper's reference [47] [C-001]. When separate films stand for separate strain states, each film's thickness and composition need to be known, and at least one cross-check must tie the two preparation routes together.

**Assessment.** Sound for the MOKE results: Method 1 puts one film through several curvatures of both signs. Gap for the magnetometry: every Ms value belongs to a different film grown on a different mold, no film was measured by both MOKE and SQUID, and nothing shows that a film grown on a 5 mm radius mold matches one grown flat in thickness, composition or microstructure. The main text mentions Method 2 only as an addition ("In addition, strain was also generated ..."); that all magnetometry used it is stated only in the SM.

**Claims affected.** A-05, C-02, C-08, C-09, E-03, F-01.

**What would close it.** Ms and loops of one flat-deposited film measured flat, bent convex, bent concave and flat again; or, for Method 2, thickness (for example by X-ray reflectivity) and composition of each film, repeated films per strain, and MOKE loops of the same pieces.

## Topic 2: Composition and structure of the films

**What the paper does.** Composition by EDXS in the SEM, "over multiple regions" (p. 2); SM Fig. S5 shows one spectrum and a table (Al 52.9, Fe 18.3, Co 28.8 at.%). The films are stated to be amorphous (p. 2, SM S1). Morphology by SEM (one image at +0.25 %) and AFM (unstrained films on Si and PI).

**What standard practice requires.** A stated quantification procedure with an uncertainty; standardless EDXS has much broader systematic errors than analysis with standards [C-008, abstract only]. For a 25 nm film between a 15 nm seed and a 5 nm cap, the other layers and the substrate contribute to the spectrum. A structural statement needs a diffraction measurement, and a statement about local order needs a local probe.

**Assessment.** Gap. The composition has no uncertainty, the Fe and Co K lines used are barely above background, and an unlabelled peak larger than the Al K line lies next to it. No diffraction data support "amorphous", and nothing at all measures local order, which the title names. The Co:Fe ratio of about 1.6:1 appears only in the SM figure and is not used in the model.

**Claims affected.** A-01, A-02, A-03, E-01, E-02.

**What would close it.** The EDXS procedure and per-region values with uncertainty, one independent composition measurement, a diffraction pattern, and a local-structure measurement if local order is to be claimed.

## Topic 3: MOKE loops and domain imaging

**What the paper does.** Longitudinal MOKE microscopy with the field parallel and perpendicular to the stress axis at 0, ±0.03, ±0.12, ±0.25 % (Fig. 2, SM Fig. S6), remanence ratios at eleven strain values (Fig. 3a), coercivity against in-plane angle at ±0.12 % (Fig. 3b), and domain images at the coercive field "from the same sample location" (SM Fig. S7).

**What standard practice requires.** Two orthogonal field geometries, both signs of strain, the unstrained reference, and an independent view of the reversal mode.

**Assessment.** Sound. This is the best-supported part of the paper: three kinds of MOKE data agree, the hard-axis saturation field grows steadily with strain, and the unstrained state is shown in every panel. Gaps of presentation only: loops are normalised with no statement of how; Fig. 3(a) has no uncertainties and its compressive-side scatter cannot be judged; Fig. 3(b) does not define its zero angle; the number of films is not stated.

**Claims affected.** B-01 to B-04, C-01 (all supported or narrowed only in wording).

**What would close it.** The normalisation procedure, the angle reference of Fig. 3(b), and uncertainties in Fig. 3(a).

## Topic 4: SQUID magnetometry and the absolute magnetization

**What the paper does.** SQUID-VSM loops in-plane and out-of-plane on flattened Method 2 films; substrate contribution subtracted (SM S8); Ms plotted for seven films with no error bars (Fig. 4a); loops shown for three (SM Fig. S8). Measurement temperature, sample dimensions and the in-plane field direction relative to the strain axis are not given.

**What standard practice requires.** The SQUID response depends on sample size, shape and orientation at the level of several per cent, and background subtraction with a reference in one geometry adds an error of that size [C-006]. Converting a moment to Ms needs the area and thickness of each piece, each with an uncertainty.

**Assessment.** Gap. No uncertainty is attached to Ms, and no information on how the volume of each film was determined. The absolute value is itself a warning: 10.2 × 10^5 A/m for a film that is 53 at.% Al exceeds the 8.2 × 10^5 A/m of a stoichiometric Co2FeAl film [C-001] and corresponds to about 2.7 µB per Co or Fe atom with the EDXS composition and the model's atomic volume, against at most 1.67 µB in the paper's own calculations. Either the volume or the composition is not what is assumed. The field axis of SM Fig. S8 is labelled mT where the out-of-plane saturation of such a film must be above 1 T, so that label is off by about 100.

**Claims affected.** C-02, C-05, C-09, E-02, E-03.

**What would close it.** Dimensions and thickness of each measured piece with uncertainties, the substrate-subtraction procedure and field range, repeat films, the raw loops for all seven films, and a corrected field axis.

## Topic 5: From loops to Ku and to the magnetostriction coefficient

**What the paper does.** Ku = µ0 Hs Ms/2 with Hs "the saturation field along the hard axis", taken "from the high-field region" of the SQUID loops (SM S7, S8); stress from σ = E_f ε/(1−ν²) with E_f = 234 GPa and ν = 0.33 (SM S2) or 0.3 (SM S8); λ from Ku = (3/2) λ σ by a straight-line fit to three tensile points (Fig. 4c).

**What standard practice requires.** The anisotropy used for λ is the in-plane uniaxial anisotropy that the stress induces, measured on the stressed film along the in-plane hard axis, with any anisotropy of the unstressed film separated; this is how the paper's reference [47] proceeds [C-001].

**Assessment.** Gap, with consequences for two claims. The SQUID hard axis is the film normal, and the plotted Ku (0.5 to 0.96 × 10^6 J/m³) has the size of the shape anisotropy µ0Ms²/2 (0.40 to 0.85 × 10^6 J/m³); the in-plane loops give an induced anisotropy of 0.4 to 3 × 10^4 J/m³. The fit therefore runs through a quantity that tracks Ms, not the magnetoelastic anisotropy; its slope is negative, and with the SM formula it gives −2.5 × 10^-4, not +4.8 × 10^-6. The stress axis has no unit, the two values of ν differ, and the modulus is 234 GPa where the cited source has 243 GPa. Processing steps interact here: Ms enters Ku linearly and Ku enters λ, so the film-to-film differences in Ms (Topic 4) pass straight into Fig. 4(b) and (c).

**Claims affected.** C-05, C-06, C-07.

**What would close it.** Ku from the in-plane hard-axis loops of one film at each strain, λ from its slope against stress with an uncertainty, and units on every axis.

## Topic 6: First-principles calculations

**What the paper does.** VASP, PBE, 520 eV cutoff, 11×11×11 mesh for relaxation and an unspecified "denser" mesh for energies, DFT+U (Dudarev) with U_Co = 3.5 eV and U_Fe = 4.5 eV, full relaxation at zero strain, then strains of ±1 to ±5 % (p. 2, SM S3). Site moments in Table I, total moments in Fig. 5, DOS at −3, 0, +3 % in SM Fig. S9, phonons in SM Fig. S3.

**What standard practice requires.** A statement of how the cell is strained (which axes are fixed, which relax). For DFT+U, where several self-consistent magnetic solutions can exist and the one reached depends on U and on the geometry [C-007, abstract only, established for oxides], the energies of the competing solutions at each strain and a test of the dependence on U. A strain grid that resolves the feature of interest.

**Assessment.** Sound in its basic settings: the cutoff, mesh and convergence criteria are standard, the Co2FeAl reference reproduces the known 5 µB, and the phonon check is a step many model studies omit. Gaps: the strain is called "uniaxial" in the text and "epitaxial" in two captions, with no description of the cell; no energies are given for the parallel and antiparallel states; the U test is asserted without data; the functional is cited to both the PBE and the PBEsol papers; Table I and Fig. 5(b) disagree on the moment at zero strain and under tension; and the grid has one point inside the 2 % interval in which the whole effect occurs.

**Claims affected.** D-03, D-04, D-05, D-06, D-07, E-04, E-05, E-08.

**What would close it.** The strained cell described; total energies of both magnetic states against strain; Table I recomputed at U = 0 and U ± 1 eV; a full table of moments that reproduces Fig. 5(b); points every 0.1 to 0.2 % between −1 % and +1 %.

## Topic 7: Consistency between the calculation and the measurement

**What the paper does.** Compares the direction of the calculated moment change with the direction of the Ms differences (p. 4) and calls them consistent.

**What standard practice requires.** Quantities obtained in different ways should agree in scale and units before a mechanism is inferred: the same strain range, the same kind of strain, and the same absolute magnetization.

**Assessment.** Gap. The calculated strains are 4 to 170 times the experimental ones. The model's zero-strain moment corresponds to 4.0 × 10^5 A/m against 10.2 × 10^5 A/m measured. The calculated response is a step; the measured one grows with strain. The model has Co:Fe = 1:1 and complete chemical order; the film has 1.6:1 and is described as amorphous. None of these differences is discussed.

**Claims affected.** E-01, E-02, E-03, F-01.

**What would close it.** Calculated Ms against strain plotted with the single-film data over ±0.3 %, for cells that match the measured composition and include disorder.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. The supplementary material is cited as "[27] Supplemental material" with no location; it is not among the arXiv ancillary files, and its TeX source and figures are in the arXiv source bundle, uncompiled. Some pointers from the main text do not resolve in it (the formation energy, "Table I in SM", the full set of SQUID loops).

**What standard practice requires.** The supplementary material posted with the paper, and the data behind the main figures available or the reason stated.

**Assessment.** Gap. A reader of the PDF alone cannot learn that the magnetometry used separately deposited films, which is the most important fact for the headline result.

**Claims affected.** All claims that cite the SM; chiefly C-02, C-05, C-06, D-03.

**What would close it.** The compiled supplement posted as an ancillary file, with the loops for all seven films, input and output files of the calculations, and the missing formation energy.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 5, 6; C-05, C-06 |
| P-3 | Same samples and values throughout | departs | D-04, D-05 (Table I against Fig. 5b); B-03; Topic 2 |
| P-4 | Numbers recomputable | departs | C-05, C-06 (λ), D-04, D-05; E-07 complies |
| P-5 | Figures show what text says | departs | B-03, B-05, C-06, E-05; Fig. 2 complies (B-01) |
| P-6 | Separate panels, separate data | complies | B-01, B-04 (repeated 0 % images are the same state by design) |
| P-7 | Control comparison | departs | C-02, C-09, F-01 (no film of another composition) |
| P-8 | Alternatives tested | departs | C-02, E-02 |
| P-9 | Processing steps described | not enough detail to tell | Topics 3, 4, 5 |
| P-10 | Unprocessed data for headline | departs | C-02 (loops for 3 of 7 films); Topic 4 |
| P-11 | Robust to processing choices | not enough detail to tell | Topic 4, 5 |
| P-12 | Evidence matches tier-3 claims | departs | C-02, E-01, E-02, F-01 |
| P-13 | Independent lines of evidence | complies for B-01 and C-01; departs for C-02, E-01, E-02 | Topics 1, 3, 7 |
| P-14 | Conclusions match results | departs | C-08, F-01, F-02, E-08 |
| P-15 | Values beyond established limits | departs | C-02 (Ms above a Co2FeAl film), C-05 (Ku), B-05 (field axis) |
| P-16 | Sample numbers stated | departs | C-02, A-05; Topic 4 |
| P-17 | Selection choices disclosed | not enough detail to tell | A-03, B-01; Topic 3 |
| P-18 | Scatter fits measurement | not enough detail to tell | B-03, C-02 (no uncertainties to compare with) |
| P-19 | Uncertainties stated | departs | A-02, B-03, C-02, C-06, C-07 |
| P-20 | Uncertainties propagated | departs | C-05, C-06; Topic 5 |
| P-21 | Calibration described | not enough detail to tell | A-04, A-05; Topics 1, 4 |
| P-22 | SQUID geometry and background | not enough detail to tell | C-02; Topic 4 |
| P-23 | Film volume per sample | departs | C-02; Topic 4 |
| P-24 | One film through all strains | complies for MOKE; departs for SQUID | A-05, C-02, C-08; Topic 1 |
| P-25 | λ from in-plane anisotropy against stress | departs | C-05, C-06; Topic 5 |
| P-26 | EDXS quantification of a thin layer | not enough detail to tell | A-02; Topic 2 |
| P-27 | Competing magnetic solutions compared | departs | D-04, D-05, D-06; Topic 6 |
| P-28 | Sensitivity to U shown | departs | D-07; Topic 6 |
| P-29 | Model matched to sample | departs | E-01; Topic 7 |
| P-30 | Same strain kind and range | departs | D-02, D-05, E-02, E-03; Topics 6, 7 |
| P-31 | Stability against competing phases | departs | D-03 |

## Effect on verdicts

No verdict changed.
