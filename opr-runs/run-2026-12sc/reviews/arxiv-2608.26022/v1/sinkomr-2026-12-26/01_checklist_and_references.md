# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) dV/dI current-bias sweeps to extract critical currents and diode efficiency; (ii) out-of-plane and in-plane field protocols; (iii) device engineering by oxidation and etching, and Ti substitution. Ad hoc items are written for all three. All seven core cards apply.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data and analysis available? | C-AVAILABILITY | p.9 |
| P-2 | Uncertainty on eta and Ic, and how obtained? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | A control where the effect should be absent, shown absent? | C-CONTROLS | pristine, Ti devices |
| P-4 | Ordinary alternatives tested by measurement? | C-CONTROLS | Discussion |
| P-5 | Processing (onset criterion) described and robust? | C-PROCESSING | Eq. 1 |
| P-6 | Evidence proportionate to tier-3 claims; more than one independent line? | C-EVIDENCE | abstract |
| P-7 | Same samples, labels and values everywhere? | C-CONSISTENCY | all |
| P-8 | Number of independent units and sweeps; scatter against effect size? | C-STATISTICS | Figs. 3, 4 |
| P-9 | Are switching-current distributions for each polarity measured, so that a polarity difference is separated from ramp-to-ramp scatter? Benchmark: switching currents are random variables with a distribution (C-010). | ad hoc (i) | Figs. 3, S6-S9 |
| P-10 | Is the AC excitation small compared with the onset current and with the differences claimed? Benchmark: unverified judgement (a lock-in dV/dI averages over the AC amplitude). | ad hoc (i) | Fig. 2, S3 |
| P-11 | Are Joule heating and sweep order excluded (reversed order, pulsed bias, rate dependence)? Benchmark: C-003 reports these checks. | ad hoc (i) | Methods |
| P-12 | Is residual and trapped flux controlled for zero-field diode claims? Benchmark: C-001, C-002 describe such procedures. | ad hoc (ii) | Figs. 2-4 |
| P-13 | Is vortex-related nonreciprocity (surface barrier, screening current) tested? Benchmark: C-005. | ad hoc (ii) | Fig. 4, S10 |
| P-14 | Does field training show memory after the field is removed? Benchmark: C-002. | ad hoc (ii) | S8, S9 |
| P-15 | Does the chemical control change only the variable it is meant to test? Benchmark: C-007. | ad hoc (iii) | S13, S14 |

## Part B: Reference triage

Record checks were run with verify_citations.py on the 53 references with a DOI (all of the list except 39 and 55, which were looked up separately). All match except: ref 33 (year cited 2023, record 2022, the online year; cosmetic). One lookup first failed because this review had typed the DOI of ref 12 wrongly; the corrected DOI matches. Notices: refs 10 and 16 carry published corrections (10.1038/s41563-022-01340-z; 10.1038/s42005-023-01448-x); no claim leans on either alone.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 39 Ge et al. | Prior zero-field SDE and field training in CsV3Sb5; cited only inside a CDW block citation | p.3 (24-39) | found as arXiv:2506.04601 | high |
| 17 Le et al. | Prior zero-field SDE in CsV3Sb5 | p.3 | matches | high |
| 34 Saykin et al. | Cited as support for normal-state TRS breaking | p.8 | matches | high |
| 31 Xu et al., 29 Mielke et al. | Support for normal-state TRS breaking | p.3, p.8 | match | medium |
| 3 Nadeem et al. | Symmetry relation (P x B).I | p.3, p.7 | matches | medium |
| 55 Wu et al. | CDW suppression at x = 0.24 | p.6, S13 | matches (Crossref) | high |

Background, low priority (records match): 1, 2, 4-16, 18-28, 30, 32, 33, 35-38, 40-54.

Incomplete or placeholder citations: none found.

Relevant work not cited: W. Zhang et al., arXiv:2605.29665 (zero-field SDE in hBN-encapsulated CsV3Sb5 flakes below about 100 nm); Hou et al. (ref 8) is cited only generically although it describes the vortex edge-barrier diode mechanism (C-005).
