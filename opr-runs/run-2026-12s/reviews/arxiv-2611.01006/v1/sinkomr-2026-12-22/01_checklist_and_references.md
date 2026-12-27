# Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) Pauli rate-equation modelling of a two-level dot, (ii) noise-driven lead heating and thermocurrent measurement, (iii) least-squares fitting of the model to one trace. Ad hoc items are written for all three. No user concerns.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Is the data or a repository available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the fit and simulation code available or fully described? | C-AVAILABILITY 2 | SM VII |
| P-3 | Do values and statements agree between abstract, text, captions, SM? | C-CONSISTENCY 1 | III.D, IV |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | S1-S3, Fig. 5 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-5 |
| P-6 | Are separate panels separate data? | C-CONSISTENCY 4 | Figs. 3-5 |
| P-7 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | Fig. 5d |
| P-8 | Were choices protected against expectation? | C-CONTROLS 2 | fit |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | III.D |
| P-10 | Is every processing step described? | C-PROCESSING 1 | Fig. 5 |
| P-11 | Is unprocessed data shown? | C-PROCESSING 2 | Figs. 5, S4 |
| P-12 | Do features survive other processing or fit choices? | C-PROCESSING 3 | SM VII |
| P-13 | Is evidence proportionate to each claim? | C-EVIDENCE 1 | IV |
| P-14 | More than one independent line per headline claim? | C-EVIDENCE 2 | III.D |
| P-15 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | abstract, IV |
| P-16 | Does any value exceed an established limit (here: validity limits of rate equations)? | C-EVIDENCE 4 | II, Figs. 2-4 |
| P-17 | Number of devices, sweeps, drive levels stated? | C-STATISTICS 1 | III.D |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Fig. 5 |
| P-19 | Are analysis choices disclosed (fit range, bounds, data half)? | C-STATISTICS 3 | SM VII |
| P-20 | Does scatter fit the quoted error bars? | C-STATISTICS 4 | Fig. 5d |
| P-21 | Uncertainty on each headline quantity? | C-UNCERTAINTY 1 | Γ_G, ΔE, fit values |
| P-22 | Uncertainty propagated? | C-UNCERTAINTY 2 | Γ_eff |
| P-23 | Calibration (lever arm, noise amplitude, temperature) described? | C-UNCERTAINTY 3 | III.D |
| P-24 | Is k_B T larger than the level broadening, as sequential rate equations require? | ad hoc (i); Bonet et al. 2002 | II, Figs. 2-5 |
| P-25 | Is spin degeneracy treated the same way in extraction and model? | ad hoc (i); Bonet et al. 2002 | SM IV, II |
| P-26 | Is rectification of the noise drive excluded (contact swap, asymmetry check)? | ad hoc (ii); Gireesan et al. 2026 | III.D |
| P-27 | Are both lead temperatures determined at each drive level? | ad hoc (ii); Gireesan et al. 2026 | III.D |
| P-28 | Are fit parameters identifiable, with goodness of fit and residuals? | ad hoc (iii); unverified judgement (standard least-squares practice) | SM VII |

No core card was dropped.

## Part B: Reference triage

Record check: Crossref lookups were tried for the 50 of 51 listed works with a DOI; 44 match; 6 lookups were rate-limited (refs 3, 10, 22, 28, 40, 44; not checked). Ref. 1: no DOI recovered, not checked. No record mismatch and no correction or retraction was reported for any record that was looked up. Ref. 52 is the Supplemental Material.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] Sierra & Sánchez 2014 | states prior theory of two-level dot | I | matches | none seen | high |
| [29] Svilans et al. 2016 | states prior excited-state explanation | I | matches | none seen | high |
| [32] Gireesan et al. 2026 | fit constraint on T_L; device method | III.D, SM VII | matches | none seen | high |
| [15] Svensson et al. 2013 | prior phenomenological model | I | matches | none seen | medium |
| [26] Staring et al. 1993 | prior nonlinear observation | I | matches | none seen | medium |
| [34] Sánchez & López 2013; [35] Meair & Jacquod 2013 | second-order theory | I | matches | none seen | medium |
| [25] Beenakker & Staring 1992; [48] Beenakker 1991 | linear theory, regime | I, II | matches | none seen | medium |
| [49] Bonet et al. 2002 | rate-equation method and its conditions | II | matches | none seen | high |
| [40] Reddy et al. 2007 | prior experiment "weak deviations" | I | not checked (lookup failed; record read via OpenAlex) | none seen | medium |
| [24] Dzurak et al. 1997 | prior excited-state signature | I | matches | none seen | medium |

Background, low priority: refs 1-7, 9-14, 16-23, 27, 28, 30, 31, 33, 36-39, 41-47, 50, 51.

Incomplete or placeholder citations: none found.

Relevant work not cited: P. A. Erdman et al., Phys. Rev. B 95, 245432 (2017), treats thermoelectric transport through an interacting multilevel dot with master equations, including nonlinear coefficients at large biases; a reader would expect it next to the statement that theory beyond linear response is open.
