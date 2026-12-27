# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headlines: XRD (θ-2θ), XPS, resistive transport with a formula-based doping estimate, lithographic devices with Ic(B). SEM is used qualitatively and got no ad hoc items. No user concerns (standard review).

| # | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (Tc definition, fits, XPS constraints) repeatable? | C-AVAILABILITY | SI S2, S9, S12 |
| P-3 | Do Tc, ΔTc, p, c, FWHM carry uncertainties? | C-UNCERTAINTY | Table 1, S1, S2 |
| P-4 | Are instruments and energy scales calibrated? | C-UNCERTAINTY | XPS, XRD |
| P-5 | Is there a control where the effect should be absent (bare substrate XRD, unetched XPS, unconstricted bridge Ic(B))? | C-CONTROLS | Figs. 1-3, 5 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | oxygen/doping, Josephson |
| P-7 | Are processing steps described, and do conclusions survive other choices (satellite in or out of the O 1s total)? | C-PROCESSING | Fig. 3, S14, S17 |
| P-8 | Is evidence proportionate to each headline claim, from more than one method? | C-EVIDENCE | abstract |
| P-9 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, p. 12 |
| P-10 | Do any values lie outside established limits? | C-EVIDENCE | XPS energies, Tc |
| P-11 | Same values everywhere? | C-CONSISTENCY | Fig. 2 vs S2; Fig. 3 vs S9; S1 vs S2 |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | p, ε, Aeff, ΔTc |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-6, S16 |
| P-14 | Is the number of independent films and devices stated? | C-STATISTICS | all |
| P-15 | Are differences large compared with sample-to-sample scatter? | C-STATISTICS | Tc series, devices |
| P-16 | Are XRD lines checked against substrate lines from Cu Kβ / W Lα? (benchmark: spurious Cu Kβ substrate lines on SrTiO3 reported in arXiv:2302.10852) | ad hoc, XRD | Figs. 1a, 2a |
| P-17 | Are phase assignments unique against 00l lines of 2201/2212, with fractions from a method that handles texture and overlap? (Bragg's law; unverified judgement on the fraction method) | ad hoc, XRD | S1, S2 |
| P-18 | Are core-level energies consistent with reported Bi-based cuprate values (Bi 4f7/2 158.5 eV, Cu 2p3/2 933.2 eV, arXiv:cond-mat/9406115)? | ad hoc, XPS | S8, S9 |
| P-19 | Does Ar+ sputtering alter the chemical state? (benchmark: Ar+ changes Bi valency in Bi-2212, OSTI record 6749275) | ad hoc, XPS | S9 |
| P-20 | Is p determined independently of Tc, with a material-appropriate Tc,max? (benchmark: Wang et al. 2021, the paper's ref. 14) | ad hoc, transport | Table 1, Fig. 4f |
| P-21 | Is there a zero-voltage state and a defined Ic criterion? | ad hoc, junction (logic) | Fig. 5d, S16 |
| P-22 | Are bridge dimensions compatible with Josephson behaviour (bridge length against ξ)? (benchmark: arXiv:1505.06887) | ad hoc, junction | D3 |
| P-23 | Is the Fraunhofer period-area relation the one valid for a thin-film planar geometry? (benchmark: Clem, arXiv:1003.0839) | ad hoc, junction | Eqs. 2-4 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 11 Sterpetti 2017 | dome comparison; popt = 0.16 (SI ref 6) | p. 7-8, SI p. 15 | matches | none reported | high |
| 14 Wang 2021 | dome comparison; Presland use (SI ref 11) | p. 8, SI p. 15 | matches | none reported | high |
| 52 Presland 1991 (SI 10) | basis of the p estimate | p. 8, SI p. 15 | matches | none reported | high |
| 50 Nichols 2014 (SI 5) | sole support for the Kα3,4 satellite reading | p. 7, SI p. 11 | matches | none reported | high |
| 48 Gayathri 2021 (SI 2) | support for lattice constants in sputtered films | p. 4, SI p. 6 | matches | none reported | medium |
| 49 Mark 2023 (SI 3) | support for strain reading | p. 5, SI p. 7 | year differs (arXiv 2022, journal 2023); title as printed lacks the formula | none reported | medium |
| 23 Balestrino 2005, 33 Koster 2012 | growth window, Bi volatility | p. 2-3 | not checked | not checked | medium |
| 31 Nane 2013 | degradation at high T | p. 4 | not checked | not checked | medium |
| SI 1 Pakdil 2016 | phase-percentage formula | SI p. 5 | not checked | not checked | medium |
| SI 4 Biesinger 2017 | Cu 2p analysis | SI p. 10 | not checked | not checked | medium |

Background, low priority, record not checked (no identifier given): refs 1-10, 12, 13, 15-22, 24-30, 32, 34-47, 51, 53-57, SI 7-9, 12-14.

Incomplete citations: ref 45 has volume but no page; ref 49's title has lost the compound formula.

Uncited work a reader would expect: Clem, "Josephson junctions in thin and narrow rectangular superconducting strips" (arXiv:1003.0839), for the period-area relation of a thin-film planar junction.
