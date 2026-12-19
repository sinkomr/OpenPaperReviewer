# Phase 1: Checklist and reference triage

## Part A: Checklist

Technique cards: no technique cards installed (ablation). Techniques used in the paper, all counted as techniques with no card: low-temperature scanning tunneling microscopy and spectroscopy with lock-in detection; superconducting-tip Josephson STM (phase-diffusive regime, Ivanchenko-Zil'berman); atomic-registry assignment of topography to the CuO2 lattice; tight-binding plus Wannier-function tunneling calculation of the local critical current.

Concerns from intake: none (standard review).

Dropped from the cards: C-CONTROLS item 2 (randomization, blinding), which does not apply to a single-sample spectroscopic measurement with no allocation or subjective scoring. All other core items are kept.

Core-card items (source: card id; "applies" gives where in the paper):

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, and is the location stated? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis described in enough detail to repeat it, or is code available? | C-AVAILABILITY 2 | Methods paragraph; Eq. (1); Fig. 4 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | Fig. 1d, Fig. 2c,d (g0 values, junction resistances, gap) |
| P-4 | Are uncertainties carried into derived quantities (1/R_J^2, g0 ratios, Ic)? | C-UNCERTAINTY 2 | Fig. 1d; comparison of Fig. 2 with Fig. 4 |
| P-5 | Is calibration described (lock-in, current preamplifier, length scale, bias zero)? | C-UNCERTAINTY 3 | Methods paragraph; scale bars of Figs. 1-2 |
| P-6 | Is there a comparison in which the effect should be absent, and is it shown to be absent? | C-CONTROLS 1 | Josephson origin (Fig. 1); Cu sites and diagonals (Fig. 2) |
| P-7 | For each headline interpretation, is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Josephson origin; O/Cu contrast; d-wave interpretation |
| P-8 | Is every step from raw data to plotted result described (offsets, smoothing, background subtraction, normalization)? | C-PROCESSING 1 | Figs. 1c, 2c,d, 3 (stacks offset; line profiles) |
| P-9 | Are unprocessed data shown alongside processed for the key results? | C-PROCESSING 2 | Fig. 2b,c; Fig. 3 |
| P-10 | Do features survive reasonable changes of processing parameters (baseline, binning)? | C-PROCESSING 3 | g0 contrast of 2c,d |
| P-11 | Is the evidence stronger for exceptional claims than for routine ones (no tier-3 claim here)? | C-EVIDENCE 1 | whole paper |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Josephson origin; d-wave interpretation |
| P-13 | Does each abstract and conclusion statement match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Summary paragraph |
| P-14 | Does any quoted or plotted value lie beyond an established limit? | C-EVIDENCE 4 | g0 values vs total conductance (Fig. 1c,d); Ic R_N scale |
| P-15 | Does each quantity have the same value and units throughout? | C-CONSISTENCY 1 | g0 units (Fig. 1c inset vs 1d); setpoints; a0 |
| P-16 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | R_J = V/I; 1/R_J; exponent of Fig. 1d |
| P-17 | Does each figure show what the text says, with labelled axes and scale bars? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-18 | Do figures presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2c (A, B), 2d (C, D), 3c-g (paths A, B); Fig. 2b vs 3 |
| P-19 | Is the number of independent samples stated (tips, crystals, regions), with the unit named? | C-STATISTICS 1 | all results |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 1d fit; contrast ratio O/Cu |
| P-21 | Are choices (which region, which sites, which paths, which tip) disclosed, with how the examples were chosen? | C-STATISTICS 3 | "selected" O and Cu sites (Fig. 3a,b); representative position |
| P-22 | Is the scatter consistent with the stated measurement (not too smooth, not too noisy)? | C-STATISTICS 4 | Fig. 1d (fit residuals), Fig. 2c,d |

Ad hoc items for techniques with no card (each names a benchmark source, verified in Phase 7):

| Id | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Is the Josephson origin of a zero-bias STM feature shown by its known fingerprints (scaling with normal conductance, a stated environment/noise temperature, and ideally I-V line shape or a tip-quench control)? | ad hoc | Naaman, Teizer, Dynes, PRL 87, 097004 (2001) [C-002] | Fig. 1c,d |
| P-24 | Is the registry of the topographic image with the CuO2 lattice established and explained, since the Cu/O assignment decides the interpretation? | ad hoc | Wei et al., arXiv:2610.38421 (states Bi atoms sit above Cu) [C-003] | Fig. 2a,b overlay |
| P-25 | Is the measured g0(r) compared with the calculation for the same observable (Ic^2, normalised by junction conductance and tip height as measured), and is a contrast calculation for another pairing symmetry shown? | ad hoc | Choubey and Hirschfeld, PRB 110, 184519 (2024), arXiv:2406.09878 [C-001] | Fig. 2 vs Fig. 4 |
| P-26 | Is the mapping protocol (feedback at each pixel or constant height) stated and is its effect on g0, which scales as the square of the normal conductance, handled? | ad hoc | Naaman et al. 2001 [C-002] (Ic proportional to normal conductance) | Methods paragraph; Fig. 2b |

## Part B: Reference triage

Method for access: records of every reference with a DOI or arXiv identifier were checked with `scripts/verify_citations.py` in Phase 7 and against OpenAlex/Crossref/arXiv by hand in Phase 1; the sources below with "abstract" or "full text" were opened.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [38] Choubey, Hirschfeld, PRB 110, 184519 (2024) | theoretical basis (source of Eq. 1 and of the predicted Ic(r) pattern); comparison | p.4 "Eq. (1) ... [38]"; p.4 "sign-changing pairing amplitudes ... interference [38]"; Intro | matches (arXiv:2406.09878; journal DOI not resolved by Crossref, arXiv record matches title, authors) | none found | high |
| [31] Naaman, Teizer, Dynes, PRL 87, 097004 (2001) | basis of method (phase-diffusive Josephson STM) | p.3 "[31, 43]" twice | matches | none found | high |
| [43] Ivanchenko, Zil'berman, Sov. Phys. JETP 28, 1272 (1969) | basis of method (g0 proportional to Ic^2) | p.3 | not checked (no DOI or arXiv id) | not checked | medium |
| [45] Choubey et al., PRB 96, 174523 (2017) | basis of method (Wannier tunneling matrix elements) | p.4 | matches (arXiv:1706.10007 "Universality of scanning tunneling microscopy in cuprate superconductors") | none found | medium |
| [44] Drozdov et al., Nat. Commun. 9, 5210 (2018) | basis of method (tight-binding parameters) | p.4 | matches (DOI 10.1038/s41467-018-07686-w) | none found | medium |
| [42] Liu et al., Chin. Phys. B 28, 077403 (2019) | sole support for a sample statement | p.2 | matches | none found | medium |
| [32] Li et al., arXiv:2610.34382 | one of several supports (capability of JSTM); motivation | p.1 | matches | none found | medium |
| [46] Wei et al., arXiv:2610.38421 | support for the Note added (independent study) | p.5 | matches | none found | medium |
| [30] Šmakov, Martin, Balatsky, PRB 64, 212506 (2001) | support for a history statement | p.2 | matches (OpenAlex title "Josephson scanning tunneling microscopy") | none found | low |
| [33] Kimura et al., PRL 101, 037002 (2008); [34] Hamidian et al., Nature 532, 343 (2016); [35] Joo et al., Nano Lett. 19, 1112 (2019) | background (prior JSTM) | p.2 | [33], [34] match; [35] not checked (no DOI, not found by search) | none found | low |
| [16] Zhu et al., PRX 11, 031011 (2021); [17]-[19] | background (twisted junctions) | p.1 | [16] matches; [17]-[19] not checked | none found | low |
| [6] Tsuei, Kirtley RMP 72, 969 (2000); [14] Wollman et al. (1993); [15] Tsuei et al. (1994) | background (phase-sensitive d-wave evidence) | p.1 | matched in Phase 7 script run (see citations.json) | none found | low |
| Remaining references [1]-[5], [7]-[13], [20]-[29], [36], [37], [39]-[41] | background | Introduction | not checked individually; no mismatch noticed. [36], [37] (Graham, Morr) matched by Crossref | none found | low |

Reading list for Phase 4: [38], [31], [45], [44], [42], [46], [32], [30] (and [43] if reachable).

Incomplete or placeholder citations in the text: none found. Every bracketed number has an entry.

Relevant work not cited: Randeria, Feldman, Drozdov, Yazdani, "Scanning Josephson spectroscopy on the atomic scale", Phys. Rev. B 93, 161115 (2016) (OpenAlex record opened, abstract only): an earlier atomic-scale JSTM demonstration with a superconducting tip, relevant to the paper's statement that the application of JSTM is "relatively unexplored" and to the benchmark for atomic-resolution Josephson maps. Not essential to any verdict; unverified beyond abstract.
