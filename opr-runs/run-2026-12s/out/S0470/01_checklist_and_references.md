# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: scanning NV microwave-field imaging; FFT/isofrequency analysis; near-field diffraction simulation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code behind Figs. 1–4 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are model and analysis described well enough to redo? | C-AVAILABILITY 2 | Methods, supplement |
| P-3 | Are measured values (k, offsets, ratios) given with uncertainties? | C-UNCERTAINTY 1 | Figs. 2, 4g |
| P-4 | Are model inputs (Ms, A, field angle) stated and their uncertainty carried through? | C-UNCERTAINTY 2 | Fig. 2b, supplement |
| P-5 | Are field, lift height and FFT scale calibrated? | C-UNCERTAINTY 3 | Figs. 1–3 |
| P-6 | Is there a measurement where the cross term should be absent? | C-CONTROLS 1 | BV claim, p. 3 |
| P-7 | Are ordinary alternatives for low-k weight tested by measurement? | C-CONTROLS 3 | Fig. 2b, Fig. 3b |
| P-8 | Are processing steps stated (window, background, median subtraction)? | C-PROCESSING 1 | Figs. 2, 3 |
| P-9 | Do features survive processing choices and are raw maps shown? | C-PROCESSING 2, 3 | Figs. 2b, 3a |
| P-10 | Is evidence in proportion for each headline claim? | C-EVIDENCE 1, 3 | abstract, conclusion |
| P-11 | Is there a second independent line of evidence? | C-EVIDENCE 2 | mechanism |
| P-12 | Do values and conditions agree across text, captions, figures, supplement? | C-CONSISTENCY 1, 3 | whole paper |
| P-13 | Do quoted numbers recompute from dispersion and figures? | C-CONSISTENCY 2 | Fig. 2 |
| P-14 | How many maps, fields, devices support each result? | C-STATISTICS 1 | Figs. 1–3 |
| P-15 | Is the signal model consistent with NV ESR contrast (one circular polarization, saturation)? | ad hoc (NV); benchmark C-001, C-002 | Eqs. 1–2 |
| P-16 | Is the field angle set by the NV axis included in the dispersion? | ad hoc (NV); benchmark C-001 | Figs. 1–3 |
| P-17 | Does the FFT offset of a cross-term contour equal the measured excited wave vector? | ad hoc (FFT); unverified judgement (follows from Eq. 2) | Fig. 2 |
| P-18 | Does the printed susceptibility give the Kittel frequency at k → 0? | ad hoc (simulation); benchmark C-001 | Eq. S8 |
| P-19 | Are simulation conditions matched to the measurement? | ad hoc (simulation); unverified judgement | Figs. 1, 2, 4 |

C-CONTROLS 2 (blinding) and C-EVIDENCE 4 (limits) are dropped: not applicable to this wave-imaging study. C-STATISTICS 2–4 are dropped: no statistical tests or scatter data.

## Part B: Reference triage

Record checks were run with `verify_citations.py`; failed lookups were retried against Crossref where possible.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] Bertelli 2020 | NV interference imaging; antenna-field method | p. 2, supplement | matches | none found | high |
| [18] Simon 2022 | prior lift-height filtering, scattering, caustics suggestion | pp. 1–3 | matches (Phase 7 retry) | none found | high |
| [30] Zhou 2021 | defects give caustics | p. 3 | matches (Phase 7 retry) | none found | medium |
| [29] Bhaskar 2020 | BV efficiency and confinement | p. 3 | matches | none found | medium |
| [24] d'Allivy Kelly 2013 | support for "ubiquitous" momentum mixing | p. 1 | matches | none found | high |
| [25] Makartsou 2024 | same | p. 1 | matches | none found | high |
| [22], [23] Vlaminck group | basis of the NFD model | p. 2, supplement | matches | none found | medium |
| [27] Kalinikos–Slavin | dispersion | p. 2, supplement | matches (Crossref title, first author, year) | none found | medium |
| [26] Beaulieu 2018 | film growth and damping | p. 1 | matches (Phase 7 retry) | none found | medium |

Background, low priority: [1]–[10], [12]–[17], [19]–[21], [31]–[33]. Records match, ([30] and [26] on a Phase 7 retry). [21] has a published correction (doi:10.1103/physrevapplied.21.014032 record, 2024-06-03); no claim leans on it alone.

Placeholder: ref. [28] reads "See Supplemental Material at [URL r]".

Uncited work: none named. Ref. [18] is cited but not credited for its observation of scattered standing waves and isofrequency-contour occupation in YIG.
