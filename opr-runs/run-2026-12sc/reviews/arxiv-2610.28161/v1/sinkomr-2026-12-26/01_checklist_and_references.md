# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques given ad hoc items: TES pulse-shape modelling; multi-parameter Bayesian waveform fitting; particle discrimination; NaI scintillation timing. No core card dropped entirely; C-CONTROLS item 2 (blinding) is kept as a note only.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available or described well enough to redo? | C-AVAILABILITY | Sec. 5 |
| P-2 | Do values carry uncertainties that include priors and model assumptions? | C-UNCERTAINTY | Tables 3, 4 |
| P-3 | Is the voltage/temperature and energy calibration described? | C-UNCERTAINTY | Sec. 5 |
| P-4 | Is there a control where light absorption is absent? | C-CONTROLS | Secs. 3–5 |
| P-5 | Are alternatives to each interpretation tested by measurement? | C-CONTROLS | Sec. 5 |
| P-6 | Are processing and fit choices (priors, likelihood, windows) stated and robust? | C-PROCESSING | Sec. 5 |
| P-7 | Is evidence proportional to the claim, with independent lines? | C-EVIDENCE | Abstract, Sec. 6 |
| P-8 | Do abstract and conclusions match the results? | C-EVIDENCE | Abstract, Sec. 6 |
| P-9 | Are values within established limits or earlier measurements (time constants, light fraction)? | C-EVIDENCE | Tables 3, 4 |
| P-10 | Are samples, dimensions and values the same everywhere? | C-CONSISTENCY | Secs. 2–5 |
| P-11 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | Tables 3, 4, Fig. 5 |
| P-12 | Are event numbers, selection and representativeness stated? | C-STATISTICS | Fig. 6 |
| P-13 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS | Fig. 6 |
| P-14 | Is the record long enough to determine each fitted time constant (Pröbst model practice; benchmark: [16], which states the record must cover the decay)? | ad hoc (benchmark C-001) | Sec. 5 |
| P-15 | Are fit residuals shown and simpler models compared, as done for the same detectors earlier? | ad hoc (benchmark C-001) | Fig. 5 |
| P-16 | Is the parameter set identifiable from one sensor waveform (degeneracy analysis)? | ad hoc (unverified judgement; tested by calculation) | Table 2 |
| P-17 | Are particle classes compared at matched energy and signal-to-noise? | ad hoc (unverified judgement) | Fig. 6 |
| P-18 | Is the scintillation emission time of undoped NaI at low temperature accounted for? | ad hoc (benchmark C-004) | Eq. 4.2 |

## Part B: Reference triage
Records were checked with `verify_citations.py` on the 28 references with DOIs. "First author" mismatches arise only from citing a collaboration name.

| Ref | Role | Where | Record | Notice | Priority |
|---|---|---|---|---|---|
| [16] | basis of observations and detector description | p.1–4, 9, 15 | matches (title) | none | high |
| [18] | theoretical basis (Pröbst model) | Sec. 4, App. A | matches (title) | none | medium (paywalled; appendix checked by calculation) |
| [19] | remoTES design | p.2 | matches | none | high |
| [22] | remoTES validation of LY bands | p.4 | matches | a correction notice is on the record | medium |
| [24]–[27] | transmittance curves, emission wavelengths | Fig. 3 | [24] matches; [25]–[27] not checked (no DOI) | – | low |
| [31] | fitting procedure | p.10 | not checked | – | medium |
| [32] | support for frequency dependence of phonon decay | p.13 | matches | none | high |
| [33] | NaI non-proportionality | p.15 | matches | none | medium |

Background, low priority: [1]–[15], [17], [20], [21], [23], [28]–[30]. Records: [1] DOI not found in the registry; [28] registry year 2020 (e-book) against 1997 cited; [20], [21] not checked; the others match by title.

Incomplete citations: [15] has no volume or page; [25] repeats the year. 

Relevant work not cited: heat-channel-only pulse-shape discrimination in scintillating bolometers (Arnaboldi et al., arXiv:1011.5415), expected because the abstract claims a first; cryogenic scintillation timing of NaI (Clark et al., arXiv:2112.11688), expected because τℓ is at the scintillation time scale.
