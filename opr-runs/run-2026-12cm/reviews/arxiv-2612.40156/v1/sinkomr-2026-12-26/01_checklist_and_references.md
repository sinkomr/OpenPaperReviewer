# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: heat capacity in high fields (ad hoc items), magnetization, THz spectroscopy, magnetocaloric effect, linear spin-wave fit, tensor networks (ad hoc items).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available and located? | C-AVAILABILITY | whole paper |
| P-2 | Do headline values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2–5, p. 11 |
| P-3 | Is there a comparison where each claimed feature should be absent? | C-CONTROLS | low- and high-field anomalies |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline interpretations |
| P-5 | Are processing steps (phonon subtraction, peak picking) described and robust? | C-PROCESSING | Figs. 2, 3, 5 |
| P-6 | Does each conclusion rest on a specific result, at the same strength? | C-EVIDENCE | abstract, summary |
| P-7 | Are there independent lines of evidence for each headline claim? | C-EVIDENCE | high-field anomaly, crossover |
| P-8 | Do text, captions and figures agree? | C-CONSISTENCY | Figs. 2–5 |
| P-9 | Are samples and their number stated? | C-STATISTICS | methods |
| P-10 | Are anomalies that are called transitions distinguished from crossovers or specific-heat humps? (BKT transition temperatures lie below the Cp maximum) | ad hoc; Zhu et al. (2025) [29] | Figs. 2, 3 |
| P-11 | Are field alignment, demagnetization and crystal quality addressed where features split by 1–2 % in field? | ad hoc; unverified judgement, lattice constants from Zhong et al. (2020) | Fig. 2(c), Fig. 3(c) |
| P-12 | Is tensor-network output converged and free of ansatz-imposed symmetry breaking? (bond-dimension dependence is shown in Xu et al. (2025)) | ad hoc; Xu et al. (2025) [25] | Fig. 5 |
| P-13 | Are magnetocaloric curves read as isentropes (entropy landscape), not as latent heat? | ad hoc; Garst and Rosch (2005) | Fig. 5(a) |

No core card was dropped. Protection against expectation (blinding) does not apply to these measurements.

## Part B: Reference triage

Record checks were made with `verify_citations.py` (identifiers supplied by the reviewer, as the list prints none except for arXiv items).

| Ref. | Role in the paper | Where cited | Record | Priority |
|---|---|---|---|---|
| [28] Zhu et al. 2024 | support for α = 0.07, low-field SS | pp. 3, 4, 9 | matches | medium |
| [29] Zhu et al. 2025 | main support for low-field SS, BKT assignments, J values | pp. 3, 4, 11 | matches | high |
| [30] Chen et al. 2026 | comparison, competing interpretation, statement on limited measurements | pp. 3, 6, 9, 11, 16 | matches (read as arXiv v3, 2024/2025; published 2026) | high |
| [25] Xu et al. 2025 | main outside support for Ψ over V | pp. 3, 12 | matches | high |
| [23] Sellmann et al. 2015 | cited as favouring V by semiclassical/CMF | pp. 3, 12 | matches | high |
| [24] Yamamoto et al. 2014 (erratum) | same; the erratum is cited, not the article | pp. 3, 12 | matches (erratum) | high |
| [32] Cui et al. 2025 | MCE comparison | p. 12 | matches | medium |
| [9] Nie, Tarjus, Kivelson 2014 | background | p. 2 | mismatch: printed as "N. Laimei, T. Gilles, and S. A. Kivelson"; record authors are Laimei Nie, Gilles Tarjus, Steven Allan Kivelson | low |

Background, low priority, record matches: [1]–[8], [10]–[22], [26], [27], [33]–[39], [41]–[43]. ([19], [38], [39] support mechanism wording; no verdict here leans on them.) [21]'s first-author surname is indexed as "Da Liao"; not treated as an error.

Incomplete citations: [31] "available at [URL or repository]" (placeholder); [40] "in preparation", cited for the theoretical analysis of the bond nematicity.

Relevant work not cited: none is put forward; the Yamamoto et al. article itself (Phys. Rev. Lett. 112, 127203) should replace or accompany the erratum [24].

Notices: none seen on any record checked.
