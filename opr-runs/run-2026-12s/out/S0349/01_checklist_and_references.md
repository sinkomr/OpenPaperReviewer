# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: homodyne spin noise spectroscopy with multi-component line-shape fitting; Arrhenius analysis of linewidths with a hyperfine/localization estimate; forward/back-scattering depth inference. Ad hoc items are written for all three. No core card was dropped. No user items.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data and analysis code available or described well enough to repeat? | whole paper |
| P-2 | C-UNCERTAINTY | Are uncertainties stated, explained and propagated? | Tables I, II; Figs. 3–8 |
| P-3 | C-UNCERTAINTY | Are field, frequency and power calibrations described? | Sec. II; Figs. 3, 8 |
| P-4 | C-CONTROLS | Are ordinary alternatives tested by measurement? | Secs. V–VII |
| P-5 | C-CONTROLS | Were analysis choices protected against expectation? | fits |
| P-6 | C-PROCESSING | Is every processing step (normalisation, fitting, fixed parameters) described? | Secs. III–VII |
| P-7 | C-PROCESSING | Do the results survive other fit choices? | Figs. 2, 4–8 |
| P-8 | C-EVIDENCE | Is the evidence proportionate to each claim, and are conclusions no stronger than results? | abstract, IX |
| P-9 | C-EVIDENCE | Do independent measurements support each headline claim? | headline claims |
| P-10 | C-CONSISTENCY | Are samples, values and conditions the same everywhere and recomputable? | whole paper |
| P-11 | C-STATISTICS | How many independent samples, spots and repeats? | Sec. II |
| P-12 | ad hoc, unverified judgement | Are Gaussian (nuclear field) and Lorentzian widths determined from the line shape, not assumed? | Secs. III, VI |
| P-13 | ad hoc, unverified judgement | Is the activation prefactor constrained, or fixed and said to be? | Eq. (5), Table I |
| P-14 | ad hoc, unverified judgement | Is the depth model checked against measured absorption at the probe energies, including back-face reflection? | Sec. VII |
| P-15 | ad hoc, unverified judgement | Is the non-perturbative regime shown (area linear in power, width independent of power)? | Sec. V |

## Part B: Reference triage

Record checks were made by Crossref lookup and `verify_citations.py` for the references in the table below.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [3] | hyperfine constant; HF stronger for holes; power dependence | II, IV–VI | matches | high |
| [4] | two hole groups; comparison with Hanle; HF constant | I, III, VI, VIII | matches | high |
| [5] | energy dependence of T2* | IV | matches | medium |
| [6] | HF constant; hole localization in films | I, VI, VIII | matches | medium |
| [7] | prior SN on MAPbI3, DP interpretation | I | matches | medium |
| [9] | DP inactive in orthorhombic MAPbI3 | I | matches | medium |
| [19] | prior SN on perovskites | I | matches | medium |
| [28] | hopping model, Eq. (5), Eq. (7) | VI | matches | high |
| [29] | literature g-factor ranges | III | matches | medium |
| [33] | faster fading of electron signal with T | VI | matches | medium |
| [40] | absorption varies by a factor of 100 | VII | matches | high |

Other references ([1], [2], [8], [10]–[18], [20]–[27], [30]–[32], [34]–[39]): background or method support, low priority, record not checked except [14], [16], [36] (found, matching).

- Placeholder or incomplete citations: [19] has no year in the list.
- Uncited relevant work: none that can be named with confidence.
