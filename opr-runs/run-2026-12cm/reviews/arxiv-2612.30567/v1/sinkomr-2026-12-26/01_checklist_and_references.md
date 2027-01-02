# Checklist and references

## Part A: Checklist

Core cards (all seven apply): C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Within them, the items on blinding and randomization and on unprocessed image data were dropped as not applicable.

Techniques: capacitive dilatometry, ultrasound, magnetometry, dielectric measurement, specific heat, XRD and NQR, Landau-Ginzburg symmetry analysis. Ad hoc items were written for the first-order transition and critical point analysis, the low-temperature dynamics claim, and ultrasound and specific heat.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are source data or a repository available? | C-AVAILABILITY | p.58 |
| P-2 | Do headline quantities (Bc, Tc) carry uncertainties that include model assumptions? | C-UNCERTAINTY | Figs. 1c, 3b |
| P-3 | Are thermometry, field and dilatometer calibrations described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where the effect should be absent (other field directions, high field)? | C-CONTROLS | Fig. 2b, ED Fig. 7 |
| P-5 | Are ordinary alternatives (disorder, spin freezing, kinetic hysteresis) tested by measurement? | C-CONTROLS | abstract, discussion |
| P-6 | Are offsets, subtractions and fits described and robust? | C-PROCESSING | Figs. 2, 4; ED Figs. 4, 6 |
| P-7 | Does the evidence for tier-3 claims exclude ordinary explanations? | C-EVIDENCE | abstract |
| P-8 | Do independent probes support each headline claim? | C-EVIDENCE | abstract |
| P-9 | Do values agree across text, figures, tables and cited sources? | C-CONSISTENCY | all |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Methods |
| P-11 | How many samples carry each result? | C-STATISTICS | Methods |
| P-12 | Is a first-order transition shown to be an equilibrium one (hysteresis against sweep rate, equilibration)? Benchmark: slow equilibration below 200 mK reported for Pr2Zr2O7 (ref. 28) [C-002] | ad hoc | Figs. 2-3 |
| P-13 | Is the critical exponent used to locate the end point justified or varied? Benchmark: unverified judgement (liquid-gas universality from textbooks) | ad hoc | Fig. 3b |
| P-14 | Is a claim of persistent quantum dynamics tested by a dynamical probe such as ac susceptibility? Benchmark: ac freezing reported in refs. 68 and 28 [C-001, C-002] | ad hoc | abstract, p.12 |
| P-15 | Are ultrasound comparisons made between the same acoustic mode and geometry? Benchmark: ref. 50 [C-006] | ad hoc | p.9 |
| P-16 | Does the nuclear Schottky analysis separate amplitude from splitting, with data spanning the peak? Benchmark: ref. 65 [C-008] | ad hoc | pp.42-44 |

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref), 2026-12-26: 51 of the 52 identifiers looked up match; ref. 27 differs only in the form of the first author's surname ("Ciomaga Hatnean"). Notice: ref. 64 (Kondo 1961) has a correction record (doi:10.1143/jpsj.17.413a); no claim leans on it beyond a constant. No retractions found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 26 Kimura 2013 | basis for spin ice, quantum dynamics, CEF scheme, sample #3 | intro, Methods | matches | high |
| 68 Matsuhira 2009 | source of a Weiss temperature | ED Table 3 | matches | high |
| 28 Petit 2016 | Weiss temperature, prior sample | ED Table 3 | matches | high |
| 30 Tokiwa 2018 | specific heat of #1; Weiss temperature | Methods | matches | high |
| 41 Bojesen 2017 | theoretical support for plateau argument | p.7 | matches | high |
| 47 Saito 2005 | comparison for dielectric response | p.8 | matches | high |
| 50 Erfanifam 2014 | comparison for softening | p.9 | matches | high |
| 65 Mirebeau 2005 | basis for T1/tau argument | p.44 | matches | high |
| 31 Sibille 2016 | comparison, metamagnetic anomaly | p.5, p.37 | matches | medium |
| 29 Wen 2017 | disorder | Methods | matches | medium |
| 39 Benton 2018 | disorder | p.5 | matches | medium |
| 40 Sakakibara 2003 | liquid-gas transition in Dy2Ti2O7 | several | matches | medium |
| 63 Nakanishi 2011 | comparison for softening | Methods | matches | medium |
| 66 Xu 2021 | vibronic states | p.45 | matches | medium |
| 35 Patri 2020 | theory of magnetostriction | p.7 | matches | medium |
| 25 Machida 2010 | comparison, Pr2Ir2O7 | p.5, p.37 | matches | low |

Other references (1-24, 27, 32-34, 36-38, 42-46, 48-49, 51-62, 64, 67 and SI 1-10): background or method references, low priority; records matched where looked up.

Citation defects: the main text and Methods cite "Ref. 1" (listed as Balents, a review) for sample growth, the CEF scheme, sample #3 data and the lattice and CEF specific heat, which are items of ref. 26 (Kimura 2013, ref. 1 of the SI list). "Yb2Ti2O7 ...10" and "CdCr2O4 4" point to Sibille 2020 and Takagi 2019 instead of refs. 48 and 49.

Relevant work: the listed refs. 68 and 28 already report spin freezing in Pr2Zr2O7; the paper does not discuss it.
