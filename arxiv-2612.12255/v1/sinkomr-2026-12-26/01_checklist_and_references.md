# Phase 1: Checklist and reference triage

## A. Checklist

Core cards, all applied:

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data, code and supplementary material available? | whole paper |
| P-2 | C-UNCERTAINTY | Do reported quantities carry uncertainties, propagated and calibrated? | Figs. 1–5, rates, spacings |
| P-3 | C-CONTROLS | Are there controls, blinding, and measured tests of alternatives? | NB/SA/DI comparison, LPEM, EELS |
| P-4 | C-PROCESSING | Is processing described, raw data shown, and results robust to it? | spacing extraction, EELS maps, DFT potential |
| P-5 | C-EVIDENCE | Is evidence proportional, independent, and are conclusions no stronger than results? | abstract, Discussion |
| P-6 | C-CONSISTENCY | Do samples, numbers and figures agree with the text? | whole paper |
| P-7 | C-STATISTICS | Are n, effect sizes, selection rules and scatter stated? | LPEM, cryo-EM, drip, rheology |

No core card was dropped.

Ad hoc items (techniques: rheometry, liquid-phase EM, cryo-EM, STEM-EELS, DFT/AIMD, CO2 nanobubble preparation):

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-8 | Are bulk nanobubbles distinguished from droplets, particles and contaminants by a perturbation test or a blank? | Eklund et al. 2021 (doi:10.1016/j.cocis.2021.101427), abstract opened | NB water |
| P-9 | Are pH, electrolyte concentration and exchangeable cation controlled when comparing clay swelling and rheology? | Segad et al. 2012 (doi:10.1021/jp300531y), abstract opened | DI/NB/SA comparison |
| P-10 | Is the beam dose stated against damage and bubbling, with a control for it? | Ilett et al. 2020 (doi:10.1098/rsta.2019.0601), abstract opened | LPEM, cryo-EM, EELS |
| P-11 | Are carbon K-edge features assigned by comparison with reference compounds, separating carbonate from organic carbon? | Macías-Sánchez et al. 2017 (doi:10.1038/s41598-017-12673-0) | Fig. 4b |
| P-12 | Do the DFT models contain the species and concentrations the conclusions name, with sampling and dispersion treatment stated? | unverified judgement | Fig. 5 |

Rheometry items (wall slip, gap, replicates) are covered by P-3 and P-7.

## B. Reference triage

Record check by `verify_citations.py` in this run. The paper prints no identifiers; identifiers were supplied by the reviewer and a failure of a reviewer-supplied identifier is not a fault of the paper.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 32 Xie et al. 2023 | sole support for the 291 eV assignment | p. 8 | matches | none found | high |
| 16 Segad et al. 2012 | support: equilibrium structures resolved by cryo-EM | p. 2 | matches (doi:10.1021/jp300531y) | none found | medium |
| 24 Cerrón-Calle et al. 2022 | support: NB properties | p. 2 | matches (title, year; first author printed with initial) | none found | medium |
| 27 Zheng 2021 | support: LPEM limits for clay | p. 2 | matches (doi:10.1557/s43577-021-00113-4) | none found | medium |
| 13 Whittaker et al. 2023 | one of two supports: two swelling regimes | p. 2 | matches | none found | low |
| 14 Meleshyn and Bunnenberg 2005 | one of two supports: two regimes | p. 2 | matches | none found | low |
| 30 Gournis et al. 2008 | support: layer charge and cation exchange | p. 3 | matches | none found | low |

Other references, background, low priority. Record matches: 1 (the record carries an erratum, doi:10.1016/j.clay.2023.107036), 2, 4, 5, 7, 8 (the record carries a correction, doi:10.1038/s41570-020-0184-1), 9, 15, 18, 19, 23, 38. Neither notice bears on a claim here. Not checked (no identifier in the paper and none supplied or confirmed): 3, 6, 10–12, 17, 20–22, 25, 26, 28, 29, 31, 33–37, 39–43.

Incomplete or placeholder citations: none found. Reference 28 is listed as "A. Meunier, Clays. Clays, 1–472 (2005)", a duplicated title.

Relevant work not cited: Segad et al. is cited, but its finding that Ca-montmorillonite forms stacks with 2 nm spacing while Na-montmorillonite disperses is not discussed although the bentonite contains calcite.
