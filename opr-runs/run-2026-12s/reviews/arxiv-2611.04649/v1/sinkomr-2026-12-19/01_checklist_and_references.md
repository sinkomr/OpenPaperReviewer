# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: ARPES (25 eV and 95 eV), resonant photoemission at the Mn L3 edge, time-resolved ARPES (1.55 eV pump, 6.2 eV probe), XPS (95 eV and 850 eV), and a chemical treatment (aqueous HCl immersion). Ad hoc items were written for ARPES/spectral-weight analysis, trARPES, XPS core-level analysis and the hydrogenation treatment. Resonant photoemission is a supporting technique and got no ad hoc items of its own.

No concerns were given at intake (standard review), so there are no items tagged `user`.

### Core-card items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind the main results available, with a stated place or reason? | C-AVAILABILITY 1 | whole paper (no statement found) |
| P-2 | Is the analysis described well enough to repeat (band-gap extraction, lifetime fits, normalisation, core-level fits)? | C-AVAILABILITY 2 | Figs. 1g, 3, 4, 5 |
| P-3 | Does each headline quantity carry an uncertainty and a stated way of getting it (E_g, τ, ΔI/I0 ratios, core-level shifts)? | C-UNCERTAINTY 1 | Figs. 3, 4, 5; p. 4 |
| P-4 | Are uncertainties carried into derived quantities (gap changes of ≈ 30 meV, ratios "half", "three times")? | C-UNCERTAINTY 2 | p. 4, Figs. 3, 4 |
| P-5 | Is calibration described (energy scale, E_F reference, XPS binding-energy calibration, fluence)? | C-UNCERTAINTY 3 | Methods, p. 2; Fig. 5 |
| P-6 | Is there a control in which the effect should be absent (HCl-free or untreated aged crystal, treatment that does not insert H, dehydrogenated crystal)? | C-CONTROLS 1 | all hydrogenation claims |
| P-7 | Were expectation-protecting steps (blinding, fixed analysis, order of measurement) used or reported? | C-CONTROLS 2 | whole paper |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement (Cl or O incorporation, etching, surface composition change, fluence, surface photovoltage, sample-to-sample variation)? | C-CONTROLS 3 | claims on binding sites, dopant, stoichiometry dependence |
| P-9 | Is every processing step between raw and plotted data described (background subtraction, normalisation, k-integration, Shirley background, smoothing)? | C-PROCESSING 1 | Figs. 1g, 4, 5 |
| P-10 | Is raw (un-normalised) data shown or available beside the processed spectra? | C-PROCESSING 2 | Figs. 1g, 4a, 4b, 5 |
| P-11 | Do the features the claims rest on survive changes in the processing (normalisation point, integration window, bracket width)? | C-PROCESSING 3 | Figs. 3, 4 |
| P-12 | Is each headline conclusion matched in strength by the evidence (tier-2 claims; "striking", "first", "selective dopant")? | C-EVIDENCE 1 | abstract, conclusions |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | claims on H binding and defect interaction |
| P-14 | Does every concluding statement trace to a result in the body at the same strength? | C-EVIDENCE 3 | abstract, conclusions |
| P-15 | Is any value beyond an established limit (gap, lifetimes, shifts) and is it discussed? | C-EVIDENCE 4 | Figs. 3, 5 |
| P-16 | Are the same samples, compositions and values given everywhere (46/93 h, Mn0.93Sb2.07Te4 and Mn0.77Sb2.25Te4, gap values, 100 meV, "1 ps")? | C-CONSISTENCY 1 | abstract, p. 2, p. 4, Figs. 3, 4 |
| P-17 | Can the quoted ratios and differences be recomputed from the values given? | C-CONSISTENCY 2 | p. 4 |
| P-18 | Does each figure show what the text and caption say (panel labels, legends, caption order)? | C-CONSISTENCY 3 | Figs. 3 and 5, p. 3 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 4 (trARPES maps and traces; static spectra in Fig. 4a, b vs. Fig. 1g) |
| P-20 | Number of independent samples per result, and the unit of replication? | C-STATISTICS 1 | all figures (one crystal per condition apparently) |
| P-21 | Effect sizes with uncertainties instead of visual impressions? | C-STATISTICS 2 | Figs. 1g, 4, 5 |
| P-22 | Were choices (representative spots, delay of maximal signal, windows) fixed or disclosed? | C-STATISTICS 3 | Figs. 3, 4c, d |
| P-23 | Is the scatter of the data consistent with the stated measurement (e.g. noise in Fig. 5a against the quoted shifts)? | C-STATISTICS 4 | Figs. 3, 4, 5 |

No core-card item was dropped. P-7 and P-15 will be answered briefly because they apply only weakly.

### Ad hoc items

Benchmarks are given as standard references; each goes through Phase 7 like any other citation and is marked unverified judgement if it could not be opened in this run.

