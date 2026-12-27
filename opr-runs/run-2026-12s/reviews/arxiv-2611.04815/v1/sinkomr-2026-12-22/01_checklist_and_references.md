# Checklist and reference triage

## Part A: Checklist

Techniques that matter: scanning Josephson tunneling spectroscopy (ad hoc items written), Wannier-based Josephson calculation (ad hoc items written), STM topography (none).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, and are lengths calibrated? | C-UNCERTAINTY | Figs. 1-3 |
| P-3 | Is there a comparison in which the effect should be absent? | C-CONTROLS | Figs. 2-3 |
| P-4 | Is each headline interpretation's ordinary alternative tested? | C-CONTROLS | interpretation |
| P-5 | Are processing steps (registration, interpolation, background) described? | C-PROCESSING | Figs. 1d, 2, 3 |
| P-6 | Do abstract and conclusions match results in strength and scope? | C-EVIDENCE | abstract, summary |
| P-7 | Is there more than one independent line of evidence? | C-EVIDENCE | headline claims |
| P-8 | Do units, scales and values agree between figures and text? | C-CONSISTENCY | all figures |
| P-9 | Do panels shown as separate measurements carry different data? | C-CONSISTENCY | Figs. 2, 3 |
| P-10 | Are numbers of samples, tips and regions stated, and is representativeness addressed? | C-STATISTICS | Figs. 2, 3 |
| P-11 | Is g0 ∝ G_N² shown, and is the junction in the phase-diffusive regime (E_J below k_B T)? | ad hoc: Naaman et al. 2001 (C-001) | Fig. 1 |
| P-12 | Is spatial variation of g0 normalized by a junction resistance, so that tip-height or matrix-element variation cancels? | ad hoc: Hamidian et al. 2016 (C-004) | Figs. 2, 3 |
| P-13 | Are the two O sublattices examined separately? | ad hoc: Lawler et al. 2010 (C-009) | Fig. 2 |
| P-14 | Is the calculated pattern compared quantitatively with data, including zeros and symmetry? | ad hoc: Choubey and Hirschfeld 2024 (C-002) | Fig. 4 |
| P-15 | Is the calculation shown to discriminate between gap symmetries? | ad hoc: Choubey and Hirschfeld 2024 (C-002) | Fig. 4 |

No core card was dropped. No user concerns.

## Part B: Reference triage

Records checked with the method's script (Crossref, arXiv API) for refs 1, 6, 30, 32-34, 36, 37, 42, 44-46: all match on first author and year. Lookups of refs 31, 35 and 38 were rate-limited (HTTP 429); their content was checked by opening a preprint or a summary where noted. No notice was seen on the sources opened; notices were not searched systematically.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [38] Choubey & Hirschfeld 2024 | theoretical basis (Eq. 1; interference) | pp. 2, 4 | preprint opened; DOI lookup rate-limited | high |
| [46] Wei et al. 2026 | comparison, concurrent work | p. 5 | matches | high |
| [31] Naaman et al. 2001 | basis of method, g0 ∝ I_c² | pp. 1, 3 | preprint opened; DOI lookup rate-limited | high |
| [34] Hamidian et al. 2016 | prior JSTM on Bi2212 | p. 2 | matches | medium |
| [44] Drozdov et al. 2018 | tight-binding parameters | p. 4 | matches | medium |
| [45] Choubey et al. 2017 | Wannier functions | p. 4 | matches | medium (not opened) |
| [32] Li et al. 2026 | JSTM phase sensitivity (FeSe) | p. 1 | matches | medium |
| [33], [35] Kimura 2008, Joo 2019 | prior JSTM on cuprates | p. 2 | matches / rate-limited | medium |
| [30], [36], [37], [43] | theory and method background | pp. 1-3 | 30, 36, 37 match; 43 not checked (no DOI) | low |
| [42] Liu et al. 2019 | Pb substitution suppresses supermodulation | p. 2 | matches | low |
| [1]-[29], [39]-[41] | background | pp. 1-2 | 1 and 6 match; others not checked | low |

Incomplete or placeholder citations: none seen.

Relevant work not cited, that a reader would expect:

- Chen et al., PNAS 119, e2206481119 (2022): atomic-resolution electron-pair density in Bi2212 by Josephson STM, with a nematic state of 4-unit-cell pair-density modulations (C-005).
- O'Mahony et al., PNAS 119, e2207449119 (2022): atomic-scale electron-pair density in Bi2212 by Josephson STM, followed along the crystal supermodulation (C-006).

Later independent work (posted around or after this preprint; not an omission): Liang et al., arXiv:2611.11339 (C-007).
