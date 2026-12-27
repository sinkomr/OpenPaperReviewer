# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: MOCVD growth; HR-XRD (symmetric scans, rocking curve, φ-scan, RSM in SI); AFM and TEM (cited, SI); frequency-domain thermoreflectance (FDTR) with an Au/Cr transducer; Bayesian parameter estimation (BPE) for uncertainty; first-principles-based phonon Boltzmann transport (RTA, Matthiessen boundary scattering); power-law fit of k(T). Ad hoc items were written for the two that carry the headline claims: FDTR with BPE (P-22 to P-26) and the phonon-BTE size-dependence calculation (P-27 to P-29). None for the structural techniques, which support the sample description and not a headline claim.

Concerns from the user: none (standard review; the request says no concerns).

Core cards (all seven apply); items dropped: C-CONTROLS item 2 (randomisation and blinding does not apply to a deterministic thermal measurement on a fixed set of samples) and C-EVIDENCE item 1 (no tier-3 claim in the registry).

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data for the main results available, and where? | C-AVAILABILITY 1 | Data Availability, p. 5 |
| P-2 | Is the analysis (FDTR fit, BPE, BTE calculation) described precisely enough to repeat? | C-AVAILABILITY 2 | pp. 2–4, SI |
| P-3 | Does each reported quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | abstract, Figs. 3–4, text values |
| P-4 | Are uncertainties of fixed inputs (C, r_spot, k_sapphire, L_Au-Cr, thickness) carried into k? | C-UNCERTAINTY 2 | pp. 2–3 |
| P-5 | Is calibration described (laser spot, transducer, reference sample)? | C-UNCERTAINTY 3 | p. 2 |
| P-6 | Is there a control measurement showing the method returns known values (reference sample)? | C-CONTROLS 1 | p. 2–3 |
| P-7 | Is each ordinary alternative to the headline interpretations tested, not only argued? | C-CONTROLS 3 | pp. 3–5 |
| P-8 | Is every step from phase data to the plotted k described (fit, priors, G23 separation)? | C-PROCESSING 1 | pp. 2–3, SI |
| P-9 | Is unprocessed data (phase lag vs frequency) shown for key results? | C-PROCESSING 2 | Fig. 2c; SI Figs. S10 |
| P-10 | Do the features survive reasonable changes to processing (priors, G23 treatment, fixed parameters)? | C-PROCESSING 3 | p. 3 |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-12 | Does each abstract and conclusion statement match a specific result, at the same strength? | C-EVIDENCE 3 | abstract, p. 5 |
| P-13 | Is any value beyond an established limit or far from others' best values, and is it discussed? | C-EVIDENCE 4 | Figs. 3–4; k vs bulk predictions |
| P-14 | Are samples and values the same everywhere (abstract, text, figures, SI)? | C-CONSISTENCY 1 | whole paper |
| P-15 | Can quoted numbers (C, n, 12%, "four of six") be recomputed from the inputs? | C-CONSISTENCY 2 | pp. 2–4 |
| P-16 | Do figures show what the text says (axes, units, legends)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-17 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1, 2c, 4 |
| P-18 | Is the number of independent samples and repeats per point stated? | C-STATISTICS 1 | pp. 2–5 |
| P-19 | Are conclusions based on effect sizes with intervals, not thresholds? | C-STATISTICS 2 | thickness and T trends |
| P-20 | Are analysis choices (exclusions, which data shown, fit ranges) disclosed? | C-STATISTICS 3 | pp. 2–4 |
| P-21 | Is scatter consistent with the stated uncertainties? | C-STATISTICS 4 | Figs. 3–4 |
| P-22 | Is every parameter to which the phase is sensitive either measured with uncertainty and carried through, or fitted? Benchmark: B-1 (Schmidt 2009), B-2 (Yang 2016, the paper's ref 36). | ad hoc | Fig. 2b, p. 3 |
| P-23 | Is the fitted pair (k, interface conductances) separable in the frequency range used, given the sensitivity curves? B-1. | ad hoc | Fig. 2b |
| P-24 | In the 293–400 K series, are the temperature dependences of C, k_sapphire, k_Au-Cr and r_spot handled? B-1. | ad hoc | pp. 4–5 |
| P-25 | Is the film thickness measured, with uncertainty, and is the series interface resistance separated by a stated, well-conditioned procedure? B-1, B-3 (Cahill 2014, the paper's ref 20). | ad hoc | pp. 2–3, SI Sec. IV |
| P-26 | Are repeat measurements (spots, days) reported, so that scatter between repeats can be judged? B-2. | ad hoc | pp. 2–3 |
| P-27 | Is the boundary-scattering model (specularity, cross-plane projection, one or two surfaces) stated, and applied as in the benchmark? B-4 (McGaughey 2011, the paper's ref 37). | ad hoc | p. 4, SI Sec. S8 |
| P-28 | Is the chosen first-principles bulk k placed among the published ones and is RTA vs iterative solution addressed? B-4 and the paper's refs 22–25. | ad hoc | p. 2, p. 4 |
| P-29 | Does the calculation also give the temperature dependence that is attributed to boundary vs phonon-phonon scattering? B-4. | ad hoc | pp. 4–5 |

Benchmark sources for the ad hoc items (to be verified in Phase 7):

- B-1: A. J. Schmidt, R. Cheaito, M. Chiesa, "A frequency-domain thermoreflectance method for the characterization of thermal properties", Rev. Sci. Instrum. 80, 094901 (2009), doi:10.1063/1.3212673 (abstract opened in this run: C-010).
- B-2: J. Yang, E. Ziade, A. J. Schmidt, "Uncertainty analysis of thermoreflectance measurements", Rev. Sci. Instrum. 87, 014901 (2016), doi:10.1063/1.4939671 (the paper's ref 36; record found, not opened: unverified judgement for the items that use it).
- B-3: D. G. Cahill et al., "Nanoscale thermal transport. II. 2003–2012", Appl. Phys. Rev. 1, 011305 (2014), doi:10.1063/1.4832615 (the paper's ref 20; record found, not opened: unverified judgement).
- B-4: A. J. H. McGaughey, E. S. Landry, D. P. Sellan, C. H. Amon, "Size-dependent model for thin film and nanowire thermal conductivity", Appl. Phys. Lett. 99, 131904 (2011), doi:10.1063/1.3644163 (abstract opened in this run: C-011).

## Part B: Reference triage

Record checks were done by one bibliographic lookup per reference in Crossref (title, first author, year, venue); notices (corrections, retractions) are shown on Crossref records when they exist and none were seen. Reference numbers are the paper's.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Yang et al., Appl. Phys. Express 17, 011001 (2024) | theoretical basis (force constants for the calculation); comparison of bulk k; support for the low-k-from-anharmonicity statement | p. 2, p. 3, p. 4 | matches (doi:10.35848/1882-0786/ad0ba8; Crossref year 2023, online) | none seen | high |
| [26] Xiao et al., Small 20, 2309961 (2024) | comparison (only prior κ measurement) | p. 2, p. 3, p. 4, Fig. 3 | matches (doi:10.1002/smll.202309961; Crossref year 2023, online) | none seen | high |
| [33] Ribeiro da Silva et al., JVST A 43, 042805 (2025) | source of a number (c_p of κ, 506 J/kg·K) | p. 2 | matches (doi:10.1116/6.0004496) | none seen | high |
| [35] Drew et al., Rev. Sci. Instrum. 97, 034903 (2026) | basis of the uncertainty method (BPE) | p. 3 | matches (doi:10.1063/5.0316853) | none seen | high |
| [27] Jiang et al., J. Appl. Phys. 131, 055305 (2022) | basis for the structure of the interface/transition layer; effective-layer assumption | p. 2, p. 3 | matches (doi:10.1063/5.0073517) | none seen | high |
| [18] Park et al., Appl. Phys. Lett. 126, 232201 (2025) | comparison (γ) and method details (FDTR procedure) | p. 1, p. 2, p. 3, Fig. 3–4 | matches (doi:10.1063/5.0270256) | none seen | medium |
| [37] McGaughey et al., Appl. Phys. Lett. 99, 131904 (2011) | basis of the boundary-scattering treatment | p. 4 | matches (doi:10.1063/1.3644163) | none seen | medium |
| [36] Yang, Ziade, Schmidt, Rev. Sci. Instrum. 87, 014901 (2016) | method comparison | p. 3 | matches (doi:10.1063/1.4939671) | none seen | medium |
| [24] Sun et al., Appl. Phys. Lett. 123, 192202 (2023); [38] Wang et al., J. Appl. Phys. 135, 065104 (2024) | theoretical support for short MFPs, lower group velocities, localisation | p. 4 | [24] Crossref returned an SSRN preprint of the same title (ssrn 4481669); the journal record was not found by one lookup; [38] matches (doi:10.1063/5.0185854) | none seen | medium |
| [25] Sun and Yang, JVST A 42 (2024) | comparison (γ calculation, ~0.12 W/m·K) | p. 3, p. 5 | matches (doi:10.1116/6.0003844) | none seen | medium |
| [16] Szwejkowski; [17] Song; [21] Karim | comparison data in Fig. 3, text | p. 1, Fig. 3 | [16], [21] match; [17]: the reference text has no journal name or year ("13, 38477–38490."), and a lookup of the title did not return it | none seen | medium |
| [39] Girolami et al., Materials 17, 519 (2024); [40] Xu et al., Fundamental Research 1, 691 (2021); [41] Song et al., ACS Appl. Mater. Interfaces 13, 40817 (2021) | support for integration with diamond or SiC | p. 4 | all match (doi:10.3390/ma17020519; 10.1016/j.fmre.2021.11.003; 10.1021/acsami.1c09736) | none seen | medium |
| [31] Cora et al., [34] Playford et al. | source of a number (density 6.1 g/cm3) | p. 2 | match (doi:10.1039/c7ce00123a; 10.1002/chem.201203359) | none seen | medium |
| [2], [9], [28], [29], [30] | growth and transition-layer background | p. 2 | [2], [9], [28], [30] match; [29] not found by one lookup | none seen | low |
| [32] Gundrum 2005; [19] Chen 1998; [20] Cahill 2014 | method and theory background | p. 2, p. 1 | match | none seen | low |

Background, low priority (one line): [1], [3]–[8], [10]–[15], [23], [42]. Records match for [3]–[6], [8], [10]–[15], [23], [42]. Not found by one Crossref lookup: [1] (Roy, 1952, J. Am. Chem. Soc.; an old record), [7] (Lu et al., Adv. Mater. 37, 2406902; the lookup returned a different paper). No notices seen.

Phase 7 note: the abstracts of [36] (C-014), [24] (C-017, SSRN record), [16] (C-019), [17] (C-018; found as doi:10.1021/acsami.1c08506, ACS Appl. Mater. Interfaces 13, 38477 (2021)), [21] (C-020), [20] (C-015), [40] (C-012), [41] (C-013) and [42] (C-016) were opened in Phase 7; see `07_verification.md` and `citations.json`. The remaining references of this table were matched at record level only and no finding relies on them.

Incomplete or placeholder citations: [17] lacks journal name and year in the list. The unit "J/cm3·K" with a value of 3090 on p. 2 is a likely typographical error, not a citation problem. References to Supplementary Information figures and tables (S1–S14, S1–S7, Secs. S4 and S8) have no corresponding file.

Work the paper does not cite that a reader would expect: none that I can name with a source I opened. A search for further measurements of κ-Ga2O3 thermal conductivity returned none beyond [26] (limited search).

Reading list for Phase 4: [22], [26], [27], [33], [35] (all high), and, because claims lean on them, [38] (support for the group-velocity and temperature-dependence statements), [25] (γ calculation outlier), [18] (comparison data and the earlier use of the same method), [40] and [41] (SiC integration), [39] (diamond integration). Access reached for each is stated in its file.
