# Checklist and reference triage

## Part A: checklist

Core cards all apply. "Protection against expectation" (C-CONTROLS 2) and the duplication part of C-CONSISTENCY 4 are answered briefly; none is dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, propagated? | C-UNCERTAINTY | chi, fractions, SA, PZC |
| P-3 | Is there a control in which each effect should be absent? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Is each processing step described and robust? | C-PROCESSING | baseline, fits, subtraction |
| P-6 | Are headline claims supported in proportion, by more than one method? | C-EVIDENCE | abstract |
| P-7 | Do text, figures and values agree, and can numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1-4 |
| P-9 | Number of independent samples and analysis choices disclosed? | C-STATISTICS | all |
| P-10 | Are band-area fractions converted to population fractions, allowing for the dependence of OH transition dipole on H-bond strength? | ad hoc (IR decomposition), benchmark C-002 | Figs. 2-4 |
| P-11 | Are decomposition fits shown with residuals, uncertainties and tests of uniqueness? | ad hoc (IR decomposition), unverified judgement | S8, S13 |
| P-12 | Is a subtracted adsorbate reference valid: same chemical state and no overlap error? | ad hoc (operando IR), benchmark C-003 (carboxylic acid O-H breadth) | Fig. 3 |
| P-13 | Are photodegradation controls present (UV without catalyst, dark with catalyst)? | ad hoc (photocatalysis), unverified judgement | Fig. 3 |
| P-14 | Is the PZC/IEP checked against an independent measurement on the same films? | ad hoc (surface charge), benchmark C-001 | Fig. 4c |

Techniques used: transmission FTIR with Gaussian decomposition, operando FTIR photocatalysis, SHG, SEM, BET, ellipsometry, UV-vis. Ad hoc items were written for the first two and for PZC determination.

## Part B: reference triage

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 42 | support for HD to LD on emptying; method | p. 8, 11 | matches | high |
| 48 | photocatalysis and humidity | p. 4, 12, 15 | matches | high |
| 50 | MD support for filling mechanism | p. 4, 11 | matches (author-name accent only) | high |
| 51 | support for layered water | p. 4 | matches | high |
| 84 | benchmark PZC 4.8 | p. 18 | matches | high |
| 91 | benzoic acids adsorb weakly | p. 22 | matches | high |
| 35 | Raman of water in np-TiO2 (bears on novelty) | p. 3 | matches | medium |
| 76 | 1560 cm-1 band (cited in text as 64) | p. 12 | matches | medium |

Notices: the record check run in this review (verify_citations.py) reported no correction or retraction on any listed DOI.

Background, low priority (records checked by DOI, all resolve and match apart from parsing and accent artefacts; ref 78 has no DOI and was not checked): 1-34, 36-41, 43-47, 49, 52-75, 77, 79-83, 85-90.

## Placeholders, duplicates, miscitations

- Refs 28 and 61 are the same paper.
- Kevorkyants et al. is cited as ref 64 (Shen, SHG) in the text; it is ref 76.

## Relevant work not cited

- Borghi et al., titania isoelectric points from about 3 to 6.3 depending on morphology (C-001): bears on the PZC comparison.
