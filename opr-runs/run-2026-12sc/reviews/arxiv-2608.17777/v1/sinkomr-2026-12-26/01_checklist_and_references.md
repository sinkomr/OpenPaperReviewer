# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 10 |
| P-2 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | Figs. 6, 8-10 |
| P-3 | Are uncertainties and constants carried into derived quantities? | C-UNCERTAINTY | Eqs. 11-13 |
| P-4 | Are the calibrations described well enough to repeat? | C-UNCERTAINTY | Sec. II C |
| P-5 | Is there a control or null case? | C-CONTROLS | Fermi-liquid window, zero strain |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. IV A-C |
| P-7 | Is each processing step described with parameters? | C-PROCESSING | Eq. 5, SG filter |
| P-8 | Are unprocessed data shown or available? | C-PROCESSING | Figs. 4, 5a |
| P-9 | Do features survive reasonable processing choices? | C-PROCESSING | Figs. 8-10 |
| P-10 | Is the evidence proportionate for tier-3 claims? | C-EVIDENCE | second transition |
| P-11 | Do independent lines of evidence support headlines? | C-EVIDENCE | entropy, c |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE | Abstract, Sec. V |
| P-13 | Are values consistent everywhere and recomputable? | C-CONSISTENCY | all |
| P-14 | Do figures show what the text says, with units? | C-CONSISTENCY | Figs. 5-9 |
| P-15 | Is the number of samples stated? | C-STATISTICS | Sec. II A |
| P-16 | Is scatter in keeping with the quoted noise; are guides and curves marked? | C-STATISTICS | Fig. 10 |
| P-17 | Is the a.c. ECE measurement shown to be in the claimed frequency regime (amplitude against frequency at representative T and strain)? Benchmarks: Ikeda et al. [14] (C-004), Straquadine et al. [15] (C-003) | ad hoc | Sec. II B |
| P-18 | Is the thermal link k measured under the same conditions as the oscillation, and is the absolute amplitude convention stated? Benchmark: unverified judgement | ad hoc | Sec. II C |
| P-19 | Is the absolute scale tied to a stated independent constant (here the elastic-constant temperature derivative)? Benchmark: Li et al. [12] Methods (C-001) | ad hoc | Eq. 9-11 |
| P-20 | Are second-order transitions judged with the Ehrenfest relation, including the strain-independent case? Benchmark: thermodynamic identity, unverified judgement | ad hoc | Sec. IV A-B |

Techniques given ad hoc items: a.c. elastocaloric measurement and its calibration; entropy and specific-heat reconstruction. No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 13 entries with DOIs and on the data DOI. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Li et al., Nature 2022 | method and calibration basis; comparison; theory | Secs. I, II, III C, IV | matches | none found | high |
| [21] Li et al., PNAS 2021 | comparison benchmark; support for "no further transition" | Secs. III, IV B, IV C | matches | none found | high |
| [16] Grinenko et al., Nat. Phys. 2021 | muon-spin transition and magnetic phase | Secs. I, IV | matches | none found | high |
| [15] Straquadine et al., 2020 | basis of frequency-response argument | Sec. II B | matches | none found | medium |
| [14] Ikeda et al., 2019 | a.c. ECE technique | Sec. I | matches | none found | medium |
| [22] Li et al., 2020 | setup | Sec. II A | matches | none found | low |
| [27] data set | data availability | p. 10 | not found (DOI returns 404) | none | medium |

Background, low priority, records match: [11], [17], [18], [19], [20], [23], [25]. Not checked (not central, not looked up by identifier): [1]-[10], [13], [24] (a footnote), [26] (a footnote).

Incomplete citations: Ref. [27] reads "See DOI: ," before the link.

Relevant work not cited: none named; no specific source found that a reader would need.
