# Checklist and reference triage

Techniques: single-crystal growth, synchrotron powder XRD, EDS, TEM, resistivity and Seebeck, XPS, ultraviolet and resonant photoemission, XAS, DFT. Ad hoc items are written for transport, photoemission/XAS and DFT.

## Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do the headline quantities (ρ, S²σ, U, band position) carry uncertainties? | C-UNCERTAINTY | Figs. 2, 5, 6 |
| P-2 | Are calibrations, fit parameters and derived-quantity inputs reported? | C-UNCERTAINTY | §2, Figs. 1, 3, 5 |
| P-3 | Does the paper propagate geometry and calibration errors into σ and S²σ? | C-UNCERTAINTY | Fig. 2 |
| P-4 | Do numbers agree between text, figures and derived values? | C-CONSISTENCY | all |
| P-5 | Is there an x = 0 control measured the same way? | C-CONTROLS | all |
| P-6 | Are ordinary alternatives to each mechanism tested by measurement? | C-CONTROLS, C-EVIDENCE | interpretation |
| P-7 | How many independent crystals stand behind each result? | C-STATISTICS | Fig. 2 |
| P-8 | Is processing (background, normalization, subtraction, surface preparation) described? | C-PROCESSING | Figs. 3, 5-9, 11 |
| P-9 | Are raw data and code available? | C-AVAILABILITY | whole paper |
| P-10 | Are DFT configuration and model choices reported? | ad hoc, unverified judgement | §2, Figs. 4, 10 |
| P-11 | Is supplementary material available? | C-AVAILABILITY | Figs. S1-S3 |
| P-12 | Is a resistivity below the parent compound acknowledged and checked? | C-EVIDENCE; benchmark Sales et al. (C-001) | Fig. 2(a) |
| P-13 | Are S and σ measured on the same or demonstrably equivalent specimens? | ad hoc; Borup et al. (C-016, abstract only, so unverified judgement) | Fig. 2(d) |
| P-14 | Are band-identity and surface/bulk claims supported by momentum or depth resolution? | ad hoc; Kang et al. (C-002) as benchmark | Figs. 5, 7, 9 |
| P-15 | Are peak fits constrained and their uncertainties given? | ad hoc, unverified judgement | Figs. 3, 5 |
| P-16 | Are difference spectra above their noise and normalized to flux? | ad hoc, unverified judgement | Figs. 7-9 |
| P-17 | Does the Auger analysis follow the Cini-Sawatzky comparison? | ad hoc; Sawatzky (C-005) | Fig. 6 |
| P-18 | Are valence states assigned against references or multiplet analysis? | ad hoc, unverified judgement | Figs. 8, 11 |
| P-19 | Is a thermoelectric promise supported by zT or a stated application metric? | ad hoc; Snyder and Toberer (C-006) | abstract, conclusions |

Core-card items dropped: randomization and blinding (not meaningful for these measurements); significance testing (no hypothesis tests); image duplication (no repeated panels were seen).

## Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Vijay 2025, J. Phys. Condens. Matter | parent splitting, band positions, valence-fluctuation precedent | pp. 1, 9, 10, 14, 17, 19 | not found under the DOI tried; not checked | none seen | high |
| [2] Vijay 2023 | parent binding energies, Fe doping | pp. 1, 2, 9, 10 | matches | none seen | high |
| [4] Kang 2020 | CoSn flat band background | p. 1 | matches | none seen | high |
| [6] Sales 2021 | doping background; transport benchmark | pp. 1, 2 | matches | none seen | high |
| [27] Kim 2014 | analogy for resistivity drop | p. 6 | matches | none seen | medium |
| [28], [29] | power-factor comparison | p. 7 | match | none seen | medium |
| [30] Mehnert-Birk 2026 | power-factor comparison | p. 7 | matches | none seen | medium |
| [37], [38] Cini, Sawatzky | basis of the U method | p. 13 | [37] DOI found by Crossref: 10.1016/0038-1098(77)90390-8; [38] matches | none seen | high |
| [7], [12] | background statements | p. 2 | match | none seen | low (read because they looked misapplied) |

Background, low priority: [3], [5], [8]-[11], [13]-[26], [31]-[36], [39]-[44]. Records looked up by DOI matched for those with a DOI tried; [11] was not found under the DOI tried and [35] was not checked (the DOI tried belonged to another work); [26] and [34] (software, handbook) not checked; [43] was flagged for first-author spelling (diacritics) only.

Incomplete citations: none as "[ref]"; [9] is listed and not cited. [28]-[30] are given as "et al." without titles.

Relevant work not cited: Huang et al., Phys. Rev. Lett. 128, 096601 (2022), on the strong anisotropy of CoSn resistivity (C-004), directly relevant to a c-axis measurement.
