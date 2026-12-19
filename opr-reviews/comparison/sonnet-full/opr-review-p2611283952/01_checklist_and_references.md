# Phase 1: Checklist and reference triage

Concerns restated at intake: none (standard review). No concern items are tagged `user`.

## Part A: Checklist

### Cards selected

Core cards (all, from `references/checklists/core/`): availability.md, consistency.md, controls.md, evidence.md, processing.md, statistics.md, uncertainty.md.

Technique and claim cards opened:

- CL-PHASE-TRANSITIONS: `physics/condensed-matter/phase-transitions.md` (the paper assigns TN and T3D, a 2D-3D crossover and critical exponents).
- CL-EXOTIC-GROUND-STATES: `physics/condensed-matter/exotic-ground-states.md` (a claimed coupling between magnetic order and structure; long-range order versus short-range; a coexisting component).
- T-INELASTIC-X-RAY: `physics/condensed-matter/inelastic-x-ray-scattering.md` (resonant elastic X-ray scattering at the Ir L3 edge; only items on incident-energy dependence and normalisation apply, the RIXS items do not).
- T-XRD: `physics/condensed-matter/xrd.md` (Rietveld lattice parameters and bond lengths).
- T-MODEL-FITTING: `physics/methods/model-fitting.md` (two-component power laws, double stretched exponentials).
- T-LARGE-FACILITIES: `physics/methods/large-facilities.md` (synchrotron data throughout).
- T-CRYSTAL-GROWTH: `physics/condensed-matter/crystal-growth.md` (flux-grown crystals).
- T-REPRODUCIBILITY-ACROSS-SAMPLES: `physics/methods/reproducibility-across-samples.md` (one crystal, one powder batch).

