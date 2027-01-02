# Checklist and reference triage

## Part A: Checklist

Techniques: Josephson voltage standard (Shapiro-step locking); degenerate parametric amplifier gain/phase measurement; Y-factor noise calibration; quadrature (IQ) histogram squeezing measurement; microwave filter isolation. Ad hoc items written for all but the last (covered by P-10).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or a repository available? | C-AVAILABILITY 1 | all |
| P-2 | Is analysis code or a full description available? | C-AVAILABILITY 2 | Figs. 2, 5 |
| P-3 | Are uncertainties given on headline quantities? | C-UNCERTAINTY 1 | gain, noise, squeezing |
| P-4 | Are calibration and model uncertainties carried through? | C-UNCERTAINTY 2 | noise photons, 3.33 % |
| P-5 | Are calibrations described? | C-UNCERTAINTY 3 | S3 |
| P-6 | Is there a control in which the effect is absent? | C-CONTROLS 1 | Figs. 2, 3, 5 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | leakage, drift |
| P-8 | Is every processing step described? | C-PROCESSING 1 | averaging, masking, normalisation |
| P-9 | Do features survive reasonable processing choices? | C-PROCESSING 3 | noise dip, histogram fits |
| P-10 | Do text, captions, figures and supplement give one value per quantity? | C-CONSISTENCY 1 | all |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | slope, fp, squeezing |
| P-12 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–5, S2 |
| P-13 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | squeezing |
| P-14 | Do conclusions go no further than results? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Are replicate count and unit stated? | C-STATISTICS 1 | Fig. 5 |
| P-16 | Does the scatter fit the stated sample size? | C-STATISTICS 4 | Fig. 5f,g |
| P-17 | Does the phase inside a Shapiro step include the junction's current–phase dependence? | ad hoc (RCSJ/Adler locking; benchmark C-004, Danner et al. 2021) | p. 4 |
| P-18 | Is the input-referred noise of a phase-sensitive amplifier defined per quadrature, with its limit? | ad hoc (unverified judgement; follows from the paper's Eqs. S11–S20) | Fig. 2d |
| P-19 | Is squeezing referenced to a calibrated vacuum state with drift controlled and statistical error stated? | ad hoc (unverified judgement) | Fig. 5f,g |
| P-20 | Is the Y-factor reference plane and load-temperature difference stated? | ad hoc (unverified judgement) | S3 B |

Dropped core items: C-CONTROLS 2 (randomisation/blinding), C-PROCESSING 2 (merged into P-1), C-EVIDENCE 2 and 4 and C-CONSISTENCY 4 (merged into P-13 and P-12), C-STATISTICS 2–3 (merged into P-3 and P-15).

## Part B: Reference triage

Record checks used `verify_citations.py` with identifiers from the paper's links or the reviewer's lookup.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [16] Nehra 2026 | same circuit without a voltage standard; ICTA performance; simulator | p. 1–2, S2 C, S4 B | matches | none found | high |
| [20] Martel 2025 | voltage-noise limitation of the ICTA; gain–bandwidth | p. 1, 3 | matches | none found | high |
| [13] Peugeot 2021 | JP lacks phase coherence; prior dc-biased squeezing | p. 1 | matches | none found | high |
| [22] Danner 2021 | injection-locking limits | p. 1 | matches | none found | high |
| [11] Jebari 2018 | ICTA basis; no phase-sensitive operation | p. 1–2 | matches | none found | medium |
| [18] Aissaoui 2026 | Hamiltonian form; injection-locking difficulty | p. 1 | matches | none found | medium |
| [28] Smirr 2025 | millikelvin Josephson voltage sources | p. 2 | matches | none found | medium |
| [17] Paradina 2026 | JP lacks phase coherence | p. 1 | matches | none found | medium |

Background, low priority: [1]–[10], [12], [14], [15], [19], [21], [23]–[27], [29]–[32]. Records match where checked. [15] carries a publisher correction (doi:10.1103/physrevx.14.011011, 2024); no claim leans on it. The hyperlink on [6] in the PDF points to doi:10.1016/j.scib.2021.05.018, an unrelated article; the printed reference is correct (the work is doi:10.1016/j.scib.2021.05.024). [24]'s identifier was looked up by author (doi:10.1088/1367-2630/adb777).

No placeholder citations. Relevant uncited work: none that the reviewer can name from a source it opened.