| Id | Question | Source | Where |
|---|---|---|---|
| P-24 | ARPES/photoemission spectral weight: is a spectral-weight transfer claimed only after both spectra were normalised in a stated, physically motivated way (e.g. to incident flux or a core-level or high-energy region), and is the difference compared with the reproducibility of repeated cleaves and spots? | ad hoc, benchmark: S. Hüfner, Photoelectron Spectroscopy, Springer (3rd ed. 2003) — unverified judgement (book not opened in this run) | Figs. 1g, 4a, 4b |
| P-25 | trARPES: when ΔI/I0 is used to infer a change in the density of states, are pump fluence (linearity), excitation density and surface photovoltage controlled, and are lifetimes and amplitudes compared at equal fluence? | ad hoc, benchmark: J. A. Sobota, Y. He, Z.-X. Shen, Rev. Mod. Phys. 93, 025006 (2021), "Angle-resolved photoemission studies of quantum materials" — unverified judgement | Figs. 3, 4c, d; Methods p. 2 |
| P-26 | trARPES gap and peak positions: are quoted gaps extracted by a stated procedure with uncertainty, compared with the instrumental energy resolution (here 100 meV)? | ad hoc, benchmark: same as P-25 | p. 4, Fig. 3 |
| P-27 | XPS core-level assignment: are components fitted (line shape, width, constraints) and compared with reference spectra, with Cl, O and C checks and consistent normalisation across the spectra of different samples? | ad hoc, benchmark: G. Greczynski and L. Hultman, Prog. Mater. Sci. 107, 100591 (2020), "X-ray photoelectron spectroscopy: Towards reliable binding energy referencing" — unverified judgement | Fig. 5; p. 5–6 |
| P-28 | Hydrogen treatment: is hydrogen itself detected (e.g. ToF-SIMS, nuclear reaction analysis, NMR), its depth profile compared with the photoemission probing depth, and the effect shown reversible (annealed crystal returns to the as-grown spectrum)? | ad hoc, benchmark: ref. [26] (H. Deng et al., Nat. Commun. 13 (2022); used ToF-SIMS and XPS for the same treatment in Bi2Te3) | all hydrogenation claims |

## Part B: Reference triage

Record check: the paper's reference list has no DOIs or titles. For the references on the reading list, and for others that carry weight, I identified a DOI from first author, journal, year and subject, with the Crossref lookup (and `verify_citations.py`, which confirmed first author and year for each; titles are not given in the paper). I did not check the other references one by one.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Tamanna et al., Nat. Commun. 15 (2024) | basis of method (hydrogenation protocol, crystal growth); theoretical/experimental basis for H binding at Mn–Te sites, carrier-density change, FM→AFM switch | p. 1, 2, 4, 5 | matches (doi:10.1038/s41467-024-53319-w; first author, year agree) | none found in the Crossref record | high |
| [26] Deng et al., Nat. Commun. 13 (2022) | basis of method (hydrogenation protocol); basis for "H+ coordination close to the Te sites" | p. 2, 6 | matches (doi:10.1038/s41467-022-29957-3) | none found | high |
| [9] Xiong et al., Materials 16 (2023) | source of defect types (V_Mn, V_Sb, Mn_Sb), "negatively charged MnSb", formation energies; DOS character | p. 4–5 | matches (doi:10.3390/ma16155496) | none found | high (theoretical basis for the defect picture) |
| [35] Xi et al., J. Phys. Chem. Lett. 13 (2022) | comparison/benchmark for the band gap | p. 4 | matches by author, year, journal (doi:10.1021/acs.jpclett.2c02775); the title of this record is about antisite defects and magnetism in MnSb2Te4 with TC ≈ 40 K | none found | medium (only benchmark for the gap values) |
| [10] Liu et al., Phys. Rev. X 11 (2021) | source of number (antisite concentrations), FM/AFM link to Mn content | p. 1, 4 | matches (doi:10.1103/physrevx.11.021033; arXiv:2007.12217) | none found | medium |
| [36] Iwanowski et al., J. Alloys Compd. 491 (2010) | basis for Mn 2p peak assignment (Mn2+ in Mn–Te and reduced valence) | p. 5 | matches by author, year, journal (doi:10.1016/j.jallcom.2009.10.223; title: "X-ray photoelectron study of NiAs-type MnTe") | none found | medium |
| [8] Li et al., Sci. China Mater. 65 (2022) | same assignment of Mn 2p; FM tendency of Mn-rich samples | p. 1, 5 | not checked (no identifier in the reference list; not looked up) | not checked | medium |
| [32] Zhao et al., Nat. Commun. 7 (2016) | basis for the expected shift of the chemical potential on electron doping | p. 2 | matches (doi:10.1038/ncomms10957) | none found | medium |
| [11] Hu et al., ACS Nano 18 (2024) | source of antisite concentration numbers | p. 1 | not checked | not checked | low |
| [30], [31] Yan et al. PRB 100 (2019); Eremeev et al. JALCOM 709 (2017) | DOS character (Te 5p / Mn 3d, Sb 5p / Mn 3d) | p. 2, 4 | not checked | not checked | low |
| [19] Kiyoi et al., Commun. Mater. 7 (2026) | background: hydrogen amphoteric behaviour in semiconductors | p. 1, 4 | matches (doi:10.1038/s43246-025-00955-4) | none found | low |

Background references, low priority: [1]–[7], [12]–[17], [20]–[25], [27]–[29], [33], [34]. Not looked up one by one (no identifiers in the list). None is known to have a mismatching record.

Incomplete or placeholder citations in the text: none found. In-text slips unrelated to citations: "Coming back to Fig. 1c" (p. 3, meant 1g?), "absorption edge in b" (p. 3, unresolved figure reference), "transients shown in Fig. 4" (p. 4, meant Fig. 3).

Relevant work the paper does not cite: none that I can name from a source I opened. A direct probe of hydrogen in the same compound (the paper cites [18] for XPS and DFT, and [26] for ToF-SIMS in Bi2Te3) is the work a reader would expect to see compared; no specific MST study with such a measurement was found in the limited search done.

Reading list for Phase 4 (fixed at the end of Phase 2): [18], [26], [9], [35], [10], [36], [32].
