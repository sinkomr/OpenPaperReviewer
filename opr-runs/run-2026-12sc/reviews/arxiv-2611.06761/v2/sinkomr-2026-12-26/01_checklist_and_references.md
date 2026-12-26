# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (a) VTS noise calibration in frequency-translating mode, (b) true-gain measurement of a TWPA against a through line, (c) magnetic-field tests, (d) readout requirements of a sub-GHz haloscope. Ad hoc items were written for all four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY 2 | Sec. IV, V |
| P-3 | Does each reported quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | gain, noise |
| P-4 | Are calibration and model uncertainties, including correlated ones, carried through? | C-UNCERTAINTY 2 | Sec. V |
| P-5 | Is each instrument's calibration described? | C-UNCERTAINTY 3 | thermometer, analyzer, VNA |
| P-6 | Is there a comparison where the claimed effect is absent (field, circulator, pump off)? | C-CONTROLS 1 | Secs. IV |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | noise above SQL, 365 MHz feature |
| P-8 | Is every processing step (binning, composite selection, fit) described? | C-PROCESSING 1 | Figs. 1, 3, 6, 7 |
| P-9 | Is raw data shown for the headline results? | C-PROCESSING 2 | Figs. 1, 3, 7 |
| P-10 | Is each abstract and conclusion statement matched by a result of the same scope? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-11 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE 2 | noise |
| P-12 | Do values agree between text, captions and figures? | C-CONSISTENCY 1 | gain, noise bands |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | occupations, ripple period, Friis |
| P-14 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1, 3, 6 |
| P-15 | Is the number of repetitions and devices stated? | C-STATISTICS 1 | drift, reproducibility |
| P-16 | Does the scatter fit the stated uncertainty? | C-STATISTICS 4 | Fig. 7 |
| P-17 | Is loss between the calibration source and the amplifier input measured or bounded? | ad hoc (a); Malnou et al., arXiv:2312.14900 | Sec. IV |
| P-18 | Are the signal and idler gains at which noise was measured stated, and is follow-on noise shown to be negligible there? | ad hoc (a); Malnou et al., arXiv:2312.14900 | Sec. IV D |
| P-19 | Are thermal gradients and residual photons from warmer stages at the source bounded? | ad hoc (a); Malnou et al., arXiv:2312.14900 | VTS |
| P-20 | Is the gain reference measured in an equivalent line, and is the gain kind (on/off, true) stated? | ad hoc (b); Howe et al., arXiv:2507.07706 | Sec. III B |
| P-21 | Is field resilience stated with the field strength, orientation and cooling history, and measured with gain and noise? | ad hoc (c); Janssen et al., arXiv:2509.15043 | Sec. IV D 3 |
| P-22 | Is the readout-noise target derived for the frequencies and temperature of the experiment, separating cavity temperature from amplifier noise? | ad hoc (d); Chakrabarty et al., arXiv:2303.07116 | Fig. 6 |

Dropped: C-CONTROLS 2 (blinding), C-CONSISTENCY 4 (no panels presented as separate measurements look repeated; checked in passing), C-STATISTICS 2 and 3 (no significance testing), C-EVIDENCE 1 (no tier-3 claim), C-EVIDENCE 4 (no value beyond an established limit: all noise values are above the SQL), C-PROCESSING 3 folded into P-8.

## Part B: Reference triage

Record checks by `verify_citations.py` for references with an arXiv id or DOI (year differences between preprint and journal account for the script's mismatches on [39], [40], [41], [43]; [80] is listed under a collaboration name).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [41] Faramarzi 2025 | basis of device and method; comparison (compression) | pp. 1, 3, 4, 6 | matches (arXiv) | none | high |
| [39] Chakrabarty 2024 | source of the 150 mK target behind the DFSZ statement | footnote 87 | matches (arXiv) | none | high |
| [18] Howe 2026 | comparison (gain and ripple, shielding), Eq. (4) | pp. 3, 4, 8 | matches (DOI) | correction, 2026-06-01, on the publisher record; content not read | medium |
| [19] Janssen 2026, [20] Boutan 2026 | support for field resilience | pp. 1, 3 | matches | none | medium |
| [23] Oakes 2023 | source of JPA numbers | p. 1 | matches (DOI) | none | medium |
| [43] Malnou 2024 | method | pp. 2, 5 | matches (arXiv) | none | medium |
| [16] Eom 2012 | source of pump-power comparison | pp. 1, 3 | matches (arXiv) | none | medium |

Background, low priority: all other entries. [15], [27], [40], [42], [63], [93] match their arXiv records; the rest were not checked (no identifier given in the list).

Incomplete or placeholder citations: none found. Reference [18] is cited for a "Table V" that the arXiv version does not contain (see ref_18).

Relevant work not cited: none that the review can name with confidence.
