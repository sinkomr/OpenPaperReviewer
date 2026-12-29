# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: mid-IR pump-probe (TA) microscopy with exponential kinetic fitting; TA spectroscopy with resonance-to-twist-angle assignment; electrostatic gating; continuum-model band structure and Kubo spectra. Ad hoc items are written for the first four.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data and analysis code available in usable form? | C-AVAILABILITY | p. 9, SI |
| P-2 | Do headline values carry uncertainties with a stated origin, propagated where derived? | C-UNCERTAINTY | angles, lifetimes, enhancements |
| P-3 | Is the calibration of probe energy, time resolution, field and fill factor described? | C-UNCERTAINTY | Methods, Fig. 5 |
| P-4 | Is there a control in which each claimed effect should be absent (off resonance, other angle, MLG)? | C-CONTROLS | Figs. 3-5 |
| P-5 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | abstract |
| P-6 | Is every processing step (normalization, deconvolution, fitting) described and robust? | C-PROCESSING | Figs. 1-5 |
| P-7 | Does the evidence for the mechanism claim exclude ordinary explanations, with an independent line? | C-EVIDENCE | interzone, bottleneck |
| P-8 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusions |
| P-9 | Are samples, values and units the same everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Can quoted ratios and derived numbers be recomputed from the figures and tables? | C-CONSISTENCY | Figs. 1, 3, 4, 5 |
| P-11 | Do the figures show what the text says, with readable axes? | C-CONSISTENCY | all figures |
| P-12 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 3-5 |
| P-13 | Is the number of independent regions or devices stated for each result? | C-STATISTICS | all |
| P-14 | Are pump fluence, carrier density and hot-electron temperature given, and is the fluence dependence checked? | ad hoc (kinetics); benchmark: Mehew et al. 2024 (power dependence) | Figs. 3-5 |
| P-15 | Are fitted times well above the instrument response, with the response measured and shown? | ad hoc (kinetics); benchmark: unverified judgement | Table S1 |
| P-16 | Are resonance peaks bracketed by data on both sides? | ad hoc (spectroscopy); benchmark: unverified judgement | Figs. 1b, 2a |
| P-17 | Is the twist angle fixed by a method independent of the model being tested? | ad hoc (spectroscopy); benchmark: Li et al. 2024 (transport-determined angles) | Figs. 1d, 3 |
| P-18 | Are band-model parameters stated and the gap compared with measured gaps? | ad hoc (modelling); benchmark: Li et al. 2024 | Figs. 1a, 2a, 5c |
| P-19 | Are leakage, hysteresis, charge-neutrality point and dielectric field limits reported for gating? | ad hoc (gating); benchmark: unverified judgement | Fig. 5 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record checks by scripts/verify_citations.py; numbers are the paper's.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 16 Li et al., Nano Lett. 24, 15956 (2024) | comparison for spectra; literature angle points | pp. 2-3, SI S3 | matches | none | high |
| 17 Mehew et al., Sci. Adv. 10 (2024) | main outside support for interzone/umklapp mechanism | pp. 3-4, 8 | matches | none | high |
| 21 Havener et al., Nano Lett. 14, 3353 (2014) | source of the angle-energy law and its constants | p. 2, Fig. 1d, SI S3 | matches | none | high |
| 4 Cao et al., Nature (2018) | superconductivity and insulator statement | p. 1 | matches | none | medium |
| 46 Graham et al., Nano Lett. 13, 5497 (2013) | supercollision assignment | p. 6, SI S4, S7 | matches | none | medium |
| 18 Bistritzer and MacDonald (2011) | theoretical basis (standard model) | p. 1, SI S5 | matches | none | low |
| 32 Song et al., PRL 109, 106602 (2012) | supercollision theory | p. 3 | matches | none | low |
| 2 Tarnopolsky et al. | moiré bands | p. 1 | matches | record lists a correction | low |
| 19 Zhou et al. | cited with refs 4, 20 for the MA flat-band statement; the record is about rhombohedral trilayer graphene | p. 1 | matches | none | low |

Background, record matching, no other notice: 3, 5, 6, 13, 23, 24, 25, 28, 31. Not checked (no DOI or arXiv identifier supplied to the lookup): 1, 7-12, 14, 15, 20, 22, 26, 27, 29, 30, 33-45, 47, 48.

Incomplete citations: ref 1 has no venue; ref 13 has a malformed DOI string ("10.1063/5.0335796/3407983"). No "[?]" placeholders.

Uncited relevant work: none identified that a claim depends on.
