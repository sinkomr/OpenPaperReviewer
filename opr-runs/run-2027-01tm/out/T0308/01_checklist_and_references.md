# Phase 1: checklist and reference triage

## Part A: Checklist

All seven core cards apply. Techniques with ad hoc items: helicity-resolved transient reflectance (AP spectroscopy), optical excitation of moiré ferromagnets, exact diagonalization.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | Data statement |
| P-2 | Do switching fields, fields, ν and θ carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2, 3; Methods 2, 3 |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | ν = −2, −4/5, D3, D4 |
| P-4 | Are alternatives to the FTI tested by measurement? | C-CONTROLS | Discussion |
| P-5 | Is every processing step described and are zeros or exclusions visible? | C-PROCESSING | Methods 6 |
| P-6 | Is the evidence strong enough for a tier-3 claim, with independent methods? | C-EVIDENCE | H1, H5, H7 |
| P-7 | Do abstract, text, figures and methods agree? | C-CONSISTENCY | whole paper |
| P-8 | Are replicates and sweep selection stated? | C-STATISTICS | Figs. 2, 3 |
| P-9 | Does a non-polarized state give equal, finite AP response in both helicities? | ad hoc (AP spectroscopy; benchmark: ED Fig. 10 of the paper, unverified judgement) | Fig. 2 |
| P-10 | Is the probe power below thresholds for optical spin orientation in tMoTe2? | ad hoc (C-006, C-007) | Methods 7 |
| P-11 | Is the transient signal shown to scale with the equilibrium oscillator strength (saturation)? | ad hoc (unverified judgement) | Methods 6 |
| P-12 | Do ED conclusions survive changes of size, band truncation and interaction? | ad hoc (C-004) | Fig. 4 |
| P-13 | Is an FTI found at physical intervalley interaction? | ad hoc (C-004) | Fig. 4c |

Dropped: none. Items within core cards on randomization and blinding are not applicable to this kind of experiment.

## Part B: Reference triage

Record lookups were run with verify_citations.py on references with identifiers.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] | basis of method | p. 2-3 | matches | correction (10.1038/s41586-026-10717-y): field stated in ED captions | high |
| [13] | support: resistive state at −4/3 | p. 2, 11 | matches (title differs slightly) | none | high |
| [14] | same | p. 2, 11 | matches | none | high |
| [16] | theory basis for FTI and its stabilization | p. 2, 9 | matches | none | high |
| [22], [23], [27] | optical selection rules; optical switching | p. 3, 7, 17 | [23] year 2026 in record, 2025 cited; [27] no identifier, read on arXiv | none found | high ([23], [27]); medium ([22]) |
| [25] | field-induced transitions at ν = −2 | p. 9 | matches | none | medium |
| [35] | QSH at −2 and FQSH at −3 | p. 9 | matches | none | medium |
| [52] | universal magnetic phases near −3 | p. 9 | not checked (no identifier) | not checked | low |
| [58] | two-terminal transport | p. 11 | matches | none | medium |
| [59], [60] | AP oscillator strength analysis | p. 16 | [59] matches; [60] not checked | none | medium |
| [65] | data | p. 32 | not found in Crossref; DataCite host not reachable | not checked | medium |

Background, low priority (records of [1]-[4], [24], [53] match; others without identifiers not checked): [5]-[11], [15], [17]-[21], [24], [26], [28]-[34], [36]-[51], [53]-[57], [61]-[64].

Incomplete citations: [43] and [54] are the same paper listed twice.

Uncited work: none named.
