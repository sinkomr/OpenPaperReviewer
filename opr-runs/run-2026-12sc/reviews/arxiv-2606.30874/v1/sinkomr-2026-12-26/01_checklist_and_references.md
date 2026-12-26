# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: low-temperature relaxation or PPMS specific heat with nuclear/Schottky subtraction (items P-12 to P-14) and residual-linear-term thermal conductivity (items P-15 to P-18).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the figures available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Fits of C and κ |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | γ_r/γ, Δ, α, Hc2 |
| P-4 | Is model uncertainty carried into derived values? | C-UNCERTAINTY | α, b |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Above Hc2 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Upturn, residual terms, anisotropy |
| P-8 | Are all processing steps described? | C-PROCESSING | Phonon subtraction, fits |
| P-9 | Do conclusions survive reasonable fit choices? | C-PROCESSING | α(0), γ_r |
| P-10 | Do conclusions correspond to shown results, no more strongly? | C-EVIDENCE | Abstract, IV |
| P-11 | Are samples, values, units and figure labels consistent? | C-CONSISTENCY | Figs. 1–4 |
| P-12 | Does the upturn follow the T⁻² form and field dependence of the claimed nuclear Schottky? | ad hoc (unverified judgement: textbook nuclear heat capacity) | Fig. 1 |
| P-13 | Are the nuclear parameters stated and the Zeeman and quadrupole terms compared numerically? | ad hoc (unverified judgement) | III.A |
| P-14 | Is possible thermal decoupling of nuclei (long T1) in the calorimetry addressed? | ad hoc (unverified judgement) | Fig. 1 |
| P-15 | Is κ0/T obtained from a stated low-T fit with κ/T = a + bT^(α−1), a and its uncertainty printed? | ad hoc (Shakeripour et al. 2009, C-005) | III.B |
| P-16 | Is κ0/T compared with the Wiedemann-Franz normal value and with sample geometry stated? | ad hoc (C-005) | III.B |
| P-17 | Is the H dependence compared with reference s-wave, multiband and nodal behaviour? | ad hoc (C-005) | III.B |
| P-18 | Is a normal state reached and Hc2 established for the normalizing field? | ad hoc (C-005) | Figs. 3–4 |

Core items kept: all cards apply; from C-STATISTICS only the reporting of sample number is relevant (folded into P-11), since there are no population statistics.

## Part B: Reference triage

Record checks by `verify_citations.py` (DOIs and arXiv ids; DOIs for references printed without one were supplied by the reviewer).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Wang et al. | comparison: residual term 2.5 % and H∥c dependence | p. 1, p. 4 | matches (arXiv:2412.08450; PRL record itself not looked up) | none found | high |
| [13] Ribak et al. 2020 | gap value, Hc2, Tc, sample recipe | p. 1–3 | matches | none found | high |
| [24] Zhou et al. | nodeless two-band penetration depth | p. 1 | matches (arXiv:2507.07584) | none found | medium |
| [16] Ribak et al. 2017 | contrasting anomaly in 1T-TaS2 | p. 2 | matches | none found | medium |
| [17] Murayama et al. | 1T-TaS2 background | p. 1 | matches | none found | low |

Other references, background, low priority: [1]–[12], [14], [15], [18]–[23], [26]. Records match for [1]–[12], [14], [15], [18], [20], [22], [26]. [19] matches and carries a publisher correction (doi:10.1038/s41586-023-06196-0), background use only. [21] confirmed by its arXiv id 2405.16523 (the DOI tried by the reviewer was not found). [23]: Crossref title search returns 10.1038/s41467-024-51631-z with the cited title, volume and article number; matches.

- **Placeholder or odd citation text:** [24] and [25] end with "APS metadata accessed via official short DOI", which is not bibliographic information. [24] and [25] also repeat the arXiv id.
- **Relevant work not cited:** none beyond the listed. The specific-heat results inside [24] and [25] are relevant to γ_r and are not compared with the paper's value.
