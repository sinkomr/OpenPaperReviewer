# Phase 1: Checklist and reference triage

This run had no tool for spawning sub-agents, so the card selection was done in the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- CL-PHASE-TRANSITIONS: `physics/condensed-matter/phase-transitions.md` (transition temperatures, critical exponents, crossover).
- CL-EXOTIC-GROUND-STATES: `physics/condensed-matter/exotic-ground-states.md` (coupling between magnetic order and lattice; two coexisting magnetic components).
- T-CRYSTAL-GROWTH: `physics/condensed-matter/crystal-growth.md` (flux-grown crystals; powder from ground crystals).
- T-INELASTIC-X-RAY: `physics/condensed-matter/inelastic-x-ray-scattering.md` (resonant elastic X-ray scattering at the Ir L3 edge).
- T-XRD: `physics/condensed-matter/xrd.md` (Rietveld refinement of lattice parameters, bond lengths and rotations).
- T-MODEL-FITTING: `physics/methods/model-fitting.md` (composite power laws, double-stretched exponentials).
- T-LARGE-FACILITIES: `physics/methods/large-facilities.md` (NSLS-II CHX and PDF beamlines).
- T-REPRODUCIBILITY-ACROSS-SAMPLES: `physics/methods/reproducibility-across-samples.md` (one crystal, one batch).
- T-GLASS-TRANSITION: `physics/soft-matter/glass-transition.md` (relaxation times, compressed/stretched decays, stationarity, jamming language). Items 1, 3, 6, 7 dropped as not applicable (no glass transition, no amorphous sample, no dynamic length scale, no granular jamming).

Techniques in the paper without a card: X-ray photon correlation spectroscopy (coherent resonant magnetic scattering). Ad hoc items P-31 to P-35 cover it. Pair distribution function analysis is named ("total scattering") but not used in any result, so no item is written for it.

