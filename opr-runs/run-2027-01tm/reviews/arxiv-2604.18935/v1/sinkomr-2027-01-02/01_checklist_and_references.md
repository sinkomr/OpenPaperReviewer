# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Items dropped: C-CONTROLS 2 (blinding/randomization) does not plainly apply to thin-film transport.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the headline results available, in what form? | C-AVAILABILITY | Methods |
| P-2 | Are analysis and fit procedures (PNR, fits, simulation) reproducible from the text? | C-AVAILABILITY | PNR, Figs. 2–3 |
| P-3 | Are samples, values and units consistent across text and figures? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 1–3, Jc, ρ |
| P-5 | Do figures show what the text says, with readable axes? | C-CONSISTENCY | Figs. 1–4 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 4 |
| P-7 | Is there a control where the effect should be absent (no MBAT, no MnTe, no Cr2Te3)? | C-CONTROLS | Figs. 2, 4 |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | headline |
| P-9 | Is evidence in proportion to tier-3 claims, with independent lines? | C-EVIDENCE | headline |
| P-10 | Are conclusions worded no more strongly than results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Do values exceed established limits without comment? | C-EVIDENCE | PNR moments |
| P-12 | Is every processing step (background removal, fits) described and robust? | C-PROCESSING | Fig. 2 |
| P-13 | Are unprocessed data shown for headline results? | C-PROCESSING | Ryx, reflectivity |
| P-14 | Are numbers of samples/devices/repeats stated? | C-STATISTICS | all |
| P-15 | Do data scatter as the measurement should? | C-STATISTICS | Figs. 2, 4 |
| P-16 | Do reported quantities carry uncertainties, propagated? | C-UNCERTAINTY | SLD, Hc, p, Jc |
| P-17 | Are calibrations described? | C-UNCERTAINTY | STEM scale, thickness |
| P-18 | STEM: are layer identities confirmed by thickness or composition (1.36 nm SL vs 1.02 nm QL)? | ad hoc, benchmark C-005 | Fig. 1a |
| P-19 | PNR: do fitted nuclear SLDs agree with composition and scattering lengths? | ad hoc, benchmark C-004 | Fig. 1b |
| P-20 | PNR: is the net moment of an antiferromagnetic layer consistent with its canting? | ad hoc, benchmark C-002 | Fig. 1b |
| P-21 | AHE: are all magnetic conductors in the stack (here Cr2Te3) excluded as the source? | ad hoc, benchmark C-003 | Fig. 2 |
| P-22 | SOT switching: are non-magnetic (resistive, thermal) contributions excluded and states checked against field loops? | ad hoc, benchmarks C-006, C-008 | Fig. 4 |

Techniques with ad hoc items: cross-section STEM, PNR, anomalous Hall transport, current-pulse switching. None were written for the simulations.

## Part B: Reference triage

The paper's reference list gives no DOIs or arXiv identifiers, so no bulk record lookup was run on it. Records were checked for the references opened or relied on.

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] He et al., Nat. Commun. 9, 2767 (2018) | sole support for prior AHE below 240 K in BAT/MnTe | p.2 | matches (C-001) | none seen | high |
| [37] Han et al., PRL 119, 077702 (2017) | benchmark for "low" Jc | p.5 | matches (C-006) | none seen | high |
| [38] Wu et al., PRL 123, 207205 (2019) | benchmark for Jc | p.5 | record lookup only (C-009) | not checked | medium |
| [39] Ye et al., Nano Lett. 22, 1366 (2022) | benchmark for Jc | p.5 | matches (C-007) | none seen | medium |
| [9] Otrokov et al., Nature 576, 416 (2019) | MnBi2Te4 TN ≈ 25 K | p.2 | matches (C-010) | none seen | medium |
| [35] de Coster & Gilbert, IEDM 2021 | basis of simulation method | p.4 | not checked | not checked | medium |
| [16] Katmis et al., Nature 533, 513 (2016) | proximity-coupling background | pp.2, 5 | not checked | not checked | low |

Background, low priority, not checked (no identifier in the paper): [1]–[8], [10]–[15], [17]–[19], [21]–[34], [36], [40]–[44].

Incomplete citations: [27] ends after "2026," with no volume or pages; [24] gives no venue.

Relevant work not cited: Cr2Te3 thin-film magnetism and AHE (C-003), bearing on the buffer used here. Electrical-switching artefacts in antiferromagnet devices (C-008), bearing on how switching loops are validated.
