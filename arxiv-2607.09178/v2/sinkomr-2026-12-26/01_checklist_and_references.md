# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all used. Dropped: C-CONTROLS 2 (blinding/randomisation; not meaningful for a resonator sweep). No user concerns. Techniques with ad hoc items: nonlinear-resonator readout and MKID noise spectroscopy.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or the analysis described? | C-AVAILABILITY 2 | Figs. 3, 7, 8 |
| P-3 | Does each reported quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | 16 ± 4, 17 ± 4, Fig. 8 τ |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | Fig. 7 ratios |
| P-5 | Is the calibration (IQ to frequency, power) described? | C-UNCERTAINTY 3 | Figs. 3, 7, 8 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Figs. 7, 8 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Fig. 8 interpretation |
| P-8 | Is every processing step described? | C-PROCESSING 1 | Figs. 7, 8 |
| P-9 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 7 |
| P-10 | Do results survive processing choices (fit, binning)? | C-PROCESSING 3 | Fig. 7 bins, Fig. 8 fits |
| P-11 | Is the strength of evidence proportionate? | C-EVIDENCE 1 | headline claims (no tier-3 claim) |
| P-12 | Is there a second, independent line of evidence? | C-EVIDENCE 2 | enhancement |
| P-13 | Are conclusions matched to results? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-14 | Is any value beyond an established limit? | C-EVIDENCE 4 | gain-bandwidth |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | captions, text, listing |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Eqs. 8-22, Fig. 8 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-18 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 3, 7, 8 |
| P-19 | Are sample size and unit of replication stated? | C-STATISTICS 1 | five detectors |
| P-20 | Effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 7 |
| P-21 | Selection and exclusion rules disclosed? | C-STATISTICS 3 | "operably stable", maximum, representative |
| P-22 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 7, 8 |
| P-23 | Is the nonlinear model (Kerr/Duffing, a_c = 4√3/9, derivatives) that of the established treatment, and used within its adiabatic limit? | ad hoc; Swenson et al. 2013 [11] | Secs. II |
| P-24 | Are the resonator parameters (f0, Qr, Qc, drive power) reported so that detunings and time constants can be converted to physical units? | ad hoc; Swenson et al. 2013 [11] | Figs. 3, 7, 8 |
| P-25 | Is the feedback-enhanced noise separated into TLS, amplifier and quasiparticle parts? | ad hoc; Swenson et al. 2013 [11]; Gao et al. 2007 [9] | Fig. 8 |
| P-26 | Is readout-power quasiparticle heating considered as a competing source of feedback or bandwidth change? | ad hoc; Guruswamy et al. 2017 (arXiv:1701.09145) | Fig. 8 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [11] Swenson 2013 | theoretical basis (Eqs. 12, 15, 16, a_c) | pp. 1, 3-5, 7 | matches | high |
| [2] Zmuidzinas 2012 | basis of Eq. 1 and I* | pp. 1-3 | matches | medium (full text not opened) |
| [19] Anferov 2020 | Kerr-cavity formalism, reactive response | pp. 3, 11 | matches | medium |
| [21] Eichler 2014 | one-port mapping | pp. 3, 11 | matches | medium |
| [20] Yurke 2006 | Kerr coefficient | pp. 3, 11-12 | matches | medium |
| [9] Gao 2007 | TLS noise saturation | p. 1 | matches | medium |
| [13] Goldie 2012, [14] Thomas 2020 | dissipative effects; frequency-domain studies | pp. 1, 3 | match | medium |
| [17] Rouble 2024 | tone-based operating-point control | p. 2 | matches | medium |

No notices found. Background, low priority: [1], [3], [4], [6], [7], [10], [12], [16] match their records; [5], [8], [15], [18] not checked (no DOI or arXiv identifier confirmed). [7] and [8] were first looked up with identifiers supplied by this review that proved wrong; [7] then matched at doi:10.1063/1.5040968; [8] is not checked. The paper's list gives no identifiers for these.

Incomplete or placeholder citations: none. One statement of prior work carries no citation at its sentence ("improvements in detector performance have been reported when operating in this regime", p. 1); [11] reports such an improvement.

Relevant work not cited: T. Guruswamy, C. N. Thomas, S. Withington, D. J. Goldie, "Electrothermal Feedback in Kinetic Inductance Detectors", arXiv:1701.09145 (2017), which treats how readout-power feedback changes KID responsivity, noise and bandwidth; a reader would expect it as the competing (thermal) feedback mechanism.
