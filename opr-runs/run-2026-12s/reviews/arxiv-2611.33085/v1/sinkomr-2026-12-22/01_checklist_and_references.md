# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: NV-ensemble T1 relaxometry (ad hoc items written). Bulk SQUID susceptibility and AFM thickness only support it (no items). No user concerns. No core card was dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and their location available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 2-4, S4-S11 |
| P-4 | Are uncertainties carried into derived statements? | C-UNCERTAINTY | dips, trends |
| P-5 | Is calibration (field, temperature, SQUID) described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | off-flake data |
| P-7 | Was anything done to protect against expectation? | C-CONTROLS | whole study |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | interpretation |
| P-9 | Is every processing step described? | C-PROCESSING | fits |
| P-10 | Are raw data shown for headline results? | C-PROCESSING | Figs. S4-S11 |
| P-11 | Do features survive other fit choices? | C-PROCESSING | stretched vs double fit |
| P-12 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE | title, summary |
| P-13 | Is there a second independent line for headline claims? | C-EVIDENCE | SQUID, Raman |
| P-14 | Do conclusions match specific results? | C-EVIDENCE | abstract, summary |
| P-15 | Do values exceed established limits? | C-EVIDENCE | field dependence |
| P-16 | Same samples, fields and numbers everywhere? | C-CONSISTENCY | all |
| P-17 | Do derived numbers recompute? | C-CONSISTENCY | energy scales |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-19 | Are separate measurements separate data? | C-CONSISTENCY | Fig. 4a, S10, S11 |
| P-20 | Is the number of independent samples stated? | C-STATISTICS | one flake per thickness |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS | T1 changes |
| P-22 | Are analysis choices disclosed? | C-STATISTICS | fit switch at 50 K |
| P-23 | Does the scatter fit the stated errors? | C-STATISTICS | low-temperature T1 |
| P-24 | Is background relaxation measured at the same field and temperature and subtracted as a rate? Benchmark: Jarmola et al. (C-010). | ad hoc | Fig. 2 |
| P-25 | Are NV charge-state dynamics in the dark excluded for fast components? Benchmark: Giri et al. (C-011). | ad hoc | Fig. 3 |
| P-26 | Is flake-sensor coupling shown and compared with earlier work on the same material? Benchmark: Kumar et al. 2024 (C-001). | ad hoc | all flakes |
| P-27 | Is the effect compared with a dipolar estimate versus thickness and depth? Benchmark: unverified judgement (magnetostatics). | ad hoc | thickness claims |
| P-28 | Is the sample temperature under illumination established? Benchmark: unverified judgement. | ad hoc | low-temperature data |

## Part B: Reference triage

Record checks used `verify_citations.py` on the references whose identifier could be extracted from the PDF text; identifiers broken across lines were compared by eye. No correction or retraction notice was reported. Lookups for refs. 31 and 55 failed (rate limit).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 43 Kumar 2024 | sole support for the thickness explanation; prior method | pp. 4-6, 9 | matches | high |
| 23 Do 2017 | theoretical basis, heat capacity, susceptibility | pp. 4, 6, 8 | matches | high |
| 27 Sandilands 2015 | Raman continuum, Fano lines, 8 meV | pp. 2, 4 | matches | high |
| 7 Banerjee 2017 | neutron continuum | pp. 2, 4 | matches | medium |
| 13, 14 Kubota 2015, Widmann 2019 | structural transition, entropy release | pp. 2, 4 | matches | medium |
| 26 Glamazda 2017 | Raman continuum | p. 2 | matches | medium |
| 64, 65 Yoshitake 2016, Nasu 2015 | theory for the 50 K feature | pp. 6-7 | matches | medium |
| 52 Jarmola 2012 | high-temperature background | p. 4 | matches | medium |
| 63 Sandilands 2016 | crossover scale from optics | p. 6 | matches | medium (not opened) |
| 54-56 | Fano line and metallicity | p. 4 | matches (55 not checked) | low |
| 57, 58 | fractionalized-regime excitations | p. 4 | matches | low (not opened) |
| 1-6, 8-12, 15-22, 24, 25, 28-42, 44-51, 53, 59-62, 66-69 | background and method | various | matches where checked | low |

Incomplete or placeholder citations: none. Ref. 21 appears twice in one citation group (p. 3 of the PDF).

Relevant work not cited: Baek et al., 35Cl NMR on α-RuCl3 (C-012). NMR 1/T1 is the closest established analogue of this measurement; it reports changes below about 160 K and a maximum of 1/(T1 T) near 30 K at 15 T.
