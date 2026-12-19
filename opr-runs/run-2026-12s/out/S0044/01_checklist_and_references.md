# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) solid-state synthesis and controlled slow cooling through Tc; (2) EBSD grain mapping and grain-size statistics; (3) piezoresponse force microscopy with manual vortex counting; (4) analysis of the cooling-rate dependence of a defect density against a power law; (5) an analytic/numerical model (ensemble-averaged freeze-out); (6) XRD phase check. Ad hoc items were written for (3), (4), (5) and (2). Synthesis, XRD and cooling hardware are covered by the core cards.

Core-card items (all seven cards apply; C-PROCESSING applies because vortex counts and grain-size distributions are derived from images):

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, with an identifier or a stated reason? | C-AVAILABILITY 1 | Figs. 2b, 3e; EBSD; PFM |
| P-2 | Is the analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Eq. (5) solver; vortex counting; grain statistics |
| P-3 | Does every headline quantity carry an uncertainty, and is its derivation stated? | C-UNCERTAINTY 1 | ⟨L⟩, σL; n(R); µeff; α |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | µeff, n, k (Suppl. S6), ΔTc |
| P-5 | Is calibration (temperature, PFM, EBSD) described? | C-UNCERTAINTY 3 | cooling rate, sample temperature; PFM; EBSD |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | polycrystals vs single crystals; no-confinement control |
| P-7 | Were randomization, blinding or a pre-fixed analysis used? | C-CONTROLS 2 | manual vortex counting; grain choice |
| P-8 | Is each ordinary alternative tested by measurement and not only argued? | C-CONTROLS 3 | interpretation of µeff |
| P-9 | Is every processing step (EBSD clean-up, grain filter, vortex identification, fit) described? | C-PROCESSING 1 | Methods B; Fig. 2b; Fig. 3e |
| P-10 | Is unprocessed data shown or available? | C-PROCESSING 2 | PFM images; EBSD |
| P-11 | Do the features survive reasonable changes in processing? | C-PROCESSING 3 | grain-size cut, boundary angle, vortex criteria |
| P-12 | Is the evidence strong enough for each tier-3 claim? | C-EVIDENCE 1 | H5 (control parameter; general strategy) |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H2-H4 |
| P-14 | Is each conclusion matched in scope to a specific result? | C-EVIDENCE 3 | abstract, p. 5 conclusions |
| P-15 | Does any value lie beyond established limits, unexplained? | C-EVIDENCE 4 | n at 10 K/min vs single crystal; ΔTc |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract, text, captions, Suppl. |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | 400% increase; µbulk; ΔTc; k; σL |
| P-18 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 1c, 2b, 3e, S5, S6 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3a-d; Fig. S5 insets |
| P-20 | Sample size and unit of replication per result? | C-STATISTICS 1 | 20 grains per sample; one sample per rate |
| P-21 | Effect sizes with uncertainties, not thresholds? | C-STATISTICS 2 | µeff vs µbulk |
| P-22 | Analysis choices (exclusions, representative images, comparisons) disclosed? | C-STATISTICS 3 | 10 K/min point; ~20 grains; EBSD exclusions |
| P-23 | Does the scatter fit the stated measurement? | C-STATISTICS 4 | Fig. 3e error bars; single-crystal scatter |

Core items dropped: none.

Ad hoc items:

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Is vortex identification defined for randomly oriented grains (tilted c-axis, stripe-only regions, surface sections of vortex lines), and counted blind to cooling rate? Benchmark: the single-crystal work counts vortex cores on c-oriented platelets (C-001, C-002). | ad hoc | Methods, Fig. 3a-e |
| P-25 | Is a KZ exponent given with a fit over at least two decades, a stated uncertainty and an explicit separation of the KZ, saturated and anti-KZ regimes? Benchmark: C-002 (KZ range and turn-around fitted separately; batch-to-batch spread up to a factor of four reported) and C-001. | ad hoc | Fig. 3e, µeff = 0.25, 10 K/min point |
| P-26 | Are rate-dependent extrinsic effects (time at temperature, stoichiometry, strain-driven vortex annihilation, thermal lag) excluded by measurement? Benchmark: C-001 (annealing/chemical-defect test), C-003 (strain-driven vortex/anti-vortex unfolding and annihilation in ErMnO3 polycrystals). | ad hoc | S4, S5, S6 |
| P-27 | Do the model's physical length and time scales agree with the single-crystal calibration of the same transition (ξ0, freeze-out length at a stated rate)? Benchmark: C-001 (ξ0 ≈ 0.06 Å, crossover length ≈ 2.2 µm at ≈ 1 K/min), C-002. | ad hoc | Eq. (5), Suppl. S1C, S2; Fig. 1c |
| P-28 | Is the grain size defined (equivalent diameter, section or 3D), with enough grains, and is the grain-size distribution that of the same samples imaged by PFM? No benchmark could be opened: unverified judgement. | ad hoc | Fig. 2, Methods B |

