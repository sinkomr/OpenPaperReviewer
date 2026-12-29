# Checklist and reference triage

## Part A: checklist

All seven core cards apply. Dropped within them: blinding and randomization (not applicable to an instrument demonstration), human or animal items.

Techniques: RF-driven magnetic deflector, MOKE, broadband FMR, stroboscopic Lorentz TEM, micromagnetic simulation. Ad hoc items were written for the RF deflector, the FMR-to-device link, the stroboscopy and the simulation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary files available? | C-AVAILABILITY | end matter |
| P-2 | Are the same samples and values given everywhere? | C-CONSISTENCY | all |
| P-3 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-5 |
| P-4 | Are capability statements backed by a built example? | C-EVIDENCE | Sec. II A, III |
| P-5 | Is the drive (current or S-parameters) measured versus frequency? Benchmark: Moller et al. 2020 controlled standing waves on the RF line (C-002). | ad hoc | Fig. 2(b) |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | Sec. II B |
| P-7 | Is the MOKE processing described? | C-PROCESSING | Fig. 2(a) |
| P-8 | Is deflector linearity shown as output against input? | ad hoc (unverified judgement) | Sec. III |
| P-9 | Do headline numbers carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2, 5 |
| P-10 | Is ellipticity quantified against frequency? | ad hoc (unverified judgement) | Fig. 2(b) |
| P-11 | Is the FMR background handling shown? | C-PROCESSING | Fig. 2(c) |
| P-12 | Are two spectra compared on one axis for one device? | ad hoc (unverified judgement) | Sec. II B |
| P-13 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. II |
| P-14 | Is the electron pulse duration measured? Benchmark: C-004, C-005 report measured pulses. | ad hoc | Sec. II C |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | Sec. II C |
| P-16 | Is a structural cause shown by a structural image? Benchmark: C-003. | ad hoc | Fig. 5 |
| P-17 | Do statistics and scatter fit the measurement; are derived values right? | C-STATISTICS | Sec. II C, App. S2 |
| P-18 | Is simulation discretization convergence shown? | ad hoc (unverified judgement) | Sec. IV |
| P-19 | Do cited works say what they are cited for? | C-EVIDENCE | Sec. I |

## Part B: reference triage

Records were checked with scripts/verify_citations.py and a Crossref title search. All entries with a DOI were found; no correction or retraction was reported. The script flagged a first-author mismatch for [9], [23], [24] and [29], whose titles and years agree; the differences are diacritics (Möller, Weßels, Krüger). [21] is a book, not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [18] Huber 2022 | limit of earlier micro-optics | Sec. I | matches | high |
| [9] Möller 2020 | comparison of vortex data | Sec. II C | matches (diacritic) | high |
| [23] Möller 2022 | orbit avoiding grains | Sec. II C | matches (diacritic) | high |
| [22] Wang 2025 | stripe-domain resonances | Sec. II B | matches | high |
| [36] Pohl 2017 | lever arm for pulse estimate | App. S2 | matches | high |
| [10], [11] Reisbick | stripline choppers | Sec. I | matches | medium |
| [15], [16], [38] | RF cavity choppers | Sec. I, App. S2 | matches | medium |
| [30] Bolte 2008 | velocity comparison | Sec. II C | matches | medium |
| [31], [32] | critical velocity | Sec. II C | matches | medium |
| [33], [34] | material parameters | Sec. IV | matches | medium |

Background, low priority: [1]-[8], [12]-[14], [17], [19]-[21], [24]-[29], [35], [37].

Incomplete or placeholder citations: none found. Uncited work: none added.
