# 01 Checklist and reference triage

## Part A: Checklist

Techniques: quasi-static I-V sweeps with sinh fitting; electroforming classification; pulse switching and relaxation; wafer-scale database and storage benchmark.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available with an identifier? | C-AVAILABILITY | p. 10 |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY | p. 10, S4 |
| P-3 | Are values consistent across sections, tables and figures? | C-CONSISTENCY | all |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | S5, S6 |
| P-5 | Do figures and keys show what the text says? | C-CONSISTENCY | Fig. 4 |
| P-6 | Is there a control where an effect should vanish (noise, shorts, opens)? | C-CONTROLS | S4, S5 |
| P-7 | Are ordinary alternatives tested? | C-CONTROLS | S5 |
| P-8 | Is every processing step described? | C-PROCESSING | S4, S5 |
| P-9 | Do results survive other thresholds and windows? | C-PROCESSING | S5 |
| P-10 | Are independent units (wafers, devices) stated? | C-STATISTICS | S5 |
| P-11 | Are exclusions disclosed with numbers? | C-STATISTICS | p. 6, S5 |
| P-12 | Are uncertainties and calibration of resistance given? | C-UNCERTAINTY | methods |
| P-13 | Is evidence proportionate to conclusions? | C-EVIDENCE | p. 7 |
| P-14 | Is electroforming identified against an independent state measure? | ad hoc; unverified judgement, after recommended practice [C-003] | S4.1, S5.1 |
| P-15 | Are failed (shorted, stuck) devices screened and counted, with yield? | ad hoc; unverified judgement [C-003] | S5 |
| P-16 | Is the read bias matched to the benchmarking method? | ad hoc; [C-001] | p. 3 |
| P-17 | Are fitted parameters identifiable over the fit window? | ad hoc; unverified judgement | S4.2 |
| P-18 | Is the resistance noise floor given for switching and relaxation magnitudes? | ad hoc; unverified judgement | S5.4, S5.5 |
| P-19 | Are benchmarks repeated, with cache state stated? | ad hoc; unverified judgement | S6 |

No core card was dropped whole; blinding and randomization items do not apply to this data descriptor.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] | basis of protocol; source of 0.2 V read bias | pp. 1, 3, 7 | matches | none reported | high |
| [20] | basis of sinh form | pp. 3, 22 | matches | none reported | medium |
| [22] | basis of sinh form and switching model | pp. 3, 4, 22 | matches | none reported | medium |
| [21] | basis of sinh form | p. 3 | matches | none reported | low |
| [27] | switching-uncertainty method | pp. 4, 25 | matches | none reported | medium |
| [28] | volatility model (Eq. S3) | pp. 4, 27 | not checked (no identifier obtained) | not checked | medium |
| [12] | reporting practice | pp. 1, 2, 21 | matches | none reported | medium |
| [19] | instrument user guide | pp. 3, 19 | not checked (host unreachable) | not checked | medium |

Background, low priority: [1]-[11], [13], [15]-[18], [23]-[26], [29]-[57]. Records looked up: [2] (matches; an erratum is on the record, doi:10.1038/nature08166; background only), [3], [13], [38] (match). The others were not checked (no identifier in the paper).

Placeholder or incomplete citations: none seen. Uncited work: none named.
