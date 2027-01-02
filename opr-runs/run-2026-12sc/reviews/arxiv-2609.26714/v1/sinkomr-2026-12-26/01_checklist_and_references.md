# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: C-CONTROLS 2 (blinding and randomization; no allocation step in a materials study of this kind), C-CONSISTENCY 4 is kept but limited to Figs. 2/3/S7.

Techniques in the paper: stylus-profilometry stress, XRD, four-probe transport, CPW resonator loss and frequency versus power and temperature, Mattis-Bardeen/TLS fitting, field cooling. Ad hoc items are written for resonator measurements, Mattis-Bardeen fitting and XRD.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or described well enough to repeat? | C-AVAILABILITY 2 | Sec. IV, Appendices |
| P-3 | Does each headline quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | Tc2nd, A2nd, B2nd, Tc, RRR, stress |
| P-4 | Are uncertainties carried into derived amplitudes? | C-UNCERTAINTY 2 | Fig. 4 |
| P-5 | Is instrument calibration (thermometry, profiler, photon number) described? | C-UNCERTAINTY 3 | Appendices B, D, E |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | stitch-bond and field-cooled chips |
| P-7 | Is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Secs. IV, V |
| P-8 | Is each processing step described with its parameters? | C-PROCESSING 1 | circle fit, sequential fit |
| P-9 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 2, 3 |
| P-10 | Do the conclusions survive reasonable changes in fitting choices? | C-PROCESSING 3 | common Tc2nd, shared amplitudes, T range |
| P-11 | Is tier matched by strength of evidence? | C-EVIDENCE 1 | no tier-3 claim |
| P-12 | Is there a second, independent line of evidence for each headline claim? | C-EVIDENCE 2 | low-gap component, stress trend |
| P-13 | Do conclusions match results in scope? | C-EVIDENCE 3 | abstract, Sec. V |
| P-14 | Does any value exceed established limits? | C-EVIDENCE 4 | Qi, Tc |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-16 | Can derived numbers be recomputed from the paper? | C-CONSISTENCY 2 | Fig. 4 vs Fig. 3, Appendix I, XRD slope |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-4, S6 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2, 3, S7 |
| P-19 | Number of independent chips and resonators, and how chosen? | C-STATISTICS 1 | microwave data |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | stress trend |
| P-21 | Are exclusions and selections disclosed? | C-STATISTICS 3 | resonators plotted |
| P-22 | Is the scatter consistent with the stated error bars? | C-STATISTICS 4 | Fig. 3 residuals |
| P-23 | Are loss and frequency shift from the same quasiparticle population tied by one surface-impedance participation factor, and does the fit respect it? Benchmark: McRae et al., Eq. (11) [C-001] | ad hoc | Eqs. (1)-(7), Fig. 4 |
| P-24 | Is TLS saturation established and its temperature dependence handled (Eqs. of McRae et al.) [C-001] | ad hoc | Appendices E, F |
| P-25 | Is chip-to-chip variation separated from the studied variable (replicate chips)? Benchmark: McRae et al. on resonator loss variability [C-001] | ad hoc | Table S1, Sec. III |
| P-26 | Are trapped vortices tested at a field above the trapping threshold of the trace width? Benchmark: Song et al. [C-003] | ad hoc | Appendix H |
| P-27 | Is a second XRD peak shown with its fitted parameters and tied to the property it is said to explain? (unverified judgement) | ad hoc | Appendix C, Fig. S2 |

## Part B: Reference triage

Records were looked up with `verify_citations.py` against the DOIs/arXiv links in the PDF.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Lee et al. | main outside support for the ω-phase interpretation and the 2.3 K value | Sec. V | matches | none found | high |
| [35] Bahrami et al. | motivation for vortex test | App. H | matches | none found | medium |
| [23] Song et al. | basis for vortex loss | Sec. V, App. H | matches | none found | medium |
| [2] McRae et al. | TLS formulae, method | Secs. I, IV, App. F | matches | none found | medium |
| [19] Kopas et al. | resonator layout | Sec. II | matches | none found | low |
| [34] Gao et al. | Mattis-Bardeen forms | App. G | matches | none found | low |
| [8] Gao thesis | TLS/MB basis | several | not checked (thesis) | - | low |
| [20] Megrant et al. | circle fit | Sec. II | matches | none found | low |
| [10] Abadias et al. | stress review, Eq. (I1) | Sec. I, App. I | matches | none found | low |

Background, low priority (records match where a DOI exists): [1], [5]-[7], [9], [11]-[17], [21], [24], [29], [30], [36]. Not checked (books, theses, proceedings, software): [3], [4], [18], [25], [26], [27] (record matches), [28], [31]-[33], [37].

Incomplete or placeholder citations: none seen. Uncited work a reader would expect: none named.
