# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: XRD, transport, SQUID magnetometry, TDO penetration depth, relaxation calorimetry. Ad hoc items written for TDO, calorimetry and magnetometry.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | Secs. III B-E |
| P-3 | Are calibrations described (TDO G, addenda, demagnetization)? | C-UNCERTAINTY | Secs. II, III |
| P-4 | Are alternatives tested by measurement or fit (power law, two-gap, impurity phase)? | C-CONTROLS | III D, E |
| P-5 | Are processing steps and fit parameters described and robust? | C-PROCESSING | Figs. 2, 4, 5, 7 |
| P-6 | Is each headline claim supported by evidence proportionate to it? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are the same samples and values used throughout? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers be recomputed from stated inputs? | C-CONSISTENCY | Eqs. 3-16 |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-7 |
| P-10 | Are sample number and analysis choices disclosed; does scatter fit? | C-STATISTICS | whole paper |
| P-11 | TDO: are low-T fits confined to the low-temperature limit (about Tc/3, a rule of thumb, unverified), with λ(0) fixed independently? | ad hoc; Prozorov and Giannetta, arXiv:cond-mat/0605612 (C-005) | III D |
| P-12 | TDO: is the exponent of a free power law reported? | ad hoc; C-005 | III D |
| P-13 | Calorimetry: is the α-model fit consistent with the jump, ΔC/γTc = 1.426 (α/1.764)^2, and entropy balance? | ad hoc; Johnston, arXiv:1304.2275 (C-004) | III E |
| P-14 | Magnetometry: is the demagnetization factor appropriate to the geometry and applied with the right sign? | ad hoc; Prozorov and Kogan, arXiv:1712.06037 (C-006) | III C |
| P-15 | Is "dirty limit" supported by a mean free path compared with ξ0? | ad hoc; unverified judgement | abstract |

Dropped core items: C-CONTROLS randomization and blinding (not applicable to materials characterization); image duplication (no repeated panels seen).

## Part B: Reference triage

Record checks by verify_citations.py (Crossref) on 34 references with identifiers: 33 match; [33] flags only a first-author string mismatch (umlaut in "Mühlschlegel"), treated as matching. [28] and [30] are textbooks (not checked). [9] has no identifier found; a preprint (arXiv:2601.07460) with that title was located, volume and article number not checked.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [24] Kuang 2021 | prior In2Bi work; multiband, surface states; comparison | Intro, III A, III C, IV | matches | none | high |
| [29] Lei 2024 | source of λ = 0.67, θD, "previous report" | III E | matches | none | high |
| [27] Aharoni 1998 | basis of N = 0.062 | III C | matches | none | medium |
| [32] Padamsee 1973 | α-model | III E | matches | none | medium |
| [28] Tinkham | basis of Eqs. 8, 10 | III C-D | not checked | - | medium |
| [25] Iwaya 2017 | background (β-PdBi2) | Intro | matches (printed title carries extra words belonging to another compound) | Author Correction, doi:10.1038/s41467-017-02137-4 | low |
| [1]-[23], [26], [30], [31], [33]-[37] | background, comparisons | | match or not checked | none | low |

Incomplete citations: none with placeholders. Citation anomalies: [13] (Carbotte, a review of boson-exchange superconductors) is cited with [14] for topological superconductors; [25]'s printed title reads "...in β-PdBi2Se3/NbSe2 hybrid structures", and [26]'s "Multiphase superconductivity in β-PdBi2Se3/NbSe2 hybrid structures", whereas the records are titled for β-PdBi2 and PdBi2.

Uncited relevant work: Gandhi et al., Sci. Rep. 7, 9442 (2017) (C-002), which reports strong-coupling parameters for In2Bi.
