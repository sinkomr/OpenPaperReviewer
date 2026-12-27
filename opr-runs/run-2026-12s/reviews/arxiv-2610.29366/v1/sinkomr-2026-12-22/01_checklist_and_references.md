# Checklist and reference triage

## Part A: checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits, derived quantities |
| P-3 | Are uncertainties stated on reported quantities? | C-UNCERTAINTY | fit parameters, m*, E_F, T* |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | S_sc, l_ph, kappa_ph |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY | thermometry, kappa |
| P-6 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | hybridization attribution |
| P-7 | Is each headline interpretation tested against ordinary alternatives? | C-CONTROLS | enhancement, scaling |
| P-8 | Are processing steps described (antisymmetrization, derivatives, fits)? | C-PROCESSING | Figs. 1-3 |
| P-9 | Do features survive reasonable processing choices (fit range, functional form)? | C-PROCESSING | Hamann fit, scaling fit |
| P-10 | Is evidence in proportion to each claim, with independent lines for headline claims? | C-EVIDENCE | headline claims |
| P-11 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, summary |
| P-12 | Are values beyond established limits or previous reports acknowledged? | C-EVIDENCE | n, gamma, C_p anomaly |
| P-13 | Same samples and values everywhere; which sample gave which data? | C-CONSISTENCY | all figures |
| P-14 | Can derived numbers be recomputed from the reported inputs? | C-CONSISTENCY | mu, kappa_el, S_N, l_ph, m*, q/2kF |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-3 |
| P-16 | Is the number of samples stated? | C-STATISTICS | whole paper |
| P-17 | Is mu from single-band Hall analysis mu = R_H/rho_xx with the plotted rho and n? [C-009] | ad hoc (Hall) | Fig. 1(e,f) |
| P-18 | Are multiband effects considered before single-band numbers are used? [C-009] | ad hoc (Hall) | Figs. 1, 3 |
| P-19 | Is nu = mu/E_F compared in the zero-temperature regime where it applies, with a stated sign convention? [C-008] | ad hoc (Nernst) | Eq. (4), Fig. 3 |
| P-20 | Is the scaling-form fit constrained (background, onset temperature) by independent data? [C-005] | ad hoc (Nernst) | Eq. (5), Fig. 3(d) |
| P-21 | Are diffusion-thermopower estimates consistent with the stated scattering exponent? (unverified judgement: textbook Boltzmann formula, checked by direct evaluation) | ad hoc (Seebeck) | Eq. (2), Fig. 2(a) |
| P-22 | Is the electronic thermal conductivity consistent with the Wiedemann-Franz law applied to the measured rho? (unverified judgement: definition of the law) | ad hoc (thermal) | Fig. 2(c) |

Techniques: dc resistivity, Hall, Seebeck, Nernst, thermal conductivity, specific heat. Ad hoc items written for Hall, Nernst, Seebeck and thermal transport. No core item dropped; C-CONTROLS item 2 (randomization, blinding) does not apply to single-crystal transport.

## Part B: reference triage

Record check by identifier lookup (scripts/verify_citations.py on all 68 identifiers from the PDF's links).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 26 | growth method, gap, flat bands, m*, Kondo behaviour | p.1-3, 5 | matches | none found | high |
| 28 | short-range magnetism below TF | p.1-3, 7 | matches (title has markup) | none found | high |
| 29 | ARPES coherence crossover at TF | p.1-3, 6 | matches | none found | high |
| 56 | scaling form, comparison data | p.6 | matches | none found | high |
| 30 | Nernst relation, comparison data | p.1, 5, 6 | matches | none found | high |
| 54 | field-independent Seebeck in CeRu4Sn6 | p.5 | matches | none found | medium |
| 55 | field-independent Seebeck in CeCu2Si2 | p.5 | matches | none found | medium |
| 27 | Fano line shape | p.1-2, 6 | matches | none found | medium |
| 42, 43 | CsV6Sb6 comparison | p.3 | matches | none found | medium |
| 67, 68 | specific-heat anomalies without long-range order | p.7 | matches | none found | medium |
| 31, 44-47, 62, 63 | method and theory support | p.1, 3-6 | match, except as below | 44: correction (doi:10.1073/pnas.2012778117) | low-medium |

Background, low priority: 1-25, 32-41, 48-53, 57-61, 64-66. Notices: ref. 9 has a correction (doi:10.1038/s41567-022-01528-9), ref. 44 a correction. Refs. 36, 38, 40 were flagged for first-author mismatch; the registry names carry diacritics that are garbled or differ in form from the paper (Kästner, Sütsch, Nozières), so this is an encoding difference. Ref. 12: no year printed. Refs. 48 and 61: the Crossref lookup failed; OpenAlex returned matching records.

Incomplete or placeholder citations: none found.

Relevant work not cited: none that the review can name with confidence.