Dropped card items that plainly do not apply: CL-PHASE-TRANSITIONS 6 (quantum criticality); CL-EXOTIC-GROUND-STATES 3, 5, 6, 7, 8; T-CRYSTAL-GROWTH 2, 3; T-INELASTIC-X-RAY 1, 2, 3, 6, 7, 8 (no inelastic spectra; the energy dependence of the magnetic peaks is shown in SM Figs. 2–3); T-XRD 2, 3, 5, 7, 8; T-MODEL-FITTING 8; T-LARGE-FACILITIES 6; T-REPRODUCIBILITY 6, 7; T-GLASS-TRANSITION 1, 3, 6, 7.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is analysis code available or the analysis described well enough to redo it? | C-AVAILABILITY 2 | critical fits, XPCS pipeline (SM Sec. I) |
| P-3 | Does each quantity have the same value everywhere (text, tables, figures, SM)? | C-CONSISTENCY 1 | TN, T3D, Pk2 range, Fig. 3(b) labels, Fig. 3(c) quantity |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | ⟨γ⟩ ≈ 1.8, rotation from bond length, g2 normalization |
| P-5 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Fig. 2(b) Pk2, Fig. 3(c), Fig. 4(h) vs SM Fig. S9 |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS 1 | XPCS (static reference, structural peak), structural anomaly away from TN |
| P-7 | Is each ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | two-grain/mosaic origin of two components; drift or beam effects as source of compressed decays |
| P-8 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | "driving", "dynamically imprinting" |
| P-9 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | 2D XY character, quadratic coupling |
| P-10 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, conclusions |
| P-11 | Is each processing step described (background, normalization, fitting)? | C-PROCESSING 1 | integrated intensities, XPCS background and g∞ |
| P-12 | Is unprocessed data shown alongside processed data for headline results? | C-PROCESSING 2 | g2 vs |F|² |
| P-13 | Do features survive reasonable changes in processing choices? | C-PROCESSING 3 | ROI choice, g∞, fit ranges |
| P-14 | Is the number of independent samples/runs stated? | C-STATISTICS 1 | single crystal, single XPCS series per T |
| P-15 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | exponent comparisons with universality classes |
| P-16 | Is scatter consistent with stated uncertainties? | C-STATISTICS 4 | Fig. 3(a–c) scatter vs fit; Table I ± 0.03 K |
| P-17 | Does each reported quantity carry an uncertainty, with its method stated? | C-UNCERTAINTY 1 | Tables I–II, Fig. 3 points, τF, γ |
| P-18 | Are uncertainties propagated, including model assumptions? | C-UNCERTAINTY 2 | exponents with free TN; derivative quantities |
| P-19 | Is the order parameter measured and shown to set in at the transition? | CL-PHASE-TRANSITIONS 1 | magnetic intensities (Fig. 2(a)) |
| P-20 | For critical exponents: fit range in reduced temperature, how Tc was fixed, background/correction terms, sensitivity to these choices? | CL-PHASE-TRANSITIONS 5 | Tables I–II, ν |
| P-21 | How broad is the transition, and is the width intrinsic or from a spread of Tc? | CL-PHASE-TRANSITIONS 7 | two components, 225 vs 240 K |
| P-22 | Is the order shown to be bulk and from the main phase, not from a minority region? | CL-EXOTIC-GROUND-STATES 1–2 | 2D-like component weight 0.29 |
| P-23 | Is structural disorder quantified and tested as the source of the features? | CL-EXOTIC-GROUND-STATES 4 | "local strain ... interstitial defects" speculation |
| P-24 | Growth conditions fully reported; composition (oxygen) measured; homogeneity; single grain; which specimen for which data? | T-CRYSTAL-GROWTH 1, 4–8 | Methods |
| P-25 | Are intensities from different reflections/geometries normalized consistently, and is the momentum coverage appropriate? | T-INELASTIC-X-RAY 4–5 | (1 2 0) vs (3 2 4̄) comparison |
| P-26 | Is the refined structural model plausible, not only agreement indices? Lattice calibration? | T-XRD 1, 4, 6 | SM Table I, Fig. 3 |
| P-27 | Model choice and number of components justified; correlated parameters; residuals; model comparison; fixed parameters; uncertainty method? | T-MODEL-FITTING 1–7 | Eq. 3 (7 parameters), double-stretched exponential (≥5 parameters), structural power laws |
| P-28 | Beam damage and dose; region illuminated; instrument resolution; background; normalization; configuration reported? | T-LARGE-FACILITIES 1–5, 7 | RXD/XPCS at CHX; XPD at 28-ID-1 |
| P-29 | How many samples were measured; independent preparations; history? | T-REPRODUCIBILITY 1–5 | one crystal; powder from same batch |
| P-30 | Were relaxation times measured in a stationary state, and over how many decades; does the conclusion survive a change of fitting function? | T-GLASS-TRANSITION 2, 4, 5 | XPCS τF and γ |
| P-31 | Is the speckle contrast (β) reported and compared with that expected from beam size, coherence and pixel size? | ad hoc; benchmark: Sutton, C. R. Physique 9, 657 (2008), doi:10.1016/j.crhy.2007.04.008 | XPCS geometry (Eiger 75 µm pixels at 1.5 m) |
| P-32 | Is stationarity shown by two-time correlation functions or intensity time traces? | ad hoc; benchmark: Sutton et al., Opt. Express 11, 2268 (2003), doi:10.1364/OE.11.002268 | Fig. 4, SM Figs. S7–S9 |
| P-33 | Is X-ray-induced dynamics excluded by a dose or attenuation test? | ad hoc; benchmark: Ruta et al., Sci. Rep. 7, 3962 (2017), doi:10.1038/s41598-017-04271-x | resonant XPCS at Ir L3 |
| P-34 | Are g2 normalization and baseline (g∞) choices stated, applied consistently, and the decays reported as raw g2 as well as normalized |F|²? Is the observed window long enough relative to τ? | ad hoc; benchmark: Sutton (2008) as P-31 | Fig. 4(e–h), SM Fig. S9 |
| P-35 | For compressed exponentials attributed to ballistic/stress relaxation, is the q-dependence of τ (τ ∝ 1/q) tested? | ad hoc; benchmark: Cipelletti et al., PRL 84, 2275 (2000) [ref 59] | Sec. V.1 |
| P-36 | Are quoted universality-class exponents the accepted ones, and can the measured exponents distinguish the classes? | ad hoc; benchmark: Bramwell & Holdsworth, J. Phys.: Condens. Matter 5, L53 (1993), doi:10.1088/0953-8984/5/4/004; Taroni, Bramwell & Holdsworth, J. Phys.: Condens. Matter 20, 275233 (2008), doi:10.1088/0953-8984/20/27/275233 | Table I, Table II, ν |

