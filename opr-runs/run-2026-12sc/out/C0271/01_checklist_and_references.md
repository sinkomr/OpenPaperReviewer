# Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: PJVS differential comparison, QHR comparison through a CCC, PJVS-QHR current generation, cryogenic magnetic and microwave shielding. Ad hoc items are written for each.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is that said? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Does each reported quantity carry an uncertainty with components? | C-UNCERTAINTY | Tables 1-3 |
| P-4 | Are calibrations and their uncertainties carried through? | C-UNCERTAINTY | Methods |
| P-5 | Is there a standalone or magnet-off / microwave-off comparison for "no degradation"? | C-CONTROLS | pp. 5-7 |
| P-6 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS | pp. 5-7 |
| P-7 | Are processing steps (smoothing, averaging) described? | C-PROCESSING | ED Figs. 3, 4 |
| P-8 | Is evidence shown for each abstract and conclusion statement, at the stated strength? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values, units and conditions agree across the paper? | C-CONSISTENCY | whole paper |
| P-10 | Can quoted numbers be recomputed? | C-CONSISTENCY | tables, figures |
| P-11 | Are numbers of readings and independent runs stated? | C-STATISTICS | Methods |
| P-12 | Is the scatter consistent with the error bars? | C-STATISTICS | ED Fig. 4 |
| P-13 | PJVS: are quantization margins (flat spots) shown under the operating conditions of the comparison? | ad hoc (unverified judgement; method named in the paper's ref. [121], not opened) | p. 10 |
| P-14 | QHR: are contact resistance, longitudinal resistivity on both sides, and measurement current reported? | ad hoc; benchmark: Delahaye and Jeckelmann guidelines [C-006] and the graphene companion guide [C-007] | pp. 6, 10 |
| P-15 | Current source: is the generated current compared with its calculated value? | ad hoc; benchmark: Djordjevic et al. [C-002] | p. 7 |
| P-16 | Microwave leakage: is the QHR measured with the microwave bias off and on? | ad hoc; benchmark: Rodenbach et al. [C-001] | pp. 5-6 |
| P-17 | Shielding: is the absolute residual field at the chip measured, not only computed or its change? | ad hoc (unverified judgement: a SQUID reads flux changes) | pp. 5-6, ED Fig. 1 |

Dropped: nothing wholly. Randomization and blinding (C-CONTROLS 2) and image duplication (C-CONSISTENCY 4) do not apply.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [97] Djordjevic 2025 | basis of the current method; benchmark | pp. 2, 3, 7 | matches | none found | high |
| [100] Rodenbach 2025 | main prior work; comparison | pp. 3, 5 | matches | none found | high |
| [99] Hohls 2012 | prior work | p. 3 | matches | none found | medium |
| [69-86], in particular [74] Ribeiro-Palau 2015 | graphene QHR performance | p. 2 | matches ([74]) | none found | medium |
| [101-103], in particular [101] Patel 2024 | QAHR accuracy | p. 3 | matches ([101]) | none found | medium |
| [63-68], [64] Jeckelmann 2001 | GaAs operating conditions | p. 2 | matches ([64]) | none found | medium |
| [9-12] | Ohm's-law current schemes | p. 2 | matches ([10]) | none found | low |
| [98] Poirier 2025 | motivation | p. 2 | matches | none found | low |
| [50] | PJVS drive system | p. 10 | not checked (no identifier given) | - | low |
| [121] | flat-spot method | p. 10 | not checked (no identifier given) | - | low |

Background, low priority, not checked (no identifier in the list): [1-3, 5-8, 13-62, 65-73, 75-86, 87-96, 102-120]. Records for [4] and [91] match.

- Placeholder citations: none found in the text.
- Relevant work not cited: none that the review can name from a source opened in this run. The 2026 CCEM companion guide for graphene QHR measurements [C-007] would be a natural citation for the resistance measurement.
