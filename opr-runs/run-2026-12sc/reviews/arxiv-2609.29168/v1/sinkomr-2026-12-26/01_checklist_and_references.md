# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ac magnetic susceptibility under pressure, ac calorimetry under pressure, temperature–pressure phase-boundary extrapolation. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do T and P values carry uncertainties, with their origin and the pressure calibration? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is there a control in which the claimed order is absent, and are ordinary alternatives (a superconducting transition, screening or vortex effects) tested? | C-CONTROLS | H1–H5 |
| P-4 | Is every step from signal to plotted value and boundary described (definition of T_HMO, fit)? | C-PROCESSING | Figs. 1–4 |
| P-5 | Are the tier-3 claims supported by evidence that excludes ordinary explanations, and by independent lines? | C-EVIDENCE | H4–H6 |
| P-6 | Do samples, pressures and values agree between text, figures and phase diagram? | C-CONSISTENCY | Figs. 1–4 |
| P-7 | How many samples and pressures carry each conclusion, and are excluded points disclosed? | C-STATISTICS | Fig. 4a |
| P-8 | Is a χ' feature inside the superconducting state interpreted with screening (penetration depth) considered? | ad hoc; benchmark: Wu et al., Phys. Rev. Lett. 134, 236501 (2025), arXiv:2403.06650 | Fig. 1 |
| P-9 | Is the low-temperature C/T anomaly distinguished from the known lower superconducting transition? | ad hoc; benchmark: Vasina et al., arXiv:2603.29760 | Figs. 2–3 |
| P-10 | Is a claim of magnetic order backed by, or compared with, a microscopic magnetic probe? | ad hoc; benchmark: Kinjo et al., Sci. Adv. 9, eadg2736 (2023), arXiv:2307.15784 | H2 |
| P-11 | Is a QCP extrapolation constrained by points near T = 0, with a stated function and uncertainty? | ad hoc; unverified judgement | Fig. 4a |

No core card was dropped. Blinding and randomisation (part of C-CONTROLS) do not apply to these measurements.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs built from the printed journal data. 47 matched. Refs. 7 and 38 were flagged only because the text extraction broke their reference strings; compared by hand, the records match. The DOI built for Ref. 45 from volume and page does not resolve; the work was found under doi:10.1103/4gcm-mbl7 and arXiv:2601.02280 (first author Vijayan Ambika) (the paper prints no DOI, so this is not an error of the paper). No retraction or correction notice was reported for any record.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 18 Kinjo 2023 | SC2 Knight shift; bears on the low-temperature transition | p. 1 | matches | high |
| 31 Knafo 2021 | wave vector of AFM fluctuations | p. 3 | matches | high |
| 34 Thomas 2020 | prior QCP, T-linear resistivity, phase-diagram points | p. 1, 3, 4 | matches | high |
| 35 Braithwaite 2019 | divergence of A; phase-diagram points | p. 4 | matches | high |
| 37 Wu 2025 | ac susceptibility under pressure | p. 1, 2 | matches | high |
| 38 Vasina 2026 | γ maximum; change of C/T anomaly | p. 3, 4 | matches | high |
| 40 Knafo 2025 | 3D-AFM wave vector | p. 1, 3 | matches | high |
| 45 Vijayan Ambika 2026 | pressure dependence of fluctuations | p. 3 | matches (see above) | medium |
| 48 Hakuno 2024 | theory for pairing from b* fluctuations | p. 3 | matches | high |
| 41 Aoki 2021 | c-axis field-induced superconductivity | p. 4 | matches | medium |
| 42 Li 2021 | easy-axis change | p. 4 | matches | medium |

Background, low priority: 1–17, 19–30, 32, 33, 36, 39, 43, 44, 46, 47, 49, 50 (records match).

Incomplete or placeholder citations: none found.

Relevant uncited work: none named. The works that bear most on the claims (Refs. 18, 34, 37, 38) are all cited.
