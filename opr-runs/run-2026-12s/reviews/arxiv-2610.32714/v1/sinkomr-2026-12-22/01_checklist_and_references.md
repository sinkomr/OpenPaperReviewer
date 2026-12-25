# Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: nano-ARPES, c-AFM twist-angle metrology, 2D-curvature processing, tight-binding and DFT band unfolding. Ad hoc items were written for all four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data or a repository available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (curvature, velocity, bandwidth) reproducible from what is written? | C-AVAILABILITY, C-PROCESSING | Fig. 3; p. 5 |
| P-3 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | p. 5, p. 8 |
| P-4 | Are energy, momentum and length calibrations stated? | C-UNCERTAINTY | Figs. 1–3 |
| P-5 | Is there a control where the flat feature should be absent (bare h-BN, untwisted area, other device)? | C-CONTROLS | Figs. 2b, 3b |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 7–8 |
| P-7 | Does the feature survive processing choices and show in raw data? | C-PROCESSING | Fig. 3 |
| P-8 | Is the evidence in proportion to novelty claims? | C-EVIDENCE | Abstract, p. 5 |
| P-9 | Does a second, independent line support the headline? | C-EVIDENCE | Figs. 2–3 |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | p. 8 |
| P-11 | Same sample, values and units everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Do quoted numbers recompute? | C-CONSISTENCY | p. 4–5 |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4, S1–S3 |
| P-14 | Are separate panels separate data? | C-CONSISTENCY | Figs. 2, 3, S1, S2 |
| P-15 | How many devices, spots and repeats? | C-STATISTICS | whole paper |
| P-16 | Are selection choices disclosed? | C-STATISTICS | Figs. 1–2 |
| P-17 | Is the ARPES spot shown, spatially, to lie on the twisted region characterized by c-AFM? | ad hoc (nano-ARPES; benchmark Lisi et al. 2021, C-003) | p. 4 |
| P-18 | Does the K-point data show the two rotated Dirac cones expected at the stated angle? | ad hoc (nano-ARPES; benchmark Jones et al. 2020, C-001) | Figs. 2a, S1 |
| P-19 | Are h-BN substrate bands identified in the measured window? | ad hoc (nano-ARPES; benchmark Chen et al., graphene/h-BN, C-005) | Fig. 2b |
| P-20 | Is the moiré wavelength converted with the hexagonal-lattice geometry, over three directions? | ad hoc (c-AFM; benchmark Zhang et al. 2022, C-006) | Fig. 1 |
| P-21 | Are the curvature parameters stated? | ad hoc (curvature; benchmark Zhang et al. 2011, C-007) | Fig. 3 |
| P-22 | Is the calculation cell able to hold the moiré period at the stated angle without large strain? | ad hoc (supercell calculations; benchmark: moiré-period geometry, unverified judgement) | p. 4, Fig. S3 |

No core card was dropped. C-STATISTICS questions 2 and 4 have no statistical content here beyond P-3.

## Part B: Reference triage

Record check: `verify_citations.py` on 36 references with DOIs supplied by the reviewer, followed by Crossref title searches where a guessed DOI pointed to another record. Three apparent mismatches ([1], [46], [48]) were wrong DOI guesses; title searches found matching records.

| Ref | Role; where cited | Record check | Notices | Priority |
|---|---|---|---|---|
| [8] Andrei & MacDonald 2020 | theory of hybridization vs angle; p. 2, 4, 5, 6 | matches | correction 10.1038/s41563-020-00917-w | medium |
| [17] Jones et al. 2020 | prior nano-ARPES of TBG; p. 2, 5 | matches | none found | high |
| [19] Nunn et al. 2023 | prior weakly dispersive states; p. 2 | matches | none found | medium |
| [42] Zhang L. et al. 2022 | basis of twist-angle determination; p. 4 | matches | none found | high |
| [43] Ohta et al. 2006 | assignment of the two bands; p. 5 | matches (full text not reached) | none found | high |
| [46] Kishimoto & Okada 2016 | M̄ flat dispersion from vacancies; p. 5 | matches (10.1016/j.susc.2015.08.036) | none found | medium |
| [47] Kot et al. 2020 | argument against vacancies; p. 5 | matches | none found | medium |
| [48] Maddumapatabandi et al. 2024 | argument against vacancies; p. 5 | matches (10.1021/acsaelm.4c01330) | none found | medium |
| [49] Zhang P. et al. 2011 | curvature method; p. 5 | matches | none found | medium |
| [51] Knox et al. 2008 | monolayer velocity; p. 5 | matches | none found | medium |
| [58]–[62] | electron-phonon alternative; p. 7 | [58], [59], [62] match; others not checked | none found | low |

Background, low priority: [1]–[7], [9]–[16], [18], [20]–[41], [44], [45], [50], [52]–[57], [63]. Those looked up match; [9], [12], [21], [23], [25], [26], [28], [29], [33]–[41], [53], [54], [56], [57] were not checked.

Incomplete or wrong citations: no placeholders. The DFT-D3 method (p. 4) is cited as [38], which is the Perdew–Burke–Ernzerhof functional paper. [12] has a typo in its title ("Snd").

Relevant work not cited: Hamer et al., ACS Nano 16, 1954 (2022), doi:10.1021/acsnano.1c06439, an ARPES study of large-angle TBG that covers the region around M (C-002).