Techniques in the paper with no card: X-ray photon correlation spectroscopy (coherent speckle, intermediate scattering function); critical scaling of structural secondary order parameters. For XPCS, ad hoc items P-61 to P-64 are written. Considered and not used: T-GLASS-TRANSITION (dynamic heterogeneity there refers to glassy liquids, not magnetic domains), T-MAGNETOMETRY and T-SPECIFIC-HEAT (the paper contains no such data, although the phase-transition card asks for them).

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; no availability statement |
| P-2 | Is the analysis described well enough to repeat (or code available)? | C-AVAILABILITY 2 | Rietveld, Eq. 3 fits, XPCS pipeline |
| P-3 | Does each quantity keep the same value everywhere (TN, T3D, T2D-3D, gamma)? | C-CONSISTENCY 1 | Tables I-II, text, captions, SM |
| P-4 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | exponents, tau, gamma, xi = 2 pi/FWHM |
| P-5 | Does each figure show what the text says it shows (axes, units)? | C-CONSISTENCY 3 | Figs. 2-4, SM Figs. 5-11 |
| P-6 | Are separate measurements shown with separate data? | C-CONSISTENCY 4 | Fig. 2(a) inset, Fig. 4(e-h), SM Figs. 8-11 |
| P-7 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS 1 | XPCS dynamics; structural anomalies |
| P-8 | Were steps taken against expectation shaping the data (fit windows fixed in advance)? | C-CONTROLS 2 | critical fits, ROI choices |
| P-9 | Is each ordinary alternative to the headline interpretations tested by measurement? | C-CONTROLS 3 | 2D/3D assignment; collective dynamics; spin-lattice mechanism |
| P-10 | For tier-3 claims, is evidence enough to exclude ordinary explanations? | C-EVIDENCE 1 | title claim; mechanism claims |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | quadratic coupling; 2D XY inheritance |
| P-12 | Does each conclusion match a specific result, no more strongly stated? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-13 | Does any value lie beyond established limits or far from other reports? | C-EVIDENCE 4 | rotation angle, beta, TN, tau |
| P-14 | Is every processing step described (background, normalisation, fit)? | C-PROCESSING 1 | RXD intensity baseline; XPCS background; g_inf |
| P-15 | Is unprocessed data shown or available? | C-PROCESSING 2 | rocking curves, g2, diffraction patterns |
| P-16 | Do the key features survive changes in processing parameters? | C-PROCESSING 3 | fit window, baseline, ROI percentiles |
| P-17 | Is the number of independent samples stated (what counts as one)? | C-STATISTICS 1 | one crystal, one powder |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | exponent comparisons |
| P-19 | Were analysis choices fixed in advance or disclosed? | C-STATISTICS 3 | fit ranges, "representative" ROIs |
| P-20 | Is scatter in the data consistent with the stated uncertainties? | C-STATISTICS 4 | Fig. 3(a-c), SM Fig. 5(c,d) |
| P-21 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Fig. 3, Fig. 4(i,j), tables |
| P-22 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | alpha derivative; Delta c; nu |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | temperature scale, energy calibration, angle |
| P-24 | Is an order parameter and symmetry change named and measured? | CL-PHASE-TRANSITIONS 1 | magnetic Bragg intensity (done); structural parameter |
| P-25 | Is the feature shown to be a transition and not a crossover? | CL-PHASE-TRANSITIONS 2 | TN, T3D, T2D-3D |
| P-26 | Is there a bulk thermodynamic signature or volume-fraction check? | CL-PHASE-TRANSITIONS 3 | no specific heat or magnetometry shown |
| P-27 | What fixes the order of the transition (hysteresis, jump)? | CL-PHASE-TRANSITIONS 4 | not addressed; heating and cooling not compared |
| P-28 | For exponents: fitted range, how the critical point was fixed, corrections to scaling, sensitivity? | CL-PHASE-TRANSITIONS 5 | Tables I-II; nu |
| P-29 | Is the width of the transition intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Pk1 above T3D; powder vs crystal |
| P-30 | Is the order static, long-range and bulk, not short-range or frozen? | CL-EXOTIC-GROUND-STATES 1 | Pk1 (2D) component; XPCS "dynamics" at 100 K |
| P-31 | Does the signal come from the main phase and most of the sample? | CL-EXOTIC-GROUND-STATES 2 | narrow Pk1 component (defect, mosaic block) |
| P-32 | Is structural disorder quantified, and tested as the cause of features? | CL-EXOTIC-GROUND-STATES 4 | defects invoked for Pk1 |
| P-33 | Incident-energy dependence across the edge shown for the resonant peaks? | T-INELASTIC-X-RAY 2 | SM Figs. 2-3 |
| P-34 | Self-absorption and normalisation when intensities at different T or geometries are compared? | T-INELASTIC-X-RAY 4 | integrated intensity vs T |
| P-35 | Are lattice parameters and small shifts supported by angular-scale calibration and displacement control? | T-XRD 4 | Fig. 2(c,d), 3(c) |
| P-36 | Are refinement fit quality and plausibility of the model shown? | T-XRD 6 | SM Table I; Fig. 3(a,b) |
| P-37 | Is single-phase purity (secondary phases) stated with a detection limit? | T-XRD 2 | Fig. 1(f) |
| P-38 | Is the model form and number of components justified for what the data resolve? | T-MODEL-FITTING 1 | Eq. 3 (7 parameters), double stretched exponential |
| P-39 | Are parameter correlations reported? | T-MODEL-FITTING 2 | beta1, beta2, TN, T3D, A, B; tau, gamma, a |
| P-40 | Do the weights and error model match the noise? | T-MODEL-FITTING 3 | ISF fits; critical fits |
| P-41 | Are residuals shown over the whole range? | T-MODEL-FITTING 4 | Figs. 2(a), 3, 4 |
| P-42 | Is the choice among models tested (e.g. one vs two power laws, one vs two stretched exponentials)? | T-MODEL-FITTING 5 | Eq. 3; ISF decomposition |
| P-43 | Which parameters were fixed, tied or bounded, and does it matter? | T-MODEL-FITTING 6 | g_inf = 1; a = 1; fixed baseline |
| P-44 | How were fit uncertainties obtained? | T-MODEL-FITTING 7 | tables; SM Fig. 11 |
| P-45 | Is the instrument response included for narrow widths? | T-MODEL-FITTING 8 | Pk1 FWHM; xi |
| P-46 | Are beam dose and damage addressed? | T-LARGE-FACILITIES 1 | coherent focused beam, 30 min per T |
| P-47 | What part of the sample did the beam see; is the specimen characterised and stable? | T-LARGE-FACILITIES 2 | 50 micron beam on one crystal |
| P-48 | Is instrument resolution stated and compared with widths? | T-LARGE-FACILITIES 3 | rocking widths, Q resolution |
| P-49 | Is the background measured and subtracted appropriately? | T-LARGE-FACILITIES 4 | I = 1.0 baseline; XPCS background |
| P-50 | To what are the data normalised? | T-LARGE-FACILITIES 5 | monitor normalisation |
| P-51 | Which reduction software and version, and were corrections checked? | T-LARGE-FACILITIES 6 | Rietveld and correlation software |
| P-52 | Is the instrument configuration fully reported? | T-LARGE-FACILITIES 7 | energy, resolution, exposure |
| P-53 | Are growth route, conditions and crystal separation reported? | T-CRYSTAL-GROWTH 1 | Methods "Growth" |
| P-54 | Was composition measured, not assumed (oxygen, Sr)? | T-CRYSTAL-GROWTH 5 | none reported |
| P-55 | Is the specimen a single grain without twins or blocks? | T-CRYSTAL-GROWTH 7 | two rocking peaks |
| P-56 | Which batch and specimen was used for each measurement? | T-CRYSTAL-GROWTH 8 | powder vs crystal |
| P-57 | Were flux residues checked for? | T-CRYSTAL-GROWTH 4 | SrCl2 flux; Fig. 1(f) |
| P-58 | How many samples were made and measured; best vs typical? | T-REPRODUCIBILITY 1 | one crystal |
| P-59 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | powder is ground crystal |
| P-60 | Is sample history and ageing addressed? | T-REPRODUCIBILITY 5 | time after growth; thermal cycling |
| P-61 | Is there a control that separates sample dynamics from instrument drift (for instance a structural Bragg speckle recorded under the same conditions)? | ad hoc; benchmark C-003 | all XPCS claims |
| P-62 | Does the paper test the q dependence of tau and the compressed-exponential diagnostic (tau varying with 1/q)? | ad hoc; benchmark C-004 | compressed exponents; Q1-Q3 |
| P-63 | Are the time lags used within the reliable part of the acquisition window, and is the g2 baseline determined independently? | ad hoc; benchmark C-003 (g2 definition, baseline) | slow tau about 10^3 s of a 1800 s run |
| P-64 | Are beam heating, beam-induced dynamics and coherence (speckle contrast) quantified? | ad hoc; unverified judgement, no source opened | focused coherent beam at the L3 edge |

