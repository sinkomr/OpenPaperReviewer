# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (i) impedance spectroscopy and node-resolved impedance maps of RLC "topolectrical" circuits (LCR meter, one node probed at a time); (ii) circuit-Laplacian, LTspice and tight-binding modelling; (iii) biorthogonal nested Wilson loops for a non-Hermitian quadrupole index (theory only, in SM); (iv) component-disorder simulations. Ad hoc items were written for (i) and for the experimental demonstration of loss-induced topology; none for (ii)-(iv), which the paper uses as theory/simulation supporting the experiment (their evidence is in the SM, which was not supplied).

No user concerns (standard review, run not interactive). No core-card item was dropped; items that fit this paper only loosely (P-7, P-12) are answered as such in Phase 5.

### Core cards

| # | Question (short) | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 6; Code Ocean DOI |
| P-2 | Is the analysis code available or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | pp. 3-5; SM S5 |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | R = 6.61 mohm; ratios 2.677, 7.671, 1.452, 3.870; frequencies; gamma_bar |
| P-4 | Are uncertainties carried into derived quantities (gamma_bar, ratios, P)? | C-UNCERTAINTY 2 | pp. 2, 4-6 |
| P-5 | Is the LCR-meter calibration, fixture and measurement floor described? | C-UNCERTAINTY 3 | p. 3 (open/short calibration only) |
| P-6 | Is there a comparison in which the effect should be absent, and is it shown absent? | C-CONTROLS 1 | Fig. 4b; Hermitian circuit; no sub-threshold lossy sample |
| P-7 | Were randomization, blinding or pre-fixed analysis used, or stated as not used? | C-CONTROLS 2 | Corner ratio and windows definitions, p. 5 |
| P-8 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | pp. 4-6 |
| P-9 | Is each step from raw data to plotted/quoted result described? | C-PROCESSING 1 | Eq. (4), maps, ratios, normalisation of P (p. 4) |
| P-10 | Is the unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Code Ocean; Fig. 3e; SM Fig. S5 |
| P-11 | Do the features the claims rest on survive reasonable changes in processing choices (colour scales, threshold 1.1, windows)? | C-PROCESSING 3 | pp. 4-6; Fig. 1b |
| P-12 | For tier-3 claims is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim; applied to headline claims (tier 2) |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Impedance only; bulk topology not measured |
| P-14 | Does each concluding statement trace to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion p. 6 |
| P-15 | Is any value beyond an established limit (e.g. |Z_i| above R at a grounded node)? | C-EVIDENCE 4 | Figs. 3, 4 maps; R values |
| P-16 | Are the same samples/values given consistently throughout (R, f_c, gamma_bar, lambda)? | C-CONSISTENCY 1 | pp. 3-6 |
| P-17 | Can the quoted ratios and statistics be recomputed (gamma_bar from R; ratios from maps)? | C-CONSISTENCY 2 | pp. 2, 4-6 |
| P-18 | Do the figures show what the text says (axes, scales, labels)? | C-CONSISTENCY 3 | Figs. 2-4 (independent colour scales) |
| P-19 | Are separate panels/measurements independent data (e.g. Fig. 3c vs 4d same sample)? | C-CONSISTENCY 4 | Fig. 3c, Fig. 4d |
| P-20 | Number of independent samples/boards, replication, basis of sample size | C-STATISTICS 1 | one board per configuration |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only thresholds (1.1 criterion)? | C-STATISTICS 2 | pp. 5-6 |
| P-22 | Are analysis choices (which maps shown, window definitions, threshold) disclosed/fixed in advance? | C-STATISTICS 3 | pp. 3-5; SM S5 |
| P-23 | Is scatter in the data and agreement with theory what the measurement allows (calculated curves marked)? | C-STATISTICS 4 | Figs. 2c, 3d, 3e, 4 |

### Ad hoc items

