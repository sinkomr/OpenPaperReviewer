# Checklist and reference triage

## A. Checklist
Techniques: Hall/AHE transport, SQUID magnetometry, XAS/XMCD, dilution-refrigerator transport and critical fields, MBE/XRD, DFT. Ad hoc items were written for the first four. All core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | all |
| P-2 | Do quantities carry uncertainties and stated criteria? | C-UNCERTAINTY | Tsc, Hc2, ρAHE, M |
| P-3 | Are there controls, above all a substrate without film? | C-CONTROLS | magnetometry |
| P-4 | Are alternatives to each headline interpretation tested? | C-CONTROLS | magnetism, competition |
| P-5 | Are processing steps described and robust? | C-PROCESSING | AHE, M(H) |
| P-6 | Is the evidence in proportion to the claim, with independent lines? | C-EVIDENCE | headline claims |
| P-7 | Do values agree across text, figures and samples? | C-CONSISTENCY | all |
| P-8 | Are values within established limits? | C-EVIDENCE | ρAHE, M |
| P-9 | Is the number of samples per condition stated? | C-STATISTICS | thickness series |
| P-10 | Are µemu magnetometry signals separated from substrate, holder and impurity signals? (benchmark: Garcia et al., J. Appl. Phys. 105, 013925, 2009) | ad hoc | SQUID |
| P-11 | Is the Ti valence of the overlayer established against reference spectra? (benchmark: Scheiderer et al., Adv. Mater. 2018) | ad hoc | XAS |
| P-12 | Is the Hall angle implied by ρAHE and ρxx physically sensible? (no external benchmark: unverified judgement) | ad hoc | AHE |
| P-13 | Is Hc2(0) extrapolated from points and a model that fit? (benchmark: Liu et al., Science 2021, Ginzburg-Landau and Tinkham forms) | ad hoc | Hc2 |

## B. Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 24 Maryenko 2023 | prior work on the same interface | p. 2 | matches | high |
| 28 Ning 2024 | sole support for bulk-vacancy attribution | p. 1, 3 | matches | high |
| 37 Al-Tawhid 2022 | vacancy-induced AHE | p. 3 | matches | high |
| 41 Al-Tawhid 2023 | comparison, Tc(ns) | p. 6 | year differs | medium |
| 26 Liu 2021; 43 Arnault 2023 | anisotropy comparison | p. 6 | 26 year differs; 43 matches | medium |
| 38 Maznichenko 2024 | basis of DFT tilt argument | p. 4 | matches | medium |
| 19 Zou 2015 | mobility comparison | p. 2 | found (no reference text to compare) | medium |
| 29 H. Zhang 2025 | coexistence report | p. 1, 7 | year differs | medium |
| 20, 21 | ferromagnetism at KTO(001) | p. 1 | 20 matches; 21 matches | low |

Records: all 53 references carry a DOI and were looked up. Ref 1 carries an erratum (doi:10.1038/nature04773); it is background. Differences reported: year (online against issue year) for refs 8, 9, 11, 17, 26, 29, 30, 41, 49; records found with no comparable reference text for refs 4, 19, 33; ref 51 matched on a second run. No other notice was reported. Other references are background, low priority.

Incomplete citations: the end of the discussion has "[19]" and "[45][19][45]" as stray bracketed numbers (p. 7); the SI has its own numbering.

Relevant uncited work: Scheiderer et al., Adv. Mater. 30, 1706708 (2018), on over-oxidation of LaTiO3 films, because the paper's XAS and growth in ozone bear directly on Ti valence.
