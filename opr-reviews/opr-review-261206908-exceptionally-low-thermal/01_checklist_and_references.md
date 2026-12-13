# Phase 1: Checklist and reference triage

Run in a single agent: no sub-agent tool was available in this session, so the card selection was done here (SKILL.md allows the whole method in one agent).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE-grown films, thickness, interface.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): crystalline vs amorphous assignment from TEM and diffraction.
- `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): EDX assignment of the interlayer and absence of Pt diffusion.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): heat-diffusion fits and the series-resistor line fit.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one sample per thickness and phase.
- `references/checklists/physics/condensed-matter/thermal-transport.md` (T-THERMAL-TRANSPORT): opened because the paper claims a lattice thermal conductivity; every item concerns steady-state, 3ω, laser-flash, Seebeck, Nernst, thermal Hall or zT measurements, none of which the paper uses, so all its items were dropped.

Technique with no card: **time-domain thermoreflectance (TDTR)**, the paper's only thermal measurement. Ad hoc items P-31 to P-34 cover it.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (TDTR traces, fitted Geff, κapp) available? | C-AVAILABILITY 1 | Figs. 2–4 |
| P-2 | Is the analysis (thermal model inputs, fitting) available or described well enough to repeat? | C-AVAILABILITY 2 | §4.3, SI S3–S5 (missing) |
| P-3 | Does each quantity have one value throughout? | C-CONSISTENCY 1 | 0.26 / ~0.25 (Fig. 3c); Gd=0 ~150 / ~157 (Fig. 3b) |
| P-4 | Can derived numbers be recomputed (κ from slope, Gd=0 from intercept, κmin, κdiff, penetration depths)? | C-CONSISTENCY 2 | §2.3–2.4, §4.3 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-6 | Are separately labelled panels different data? | C-CONSISTENCY 4 | Fig. 2b, 2c–d, 4a–b |
| P-7 | Is there a comparison in which the effect should be absent (e.g., interface-only reference sample, d = 0)? | C-CONTROLS 1 | Series-resistor analysis |
| P-8 | Blinding/randomization (not expected for this kind of study; noted only). | C-CONTROLS 2 | — |
| P-9 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS 3 | κ(a) below κmin; κapp interpretation |
| P-10 | Is evidence for the tier-3 claim (below κmin and κdiff) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | §2.4, Conclusions |
| P-11 | Does more than one independent method support the headline? | C-EVIDENCE 2 | TDTR only |
| P-12 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-13 | Are values beyond established limits acknowledged and accounted for? | C-EVIDENCE 4 | κ(a) vs κmin, κdiff |
| P-14 | Is each processing step described (averaging over frequencies, exclusion of 8 nm film)? | C-PROCESSING 1 | §2.3, §4.3 |
| P-15 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Fig. 2b (4 nm only) |
| P-16 | Do results survive reasonable changes to processing choices (fit inputs, which samples enter the line)? | C-PROCESSING 3 | Fig. 3a |
| P-17 | How many independent samples stand behind each result? | C-STATISTICS 1 | One film per thickness and phase |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | κ, Gd=0 |
| P-19 | Are exclusion choices disclosed and justified? | C-STATISTICS 3 | 8 nm a-SrTiO3 excluded |
| P-20 | Does scatter match the stated measurement? | C-STATISTICS 4 | Figs. 2c–d, 4a–b |
| P-21 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | κ, Gd=0, κmin, κdiff |
| P-22 | Are uncertainties propagated into derived quantities (thickness, Pt thickness, heat capacities)? | C-UNCERTAINTY 2 | κ(a), Gd=0 |
| P-23 | Is calibration of thickness and transducer properties described? | C-UNCERTAINTY 3 | Pt 92 nm, SrTiO3 d |
| P-24 | Are growth conditions given well enough to repeat? | T-THIN-FILM-GROWTH 1 | §4.1 |
| P-25 | How was film thickness determined, on the films measured? | T-THIN-FILM-GROWTH 2 | 2/4/8 nm |
| P-26 | Was film composition measured on the film? | T-THIN-FILM-GROWTH 4 | Not reported |
| P-27 | Is interface width/intermixing measured where the claim rests on a few-nm layer? | T-THIN-FILM-GROWTH 6 | 1–2 nm interlayer |
| P-28 | Is the signal shown to come from the film, not the substrate/buffer changed by growth? | T-THIN-FILM-GROWTH 7 | Interlayer, κapp |
| P-29 | TEM specimen preparation and how much of each sample was examined; diffraction region stated. | T-ELECTRON-MICROSCOPY 1, 4, 5 | Fig. 1b, SI S1–S2 |
| P-30 | EDX: quantification, detection limit for the "no detectable Pt diffusion" absence claim, and spatial origin of interlayer signal. | T-ANALYTICAL-EM 3, 4, 5 | SI S2 |
| P-31 | (ad hoc, TDTR) Are the inputs and sensitivities of the TDTR model stated (spot sizes, Pt κ and heat capacity, film heat capacity), with a sensitivity analysis showing which parameters are determined? Benchmark: Zhao et al. [C-009]. | ad hoc | §4.2–4.3, SI S3–S4 |
| P-32 | (ad hoc, TDTR) When a film κ is obtained from a thickness series of total resistance, are enough thicknesses (and replicate samples) used to test linearity and constancy of the interface terms? Benchmark: Peng and Wilson [C-001] used 4 a-Ge and 5 a-Si thicknesses plus a wedge. | ad hoc | Fig. 3a |
| P-33 | (ad hoc, TDTR) Is the lumped-layer criterion satisfied, with the penetration depth computed as sqrt(2κ/ωC)? Benchmark: Zhao et al. [C-009]. | ad hoc | §4.3 |
| P-34 | (ad hoc, TDTR) Since κapp of Si in TDTR is known to depend on spot size, modulation frequency and transducer/interface, are spot sizes and frequency dependence reported and these known dependences considered? Benchmark: Wilson and Cahill [C-008]. | ad hoc | §2.5, Fig. 4 |
| P-35 | Fit model: functional form justified, parameters matched to data (two-point line for a-SrTiO3). | T-MODEL-FITTING 1 | Fig. 3a |
| P-36 | Parameter correlations reported (Geff vs κapp). | T-MODEL-FITTING 2 | §4.3 |
| P-37 | Fixed parameters stated and varied (Pt 92 nm, ρa/ρc, 0.7 velocity factor). | T-MODEL-FITTING 6 | §4.3, §2.4 |
| P-38 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Figs. 2c–d, 4a–b error bars |
| P-39 | How many samples were made and measured; best vs typical? | T-REPRODUCIBILITY 1 | Six samples |
| P-40 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | None |
| P-41 | Is the spread between samples related to measured sample properties (thickness, interlayer, crystallinity)? | T-REPRODUCIBILITY 3 | κapp variation; 2 vs 4 nm a-films |
| P-42 | Does comparison with other laboratories' values account for spread and uncertainty? | T-REPRODUCIBILITY 6 | a-GeTe, a-Sb2Te3, Scott et al., Cheaito et al. |

Dropped card items: T-THIN-FILM-GROWTH 3 (no in situ monitoring claims), 5 (no strain claims), 8 (not ALD); T-ELECTRON-MICROSCOPY 2, 3, 6 (no dose-sensitive, atomic-contrast or SEM claims); T-ANALYTICAL-EM 1, 2, 6, 7, 8 (no EELS, maps or valence claims in the main text); T-MODEL-FITTING 3, 4, 5, 8 (residuals and weighting not discussed beyond the overlay in Fig. 2b; no model-selection claim; no resolution issue); T-REPRODUCIBILITY 4, 5, 7; all T-THERMAL-TRANSPORT items (see above). C-CONTROLS 2 (P-8) kept as a note only.

No user concerns (standard review).

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on all 35 references (DOIs found through Crossref bibliographic search; ref. 32 by arXiv id). All 35 records match as cited. One notice: ref. 23 has a publisher's note (doi:10.1063/5.0099730), a correction to the article record; nothing in the paper's use depends on what it corrects as far as could be seen.

| Ref | Short citation | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|---|
| 3 | Agne, Hanus, Snyder, EES 11, 609 (2018) | Theoretical basis (κdiff model); source of "37% lower" | Intro p. 3; §2.4 p. 8 | matches | none | high |
| 12 | Cahill, Watson, Pohl, PRB 46, 6131 (1992) | Theoretical basis (κmin) | Intro p. 4; §2.4 p. 7 | matches | none | high |
| 11 | Medvedeva et al., PRMaterials 6, 075605 (2022) | Source of numbers (0.75ρc, 25% density drop, 49%/28% coordination reduction) | Intro p. 3–4; §2.3; §2.4; Fig. 1a | matches | none | high |
| 25 | Huang et al., JAP 94, 7341 (2003) | Source of crystalline sound velocities for κmin, κdiff | §2.4 p. 8 | matches | none | high |
| 24 | Hanzig et al., J. Appl. Cryst. 48, 393 (2015) | Source of numbers (XRR densities) | §2.4 p. 8 | matches | none | high |
| 20 | Jeong, Datta, Lundstrom, JAP 111, 093708 (2012) | Sole support for bulk κ ~11.5 W m−1 K−1 and boundary-scattering explanation | §2.4 p. 6 | matches | none | high (a Si paper cited for a SrTiO3 value) |
| 23 | Peng and Wilson, APL Mater. 10, 041111 (2022) | One of two supports for negligible quasi-ballistic transport | §2.4 p. 7 | matches | publisher's note | high |
| 29 | Cheaito et al., PRB 91, 035432 (2015) | Source of literature data in Fig. 4c; support for "no correlation" | §2.5 p. 9; Fig. 4c | matches | none | high |
| 32 | Jeong, Tadano, Lee, arXiv:2611.30276 (2026) | Sole support for BTE statement on κapp | §2.5 p. 10 | matches | none | medium |
| 16 | Scott et al., APL Mater. 6, 058302 (2018) | Comparison (Gd=0 values) | §2.3 p. 6 | matches | none | medium |
| 21 | Ghosh et al., PRB 101, 214305 (2020) | Comparison (a-GeTe 0.20) | §2.4 p. 7 | matches | none | medium |
| 22 | Li et al., Sci. Rep. 7, 13747 (2017) | Comparison (a-Sb2Te3 0.23) | §2.4 p. 7 | matches | none | medium |
| 26 | Ci et al., PRL 137, 196302 (2026) | Precedent for κ below CWP, mechanism analogy | §2.4 p. 8–9 | matches | none | medium |
| 15 | Liu et al., RSI 84, 034902 (2013) | Basis of lumped-layer method | §2.2; §4.3 | matches | none | medium |
| 14 | Cahill, RSI 75, 5119 (2004) | Basis of multilayer model | §2.2; §4.3 | matches | none | medium |
| 17 | El Hajj et al., PRB 110, 115437 (2024) | Support for Gd=0 enhancement attribution | §2.3 | matches | none | medium |
| 18, 19 | Fabian and Allen, PRL 77, 3839 (1996); PRL 82, 1478 (1999) | Support for anharmonic decay analogy | §2.3 | matches | none | medium |
| 30 | Hua et al., PRB 100, 085203 (2019) | Support for spectral-source argument | §2.5 | matches | none | medium |
| 31 | Haas et al., Nano Lett. 23, 5975 (2023) | Support for localized-mode argument | §2.5 | matches | none | medium |
| 27, 28 | Thakur and Giri (2023); Kuo et al. (2019) | Analogy (anharmonicity in crystals) | §2.4 | matches | none | low |

Background, low priority, records checked and matching: refs. 1, 2, 4, 5, 6, 7, 8, 9, 10, 13, 33, 34, 35. None with a mismatched record or a notice.

### Incomplete or placeholder citations

None in the text. Supplementary Information S1–S5 and Table S2 are cited but not supplied (arXiv page: "Supporting Information available upon request").

### Relevant work not cited

- R. B. Wilson and D. G. Cahill, "Anisotropic failure of Fourier theory in time-domain thermoreflectance experiments", Nat. Commun. 5, 5075 (2014), doi:10.1038/ncomms6075 [C-008]. It reports that TDTR κapp of Si at room temperature depends on spot size and on the transducer/interface (Al/11 nm SiO2/Si and Ta/2 nm SiO2/Si). A reader of §2.5 would expect it, because the paper's κapp finding (interface-dependent κapp below the bulk value) is of the same kind, and the spot size the paper does not report is one of the controlling variables.
