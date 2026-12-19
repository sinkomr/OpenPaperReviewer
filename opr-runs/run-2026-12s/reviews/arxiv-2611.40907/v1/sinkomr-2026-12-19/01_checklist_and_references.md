# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) Usadel-equation modelling of a Nb/Al proximity bilayer (Sec. 3); (2) multilayer Josephson-junction fabrication (Sec. 2); (3) circuit-QED spectroscopy (punchout, two-tone) and time-domain T1/T2* measurement of a transmon (Sec. 4); (4) temperature dependence of T1 and T2* and fits to published models (Fig. 4); (5) resonator spectroscopy versus temperature with circle fits, and a Bose-Einstein fit (Sec. 5); (6) QuTiP steady-state thermal master-equation simulation (Sec. 5); (7) a reference Al device (Sec. 6). Ad hoc items below cover techniques 1, 3, 4 and 6, the ones the headline claims depend on. The circle fit (5) and the fabrication (2) are routine and got no ad hoc items; the core cards cover them.

No user concerns (standard review).

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Is the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper (p. 18; no statement) |
| P-2 | Is the analysis code available or the analysis described precisely enough to repeat (fits, simulation)? | C-AVAILABILITY 2 | Figs. 4, 6; Sec. S3 |
| P-3 | Does each reported quantity carry an uncertainty, and is its derivation stated? | C-UNCERTAINTY 1 | T1, T2*, f_fit, 85% gap, punchout shift |
| P-4 | Are uncertainties carried into derived quantities (g, χ, photon number, gap)? | C-UNCERTAINTY 2 | Sec. 3, 5; Table 3 |
| P-5 | Is the calibration of each instrument and power scale described (photon number, temperature)? | C-UNCERTAINTY 3 | Sec. 4, 5; S1, S2 |
| P-6 | Is there a control in which the claimed effect should be absent, shown to be absent? | C-CONTROLS 1 | dressed vs decoupled; Al reference; no-qubit control |
| P-7 | Were steps taken against expectation (blinded or pre-fixed analysis)? | C-CONTROLS 2 | fits and "identifiable" judgements |
| P-8 | For each headline interpretation, is each ordinary alternative tested by measurement? | C-CONTROLS 3 | Secs. 5, 6 |
| P-9 | Is each processing step between raw data and plot described (circle fit, normalisation, fitting range)? | C-PROCESSING 1 | Figs. 3-6 |
| P-10 | Is unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Figs. 5, 6 |
| P-11 | Do features survive reasonable changes in processing (fit range, f_fit, fit function)? | C-PROCESSING 3 | Eq. (7), Fig. 6 |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | no tier-3 claim registered; applied to the tier-2 headline claims |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | claims on 2 K persistence and on the mechanism |
| P-14 | Does each conclusion in the abstract, title and conclusions match a specific result, with the same scope? | C-EVIDENCE 3 | title, abstract, Sec. 7 |
| P-15 | Does any value lie beyond an established limit or far beyond others' best values? | C-EVIDENCE 4 | operating temperature; T1 of 1.5-2.5 µs |
| P-16 | Are the same samples and values named consistently everywhere? | C-CONSISTENCY 1 | Tables 2, 3; Figs. 3, 4; text |
| P-17 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY 2 | χ, g, photon number, 85%/92% gap, S3 T_phi |
| P-18 | Does each figure show what the text says, with readable axes? | C-CONSISTENCY 3 | Figs. 5, 6, 7 |
| P-19 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 3 and 4; Fig. 6b and 6c |
| P-20 | Is the number of independent samples/devices/cooldowns stated per result? | C-STATISTICS 1 | one device, five runs |
| P-21 | Are effect sizes with uncertainties used, not thresholds only? | C-STATISTICS 2 | R² values; "identifiable" |
| P-22 | Are analysis choices (data shown, exclusions, fit range, comparisons) disclosed? | C-STATISTICS 3 | Fig. 6 range; Fig. 5 selection of temperatures |
| P-23 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Figs. 4, 6 |

Dropped core items: none. All seven cards apply; P-12 has no tier-3 claim to act on, and is applied to the headline tier-2 claims instead.

### Ad hoc items

| Id | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | Is the Usadel gap prediction tested against a measurement on the same stack (Tc, tunnelling spectroscopy) or against a sensitivity scan over the unreported interface parameter R_B, conductivities and coherence lengths? | ad hoc (proximity modelling) | Sec. 3, Table 1, Fig. 2 | Brammertz et al., J. Appl. Phys. 90, 355 (2001) [28 in the paper]; unverified judgement unless opened |
| P-25 | Is the "dispersive shift" the state-dependent shift of a transmon (g² E_C/(Δ(Δ−E_C))) or the state-averaged resonator pull (g²/(Δ−E_C)), and is the thermal behaviour compared with the right one? | ad hoc (circuit QED) | Sec. 4, 5; Eqs. (8)-(9) | Blais et al., Rev. Mod. Phys. 93, 025005 (2021), App. B |
| P-26 | Is the readout photon number calibrated and compared with the critical photon number and with the thermal photon number? | ad hoc (circuit QED) | Sec. 5, S3 | Boissonneault et al., Phys. Rev. A 79, 013819 (2009) |
| P-27 | Does the T1(T) model include both the thermal-bath factor and a quasiparticle term, with fit parameters (including the gap) reported and consistent with the independent gap estimate? | ad hoc (T1 vs temperature) | Fig. 4a | Anferov et al., PRX Quantum 5, 030347 (2024), App. H |
| P-28 | Does the master-equation simulation reproduce amplitudes (not only the functional form) and do ablations isolate the mechanism claimed? | ad hoc (open-system simulation) | Sec. 5, Fig. 6c, S3 | Boissonneault et al. (2009); Blais et al. (2021) |

