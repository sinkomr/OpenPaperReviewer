# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used by the paper: single-crystal XRD; HAADF-STEM; SQUID magnetometry with a Curie-Weiss analysis; temperature-dependent Raman spectroscopy with anharmonic-model and spin-phonon analysis; four-probe resistance; two-probe photoconductivity; photoluminescence with Huang-Rhys analysis; Cr L-edge XAS; Raman on a vdW heterostructure. Ad hoc items were written for the four that carry headline claims: Raman spin-phonon analysis, PL/Huang-Rhys analysis, magnetic susceptibility (Curie-Weiss) and heterostructure Raman proximity. XRD, STEM, EDS and XAS carry no headline weight and got no ad hoc items; two-probe photoconductivity is covered under P-4/P-9 of the core cards.

### Core cards (all apply; none dropped)

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is code or the analysis described precisely enough to repeat (fit ranges, parameters)? | C-AVAILABILITY 2 | Eqs. 1-3, Figs. 2, 3, 5, 7, 8 |
| P-3 | Does each reported quantity (T*, lambda, S, shifts) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | T*, Table 1, Fig. 5f |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | Table 1, S |
| P-5 | Is calibration of each instrument and the sample temperature described? | C-UNCERTAINTY 3 | all cryogenic data |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | heterostructure; T* anomalies |
| P-7 | Protection against expectation (analysis fixed before data seen; objective T*)? | C-CONTROLS 2 | T* definition |
| P-8 | Is each ordinary alternative tested by measurement, not argued? | C-CONTROLS 3 | E and F claims |
| P-9 | Is each processing step (peak fit, Gaussian decomposition, fit range) described? | C-PROCESSING 1 | Figs. 2, 3, 5, 7, 8 |
| P-10 | Is the unprocessed data shown next to the processed? | C-PROCESSING 2 | PL, Raman |
| P-11 | Do the features survive reasonable changes of processing choices? | C-PROCESSING 3 | T*, S(T), In2Se3 anomaly |
| P-12 | Is the evidence proportioned to tier-3 claims? | C-EVIDENCE 1 | E-01, E-02, E-03, F-06 |
| P-13 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | all headline |
| P-14 | Does each conclusion match a specific result, no more strongly? | C-EVIDENCE 3 | abstract, conclusion |
| P-15 | Is any value beyond an established limit? | C-EVIDENCE 4 | S, lambda |
| P-16 | Same samples and values everywhere (T*, TN, mode assignments)? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can quoted and derived numbers be recomputed? | C-CONSISTENCY 2 | 29 meV, S, lambda |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-8, S5-S6 |
| P-19 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 2/S5, 7/8 |
| P-20 | Number of independent samples stated? | C-STATISTICS 1 | whole paper |
| P-21 | Effect sizes with uncertainties, not threshold wording ("significant")? | C-STATISTICS 2 | Raman deviations |
| P-22 | Analysis choices (which modes shown, fit range, T*) disclosed? | C-STATISTICS 3 | Figs. 2, 3, S5, Table 1 |
| P-23 | Scatter consistent with measurement noise? | C-STATISTICS 4 | Figs. 3, 4b, 5f, 7, 8 |

### User concerns

None (standard review).

### Ad hoc items

Raman spin-phonon analysis (benchmarks: Balkanski et al., Phys. Rev. B 28, 1928 (1983) for the anharmonic model, record verified, content not opened; Granado et al., Phys. Rev. B 60, 11879 (1999) for the spin-phonon method, record verified, content not opened; unverified judgement where noted):

- P-24 (ad hoc): Is the anharmonic baseline fitted on a stated temperature range above the putative onset and kept fixed, and is the onset determined by an objective criterion rather than by eye? Applies to Figs. 2, 3, S5. Benchmark: Balkanski 1983 (unverified content).
- P-25 (ad hoc): Is a quasi-harmonic (thermal-expansion) contribution from the lattice anomaly separated from a spin-dependent contribution? Applies to p. 14, ref [29]. Benchmark: Granado 1999 (unverified content).
- P-26 (ad hoc): Is the spin-phonon constant defined with an order-parameter function that is non-zero in the temperature range to which it is applied? Applies to Eq. 3, Table 1. Benchmark: Granado 1999 (unverified content).
- P-27 (ad hoc): Are all observed modes shown, or is the selection stated, including the modes that show no anomaly? Applies to Figs. 2, S5, Table 1. Unverified judgement.

