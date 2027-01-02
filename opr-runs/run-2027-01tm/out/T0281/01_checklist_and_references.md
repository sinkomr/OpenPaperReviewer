# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: angle-dependent magnetotransport (MR, planar Hall) on one epitaxial film; phenomenological AMR fitting; chiral-anomaly analysis; DFT+U Weyl-node search. Ad hoc items written for the first three and for DFT. Dropped core items: C-CONTROLS 2 kept only as a disclosure question; none otherwise.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and their location available? | C-AVAILABILITY 1 | p. 5 |
| P-2 | Is analysis and code described enough to repeat? | C-AVAILABILITY 2 | fits, DFT |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | τinter, ratios |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-6 | Separate measurements, separate data? | C-CONSISTENCY 4 | Figs. 1–4 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | NLMR |
| P-8 | Are analysis choices fixed or disclosed? | C-CONTROLS 2 / C-STATISTICS 3 | fits |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | NLMR, AMR |
| P-10 | Evidence in proportion; independent lines? | C-EVIDENCE 1, 2 | headline |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, summary |
| P-12 | Any value beyond an established limit? | C-EVIDENCE 4 | τinter |
| P-13 | Every processing step described, raw data visible, robust? | C-PROCESSING 1–3 | symmetrization, fits |
| P-14 | Number of independent samples stated? | C-STATISTICS 1 | device |
| P-15 | Effect sizes with uncertainties; scatter consistent? | C-UNCERTAINTY 1, 2; C-STATISTICS 2, 4 | fits, values |
| P-16 | Instrument and angle calibration described? | C-UNCERTAINTY 3 | rotator |
| P-17 | Is the weak-field (semiclassical) condition µ ≫ ħωc met where the B² formula is used? | ad hoc; Son and Spivak, PRB 88, 104412 | σchiral |
| P-18 | Is current jetting excluded by voltage probes at different positions? | ad hoc; Liang et al., PRX 8, 031002 | NLMR |
| P-19 | Is NLMR separated from AMR and spin-disorder MR? | ad hoc; Takiguchi et al., Nat. Commun. 11, 4969 | NLMR |
| P-20 | Are crystalline and noncrystalline AMR terms both considered, in crystal-frame angles? | ad hoc; Ritzinger and Výborný, R. Soc. Open Sci. 10, 230564 | fit |
| P-21 | Is M known (aligned with H) at the field used? | ad hoc; Klein et al., PRL 84, 6090 | Figs. 3–5 |
| P-22 | Are node energies tested against U, strain and structure? | ad hoc (unverified judgement) | Fig. 5 |

## Part B: Reference triage
Record checks used verify_citations.py (Crossref). The reference list gives no identifiers; the DOIs used were supplied by the review and checked against authors and title. No retraction or correction notice was reported for any record.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 9 Son & Spivak | theory of σchiral | p. 1, 4 | matches | high |
| 10 Burkov | theory of β | p. 4 | matches | high |
| 12 Kar 2023 | source of υF and τq | p. 4 | matches | high |
| 22 Haham 2013 | M rotation; prior SRO AMR/PHE | p. 2, 3 | matches | high |
| 37 Rao 1998 | "consistent with" chiral-anomaly NLMR | p. 4 | matches | high |
| 38 Takiguchi 2020 | prior chiral anomaly in SRO | p. 4 | matches | high |
| 18 Kar 2024 | easy axis, Tc, anisotropy | p. 2, 3 | matches | medium |
| 39 Klein 2000 | domain-wall resistivity | p. 4 | matches | medium |
| 30 Oogane 2018 | C4φ elsewhere | p. 3 | matches | medium |
| 31 Tsunoda 2010 | C4φ elsewhere | p. 3 | matches | medium |

Other references (1–8, 11, 13–17, 19–21, 23–29, 32–36, 40–52): background, low priority. All records checked match by first author and year. Some titles could not be compared automatically because of markup.

Incomplete or placeholder citations: "(VASP) [38]" (p. 5) is a stray number (ref. 38 is Takiguchi); "Supplementary Information … (https://XXXXX)"; ref. 25 lacks a year.

Relevant work not cited: I. Genish, L. Klein, J. W. Reiner, M. R. Beasley, "Determination of the resistivity anisotropy of SrRuO3 by measuring the planar Hall effect", arXiv:cond-mat/0609321. It reports the same sign of intrinsic in-plane resistivity anisotropy between [1-10]o and [001]o.