Ad hoc items rest on benchmarks. Those for P-25 to P-28 were opened in this run (Phase 4). The benchmark for P-24, Ref. [28], was opened in Phase 4 in its arXiv version (see `04_references/ref_28.md`).

## Part B: Reference triage

Record check: `verify_citations.py` was run on every reference with a DOI or arXiv identifier (56 of 62; output in the work folder). All matched except [13]. [9] failed once (rate limit) and matched on a repeat. References with no identifier in the paper, not checked: [11], [25], [30], [48], [60].

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [5] Anferov, PRX Quantum 5, 030347 (2024) | basis of method (T1 and T2* models); comparison and prior art (11-24 GHz, >200 mK, 0.87 K) | pp. 3, 11, 12, S4 | matches | none found | high |
| [46] Boissonneault, PRA 79, 013819 (2009) | theoretical basis of the mechanism (Eq. 8) | p. 15 | matches | none found | high |
| [38] Connolly, PRL 132, 217001 (2024) | basis of the quasiparticle T1 fit | p. 11 | matches | none found | high |
| [28] Brammertz, JAP 90, 355 (2001) | source of numbers (Table 1: Al ξ0, ξ; Nb ξ0) and of the model | pp. 6, 7 | matches | none found | high |
| [32] Kushnir, JAP 106, 113917 (2009) | source of a number (Nb ξ = 6.7 nm) | p. 7 | matches | none found | high |
| [25] Zhao, SuST 31, 015007 (2018) | basis of the numerical Usadel framework; source of Al σ | pp. 6, 7 | not checked (no identifier) | not checked | high |
| [31] Zhao, SuST 36, 105010 (2023) | source of numbers (Nb Tc, σ) | p. 7 | matches | none found | medium |
| [22] Anferov, PR Applied 21, 024047 (2024) | basis of the fabrication method; prior art (62 µs, 160 mK) | pp. 3, 4 | matches | none found | medium |
| [23] Anferov, PRX Quantum 6, 020336 (2025) | prior art (72 GHz at 0.87 K) | p. 3 | matches | none found | medium |
| [39] Sears, PRB 86, 180504 (2012) | basis of the T2* Bose-Einstein fit | p. 11 | matches | none found | medium |
| [40] Clerk and Utami, PRA 75, 042302 (2007) | basis of the readout-dephasing model | p. 11 | matches | none found | medium |
| [45] Crowley, PRX 13, 041005 (2023) | basis of the resonator frequency-shift model | p. 13 | matches | none found | medium |
| [44] Probst, RSI 86, 024706 (2015) | basis of the circle-fit method | pp. 13, 16 | matches | none found | medium |
| [51] Blais, RMP 93, 025005 (2021) | basis of the multilevel Hamiltonian in the simulation | p. 16 | matches | none found | medium |
| [35]-[37] Catelani et al. | basis of the T1 model (via [5]) | p. 11 | matches | none found | medium |
| [12], [13] Wheatley; Wikus and Niinikoski | basis of the T² cooling-power scaling (motivation) | p. 2 | [12] matches; [13] mismatch (authors, volume, pages, year) | none found | low |
| [62], [61] Yan; Burnett | basis of T_phi extraction and fit (supplementary) | S4 | matches; [61] carries a correction notice (doi:10.1038/s41534-019-0178-3) | [61]: correction | low |

[13] as cited: "Waele, A.T.A.M.: ... Journal of Low Temperature Physics 164, 179-204 (2011)". The DOI the paper gives resolves to Wikus and Niinikoski, J. Low Temp. Phys. 158, 901-921 (2010), with the same title. The title and DOI agree; the author, volume, page and year fields differ.

[61] carries a correction (doi:10.1038/s41534-019-0178-3). The paper cites [61] only for the relation 1/T2* = 1/(2T1) + 1/Tφ, which is standard; the notice's content was not opened and is not relied on.

Background references, low priority, record matches and no notices: [1]-[4], [6]-[10], [14]-[21], [24], [26], [27], [29], [33], [34], [41]-[43], [47], [49], [50], [52]-[59]. Not checked (no identifier): [11], [30], [48], [60]. [50]'s title was not in the reference text, compare by hand: the record is Cattaneo et al., NJP 21, 113045 (2019), which matches the authors and year.

Incomplete or placeholder citations in the text: none found. Reference [11] has no DOI. [25] has no DOI. Both have complete author, title, venue and year.

Relevant work the paper does not cite, where I can name a source and why a reader would expect it: none that I opened in this run and can name with confidence. The paper's own Ref. [22]/[5] cover the Nb trilayer prior art; the standard result for the transmon state-dependent dispersive shift is in Koch et al. (the paper's [1]) and Blais et al. (the paper's [51]), which are cited but not applied to the dispersive-shift discussion (see P-25).

## Reading list for Phase 4 (fixed at end of Phase 2)

See `02_claims_registry.md`.
