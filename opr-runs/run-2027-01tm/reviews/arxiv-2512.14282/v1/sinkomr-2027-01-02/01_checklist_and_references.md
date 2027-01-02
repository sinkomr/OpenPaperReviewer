# Checklist and reference triage

## Part A: checklist

Techniques behind the headline: magneto-infrared reflectivity, Landau-level fitting, Kubo/Drude-Lorentz modelling. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | data statement |
| P-2 | Do v, Δ, m_D carry uncertainties, propagated into Table 2 and I? | C-UNCERTAINTY | p. 6, Tables, Fig. 4 |
| P-3 | Is there a comparison in which the claimed effect should be absent (e.g. R_0 for the plasma edge)? Are alternatives tested? | C-CONTROLS | p. 8–9 |
| P-4 | Are peak extraction and fitting described and robust? | C-PROCESSING | p. 5–6 |
| P-5 | Is each claim backed in proportion (independent lines)? | C-EVIDENCE | headline claims |
| P-6 | Do curves, tables, text and figures agree; can numbers be recomputed? | C-CONSISTENCY | Figs. 2–4, Tables |
| P-7 | How many crystals; is scatter consistent with quoted precision? | C-STATISTICS | Methods, Tables |
| P-8 | Do the fit curves follow the stated model with the stated parameters, with residuals shown? | ad hoc, Landau-level fitting; benchmark: Eq. (4) of the paper itself [unverified judgement as to field practice] | Fig. 2c |
| P-9 | Are the selection rules of both light polarizations accounted for in Voigt geometry? | ad hoc, magneto-IR; benchmark C-005 | p. 6 |
| P-10 | Is oscillator strength extracted (conductivity fit), not judged from reflectivity contrast, and compared with Kubo weights? | ad hoc, magneto-IR; benchmark C-004 | p. 8 |
| P-11 | Is the plasma edge entering the dielectric model measured on the same sample and temperature? | ad hoc, Drude-Lorentz; benchmark C-002 | p. 9 |
| P-12 | Is the Berry-phase/index-shift statement for a massive Dirac band used correctly? | ad hoc, Landau quantization; benchmark C-007 | p. 6 |

No core card was dropped.

## Part B: reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 13 Kunze 2024 | source of a key number (plasma energy) | p. 9 | matches (arXiv 2404.16002) | none seen | high |
| 14 Su 2021 | basis for excluding known Weyl pockets; growth method | p. 5, 10 | matches (arXiv 2102.05558) | none seen | high |
| 68 Nedoliuk 2019 | "matrix elements … generally similar" | p. 8 | matches (DOI) | none found | high |
| 67 Li & Carbotte 2013 | Kubo formula for intensities | p. 8 | matches (DOI) | none found | medium |
| 50 Lu 2022 | [110] anisotropy in TaAs | p. 7 | matches (DOI) | none found | medium |
| 11 Xu 2017 | 40 Weyl nodes by photoemission | p. 4 | matches (DOI) | none found | medium |
| 47 Jiang 2020 | Faraday/Voigt anisotropy test | p. 6 | matches (DOI; title has markup) | none found | medium |
| 10 Zhang 2020 | Raman, Fano resonance | p. 3–4 | matches (DOI) | none found | low |
| 15 Hu et al. | multi-carrier oscillations | p. 4 | mismatch: cited as 2024; Crossref record (doi:10.1063/5.0035445) is 2020 | none found | low |

Background, low priority, not checked (no identifier given in the list): refs. 1–9, 12, 16–30, 32–46, 48, 49, 51–66, 69, 70. Ref. 31 (arXiv preprint): not checked.

Incomplete citations: none as placeholders; ref. 25 lacks page and author list.

Relevant work not cited: Akrap et al., Phys. Rev. Lett. 117, 136401 (2016), which reports a nearly isotropic Kane-type cone in Cd3As2 by magneto-optics (C-003); a reader of the Fig. 4 comparison would expect it.