| # | Question | Source | Benchmark | Where |
|---|---|---|---|---|
| P-24 | Does the experiment include a lossy configuration that the theory predicts to be trivial (loss below gamma_bar_c, or another loss pattern), so that a loss-driven transition, not only the presence of grounding, is observed? | ad hoc | [57] (C-003, opened): the earlier loss-induced quadrupole experiment compared a loss configuration that opens a topological gap with one that opens a trivial gap and showed no in-gap mode in the latter | Fig. 1b, Fig. 4 |
| P-25 | Is the effective on-site loss measured (grounding resistance including trace, contact and lead resistance), and does the measured |Z_i| at grounded nodes respect the passive-network bound |Z_i| <= R? | ad hoc | unverified judgement; general measurement practice (C-005, JCGM 100:2008, not opened) | pp. 3-4, Figs. 3-4 |
| P-26 | Is the corner response distinguished from the trivial response of a Hermitian circuit in which the same nodes are simply connected to ground (strong-loss limit)? | ad hoc | unverified judgement; logic (alternatives) | pp. 3-6 |
| P-27 | Is the corner-contrast metric defined so that a circuit with no corner physics returns the baseline (ratio ~ 1) after grounded nodes with |Z_i| ~ 0 are accounted for? | ad hoc | unverified judgement; logic | p. 5, Fig. 1b |
| P-28 | Is any bulk or edge signature of the claimed topology measured (gap closing, gapped edge states, edge dipole), beyond the corner impedance? | ad hoc | [57] (C-003, opened): measured bulk bandgap, gapped edge states and in-gap corner states | pp. 4-6 |

## Part B: Reference triage

Record check: `verify_citations.py` was run on the references with a DOI that I derived from the printed journal, volume and page (13 entries). Twelve records match on first author, year and, by hand, on title; one (the Nature Communications paper [57]) did not resolve with the DOI I first derived and was found by a Crossref bibliographic search as doi:10.1038/s41467-021-22223-y (title "Non-Hermitian route to higher-order topology in an acoustic crystal", 2021; matches author, year, venue). Titles are not printed in the paper, so title matching is by hand against the record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [59] Tian, Tan, Zhang, Han, Cho, Phys. Rev. B 107, 094107 (2023) | Theoretical basis: patterned loss drives a gapped trivial lattice into a quadrupole phase; source of the model and phase boundary | p. 1 (Intro), p. 2 (Wilson loops) | matches (doi:10.1103/PhysRevB.107.094107; title "Analogous quadrupole topology induced by non-Hermiticity") | none found | high |
| [57] Gao, Xue, Gu, Liu, Zhu, Zhang, Nat. Commun. 12, 1888 (2021) | Prior experiment; sets novelty ("initially gapless Hermitian system") | p. 1 | matches after DOI correction | none found | high |
| [61] Wang, He, Ren, Wang, Phys. Rev. B 109, L020202 (2024) | Support for the disorder statement; defines corner impedance concentration measure; contrast with eigenstate IPR | p. 4, p. 5 | matches (arXiv:2306.08813) | none found | medium |
| [66] Lee et al., Commun. Phys. 1, 39 (2018) | Basis of the impedance/Green's-function method | pp. 1-2 | matches (arXiv:1705.01077) | none found | medium |
| [75] Schomerus, Phys. Rev. Research 2, 013058 (2020) | Basis for the biorthogonal-weight form of the impedance | pp. 1-2 | matches | none found | medium |
| [16] Benalcazar, Bernevig, Hughes, PRB 96, 245115 (2017) | Basis of nested Wilson loops; pi flux anticommuting reflections | p. 2 | matches | none found | low |
| [30] Imhof et al., Nat. Phys. 14, 925 (2018) | Circuit corner-mode precedent | pp. 1-2 | matches | none found | low |
| [58] Wu et al., PRB 105, 195127 (2022) | Second experimental support for loss-induced higher-order states | p. 1 | matches | none found | low |

Background (low priority): [1]-[15], [17]-[29], [31]-[56], [60], [62]-[65], [67]-[74] were not deep-dived. Records checked and matching: [15], [52], [60], [67], [71]. No identifier-based check was made for the remainder (marked not checked); none is relied on by a claim.

Incomplete or placeholder citations: Ref. [76] (Supplemental Material) has a placeholder URL ("[URL will be inserted by publisher]"). No other incomplete citations found.

Relevant work not cited: none that I can name and have opened.