## Part B: Reference triage

Record checks were done by identifier lookup with `verify_citations.py` (Crossref) for the references with an identifier I could supply; these show only that the record exists as cited.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Griffin et al., PRX 2, 041022 (2012) | Theoretical basis (freeze-out by information-propagation length, Eq. 5; τ = ξ^z); source of µbulk and single-crystal data | pp. 1-3 and Suppl. S1A | matches | none found | high |
| [31] Meier et al., PRX 7, 041014 (2017) | Source of single-crystal data, µbulk, and anti-KZ behaviour | pp. 3-5, Fig. 3e | matches (the Fig. 3e legend says 2018) | none found | high |
| [25] Schultheiß et al., Adv. Mater. 34, 2203449 (2022) | Sole support (with [26, 27]) for grains acting as decoupled Dirichlet subsystems; same material; strain and stripe domains | pp. 3-4, S5 | matches | none found | high |
| [30] Chae et al., PRL 108, 167603 (2012) | Single-crystal data in Fig. 3e; transition and vortex network | pp. 3, 5 | matches | none found | medium |
| [36] Ginzburg and Pitaevskii, Sov. Phys. JETP 7, 858 (1958) | Theoretical basis of the sharp-truncation argument (Suppl. S3) | Suppl. S2, S3 | not checked (no identifier; 1958 translation) | not checked | medium |
| [9] Liu, Polkovnikov, Sandvik, PRB 89, 054307 (2014) | Finite-size KZ scaling; "abrupt changes in critical scaling have been seen in Monte Carlo simulations under some - but not all - update dynamics" | pp. 1, 3, Suppl. S1B | matches | none found | medium |
| [24] Luscombe et al., PRE 53, 5852 (1996) | Justifies τ̃ = ξ̃^z for finite size | p. 2, Suppl. S1B | matches | none found | medium |
| [33, 34] Binder (1987); Fisher and Barber, PRL 28, 1516 (1972) | Justify ξL ≈ min(ξ, L) as "standard trends" | p. 5 | [34] matches; [33] not checked (my lookup DOI was wrong, so the "mismatch" the script printed concerns my input, not the paper's reference) | none found | medium |
| [26, 27] Hunnestad et al. (2023); Wolk et al., Matter 7, 3097 (2024) | Grain-boundary behaviour of the order parameter | pp. 3-4 | not checked (no identifier supplied) | not checked | medium |
| [22] Bergmann et al. (1998) | Justifies log-normal f(L); a polycrystalline silicon study | p. 2 | not checked | not checked | low |
| [41, 43] Pang et al. (2023); Belrhiti-Nejjar et al., Adv. Sci. 12, e06931 (2025); [42] Satoh et al. (1995) | κc and Cp for the thermalization estimate | Suppl. S6 | [43] matches; [41], [42] not checked | none found | low |
| [38, 39] Tomczyk et al. (2012); Xue et al., PRB 96, 104109 (2017) | Strain in YMnO3 ceramics; incommensurate phases | Suppl. S5 | not checked | not checked | low |

Background, low priority: [1] Kibble (matches), [2] Zurek (matches), [3-8] experiments on KZ in liquid crystals, helium, superconductors and ion crystals (not checked), [10] Chandran et al. (matches), [11-21] finite-size/finite-time scaling literature and Monte Carlo studies (not checked), [28] Choi et al. (matches), [29] Artyukhin et al. (matches), [32] Sandvik et al. (not checked), [35] SciPy (record matches; the record carries a correction notice, doi:10.1038/s41592-020-0772-5, which is not relevant to any claim here), [37] Kardar (book), [40] Nalbach et al. (not checked). No reference in this list is a mismatch or not found.

**Reading list for Phase 4:** [23], [31], [25].

Incomplete or placeholder citations: none. Two small citation-form points: the Fig. 3e legend reads "Meier et al., 2018" while Ref. [31] is a 2017 paper; Suppl. S5 cites "Fig. 3d" for the exponent that is in Fig. 3e.

Relevant work not cited that I can name: none that I can name with a specific source.
