# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: magnetotransport (MR, Hall), magnetization under pressure, relaxation calorimetry, DFT.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (critical fields, TN, symmetrization)? | C-AVAILABILITY, C-PROCESSING | Methods, Figs. 2-6, S5 |
| P-3 | Do the headline quantities carry uncertainties, and are they propagated? | C-UNCERTAINTY | Table I, Figs. 5d, S5 |
| P-4 | Are calibrations stated (field, pressure, orientation)? | C-UNCERTAINTY | Methods |
| P-5 | Is there a control in which the claimed effect should be absent (same crystal, same mounting, zero pressure in the cell; a geometry where ρxy must vanish)? | C-CONTROLS | Figs. 4f, 5, 6 |
| P-6 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS | Sec. III.C, III.D |
| P-7 | Do the features survive other reasonable processing, and are raw data shown? | C-PROCESSING | Figs. 4, 5 |
| P-8 | Does each conclusion correspond to a result, no more strongly? | C-EVIDENCE | abstract, IV |
| P-9 | Do independent measurements support each headline claim? | C-EVIDENCE | all |
| P-10 | Do quoted values agree between text, figures, captions, SI and listing? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I, Sec. III.A |
| P-12 | Do the panels show what the text says, with defined axes and angles? | C-CONSISTENCY | Figs. 2c, 4f-h |
| P-13 | How many crystals, and which one carries each result? | C-STATISTICS | Methods |
| P-14 | Is ρxy antisymmetrized and ρxx symmetrized in field, with both polarities measured (and reversal branches paired when hysteretic)? | ad hoc (magnetotransport); benchmark: parity of ρxx and ρxy under field reversal, unverified judgement | Figs. 4b-g |
| P-15 | Is the anomalous Hall term (proportional to M) separated before a feature is assigned to something else? | ad hoc; benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010) | Figs. 4e,f |
| P-16 | Are pressure-dependent magnetization values compared within one mounting (same crystal and orientation, in the cell at zero pressure)? | ad hoc (pressure magnetometry); unverified judgement | Figs. 5, 6 |
| P-17 | Is heat capacity across a first-order transition measured by a method that handles latent heat? | ad hoc (calorimetry); benchmark: A. Scheie, arXiv:1705.07129 | Fig. 3a,d, S4 |
| P-18 | Do the DFT magnetic states correspond to the measured ones? | ad hoc (DFT); unverified judgement | Fig. S6 |

No user concerns. No core card was dropped; the items on randomization and blinding do not apply.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 16 Liu et al. 2023 | main prior work on HoPtSn; cited in text as "[1]" | never cited as [16] | matches | none found | high |
| 15 Szytuła et al. 1996 | magnetic structures (collinear, spiral) used throughout | Intro | matches (the script's first-author flag is an accent in the name) | none found | high |
| 14 Zhao et al. 2020 | comparison, HoAgGe | Intro | matches | none found | medium |
| 17 Qureshi et al. 2026 | comparison, pressure response of NiBr2 | III.D | matches | none found | medium |
| 29 Fujii et al. 1990 | comparison of Δθp with CePdIn | III.B | matches | none found | medium |
| 30 Kaštil et al. 2014 | comparison, TbNiAl under pressure | III.D | matches | none found | low |
| 31 Szlawska et al. 2024 | comparison, UPd2Si2 under pressure | III.D | matches | none found | low |

Background, low priority: refs 1-13, 18-28, 32. All DOI records match; none carries a notice reported by the lookup.

Incomplete or wrong citations: the works cited as "[1]" for HoPtSn results (lattice constants, transitions, crystal growth) are Liu et al., which is entry [16]; entry [1] is a review of Ce intermetallics. Reference 16 is never cited by its number in the main text. Ref. 14 has no DOI or URL (doi:10.1126/science.aaw1666).

Relevant work not cited: none that was opened and would be expected beyond the list.

Published version: a record with the same title and authors exists in Chemistry of Materials (doi:10.1021/acs.chemmater.6c00030). Its full text was refused (HTTP 403); only the abstract was read. This review covers arXiv v1.
