# Phase 1: Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis and model code available or fully described? | C-AVAILABILITY 2 | Figs. 2, 3, 5 |
| P-3 | Do gap depths and field effects carry uncertainties? | C-UNCERTAINTY 1 | Figs. 2c, 3b |
| P-4 | Are uncertainties carried into ratios and comparisons? | C-UNCERTAINTY 2 | Fig. 4, model comparison |
| P-5 | Are bias, energy resolution and field calibrated and described? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | field series |
| P-7 | Were steps taken against expectation-driven choices? | C-CONTROLS 2 | region and site selection |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp.6-9 |
| P-9 | Is every processing step (normalization, site detection, averaging) described? | C-PROCESSING 1 | Methods, Supp. Figs. 3, 7 |
| P-10 | Are unprocessed spectra shown for the headline results? | C-PROCESSING 2 | Figs. 1-4 |
| P-11 | Do the features survive other processing choices (depth definition, normalization)? | C-PROCESSING 3 | Figs. 2c, 3b |
| P-12 | Is the tier-3 evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | TSS identification |
| P-13 | Does more than one independent kind of measurement support it? | C-EVIDENCE 2 | whole paper |
| P-14 | Is each conclusion stated no more strongly than its result? | C-EVIDENCE 3 | abstract, conclusion |
| P-15 | Does any value exceed established limits (e.g. coherence length)? | C-EVIDENCE 4 | p.9 |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | text, captions, SI |
| P-17 | Can quoted ratios and energies be recomputed? | C-CONSISTENCY 2 | Fig. 2c, p.8 |
| P-18 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 3b, 5, S9 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 1c, 3f, 1e, S2 |
| P-20 | How many independent samples, cleaves, tips and maps? | C-STATISTICS 1 | all |
| P-21 | Are effect sizes given with uncertainty? | C-STATISTICS 2 | Figs. 2c, 3b |
| P-22 | Are region and data selection rules stated? | C-STATISTICS 3 | Figs. 3, 4 |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 2c, 3b |
| P-24 | Is the total energy resolution small enough for the claimed Zeeman scale? | ad hoc (STS; thermal width 3.5 kT, benchmark Gu et al. 2025, used as unverified judgement) | Methods, p.8 |
| P-25 | Are tip and set-point effects excluded (second tip, normalization, set-point dependence)? | ad hoc (STS; unverified judgement) | Figs. 1-4 |
| P-26 | Is field-induced change separated from orbital, vortex and magnetization effects? | ad hoc (vortex STM; Yang et al., arXiv:2503.13143) | pp.6-10 |
| P-27 | Is the predicted field-direction selection rule of the surface states tested? | ad hoc (topological superconductors; Ohashi et al., arXiv:2405.07593) | Fig. 4, Supp. Fig. 8 |
| P-28 | Is theory compared with experiment on the same energy axis with thermal and modulation broadening? | ad hoc (modelling of tunnelling spectra; unverified judgement) | Figs. 1h, 5, S9 |

Techniques: STM/STS in vector fields (P-24 to P-26), surface-Green's-function modelling (P-27, P-28). No core card was dropped.

## Part B: Reference triage

Record check: one batch run of `verify_citations.py` on DOIs and arXiv ids supplied for the listed references. All matched except as noted; refs. 6 (first author spelled Roising/Røising, same record), 43 and 51 (DOIs supplied by the reviewer were not found; both works were located on arXiv, 2503.11603 and 2503.17450). Refs. 31 and 38 onwards without identifiers in the paper were checked through the supplied DOI or not checked (31). No correction or retraction notice was reported.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 43 | theoretical basis of model and surface states | p.6, SI | high |
| 46-48 | sole support for the expected field response of TSS in UTe2 | p.7 | high |
| 49-51 | support for the out-of-plane response and coherence length | p.9 | high |
| 41, 42 | basis for the disorder argument (residual resistivity ratio) | p.5, SI2 | high |
| 36, 37 | earlier residual DOS and site dependence; comparison spectra | pp.4-5, SI2 | medium |
| 40 | DFT basis of site assignment and model | pp.4, SI | medium |
| 6, 32, 44, 45 | earlier surface-state proposals | p.6 | medium |
| 33, 38, 39 | nodal surface states, growth, CDW | pp.3-4 | low |

Background, low priority: 1-5, 7-35 except those above. Record check of all with identifiers: matches (see above).

Incomplete citations: SI ref. 3 is a private communication (T. Berlijn); SI refs. 6-8 are listed but are duplicates of main refs. 36, 37, 42.

Relevant work not cited:
- Gu et al., "Pair wavefunction symmetry in UTe2 from zero-energy surface state visualization", Science 388, 938 (2025), arXiv:2501.16636. Reports a surface band on the same cleave plane with superconducting tips.
- Ohashi et al., "Anisotropic paramagnetic response of topological Majorana surface states in the superconductor UTe2", arXiv:2405.07593. Predicts Ising-like field anisotropy of these states.
- Tei, Mizushima and Fujimoto, "Possible realization of topological crystalline superconductivity with time-reversal symmetry in UTe2", arXiv:2302.09858. Symmetry protection of the surface states.
