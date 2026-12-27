# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (T1) tunnel spectroscopy of an asymmetric S/I/NS junction with BCS-type gap extraction; (T2) thermal driving by on-chip tunnel heaters with an estimated power; (T3) quasi-static load-line amplifier characterization (gain, linearity, circuit reconstruction); (T4) cryogenic DC transport measurement with room-temperature electronics. Ad hoc items were written for T1, T2 and T3. T4 is covered by the core uncertainty and processing cards.

Core cards (all seven apply; none dropped). Source column gives the card id.

| Id | Question (short form; full text in the card) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, with a stated location? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code available, or the analysis described so it can be repeated (smoothing, gain fit, LTHD)? | C-AVAILABILITY 2 | App. A4, Fig. 5 |
| P-3 | Does each headline quantity carry an uncertainty, and how was it obtained (gain, heating power, gaps)? | C-UNCERTAINTY 1 | Figs. 3–5, App. A3 |
| P-4 | Are uncertainties carried into derived quantities (PH, rd, x, G)? | C-UNCERTAINTY 2 | Fig. 5, App. A3 |
| P-5 | Is the calibration of each instrument described (current amplifier, divider, Rseries)? | C-UNCERTAINTY 3 | App. A2, A4 |
| P-6 | Is there a control in which the effect should be absent, and is it absent there? | C-CONTROLS 1 | Fig. 6 (0 pW) |
| P-7 | Were steps taken against expectation effects (order, blinding, fixed analysis)? | C-CONTROLS 2 | Figs. 3–5 |
| P-8 | Is each ordinary alternative to the thermoelectric interpretation tested by a measurement? | C-CONTROLS 3 | Sec. II, Fig. 6 |
| P-9 | Is each processing step between raw data and plotted result described (smoothing of rd, reconstruction, phase folding)? | C-PROCESSING 1 | Fig. 1c, App. A4 |
| P-10 | Is unprocessed data shown next to processed data for the headline results? | C-PROCESSING 2 | Figs. 1c, 3 |
| P-11 | Do the headline features survive reasonable processing choices (smoothing window for rd)? | C-PROCESSING 3 | Fig. 5a |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? (No tier-3 claims in this paper.) | C-EVIDENCE 1 | n/a |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Figs. 3–8 |
| P-14 | Does each concluding statement trace to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-15 | Is any value beyond an established limit or best reported value left unremarked? | C-EVIDENCE 4 | gains, Ic |
| P-16 | Are the same samples and values given consistently everywhere? | C-CONSISTENCY 1 | Abstract vs text; Devices A/B |
| P-17 | Can quoted numbers be recomputed from the reported inputs? | C-CONSISTENCY 2 | PH, gains, Ic, RT·A |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | all figures |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 4, 6, 8 |
| P-20 | Is the unit of replication stated, and the number of independent samples? | C-STATISTICS 1 | Figs. 3–8 |
| P-21 | Are effect sizes given with uncertainties and conclusions worded to match? | C-STATISTICS 2 | gains |
| P-22 | Are exclusions, example selection and the number of measured points disclosed? | C-STATISTICS 3 | Figs. 3, 4, 5b, 8 |
| P-23 | Is the scatter consistent with the stated measurement (not too small, not too large)? | C-STATISTICS 4 | Figs. 3–5, 7 |

Ad hoc items (each names a benchmark source; sources were opened in this run).

| Id | Question | Technique | Benchmark | Where |
|---|---|---|---|---|
| P-24 | Is the amplifier characterized by the figures of merit the proposal it implements specifies: gain, 1 dB compression, harmonic distortion, input-referred noise, bandwidth, thermal load? | T3 | [24] Trupiano et al., arXiv:2603.23400 (C-001) | Sec. II, Fig. 5 |
| P-25 | Is the gain defined at a clear input and output, as in the proposal (GV = |rd|/(|rd| − RL) for a junction in series with a load), and is the output voltage measured and not only inferred? | T3 | [24] (C-001) | Eq. 1, App. A4 |
| P-26 | Is the hot-electrode temperature estimated or fitted from the tunnelling model (Eq. B1) and compared with the measured heated characteristic? | T2 | [14] Marchegiani et al., PRL 124, 106801 (C-002) | p. 3, App. A3, B |
| P-27 | Is the total power dissipated by the amplifier and its bias circuit given, and not only the power delivered to the hot electrode? | T2 | [24] (C-001, which gives "~1 nW" as the thermal load estimate) | p. 5 |
| P-28 | Do the gap values derived from the sum-gap and matching-peak voltages follow from Eq. B2 and the stated fit, with the field used stated? | T1 | [14] (C-002) | Fig. 2, App. B |

## Part B: Reference triage

The paper's argument leans on: [24] (theoretical proposal, gain formula, parameters, RC cutoff), [14] and [15] (theory of the nonlinear bipolar effect and its requirement of a hotter larger-gap electrode), [17] (gap-ratio range; earlier experiments), [25] (S/I/NS configuration), [19] (Cu trap), [10] (SINIS amplifier, background). Record checks used Crossref and the arXiv API (`verify_citations.py`): 24 of the 24 references with an identifier matched (first author, year, title). References [7] (book) and [26] (book) have no identifier and were not checked. No correction, expression of concern or retraction was reported for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] arXiv:2603.23400 | theoretical basis of the amplifier; source of Eq. 1/A4–A6, of the 0.5 gap ratio, of the RC cutoff | Sec. I (p. 2), p. 3, p. 5, App. A4, B | matches | none found | high |
| [14] Marchegiani et al., PRL 124, 106801 | theoretical basis of the bipolar effect; hot electrode must have the larger gap; Eq. B1 | Sec. I, App. B | matches | none found | high |
| [17] Germanese et al., Nat. Nanotechnol. 17, 1084 | gap-ratio range for optimal performance; earlier bipolar experiments | Sec. I, p. 3 | matches | none found | high |
| [25] Hijano et al., APL 122, 242603 | S/I/NS configuration | p. 2 | matches | none found | medium |
| [19] Antola et al., arXiv:2611.33041 | Cu quasiparticle trap and thermal anchoring; multistability | p. 2, p. 3 | matches | none found | medium |
| [15] Marchegiani et al., PRB 101, 214509 | theory of the bipolar effect | Sec. I | matches | none found | medium |
| [10] Trupiano et al., PR Applied 25, 034087 | alternative thermally controlled amplifier (background) | Sec. I | matches | none found | low |
| [1] Curry et al., Sci. Rep. 9, 16976 | basis for the claim that mixing-chamber amplifiers are limited by cooling power | Sec. I | matches | none found | low |

Background, low priority (one line): [2]–[9], [11]–[13], [16], [18], [20]–[23], [26] — records match where checkable ([7] and [26] are books and not checked); no notices.

Incomplete or placeholder citations in the text: none found. Every bracketed number has an entry.

Relevant work not cited: I name none. A limited web search found no earlier experimental demonstration of voltage amplification driven by bipolar superconducting thermoelectricity; it did find reports of negative-resistance quasiparticle SIS amplifiers driven by a DC bias, which I did not open and do not use as a source.
