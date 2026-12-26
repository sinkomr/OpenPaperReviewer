# Checklist and reference triage

## A. Checklist

Techniques: VNA S-parameter spectroscopy, cavity-magnonics coupled-mode/input-output fitting (ad hoc items written), COMSOL finite-element simulation (ad hoc item), magnetic-field sweep.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, with an identifier? | C-AVAILABILITY | p.9 |
| P-2 | Is the analysis/fitting described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p.3, p.6-8 |
| P-3 | Do fitted couplings, J, modulation and delay carry uncertainties? | C-UNCERTAINTY | p.2-8 |
| P-4 | Is the VNA and field calibration described? | C-UNCERTAINTY | p.9 |
| P-5 | Is there a control in which the remote magnon signature should vanish, and are direct or leakage paths excluded? | C-CONTROLS | Figs. 3, 4, S7 |
| P-6 | Are the background subtraction, magnon-free reference and phase derivative described? | C-PROCESSING | Fig. 4 |
| P-7 | Is each conclusion in abstract and summary tied to a result, no stronger than it? | C-EVIDENCE | p.1, p.8-9 |
| P-8 | Do values agree between text, figures and supplement? | C-CONSISTENCY | throughout |
| P-9 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY | p.2-8 |
| P-10 | Do figures and captions show what the text says? | C-CONSISTENCY | all figures |
| P-11 | How many assemblies, positions or repeats stand behind each trend? | C-STATISTICS | Figs. 1-4 |
| P-12 | Is the coupling regime established from g against both linewidths? | ad hoc (Zhang et al., doi:10.1103/PhysRevLett.113.156401) | p.4-8 |
| P-13 | Are mode frequencies extracted from a model fit rather than dip positions when modes overlap? | ad hoc (Probst et al., doi:10.1063/1.4907935, on fitting complex scattering data) | Fig. 1, S6 |
| P-14 | Does the coupled-mode model, with the measured parameters, reproduce the measured spectra quantitatively? | ad hoc (Zhang et al., Eq. 3 comparison, doi:10.1103/PhysRevLett.113.156401) | S2, S8, Fig. 4 |
| P-15 | Is the simulation compared with measurement on the same parameter set and quantitatively? | ad hoc (unverified judgement) | S5, S6 |

Core-card items dropped: blinding/randomisation (C-CONTROLS 2), sample-size power and significance thresholds (C-STATISTICS 2), image duplication (no sign of repeated panels was looked for beyond visual inspection).

## B. Reference triage

Record checks were run with `verify_citations.py` on every reference with a DOI or arXiv id.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 15 Smith et al. (arXiv 2510.16163 opened) | theory basis; same three-mode structure; prior two-resonator device | p.4, p.6, p.8, S9 | matches | high |
| 3 Zhang et al. | background on polaritons; benchmark for coupling regimes | p.1 | matches | high (benchmark) |
| 25 Kurs et al. | basis of wireless energy transfer | p.1-2 | lookup failed (HTTP 429) | medium |
| 33 Probst et al. | method for bare-ring fits | p.3 | matches | medium |
| 4 Huebl et al. | cooperativity definition | p.4 | matches | low |
| 29 Li et al. (arXiv 2201.05937 opened) | comparison: remote coupling via shared resonator | p.1 | matches | medium |
| 30, 31, 32 | comparison: remote coupling by guided waves | p.1 | matches | medium |
| 39 Serha et al. | long storage time | p.8 | matches | low |

Background, low priority (records match where an identifier exists): 2 (flag is surname formatting only, "Rameshti" vs "Zare Rameshti"), 6, 8-14, 16, 18, 22, 24, 26-28, 34, 36, 38, 43. No identifier given, not checked: 1, 5, 7, 17, 19-21, 23, 35, 37, 40-42, 44, 45. No notices reported.

Incomplete or placeholder citations: "Data availability ... DOI TBC" (p.9). Ref. 45 appears in the list but no citing sentence was found in the extracted text.

Relevant work not cited: none that could be named with confidence.