No user concerns (standard review).

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on DOIs found by Crossref lookup for 61 references (books [28], [30], [57] have no identifier). Result: 59 matches, 2 mismatches. Notices: correction notices on [36] (doi:10.1038/s41467-019-10314-w) and [43] (doi:10.1038/s41535-022-00510-1); no retraction or expression of concern found on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Fujiyama et al., PRL 108, 247212 (2012) | One of several supports for 2D critical fluctuations, "strong XY anisotropy", 2D XY β ≈ 0.26 and crossover temperature | Intro p. 1; Sec. IV.A pp. 3–4; Sec. V | matches (doi:10.1103/PhysRevLett.108.247212); record title: "Two-Dimensional Heisenberg Behavior of Jeff=1/2 Isospins in the Paramagnetic State..." | none | high |
| [25] Vale et al., PRB 92, 020406(R) (2015) | Main support for XY anisotropy, 2D XY h4 framing, and the precedent of a narrow, temperature-independent component attributed to defects | Intro; Sec. IV.A pp. 4–5; Sec. IV.B.2 | matches (doi:10.1103/PhysRevB.92.020406) | none | high |
| [48] Shpyrko et al., Nature 447, 68 (2007) | Basis of the method (resonant XPCS of AFM domains) and of the double-stretched-exponential form and compressed exponents | Sec. IV.C pp. 7–8 | matches (doi:10.1038/nature05776) | none | high |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | Sole support cited for assigning the fast channel to 2D correlations ("faster recovery timescales for (2D) in-plane correlations") | Sec. IV.C.1 p. 8; Sec. V.2 | matches (doi:10.1038/nmat4641) | none | high |
| [59] Cipelletti et al., PRL 84, 2275 (2000) | Theoretical/empirical basis for γ ≈ 1.5 and ballistic stress relaxation | Sec. V.1 p. 9 | matches (doi:10.1103/PhysRevLett.84.2275) | none | high |
| [39] Crawford et al., PRB 49, 9198 (1994) | Support for c-axis anomaly coinciding with TN; benchmark for structural parameters (rotation angle) | Sec. IV.B.1 p. 5 | matches (doi:10.1103/PhysRevB.49.9198) | none | medium (raised to the reading list because the rotation-angle magnitude matters for the Fig. 1(e) placement) |
| [13] Liu et al., PRB 92, 054428 (2015) | Source of the Fig. 1(e) phase diagram | Fig. 1(e) | matches | none | medium |
| [19] Bramwell et al., PRL 84, 3744 (2000) | Cited for critical disorder of FWHM | Sec. IV.A p. 4 | matches | none | medium |
| [33] Kosterlitz, J. Phys. C 7, 1046 (1974) | Cited for 2D XY β ≈ 0.26 and h4 model | Sec. IV.A, IV.B.2 | matches | none | medium |
| [47] Chen et al., PRL 110, 217201 (2013) | Precedent for jamming/compressed dynamics of AFM domains | Sec. IV.C | matches | none | medium |
| [49] Kukreja et al., PRL 121, 177601 (2018) | Compressed relaxation precedent | Sec. IV.C | matches | none | medium |
| [56] Kubo (1966); [57] Coleman (2015, book) | Basis of Eq. 4 (FDT, linear response) | Sec. V.1 | [56] matches; [57] not checked (book) | none | medium |
| [58] Palmer et al., PRL 53, 958 (1984) | Cited for "independent parallel relaxation pathways yield stretched exponentials" | Sec. V.1 | matches | none | medium |
| [62] cited as Falcão, Biscarini, Degiorgio, Piazza, Phys. Rev. E 66, 011405 (2002) | One of several supports for γ ≈ 1.5 | Sec. V.1 | **mismatch**: PRE 66, 011405 is Götze & Sperl, "Logarithmic relaxation in glass-forming systems"; no Falcão et al. record found by Crossref search | none | low |
| [63] cited as El Shawish, van der Veen, de Groot, Santoro, Carbone, Arčon, PRL 121, 177601 (2018) | One of several supports for γ ≈ 1.5 | Sec. V.1 | **mismatch**: PRL 121, 177601 is Kukreja et al. (the same record as [49]); no El Shawish et al. record found by Crossref search | none | low |
| [40] Liu et al., PRB 92, 054428 (2015) | Duplicate of [13] | Sec. IV.B.2 | matches (same record as [13]) | none | low |

Background, low priority, record checked: [1]–[12], [14]–[18], [20]–[23], [26], [27], [29], [31], [32], [34]–[38], [41]–[46], [51]–[55], [60], [61], [64] all match. [36] and [43] carry correction notices (not used for any claim judged here). [28], [30] and [57] are books, not checked. [38] (Zafar et al., Phys. Rev. Research 8, L032024 (2026)) matches doi:10.1103/g3cv-g5zj.

### Incomplete or placeholder citations

- [13] and [40] are the same paper listed twice.
- [62] and [63]: volume/page do not correspond to the cited authors (see table).
- SM Fig. 9 caption: "as in Fig. ??" (unresolved cross-reference).
- Equation 2 cites [28]/[29] for the Landau result; SM Sec. II shows that this mean-field derivation gives β = 1/2, whereas the paper fits β as a free critical exponent (not a citation error, noted for Phase 3).

### Relevant work not cited

- Bramwell & Holdsworth, J. Phys.: Condens. Matter 5, L53 (1993), doi:10.1088/0953-8984/5/4/004: the standard source for the finite-size 2D XY magnetization exponent β = 3π²/128 ≈ 0.23, which a reader would expect next to the paper's "2D XY (β ≈ 0.26)".
- Taroni, Bramwell & Holdsworth, J. Phys.: Condens. Matter 20, 275233 (2008), doi:10.1088/0953-8984/20/27/275233: compiles effective β values of quasi-2D magnets in a "universal window" ~0.1–0.25 and discusses XY h4 behaviour; relevant to how sharply β ≈ 0.19–0.25 identifies a class.
- Sutton, C. R. Physique 9, 657 (2008), doi:10.1016/j.crhy.2007.04.008: standard XPCS review covering speckle contrast and normalization (P-31, P-34).

These are verified in Phase 7.
