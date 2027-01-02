# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: switching-current diode measurement in a vector field; two-channel Ic(T) fitting.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and carried into Ic, ΔIc, Q and fit parameters? | C-UNCERTAINTY | Figs. 1-5, Table 1 |
| P-3 | Are instruments and field calibrated? | C-UNCERTAINTY | methods |
| P-4 | Is there a configuration where ΔIc should vanish, and does it (B = 0, parallel field)? | C-CONTROLS | Figs. 1-4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretation |
| P-6 | Are processing steps (Ic extraction, extrema picking, Vd) described? | C-PROCESSING | Figs. 2, 5 |
| P-7 | Is the evidence proportionate, and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do text, figures, captions and devices agree? | C-CONSISTENCY | whole paper |
| P-9 | How many repeats and devices stand behind each result? | C-STATISTICS | all figures |
| P-10 | Are extremum values (single-point maxima) above the noise floor? | C-STATISTICS | Figs. 2, 4, 5 |
| P-11 | Is zero-field reciprocity and antisymmetry ΔIc(-B) = -ΔIc(B) shown within noise? Benchmark: C-002. | ad hoc | Figs. 1c, 3, 4 |
| P-12 | Is Cooper-pair momentum from screening currents in the leads considered? Benchmark: C-003. | ad hoc | mechanism |
| P-13 | Does the Ic(T) fit state its equations, free parameters and uncertainties, and is it discriminated from one-channel or long-junction forms? Benchmark: C-001 (single-channel short ballistic form). | ad hoc | Fig. 5a |

No core card dropped (availability, uncertainty, controls, processing, evidence, consistency, statistics all applied). No user concerns (automated run).

## Part B: Reference triage

Records were checked with verify_citations.py on all 37 references: 35 match; [7] is flagged only because the extraction garbled a diacritic (the record is the same work); [31] gives authors (C. Li, Z. Jia, ...) that do not match the record for its title and identifier (first author Wang). [33] repeats [9] with page 277 instead of 1228. Notices on records: [14] has a correction (doi:10.1126/sciadv.adk3281); [16] lists a correction record.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 30 | source of vF, mean free path; Ic near Dirac point | Secs. II.B, II.D | matches | high |
| 9 / 33 | basis of sin(πB/Bd) argument | Sec. II.B | matches ([33] wrong page) | high |
| 27 | Ic maximum near Dirac point; surface-dominated transport | Secs. I, II.B | matches | high |
| 15 | factors setting ΔIc | Sec. II.B | matches | medium |
| 29 | low carrier density of Cd3As2 | Sec. I | matches | medium |
| 34, 36 | anisotropic g-factor | Sec. II.C | matches | medium |
| 14 | harmonics and asymmetry | Sec. I | correction notice | medium |

Other references, background, low priority, records as above: 1-8, 10-13, 16-26, 28, 31 (author mismatch), 32, 35, 37.

Incomplete or placeholder citations: none found.

Relevant work not cited: a zero-field JDE in Cd3As2 asymmetric SQUIDs (arXiv:2406.03598, C-009), the same material and the same effect. The paper does cite [14] (screening-current mechanism) only for harmonics, not as an alternative.
