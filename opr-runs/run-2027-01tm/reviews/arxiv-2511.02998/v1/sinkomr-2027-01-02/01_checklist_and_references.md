# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: XRD (ad hoc), AFM, XPS (ad hoc), R(T) fitting (ad hoc), magnetoresistance and Hall (ad hoc). No user concerns. Core card "protection against expectation" (C-CONTROLS 2) and "effect sizes/thresholds" (C-STATISTICS 2) dropped: no hypothesis tests or allocation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated and carried through? | C-UNCERTAINTY | Tables 1–3, neff |
| P-3 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | SOI, strain, interface claims |
| P-4 | Are alternatives tested by measurement? | C-CONTROLS | Kondo, vacancies, interface |
| P-5 | Are processing steps (peak fits, R(T) fits) described and robust? | C-PROCESSING | Figs. 3, 4 |
| P-6 | Do conclusions match results? | C-EVIDENCE | Abstract, Sec. 4 |
| P-7 | Same samples and values everywhere? | C-CONSISTENCY | text vs tables and figures |
| P-8 | Do derived numbers recompute? | C-CONSISTENCY | V, m, Eq. (1), neff |
| P-9 | Do figures show what the text says, and distinct data in distinct panels? | C-CONSISTENCY | Figs. 2, 3, 7 |
| P-10 | Number of independent samples per result? | C-STATISTICS | all |
| P-11 | Values beyond established limits? | C-EVIDENCE | AFM statistics, Eq. (2) |
| P-12 | Are in-plane lattice parameters measured (reciprocal-space map) before strain state and volume are stated? | ad hoc; benchmark Choudhary et al., APL Mater. 10, 091118 (2022) | Table 1 |
| P-13 | Does the resistance model reproduce the data with its quoted parameters, and are the parameters identifiable? | ad hoc; benchmark Rimal et al., Phys. Rev. Mater. 8, L071201 (2024) | Eq. (1), Table 3 |
| P-14 | Is the Ir 4f line-shape model justified and the valence assignment made from binding energies? | ad hoc; benchmark Surta et al., arXiv:2406.01845 | Fig. 3 |
| P-15 | Is a multiband Hall system analysed as such, with the current and thickness stated? | ad hoc; benchmark Manca et al., Phys. Rev. B 97, 081105 (2018) | Sec. 3.2 |
| P-16 | Are low-field MR features tested (field, temperature) before a mechanism is named? | ad hoc; benchmark Niu et al., Sci. Rep. 6, 26081 (2016) | Fig. 7a |

## Part B: Reference triage

Record check by identifier lookup of the 45 references with a DOI (refs. 26, 36, 40 have none and are background; not checked).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [20] | basis for epitaxy/TEM; heterostructure | p.2, 4, 10 | matches | high |
| [24] | source of εSO ≈ 3.0 eV; CaMnO3 remark | p.8, 9 | matches | high |
| [25] | εSO vs oxygen vacancies; Ir4+; RK vs vacancies | p.8–9 | matches | high |
| [28] | basis of Eq. (1) | p.9 | matches | high |
| [46] | T^5/2 law for LSMO; µe > µh | p.11, 13 | matches (DOI broken by line wrap) | medium |
| [37] | LSMO low-temperature resistivity (listed, not cited in place of [46]) | — | matches | medium |
| [47] | carrier mobilities | p.13–14 | matches | medium |
| [43] | resistivity minimum of LSMO | p.12 | matches | medium |
| [48] | MR sign reversal in superlattices | p.12 | first-author name form differs only | low |
| [22] | strained-film c parameters | p.4 | mismatch: DOI resolves to Biswas & Jeong, Curr. Appl. Phys. (2017), "Growth and engineering of perovskite SrIrO3 thin films", not J. Appl. Phys. 116, 213703 (2014) | low |
| [7] | spin Hall background | p.2 | title in list differs from the DOI record ("Large spin-orbit torque observed in epitaxial SrIrO3 thin films") | low |

Background, low priority: [1]–[6], [8]–[19], [21], [23], [26], [27], [29]–[36], [38]–[42], [44], [45]. Records match except: [23] first author printed "Fuentas" (record: Fuentes); [39] author list in record differs. [9] carries a published correction (doi:10.1073/pnas.2014359117); it is background only.

Citation-list problems: [34] repeats [15]; [41] repeats [38]; [26] is a bare database URL.

Relevant uncited work: none named beyond the benchmarks above.
