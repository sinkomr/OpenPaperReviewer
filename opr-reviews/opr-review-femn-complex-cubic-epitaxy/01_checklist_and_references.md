# Phase 1: Checklist and reference triage

Done in the main agent: this run had no tool for spawning sub-agents, so the whole method ran in one agent (SKILL.md allows this).

## Part A: Checklist

### Cards selected

Core (all), paths relative to `references/checklists/`: `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique cards:

- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): phase and atomic arrangement from HAADF-STEM images (Figs. 3, 5).
- `physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): EDS maps, Fe:Mn ratio, atomic-resolution EDS site assignment (Figs. 2c–f, 3c,d).
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification and lattice parameter from synchrotron XRD and GIWAXS (Fig. 4).
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE films, thickness, composition, strain, interfaces.
- `physics/methods/large-facilities.md` (T-LARGE-FACILITIES): data from SSRF beamline BL02U2.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): results appear to rest on one film per substrate.
- `physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): Wiener-filtered EDS maps, spacings read from images, choice of fields of view.

Cards considered and not selected: T-SCANNING-PROBE (AFM gives only an RMS roughness; none of its items, which concern lateral sizes, layer heights and MFM/KPFM/PFM/C-AFM, applies), T-COMPOSITION-ANALYSIS (its techniques are ICP, EPMA, RBS, SIMS; the paper uses EDS, covered by T-ANALYTICAL-EM), CL-EXOTIC-GROUND-STATES and T-MAGNETOMETRY (no magnetic order is claimed from data; magnetism is only an outlook), T-TRANSPORT (transport is mentioned but no data are shown; handled under core evidence items).

Techniques used with no card: none that carries the headline outside the cards above. GIWAXS on an epitaxial film is covered by T-XRD 1, 6, 8 and T-LARGE-FACILITIES. No `ad hoc` items were needed.

No user concerns (standard review).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; "requests for materials" only |
| P-2 | Is the analysis (model coordinates, peak fitting, GIWAXS reciprocal-space construction and centroiding) described in enough detail to repeat? | C-AVAILABILITY 2 | Figs. 1, 4 |
| P-3 | Does each quantity carry an uncertainty (a, d(101), Sq, Fe:Mn, interdiffusion width, centroid positions)? | C-UNCERTAINTY 1 | pp. 4–7 |
| P-4 | Are uncertainties propagated (peak positions to a; centroid offsets compared with resolution)? | C-UNCERTAINTY 2 | Fig. 4 |
| P-5 | Is calibration described (2θ scale for XRD, GIWAXS detector, STEM pixel size, EDS quantification)? | C-UNCERTAINTY 3 | pp. 4–6 |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. a non-epitaxial or differently grown film, bare substrate scattering)? | C-CONTROLS 1 | "epitaxial stabilization"; Fig. 4 masking |
| P-7 | Were steps taken to stop expectations shaping the data (choice of imaged regions, which GIWAXS features matched)? | C-CONTROLS 2 | Figs. 3–5 |
| P-8 | Is each ordinary alternative to the phase assignment (other complex or bcc/fcc-derived phases, rotational variants, mixed phases) tested by a measurement? | C-CONTROLS 3 | Figs. 3–5 |
| P-9 | Is every processing step described (Wiener filter, substrate masking, centroid extraction)? | C-PROCESSING 1 | Figs. 3c,d, 4c,d |
| P-10 | Are unprocessed data shown for headline results (raw EDS maps, GIWAXS detector images)? | C-PROCESSING 2 | Figs. 3, 4 |
| P-11 | Do features survive changes to processing (filter parameters, slice centres and widths)? | C-PROCESSING 3 | Figs. 3c,d, 4c,d |
| P-12 | Is the evidence for any tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | no tier-3 claims (checked in registry) |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | phase ID (STEM + XRD); LaSrAlO4 claims (STEM only) |
| P-14 | Does each conclusion in the abstract and summary match a body result, no more strongly? | C-EVIDENCE 3 | "single-crystalline", "novel", AHE, "antiferromagnetic metal" |
| P-15 | Does any value lie beyond established limits? | C-EVIDENCE 4 | none expected |
| P-16 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | film thickness (20 nm vs 5 nm caption) |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 2θ values vs a = 8.73 Å; d(101) |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 4c,d "closely matching"; Fig. 4a (101) peak |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3a vs 3b; 5a,b vs 5c,d |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties (size of position mismatches)? | C-STATISTICS 2 | Fig. 4 |
| P-22 | Are analysis choices (representative regions, which features compared) disclosed? | C-STATISTICS 3 | Figs. 3–5 |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 4a peak positions; Fig. 4c,d centroids |
| P-24 | Does the paper describe specimen preparation (FIB) and show the structure was not introduced by it? | T-ELECTRON-MICROSCOPY 1 | Figs. 3, 5 |
| P-25 | Is the dose reported and is beam-induced change excluded? | T-ELECTRON-MICROSCOPY 2 | Figs. 3, 5 (metastable phase) |
| P-26 | Are imaging conditions given and images compared with simulations of the proposed structure and alternatives? | T-ELECTRON-MICROSCOPY 3 | Figs. 3b, 5 |
| P-27 | How many regions and specimens were examined, and how chosen? | T-ELECTRON-MICROSCOPY 5 | phase purity, domain fractions |
| P-28 | Specimen thickness and EDS geometry stated? | T-ANALYTICAL-EM 1 | Figs. 2, 3c,d |
| P-29 | Overlapping lines (Fe Kα / Mn Kβ) handled? | T-ANALYTICAL-EM 2 | Fe and Mn maps |
| P-30 | Quantification method and uncertainty for Fe:Mn? | T-ANALYTICAL-EM 3 | "close to 1:1" |
| P-31 | Signals not from the analysed feature (cap, substrate) excluded? | T-ANALYTICAL-EM 4 | Fig. 2 maps |
| P-32 | Spatial origin of column-resolved EDS compared with the interaction volume and column spacing? | T-ANALYTICAL-EM 5 | Fig. 3c,d |
| P-33 | Is the feature visible in unprocessed maps (Wiener filter)? | T-ANALYTICAL-EM 6 | Fig. 3c,d |
| P-34 | Dose and damage during EDS acquisition? | T-ANALYTICAL-EM 8 | Fig. 3c,d |
| P-35 | Is every peak assigned and every expected reflection accounted for, with the reference entry identified? | T-XRD 1 | Fig. 4 |
| P-36 | How much secondary phase could be undetected? | T-XRD 2 | (303)/(404) overlaps; phase purity |
| P-37 | Relative intensities used or tested? | T-XRD 3 | Fig. 4a; GIWAXS |
| P-38 | Is the 2θ scale calibrated; displacement accounted for? | T-XRD 4 | a ≈ 8.73 Å |
| P-39 | Is a structural model fitted/refined, and the fit shown? | T-XRD 6 | cI58 assignment |
| P-40 | Is epitaxy/texture supported by more than a symmetric scan? | T-XRD 8 | "single-crystalline", orientation relations |
| P-41 | Are growth conditions complete (substrate prep, T measurement, flux calibration)? | T-THIN-FILM-GROWTH 1 | p. 4 |
| P-42 | How was thickness determined, on these films? | T-THIN-FILM-GROWTH 2 | ≈ 20 nm |
| P-43 | Was composition measured on the film by a suitable method? | T-THIN-FILM-GROWTH 4 | Fe:Mn |
| P-44 | Is strain measured (in-plane and out-of-plane)? | T-THIN-FILM-GROWTH 5 | "potentially assisted by epitaxial strain"; cubic a |
| P-45 | Interface width and intermixing measured? | T-THIN-FILM-GROWTH 6 | "≈1 nm" |
| P-46 | Is the signal shown to come from the film, not the substrate/cap? | T-THIN-FILM-GROWTH 7 | GIWAXS masking; MgO/NiO caps |
| P-47 | Region illuminated by the beam and its relation to characterised specimen? | T-LARGE-FACILITIES 2 | XRD/GIWAXS vs STEM specimens |
| P-48 | Instrument resolution stated and compared with features? | T-LARGE-FACILITIES 3 | centroid offsets vs resolution |
| P-49 | Background measured and subtracted? | T-LARGE-FACILITIES 4 | "masking the substrate scattering" |
| P-50 | Reduction software and corrections stated? | T-LARGE-FACILITIES 6 | GIWAXS to Q-space conversion |
| P-51 | Full instrument configuration reported? | T-LARGE-FACILITIES 7 | p. 5 |
| P-52 | How many samples made/measured; best vs typical? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | whole paper |
| P-53 | Independent preparations? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | whole paper |
| P-54 | Variation related to sample properties; characterisation on the same samples? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | STEM vs XRD samples; AFM 5-nm film |
| P-55 | Ageing and sample history (metastable phase)? | T-REPRODUCIBILITY-ACROSS-SAMPLES 5 | whole paper |
| P-56 | Pixel calibration and sampling for spacings read from images? | T-IMAGE-ANALYSIS 3 | STEM spacings, "good agreement" |
| P-57 | Processing that changes intensities or creates features (Wiener filter)? | T-IMAGE-ANALYSIS 5 | Fig. 3c,d |
| P-58 | Choice of fields of view? | T-IMAGE-ANALYSIS 7 | Figs. 3, 5 |

Card items dropped as not applicable: T-ELECTRON-MICROSCOPY 4 (no SAED/CBED shown) and 6 (no SEM); T-ANALYTICAL-EM 7 (no EELS fine structure); T-XRD 5 (no size/strain from widths) and 7 (no phase fractions); T-THIN-FILM-GROWTH 3 (no in situ monitoring reported) and 8 (no ALD); T-LARGE-FACILITIES 1 (beam damage of a capped metallic film by hard X-rays is not a live issue here) and 5 (no absolute intensities); T-REPRODUCIBILITY-ACROSS-SAMPLES 6 and 7 (no inter-laboratory comparisons); T-IMAGE-ANALYSIS 1, 2, 4, 6, 8 (no intensities, segmentation or automated pipelines used for claims).

## Part B: Reference triage

Record checks: 25 of 26 references were checked with `scripts/verify_citations.py` (DOIs found via Crossref/OpenAlex); all 25 match. Reference [8] was found through OpenAlex (Chen D et al., "General approach for synthesizing hexagonal diamond by heating post-graphite phases", Nat. Mater. 24, 513 (2025), doi:10.1038/s41563-025-02126-9): matches. No correction, expression of concern or retraction was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Sumiyama, Ohshima, Nakamura, Phys. Status Solidi A 98, 229 (1986), doi:10.1002/pssa.2210980126 | sole support for the statement that the α-Mn-type structure is metastable in Fe–Mn; prior synthesis of the phase bears on the novelty and "epitaxial stabilization" claims | p. 3 | matches (title: "Magnetic Properties of Metastable α-Mn-Type Mn1–yFey Alloys Produced by Vapor Quenching") | none found | high |
| [20] Umebayashi, Ishikawa, J. Phys. Soc. Jpn. 21, 1281 (1966), doi:10.1143/JPSJ.21.1281 | source of the 3Q structure of γ-FeMn by neutron diffraction and torque | p. 2 | matches | none found | medium |
| [19] Shindou, Nagaosa, PRL 87, 116801 (2001) | theoretical basis of the AHE-on-distortion statement | p. 2 | matches | none found | medium |
| [22] Li X et al., PRB 111, 174445 (2025) | THE in epitaxial γ-FeMn films | p. 2 | matches | none found | low (motivation) |
| [24] Hexemer, Müller-Buschbaum, IUCrJ 2, 106 (2015) | basis of the method statement on GIWAXS | p. 6 | matches | none found | medium |
| [25] Chen, Niu, MacDonald, PRL 112, 017205 (2014); [26] Nakatsuji et al., Nature 527, 212 (2015) | support for AHE in noncollinear antiferromagnets with small net moment | p. 7 | matches | none found | medium |
| [21] Ekholm, Abrikosov, PRB 84, 104423 (2011) | one of several supports for 3Q ground state | p. 2 | matches | none found | low |

Background, low priority, all records match: [1]–[18] (graphite, diamond, Fe and Ni polymorphs). Titles of [2], [6], [13], [14], [17] are not printed in the paper; the found records ("Electron-electron correlation in graphite...", "Measurement of the cleavage energy of graphite", "Magnetism of epitaxial fcc-Fe(100) films on Cu(100)...", "Body-centered-cubic Ni and its magnetic properties", "Ab initio calculation of phase boundaries in iron along the bcc-fcc transformation path...") fit the sentences that cite them.

### Incomplete or placeholder citations

- No placeholders. The cI58 (α-Mn) structure, its space group, site sets and atomic coordinates (pp. 3–4, Fig. 1) and the statement that α-Mn's structure "was originally determined through X-ray diffraction" (p. 3) carry no citation.

### Relevant work not cited

- No specific uncited source is named here. The one closely relevant earlier work found, vapour-quenched α-Mn-type Mn1–yFey, is the paper's own Ref. [23]; the issue is how it is used, not whether it is cited. Searches for prior epitaxial α-Mn-type films and prior atomic-resolution imaging of α-Mn-type (χ-phase) structures did not find a source opened in this run, so no such work is asserted.
