# Phase 5: Methods deep-dive

## Topic 1: Transport geometry and normalization

**What the paper does.** Four-terminal van der Pauw on approximately square samples with corner contacts (Fig. 1, 5), and a circular array of radial electrodes for angle-resolved four-probe configurations (Figs 2, 4). Every curve is ρ(T)/ρ(60 K). Current and voltage contacts are drawn in insets. Methods defer to refs 3 and 18.

**What standard practice requires.** Stated contact configuration, ohmic contacts, excitation current and its independence; a stated conversion from resistance to resistivity whose assumptions the sample satisfies (P-14 to P-17). For anisotropic or inhomogeneous films the vdP formula does not give a resistivity, so a resistance ratio is the honest quantity. The YBCO benchmark used bars cut along and across steps and stated a 5 µA excitation (C-004).

**Assessment.** Sound for the comparative purpose: normalizing each configuration at 60 K and comparing shapes is appropriate when absolute resistivity is ill-defined, and the insets make the contact choice clear. Gap: excitation current, contact characterization and raw resistances are not given. This matters because a weak link with low critical current would make the lower step current-dependent, which is both a possible artefact and the most direct test of the weak-link claim. The plotted "ρ" for configurations in an anisotropic sample is really a normalized four-terminal resistance, which the text does not say.

**Claims affected.** B-02, B-04, C-04, C-10, G-01

**What would close it.** State the excitation; show the lower step at two or more currents and in small magnetic fields; give raw resistances.

## Topic 2: Replication and the unit of evidence

**What the paper does.** One device with angle-resolved transport (Fig. 2; Fig. 4 appears to use the same device); six samples in Fig. 1 without step directions; four samples in Fig. 5, one per terrace width, with two configurations each. "Frequently observe" is not quantified. Composition of the Fig. 5 samples is not stated.

**What standard practice requires.** Numbers of samples made and measured, how the shown ones were chosen, and whether replicates are independent growths (P-25, P-26). The YBCO precedent reports tails "for five samples ... but only in the T direction" (C-004).

**Assessment.** Gap. The step-direction correlation, the paper's central evidence, rests on one fully angle-resolved device plus three two-configuration samples whose steps run along a sample edge. The terrace-width dependence rests on one sample per width with other film parameters unreported.

**Claims affected.** A-05, B-04, E-01, E-04, G-01, G-02, G-05

**What would close it.** A table of all films (composition, thickness, miscut, terrace width, step direction, anneal endpoint, which configuration shows the lower step, zero reached or not); angle-resolved data on at least one more device.

## Topic 3: AFM terrace direction and width

**What the paper does.** AFM topography (1–2 nm height range) and 2D autocorrelation maps give step orientation (Fig. 2b,c) and "nominal average" widths of 920, 540, 250, 120 nm (Fig. 5a–d). The 120 nm sample was imaged after a further gentle anneal so that steps became resolvable.

**What standard practice requires.** Instrument, tip, scan conditions, how width is extracted from the autocorrelation period, and the spread of widths (P-21; T-IMAGE-ANALYSIS 4, 7).

**Assessment.** Sound for orientation: the autocorrelation maps are clear and the method is appropriate for periodic stripes. Gap for widths: no extraction procedure or uncertainty, and the narrowest sample was measured in a different state from the others. Widths are expected to correspond to substrate miscut, which is not reported.

**Claims affected.** E-02, E-04

**What would close it.** Substrate miscut angles from the supplier or XRD, the width-extraction procedure, and width distributions.

## Topic 4: STEM evidence for step-induced disruption

**What the paper does.** FIB lift-out; ADF-STEM at 300 kV, 30 mrad convergence, 77/200 mrad collection; KEMSTEM lattice rotation and spacing analysis (ref 38). One image in the main text (Fig. 2g); analysis of disrupted and compensated steps in S1 and S2 (not supplied).

**What standard practice requires.** Preparation that could create artefacts, number of regions examined and how chosen, and interpretation of contrast with imaging conditions (P-18 to P-20).

**Assessment.** Sound as to imaging conditions, which are fully stated, and the image clearly places the disruption above a substrate step; ref 29 independently reports step-induced extended defects in SLAO films (C-003). Gap: number of steps examined, the sample imaged (La–Pr film; transport device is La–Sm), and the width analysis behind L_strain are not available. Whether a given step is a line defect or a compensated step (both are said to occur) cannot be quantified from the material supplied.

**Claims affected.** C-02, C-03, C-06, C-07, C-08, C-10, E-06

**What would close it.** S1 and S2; statistics of step types over many steps; STEM on the transport device or a sister film.

## Topic 5: Modelling

**What the paper does.** A two-region step-function model (Fig. 3; method not described) and finite-element simulations of stripe geometries (Fig. 4; geometry and inputs in S3, adjusted parameters in S4, not supplied).

**What standard practice requires.** Stated inputs and whether they were constrained independently of the data; a discriminating prediction or a failed alternative model (P-31 to P-33; benchmark C-004).

