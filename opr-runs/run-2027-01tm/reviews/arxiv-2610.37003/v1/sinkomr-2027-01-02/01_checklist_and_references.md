# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: second-harmonic (non-reciprocal) transport; magnetometry; DFT band structure. Ad hoc items were written for second-harmonic transport (P-6 to P-8, P-14), symmetry (P-9) and DFT (P-10).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the scatter consistent with the stated measurement noise? | C-STATISTICS | Figs. 2, 3 |
| P-2 | Are error bars defined and uncertainties stated? | C-UNCERTAINTY | Fig. 3, p.9 |
| P-3 | Is the number of devices stated, and is there replication or an independent technique? | C-STATISTICS, C-EVIDENCE | whole paper |
| P-4 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations, and do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-5 | Do derived numbers recompute from the plotted values? | C-CONSISTENCY | Eq. (4) |
| P-6 | Are Joule-heating and thermoelectric second-harmonic voltages that are odd in the order parameter excluded? | ad hoc; benchmark C-005 | Methods, Figs. 2, 3 |
| P-7 | Are there control geometries or nulls (orthogonal current, second contact pair, frequency)? | C-CONTROLS; ad hoc; benchmark C-005 (control samples) | Fig. 2 |
| P-8 | Is the signal separated from magnetization-proportional terms? | ad hoc; benchmark C-005 | Fig. 2 |
| P-9 | Does symmetry allow the measured tensor component, and forbid it in the null phases? | ad hoc; benchmark C-009 | p.7-8 |
| P-10 | Are DFT inputs given (U, moments, structure), and is a transport coefficient computed? | ad hoc; unverified judgement | Fig. 4 |
| P-11 | Is the cross-material comparison made on a stated, like-for-like normalization and basis? | ad hoc; benchmark C-003 | p.9 |
| P-12 | Do any values exceed established benchmarks, and is that addressed? | C-EVIDENCE | p.9 |
| P-13 | Do citations used for prior results report them under the stated conditions, and is prior work covered? | C-EVIDENCE | p.4, p.9 |
| P-14 | Is the processing (anti-symmetrization) described, and is raw data shown? | C-PROCESSING | p.14 |
| P-15 | Are values consistent between text, captions and figures? | C-CONSISTENCY | whole paper |
| P-16 | Are data and code available? | C-AVAILABILITY | p.14 |

Dropped core items: protection against expectation (randomization or blinding) and separate-measurement duplication beyond what P-15 covers (no repeated panels were seen).

## Part B: Reference triage

Record checks: `verify_citations.py` on all 42 references by DOI (DOIs found by bibliographic search; the paper prints none).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | theory basis | p.3, 8, 9 | matches | none reported | high |
| [15] | source of magnetic state and symmetry | p.3-6, 9 | matches | none reported | high |
| [16] | magnetic structure | p.3-5, 8 | matches | none reported | medium |
| [25] | support for zero-field ferromagnet diode | p.4, 6, 8 | mismatch: year printed 2019, record 2016 (2019 is an erratum, PRL 122, 159903) | erratum exists | high |
| [26] | same | p.4, 6, 8 | matches | none reported | high |
| [27], [28] | theory of SOC-free non-reciprocity | p.4, 9 | match | none reported | medium |
| [33], [34] | benchmark numbers for the headline comparison | p.7, 9 | match | none reported | high |
| [35]-[37] | prior zero-field non-reciprocity | p.9 | match | none reported | high ([37]) / medium |

Background, low priority (records matched unless noted): [1]-[8], [10]-[14], [17]-[24], [29]-[32], [38]-[42]. Notes: [5] first page printed 215, record 212; [24] has a published correction (doi:10.1073/pnas.2502291122; content not read; no claim here leans on [24]); [41] year printed 1997, record 1996; [42] page printed 17593, record 17953.

Incomplete or placeholder citations: none seen.

Relevant uncited work: none identified that the review relies on.
