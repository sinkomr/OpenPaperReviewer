# Phase 1: Checklist and reference triage

## Checklist

Techniques behind the headline: inelastic x-ray scattering (ad hoc items), DFT band topology (ad hoc items), neutron scattering (ad hoc items), magnetometry (core cards only).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code, inputs and supplement available? | C-AVAILABILITY | data statement |
| P-2 | Do measured and derived values carry uncertainties? | C-UNCERTAINTY | J, moments, phonon energies |
| P-3 | Are there controls and nulls that could have shown the opposite? | C-CONTROLS | Fig. 3, Fig. 4 |
| P-4 | Are processing steps (fits, shifts, strain) disclosed and justified? | C-PROCESSING | Fig. 3d, Fig. 4 |
| P-5 | Is the evidence in proportion to the claim? | C-EVIDENCE | abstract |
| P-6 | Do text, figures and SM agree? | C-CONSISTENCY | all |
| P-7 | Are sample and point counts adequate and stated? | C-STATISTICS | Fig. 1c, Fig. 4 |
| P-8 | Was the soft-mode search done at qCDW, in the relevant polarisation, at several T from well above TMIT? | ad hoc; Subires et al. 2023 (C-009) | Fig. 4 |
| P-9 | Does the Peierls test address order-disorder or strong-coupling transitions? | ad hoc; C-009 | p. 4 |
| P-10 | Does the phonon calculation use a functional able to show the instability? | ad hoc; Kim et al. (C-003) | SM S3D |
| P-11 | Are Weyl points reported with chirality, energy and position, consistent between cells? | ad hoc; Zhao et al. (C-005) | Table S3 |
| P-12 | Is the insulator's topology fixed by all indices (Chern, Z2, Z4)? | ad hoc; Turner et al. (C-010) | p. 4 |
| P-13 | Is the change in topology separated from the change in U? | ad hoc, unverified judgement | Fig. 3 |
| P-14 | Are fitted exchange constants constrained and shown against cuts? | ad hoc, unverified judgement | Fig. 2, S6 |

No core card was dropped.

## Reference triage

| Ref | Role | Record check | Notices | Priority |
|---|---|---|---|---|
| [16] Hasegawa 2009 | source of TC, TMIT | matches | none | high |
| [17] Toriyama 2011 | the Peierls model being rejected | matches | none | high |
| [19] Zhao 2020 | prior Weyl points | matches | none | high |
| [29] Nishimoto 2012 | support against Peierls | matches | none | high |
| [37] Forslund 2019 | support against Peierls | matches | none | high |
| [38] Bhobe 2015 | valence fluctuations | matches | none | medium |
| [11] Wang 2013 | basis of axion argument | matches | none | high |
| [27] Sakamaki 2009 | prior theory | matches | none | medium |
| [32] Gooth 2019 | axion background | matches | correction (doi:10.1038/s41586-020-2303-z) | low |

Background, low priority: [1], [2], [15], [18], [20], [35], [39] match; [3]-[10], [12]-[14], [21]-[26], [28], [30], [31], [33], [34], [36], [40]-[53] not checked.

Incomplete citations: none; [36] and [40] are two editions of one book.

Relevant work not cited: Kim, Kim and Min, "Structural instability and the Mott-Peierls transition in a half-metallic hollandite: K2Cr8O16" (arXiv:1403.2803), which computes phonons of this compound and finds an instability at the zone-boundary point corresponding to qCDW when U is included.