Items dropped: CL-PHASE-TRANSITIONS 6 (quantum criticality, not claimed); CL-EXOTIC-GROUND-STATES 3, 5, 6, 7, 8 (spin liquids, ferroelectricity, density waves, nematicity: not claimed); T-INELASTIC-X-RAY 1, 3, 5-8 (RIXS and charge-order items: not applicable); T-XRD 1, 3, 5, 7, 8 (no phase ID question, intensity, size/strain, quantitative phase or thin-film claims); T-CRYSTAL-GROWTH 2, 3, 6; T-REPRODUCIBILITY 3, 4, 6, 7.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` (Crossref) on 47 references that carry a DOI I could construct, plus Crossref bibliographic search for the rest. Where an identifier I constructed pointed to a different work, the correct record was found by search and is recorded below. "Matches" means the record behind the identifier has the same first author and year as the reference, and (for those I relied on) the same journal title and volume.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Vale et al., PRB 92, 020406 (2015) | comparison and benchmark for beta; source of the two-component and defect-peak picture; basis of "2D XY h4" | Intro; Sec. IV.A, IV.B.2 | matches | none found | high |
| [24] Fujiyama et al., PRL 108, 247212 (2012) | support for 2D fluctuations and "strong XY anisotropy"; 2D XY exponent | Intro; IV.A | matches (title: "Two-dimensional Heisenberg behavior ...") | none found | high |
| [18] Ye et al., PRB 87, 140406(R) (2013) | structure; AFM reflection sensitivity | Intro; IV | matches | none found | high |
| [48] Shpyrko et al., Nature 447, 68 (2007) | basis of the double stretched exponential and compressed exponential for AFM domains | IV.C; V | matches (DOI 10.1038/nature05776; the DOI I first constructed was wrong) | none found | high |
| [51] Bandyopadhyay et al., PRL 93, 228302 (2004) | basis of compressed exponential as jamming signature | IV.C.1; V | matches | none found | high |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | comparison for fast 2D and slow 3D recovery | IV.C.1; V | matches (DOI 10.1038/nmat4641) | none found | high |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | source of the high-T linear baseline for c(T) | IV.B.2; Fig. 3 | matches; the work is on La1.67Sr0.33NiO4 | none found | high |
| [33] Kosterlitz, J. Phys. C 7, 1046 (1974) | source of the 2D XY value beta about 0.26 | IV.A | matches | none found | medium (not read; book-length access not available) |
| [27] Chikara et al., J. Appl. Phys. 107, 09D910 (2010) | pseudospin-lattice coupling; "highly anisotropic magnetostriction" | Intro; III | matches (DOI 10.1063/1.3362912, title "Giant magnetoelectric effect in the Jeff=1/2 Mott insulator Sr2IrO4") | none found | medium |
| [47] Chen et al., PRL 110, 217201 (2013) | XPCS on AFM domains; compressed exponents | IV.C | matches (metadata only) | none found | medium |
| [49] Kukreja et al., PRL 121, 177601 (2018) | compressed exponentials in XPCS | IV.C | matches | none found | medium |
| [59]-[61] Cipelletti 2000, Ramos 2001, Bouchaud-Pitard 2001 | basis of "gamma about 1.5 forced" | V | match (metadata only) | none found | medium |
| [63] El Shawish et al., PRL 121, 177601 (2018) | cited with [47-49, 52-54] for collective relaxation | IV.C.1; V | mismatch: PRL 121, 177601 is the Kukreja paper (ref 49); no El Shawish record found | none found | low |
| [38] Zafar et al., Phys. Rev. Res. 8, L032024 (2026) | structural coupling in the same system | IV.B, VI | found by search as doi:10.1103/g3cv-g5zj (title on Sr2IrO4 local lattice distortions) | none found | low |
| [32] Vale et al., JPCM 31, 185803 (2019) | 3D critical exponent values | IV.A | record is on Sr3Ir2O7 (title "Critical fluctuations in the spin-orbit Mott insulator Sr3Ir2O7") | none found | low |
| [36] Singh et al., Nat. Commun. 10, 1988 (2019) | power-law critical disorder | IV.A | record located by search: "Scaling of domain cascades in stripe and skyrmion phases" | publisher correction exists for it (Crossref 10.1038/s41467-019-10314-w; not read) | low |
| [13] and [40] | same work (Liu et al., PRB 92, 054428) listed twice | Intro; IV.B | duplicates | none found | low |

Background references [1]-[12], [14]-[17], [19]-[23], [26], [28]-[31], [34]-[35], [39], [41]-[46], [52]-[58], [62], [64]: low priority; the records of [1], [2], [5], [8], [11], [12], [14], [15], [17], [19]-[21], [26], [29], [31], [34], [35], [39], [41], [45], [46], [53], [55], [56], [58], [64] match (Crossref); [28], [30], [57] are books (not checked); [3], [4], [6], [7], [9], [10], [16], [22], [23], [42]-[44], [52], [54], [62] were not checked. None carries a notice found in Crossref metadata.

Incomplete or placeholder citations: none found in the text. A figure reference "Fig. ??" appears in SM Fig. 9's caption. The text cites "SM Fig. 6" for 100 K static profiles; SM Fig. 6 as supplied shows 200 and 205 K.

Relevant work not cited that a reader would expect: none added; the paper cites the two most relevant critical-scattering papers [24, 25], although it does not engage with the result of [25] (beta = 0.195 for the whole order parameter) or of [18] (beta = 0.18). That is a point for Phase 3, not a missing reference.

Reading list for Phase 4 is fixed in Phase 2.
