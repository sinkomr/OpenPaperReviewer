# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: (1) Hall and resistivity transport with anomalous-Hall extraction, (2) thickness scaling into bulk and surface channels, (3) SQUID magnetometry of exfoliated crystals, (4) DFT anomalous Hall conductivity. Ad hoc items were written for all four. No concerns were given. Dropped core items: C-CONTROLS 2 (blinding does not apply here).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do the scatter and error bars fit the measurement? | C-STATISTICS 4 | Figs. 2, S4, S7 |
| P-2 | Does each headline value carry an uncertainty? | C-UNCERTAINTY 1 | tan θH, σs |
| P-3 | Are data and analysis available? | C-AVAILABILITY 1, 2 | statement p. 5 |
| P-4 | Are uncertainties, including geometry, carried into derived values? | C-UNCERTAINTY 2, 3 | Fig. 2c,d |
| P-5 | Does every conclusion match a result, no more strongly? | C-EVIDENCE 3 | abstract, conclusion |
| P-6 | Are samples and values consistent everywhere, and recomputable? | C-CONSISTENCY 1, 2 | all |
| P-7 | Are processing steps described and raw data shown? | C-PROCESSING 1-3 | Eqs. 4-8, fits |
| P-8 | Do figures show what the text says, with separate data for separate measurements? | C-CONSISTENCY 3, 4 | Figs. 1-3, S |
| P-9 | Is the ordinary Hall part separated from the anomalous part? | ad hoc (1): ρyx = R0 B + anomalous term, Nagaosa et al. [C-002] | B, D |
| P-10 | Are multiband ordinary Hall effects tested by a fit? | ad hoc (1): Shu et al. [C-001] | B, D |
| P-11 | Is σxy compared with σxx against the known scaling regimes? | ad hoc (1): Nagaosa et al. [C-002] | B-05 |
| P-12 | Is the 1/t law tested on logarithmic as well as linear residuals? | ad hoc (2): unverified judgement | C |
| P-13 | Is the surface sheet conductance physically possible, in units of e²/h? | ad hoc (2): unverified judgement (dimensional estimate) | C |
| P-14 | Are geometric factors and current distribution in thick anisotropic crystals controlled? | ad hoc (2): unverified judgement | C |
| P-15 | Are the fitted bulk terms physical (positive σxx)? | ad hoc (2): unverified judgement (positivity of dissipative conductivity) | C |
| P-16 | Can thickness dependence come from differing sample quality? | C-CONTROLS 3 | C |
| P-17 | Is one sample per thickness enough to assign an effect to thickness? | C-STATISTICS 1 | D |
| P-18 | Are magnetometry backgrounds and masses controlled? | ad hoc (3): unverified judgement | D |
| P-19 | Is the temperature-independent susceptibility of physical size? | ad hoc (3): diamagnetic corrections, Bain and Berry [C-006], unverified | D |
| P-20 | Are Hall and M compared on one specimen, same field and temperature? | C-CONTROLS 1 | D |
| P-21 | Is the DFT σxy converged and its magnetic reference stated? | ad hoc (4): unverified judgement | E |
| P-22 | Is the calculated intrinsic value compared with the right measured quantity? | ad hoc (4): Nagaosa et al. [C-002] | E |

## Part B: Reference triage

Records were checked with `verify_citations.py`. The paper prints no identifiers for most entries; the DOIs checked were supplied by the reviewer and matched on first author, year and title.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [17] Shu et al. 2025 | compound background; earlier transport study | p. 1 | matches | none | high |
| [2] Nagaosa et al. 2010 | theoretical basis of AHE | p. 1 | matches | none | high |
| [3] Xiao et al. 2010 | Berry curvature | p. 1 | matches | none | low |
| [15] Fei et al. 2018; [16] Zhao et al. 2021 | background claims G-01, G-02 | p. 1 | matches | none | medium |
| [21] Ortiz et al. 2023 | compound background | p. 1 | matches | none | medium |

Background, low priority, records match: [1], [4]-[7], [9]-[14], [19], [20], [23]-[25]. [8] matches and its record carries a correction notice; no claim leans on it. [18] (Chinese Physics B, 2026) was not checked: no identifier, and a title search did not find it. [22] is the paper's own Supplemental Material.

- **Placeholder or incomplete citations:** [7] and [8] lack page or article numbers in print ([8] shows a DOI string instead).
- **Loosely matched background citations:** [13] is a thermal Hall study of insulating MnPS3, cited for thickness-dependent transverse transport.
- **Relevant work not cited:** none that could be named and verified. [17] is cited, but its transport results are not mentioned (claims B-01, B-06, D-07).
