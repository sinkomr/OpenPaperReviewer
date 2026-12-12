# Phase 1: Checklist and reference triage

Done in the main agent: this run had no tool for spawning sub-agents, so the whole method ran in one agent (SKILL.md allows this).

## Part A: Checklist

### Cards selected

Core (all), paths relative to `references/checklists/`: `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sputtered epitaxial film with cap; signal attributed to the film.
- `physics/condensed-matter/xrd.md` (T-XRD): phase and orientation from a 2θ scan of a film.
- `physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): x = 0.14 from ICP.
- `physics/condensed-matter/thermal-transport.md` (T-THERMAL-TRANSPORT): a transverse thermoelectric (Nernst) signal attributed to a particular source.
- `physics/condensed-matter/topological-semimetals.md` (CL-TOPOLOGICAL-SEMIMETALS): anomalous transverse response attributed to Berry curvature (item 5 only).
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): hysteresis, coercive field, remanence, field history.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): sinusoidal fits and reference curves in Fig. 3.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): results appear to rest on one film.

Techniques with no card: **time-domain THz emission spectroscopy** (the paper's central technique). Five `ad hoc` items cover it (P-43 to P-47). Cards considered and not selected: T-OPTICAL-SPECTROSCOPY (the paper reports no optical constants or THz conductivity), T-ULTRAFAST-SPECTROSCOPY (no pump-probe or photoluminescence), T-NONLINEAR-OPTICS (optical rectification is only excluded, not measured), T-MAGNETOMETRY (no magnetometry is reported; its absence is covered by P-41 and P-47), CL-EXOTIC-GROUND-STATES (no new ground state is claimed).

No user concerns (standard review).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (odd/even decomposition, amplitude extraction, fits) described in enough detail to repeat? | C-AVAILABILITY 2 | Figs. 2-4 |
| P-3 | Does each quantity carry an uncertainty (coercive field, remanence, retention ratios, kink temperature, x, thickness)? | C-UNCERTAINTY 1 | Figs. 2c, 4b; methods |
| P-4 | Are uncertainties carried into derived quantities (Eodd, Eeven, ratios)? | C-UNCERTAINTY 2 | Figs. 2, 4 |
| P-5 | Is calibration described (field, temperature, EO detection of Ex and Ey, zero of φ)? | C-UNCERTAINTY 3 | Fig. 3; set-up |
| P-6 | Is there a comparison in which the claimed effect should be absent, shown to be absent? | C-CONTROLS 1 | Fig. 1c (MgO), Fig. 2 Eeven |
| P-7 | Were steps taken to stop expectations shaping data (ordering, fixed analysis)? | C-CONTROLS 2 | whole paper |
| P-8 | Is each ordinary alternative to each headline interpretation tested by a measurement (demagnetization, ordinary Nernst, cap ISHE, optical effects)? | C-CONTROLS 3 | Figs. 1e,f, 2, 3 |
| P-9 | Is every processing step described (odd/even pairing of sweep branches, "peak amplitude" definition, peak-to-peak)? | C-PROCESSING 1 | Figs. 2-4 |
| P-10 | Are unprocessed waveforms shown for the headline results? | C-PROCESSING 2 | Figs. 1, 2a,b, 4a |
| P-11 | Do features survive reasonable changes to processing (choice of time delay for amplitudes)? | C-PROCESSING 3 | Figs. 2c,d, 3 |
| P-12 | Is the evidence for any tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | none tier 3 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | octupole origin, ANE mechanism |
| P-14 | Does each conclusion in abstract and summary match a result in the body, no more strongly? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Does any value lie beyond established limits? | C-EVIDENCE 4 | none expected |
| P-16 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | 0.4 T, 34%, 24%/16%, 190 K |
| P-17 | Can derived numbers be recomputed from what is shown? | C-CONSISTENCY 2 | Figs. 2c, 4b |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1c, 1e, 1f, 4a |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 2-4 |
| P-22 | Are analysis choices (representative data, which delay) disclosed? | C-STATISTICS 3 | Figs. 2-3 |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2c,d, 3, 4b |
| P-24 | Are growth conditions given well enough to repeat? | T-THIN-FILM-GROWTH 1 | methods |
| P-25 | How was the film thickness determined, on these films? | T-THIN-FILM-GROWTH 2 | 30 nm |
| P-26 | Was the composition measured on the film? | T-THIN-FILM-GROWTH 4 | x = 0.14 |
| P-27 | Is the strain state measured? | T-THIN-FILM-GROWTH 5 | magnetoelastic interpretation, 190 K kink |
| P-28 | Is it shown that the signal comes from the film, not substrate or cap? | T-THIN-FILM-GROWTH 7 | MgO/W cap; Fig. 1c,f |
| P-29 | Is every peak assigned to the claimed phase, with reference pattern? | T-XRD 1 | Fig. 1b |
| P-30 | How much secondary phase or misoriented material could go undetected? | T-XRD 2 | (02-23) minority grains |
| P-31 | Is orientation/epitaxy supported by more than a symmetric 2θ scan? | T-XRD 8 | "epitaxial", in-plane c-axis direction |
| P-32 | Is the composition measured on the reported samples after final processing? | T-COMPOSITION-ANALYSIS 1 | x = 0.14 |
| P-33 | For ICP: dissolution, blanks, standards and reference materials reported? | T-COMPOSITION-ANALYSIS 2, 4 | x = 0.14 |
| P-34 | When the transverse signal is attributed to a particular source (octupole Berry curvature, spin chirality), are ordinary-carrier (Lorentz) contributions estimated and excluded? | T-THERMAL-TRANSPORT 7 | Fig. 2c above 2 T, Fig. 2d |
| P-35 | How was the field at the sample determined; was the magnet's remanent field corrected near zero field? | T-SAMPLE-ENVIRONMENT 1 | Fig. 2c remanence, Fig. 3a |
| P-36 | Is the field and thermal history stated for each data set (especially before 0-T azimuthal scans)? | T-SAMPLE-ENVIRONMENT 2 | Fig. 3a, Fig. 4 |
| P-37 | Are sweep direction, range and rate stated and both directions shown? | T-SAMPLE-ENVIRONMENT 3 | Fig. 2c,d |
| P-38 | Is the fitted or reference model stated and justified? | T-MODEL-FITTING 1 | Fig. 3 |
| P-39 | Are residuals or goodness of fit shown? | T-MODEL-FITTING 4 | Fig. 3 |
| P-40 | How many films were made and measured; do replicate results come from independent growths? | T-REPRODUCIBILITY 1, 2 | whole paper |
| P-41 | Were the characterization data that support the claim (magnetization, structure vs T) taken on the film that shows the effect? | T-REPRODUCIBILITY 3 | net moment, 190 K kink |
| P-42 | Is the anomalous (Berry-curvature) transverse response separated from the ordinary one, and is the intrinsic mechanism distinguished? | CL-TOPOLOGICAL-SEMIMETALS 5 | hard-axis linear response; Fig. 4 discussion |
| P-43 | Was the pump direction reversed at fixed sample orientation, which separates bulk ANE emission from ultrafast-demagnetization dipole radiation (both keep polarity under sample flipping)? | ad hoc; benchmark C-001 | Fig. 1f |
| P-44 | Is the thermal-gradient regime ("bulk" vs "interface") established for this thickness, by a thickness series or a thermal model? | ad hoc; benchmarks C-001, C-002 | 30 nm vs penetration depth |
| P-45 | Is a nonmagnetic or cap-only control measured under the same high-field, low-T conditions, where ordinary photo-Nernst emission from metal films can be large? | ad hoc; benchmark C-007 | hard-axis signal, field-linear background |
| P-46 | Is the relative detection efficiency of the Ex and Ey channels calibrated? | ad hoc; unverified judgement (C-002 describes the wire-grid method but not its calibration) | Fig. 3 |
| P-47 | Is the film's net magnetization measured, so that the demagnetization contribution can be bounded? | ad hoc; benchmark C-005 | exclusion of demagnetization |

Dropped card items (do not apply): T-THIN-FILM-GROWTH 3 (no RHEED), 6 (no interface claim), 8 (no ALD); T-XRD 3-7 (no intensity, lattice-parameter, size, refinement or phase-fraction claims); T-COMPOSITION-ANALYSIS 3, 5, 6, 7; T-THERMAL-TRANSPORT 1-6, 8 (no static thermal measurements); CL-TOPOLOGICAL-SEMIMETALS 1-4, 6, 7; T-SAMPLE-ENVIRONMENT 4, 5; T-MODEL-FITTING 2, 3, 5-8; T-REPRODUCIBILITY 4-7.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on all 44 references, with DOIs found through Crossref and arXiv identifiers for [32] and [43]. All 44 records match (first author, year and, where given, title). Notices: Crossref lists an erratum to [11] (Phys. Rev. B 100, 169907 (2019)); no retraction or expression of concern was found on any record. [21] is cited as Nat. Mater. 25 (2026); Crossref gives first online 2025 in volume 25, consistent.

| Ref | Short citation | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|---|
| [9] | Ikhlas et al., Nat. Phys. 13, 1085 (2017) | theoretical/experimental basis: ANE from octupole; switching via weak moment | p1L, p2R, p3L, p3R, p4L | matches | none | high |
| [35] | Feng et al., Nano Lett. 23, 8171 (2023) | basis of method: flip symmetry, bulk vs interface gradient | p2R, p3R | matches | none | high |
| [37] | Matsuda et al., PRL 130, 126302 (2023) | source of a number: penetration depth at 800 nm | p2R | matches | none | high |
| [40] | Li et al., Nat. Commun. 14, 1642 (2023) | theoretical basis of hard-axis interpretation (spin-chirality Berry curvature) | p3L | matches | none | high |
| [28] | Song et al., Adv. Funct. Mater. 34, 2316588 (2024) | one of several supports: tiny net moment, low-T octupolar order, Zeeman switching | p1L, p2R, p3L, p4L | matches | none | high |
| [29] | Raju et al., Phys. Rev. Mater. 8, 014204 (2024) | sole support: out-of-plane kagome films on MgO(110); low-T order | p1L, p1R, p2L | matches | none | high |
| [32] | Wang et al., arXiv:2603.21924 (2026) | comparison/benchmark: window background; photo-Nernst in heavy metals | p2L, p4L | matches | none | high |
| [43] | Song et al., arXiv:2604.00482 (2026) | one of several supports: magnetoelastic distortion, 190 K kink | p3R, p4R | matches | none | medium |
| [27] | Liu et al., Sci. Rep. 7, 515 (2017) | supports tiny net moment, TN, distortion | p1L, p2R, p4R | matches | none | medium |
| [24] | Hamara et al., Commun. Phys. 6, 320 (2023) | comparison: helicity-dependent photocurrents in Mn3Sn | p1L, p2L | matches | none | medium |
| [22] | Zhou et al., APL 115, 182402 (2019) | comparison: prior Mn3Sn THz attributed to demagnetization | p1L | matches | none | medium |
| [38] | Beaurepaire et al., APL 84, 3465 (2004) | basis of demagnetization exclusion | p2R, p3R | matches | none | medium |
| [39] | Lan et al., Chin. Phys. Lett. 41, 044203 (2024) | basis of demagnetization exclusion | p2R | matches | none | medium |
| [36] | Zhang et al., Appl. Phys. Rev. 10, 021417 (2023) | ANE THz in ferromagnets; flip-polarity argument | p2R, p3R | matches | none | medium |
| [41] | Yordanov et al., Adv. Mater. 35, 2305622 (2023) | possible origin of crystal-locked signal | p3R | matches | none | medium |
| [42] | Niida et al., JPSJ 52, 1512 (1983) | magnetoelastic distortion | p3R, p4R | matches | none | medium |
| [6] | Liu and Balents, PRL 119, 087202 (2017) | easy-plane anisotropy; canting | p3L | matches | none | medium |
| [11] | Guo and Wang, PRB 96, 224415 (2017) | ANE theory for Mn3X | p1L, p2R | matches | erratum (PRB 100, 169907 (2019)) | medium |
| [33] | Pettine et al., Light Sci. Appl. 12, 133 (2023) | photogalvanic exclusion | p2L | matches | none | medium |

Background, low priority (record matches, no notices): [1]-[5], [7], [8], [10], [12]-[21], [23], [25], [26], [30], [31], [34], [44].

Incomplete or placeholder citations: none. Every bracketed number has an entry; [32] and [43] are preprints by authors overlapping with this paper.

Relevant work not cited: none identified with confidence. Two web searches for prior THz-emission work attributing emission in standalone Mn3X films to the anomalous Nernst effect found none beyond the works the paper cites ([22]-[24]).