**Assessment.** Sound as a demonstration that step-aligned stripes of lower transition temperature produce the observed anisotropy classes and geometry dependence; the qualitative agreement in Fig. 4 is real. Gap: the model is a lower-Tc stripe, not a Josephson weak link, so agreement cannot separate the two; parameters are tuned (S4); no random-patch alternative is simulated; inputs and code are not available.

**Claims affected.** D-01 to D-06, C-04, G-01

**What would close it.** Publish inputs and code; simulate a random two-Tc patch geometry; predict an unmeasured configuration before measuring it.

## Topic 6: Sample preparation and the terrace-width control

**What the paper does.** PLD growth and ozone annealing "following the methods detailed in refs. 3,18"; the Fig. 5 films are said to have comparable or better XRD crystallinity (S5) and the "same post-growth ozone anneal protocol".

**What standard practice requires.** Growth conditions, thickness and strain measured on the films compared (P-22, P-23); more than a symmetric scan to compare crystallinity (P-24). Ref 3's protocol terminates annealing at resistivity saturation and shows incomplete annealing gives broad, incomplete transitions (C-002).

**Assessment.** Gap. The control that isolates terrace width from oxygen content, thickness and phase content is either missing (S5) or asserted (same protocol). Because the protocol is adaptive, the anneal endpoint of each film is the relevant quantity, and it is not reported.

**Claims affected.** E-03, E-04, E-07, G-01, G-05

**What would close it.** S5, RSMs, film thicknesses and the anneal-saturation traces for the four Fig. 5 films.

## Topic 7: Availability

**What the paper does.** "Source data is available upon reasonable requests"; no code statement; SI referenced (S1–S6) but not part of the arXiv PDF; the published version's SI page could not be reached in this run.

**What standard practice requires.** Data in a repository with an identifier; code or a full description (P-1, P-2).

**Assessment.** Gap: data on request only; simulation code and the simple-model method unavailable; SI not in the preprint.

**Claims affected.** C-06, C-07, C-08, D-06, E-03 (Cannot Evaluate because of missing SI)

**What would close it.** Deposit source data and simulation inputs; include the SI with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Model code or description | departs | Topic 5, 7; D-01, D-03 |
| P-3 | Same value throughout | complies | C-01, C-09 (ξab 2–3 nm vs 1.7 nm in ref 3 is an outside difference) |
| P-4 | Derived numbers recomputable | complies | C-01 |
| P-5 | Figures show what text says | complies | A-04, B-02, B-03 (Fig. 2e lacks angle ticks); D-02 |
| P-6 | Separate panels distinct | complies | D-03 (Fig. 2d vs 4a differ) |
| P-7 | Control where effect absent | departs | B-04 (along-step direction is an internal control; no step-free or rotated-step control); F-04 |
| P-8 | Ordinary alternatives tested | departs | A-06, B-04, C-04, E-04, G-01 |
| P-9 | Independent lines; conclusions matched | departs | G-01, G-02, G-04 (three lines exist; conclusions stated more strongly) |
| P-10 | Zero resistance resolution | not enough detail to tell | E-02 |
| P-11 | Tc criterion; probes agree | departs | F-03, E-07 (no MI data) |
| P-12 | Field/current test of weak links | departs | C-04, C-10, F-01; Topic 1 |
| P-13 | Which phase superconducts | not enough detail to tell | C-06 |
| P-14 | Contacts and configuration | complies | B-02 (insets); contact ohmicity not shown |
| P-15 | Resistance-to-resistivity conversion | not enough detail to tell | Topic 1 |
| P-16 | Current distribution, contact-pair dependence | complies | B-02, D-03 (the dependence is the subject and is modelled) |
| P-17 | Excitation level | not enough detail to tell | B-02; Topic 1 |
| P-18 | FIB artefacts | not enough detail to tell | C-03; Topic 4 |
| P-19 | Contrast interpretation | complies | C-03 (imaging conditions stated) |
| P-20 | Regions examined | not enough detail to tell | C-03, C-08; Topic 4 |
| P-21 | AFM lateral measurement | not enough detail to tell | B-01, E-02; Topic 3 |
| P-22 | Growth conditions, thickness | departs | Topic 6 (deferred to refs 3, 18; thickness not given) |
| P-23 | Strain on compared films | not enough detail to tell | E-03; Topic 6 |
| P-24 | XRD beyond symmetric scan | departs | E-03 (S5 is symmetric θ–2θ, per the SI list) |
| P-25 | Sample count, typicality | departs | A-05, B-04, E-01; Topic 2 |
| P-26 | Independence, covariates in Fig. 5 | departs | E-04; Topic 2, 6 |
| P-27 | Uncertainties | departs | C-08, E-02 |
| P-28 | Normalization described | complies | Topic 1 |
| P-29 | Literature comparison conditions | departs | A-02 (selection disclosed), D-05, G-02 |
| P-30 | Robust to processing choice | not enough detail to tell | B-03 (single temperature, 20 K) |
| P-31 | Model inputs independent | not enough detail to tell | D-01, D-03, D-06 |
| P-32 | Discriminating prediction | departs | D-04 |
| P-33 | Alternative geometry simulated | departs | A-06, D-04, E-05 |

## Effect on verdicts

No verdict changed.