PL / Huang-Rhys analysis (benchmark: Huang and Rhys, Proc. R. Soc. A 204, 406 (1950) [62 of the paper], record not checked; unverified judgement):

- P-28 (ad hoc): Does the number of vibronic components and their spacing stay the same across the temperature range over which S is compared? Applies to Fig. 5b,c,e,f.
- P-29 (ad hoc): Are fit uncertainties for S given and is S obtained for several independent spots or samples? Applies to Fig. 5f.

Magnetic susceptibility (unverified judgement):

- P-30 (ad hoc): Are the Curie-Weiss fit range, Weiss temperature and effective moment stated, and is the deviation temperature stable against the fit range? Applies to Fig. 1f inset, Fig. S3.

Heterostructure proximity effect (unverified judgement; no source I could open in this run):

- P-31 (ad hoc): Is a control with a non-magnetic partner layer (same transfer, same thickness) shown, to separate strain, thermal-contraction mismatch and laser heating from a magnetic proximity effect? Applies to Figs. 6-8.
- P-32 (ad hoc): Is the probed depth of the Raman signal compared with the thickness of the In2Se3 layer (96 nm) and with the range of the proposed coupling? Applies to Figs. 6-8.
- P-33 (ad hoc): Is the shift or anomaly larger than the instrumental resolution and fit uncertainty, with fits to heterostructure and isolated flakes done over the same range? Applies to Figs. 7, 8.

## Part B: Reference triage

Record checks were done with the record lookup (script `verify_citations.py`) on the references that have a DOI that I could determine; other references are marked not checked. 62 references. Notices on records found: none seen on the records looked up.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [29] Fas et al., Adv. Opt. Mater. 13 (2025) | sole support for the b-lattice parameter anomaly near 130 K and the optical anomalies, basis of the claim that T* "remain unaddressed" | Intro p. 2; Discussion p. 14 | matches (doi:10.1002/adom.202402948; online 2024, vol. 13 2025) | high |
| [30] Budniak et al., Small 16 (2020) | source of the absorption-edge slope change near 120-140 K; source of "similar enhancement of S around T*" | Intro p. 2; Discussion p. 15 | matches (doi:10.1002/smll.201905924) | high |
| [59] Baral et al., arXiv:2605.16541 | support for "ferromagnetic intrachain correlations persist far above TN" | Discussion p. 15 | matches | high |
| [31] Kim et al., ACS Nano 16 (2022) | basis for the PL assignment (2E to 4A2) and for "fluorescence behaviour dominates above 130 K" | pp. 2, 10 | matches | medium |
| [28] Pandey et al., ACS Appl. Mater. Interfaces (2026) | mode assignments (Table S1), spin-phonon at TN | pp. 2, 5 | matches | medium |
| [45] Balkanski et al., PRB 28 (1983) | basis of the anharmonic model, Eq. 1-2 | p. 5 | matches | medium |
| [47]-[51] spin-phonon method refs | basis of Eq. 3 | pp. 5-6 | [47], [48] match; [49]-[51] not checked (no identifier; [49] DOI guessed by me did not match, so not used) | medium |
| [60] Buccoliero et al., arXiv:2602.16083 | cited for the causes of Cr L-edge changes | p. 15 | mismatch: title in the arXiv record is "Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4", the paper writes "Ligand-mediated magnetoelectronic coupling across metamagnetic transitions in CrPS4" | low |
| [58] Jangra et al., ACS AMI 17 (2025) | In2Se3 mode assignments | p. 11 | not checked (no identifier) | low |
| [24] Peng et al., Adv. Mater. 32 (2020) | TN ~ 38 K, magnetic structure | p. 2, p. 5 | matches (doi:10.1002/adma.202001200) | low |

Background references (low priority): [1]-[23], [25]-[27], [32]-[44], [46], [52]-[57], [61], [62] were not looked up individually (no identifier in the paper; judged background). One needs a note: [46] Klemens (1966) was not looked up, and my guess at its DOI did not match, so it was left as not checked.

Incomplete citations: the sentence "presented in Figures 2 and 3, respectively. [45,46] and the remaining Raman mode frequencies..." (p. 5) has a stray citation string; reference [62] in the Huang-Rhys definition appears as "[ ]" with the number set apart (p. 15); reference 44 is given only as an author list and journal (no title). "Figure S(3)" (p. 15) is a typographic reference to Figure S3.

Relevant work not cited that a reader would expect: none I can name with a source I opened in this run.
