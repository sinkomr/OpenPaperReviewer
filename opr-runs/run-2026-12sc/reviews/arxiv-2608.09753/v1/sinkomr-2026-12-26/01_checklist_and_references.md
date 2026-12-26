# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: low-temperature STM/STS dI/dV imaging; YSR spectroscopy with a superconducting tip and deconvolution; atom manipulation. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data deposited, with an identifier? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis (deconvolution, fits, filtering) repeatable from the description? | C-AVAILABILITY | S3, S4 |
| P-3 | Do derived values (gaps, ε, widths) carry uncertainties and their basis? | C-UNCERTAINTY | Fig. 1c, 3, 4 |
| P-4 | Are length and energy calibrations consistent? | C-UNCERTAINTY | scale bars, Δ_tip |
| P-5 | Is there a region or condition where the claimed effect should be absent? | C-CONTROLS | Fig. 3 |
| P-6 | Is every ordinary alternative tested by measurement? | C-CONTROLS | p. iv-v |
| P-7 | Is each processing step described and robust to its parameters? | C-PROCESSING | S3 B, S4 |
| P-8 | Is the evidence in proportion to the tier-3 claims? | C-EVIDENCE | abstract, conclusions |
| P-9 | Is there a second, independent line of evidence for the headline interpretation? | C-EVIDENCE | p. v-vi |
| P-10 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, III |
| P-11 | Do text, captions, figures and supplement agree? | C-CONSISTENCY | whole paper |
| P-12 | How many independent crystals, areas, defects and atoms are behind each result? | C-STATISTICS | Fig. 3, 4 |
| P-13 | Are "no correlation" and "no trend" statements quantified? | C-STATISTICS | Fig. 4, S8 |
| P-14 | Can the LDOS maps respond to LDOS changes, given the feedback setpoint? | ad hoc (dI/dV imaging); benchmark C-003 | Fig. 3d, S7, S8 |
| P-15 | Is the energy of a moved atom reproduced after returning it to the same site? | ad hoc (manipulation); unverified judgement | Fig. 3 |
| P-16 | Does the YSR analysis separate J, ρ0, K and Δ, and address the sign of ε? | ad hoc (YSR); benchmark C-002 (Eq. 1 of that work) | Eq. 1, p. v |
| P-17 | Is the CDW alternative tested at the bias, temperature and current where it was reported? | ad hoc (dI/dV imaging); benchmark C-001 | Fig. S2 |

No core card was dropped. From C-CONTROLS, randomization and blinding are not applicable to this kind of measurement.

## Part B: Reference triage

Record lookup by DOI or arXiv identifier (verify_citations.py) was run on the references that carry a link in the PDF; all looked-up records matched by first author and year, and none showed a correction or retraction notice. References [36], [38], [52] and [56] were not looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [35] Wen et al. 2020 | cited at the Friedel-versus-CDW statement; bears on the CDW alternative | p. i, ii | matches | high |
| [45] Liebhaber et al. 2020 | benchmark for the size of the variation; Fe adsorption sites; sensor precedent | p. ii, iii, iv | matches | high |
| [30] Guillamón et al. 2008 | NbS2 gap; no CDW | p. i, ii, iv | matches | high |
| [46] Kiendl et al. 2017 | width as a measure of potential scattering; potential scattering shifts ε | p. ii, v | matches | medium |
| [47] Babkin et al. 2022 | same | p. ii, v | matches | medium |
| [57] Ruby et al. 2016 | four YSR states from crystal-field split d levels | p. iii | matches | medium |
| [29] Leroux et al. 2012 | NbS2 soft phonons, Nb displacements; no CDW | p. i, v | matches | medium |
| [34] Bianco et al. 2019 | predicted NbS2 CDW | p. i, v | matches | medium |
| [33] Heil et al. 2017 | verge of CDW | p. i | matches | medium |
| [62] Leroux et al. 2018 | traces of CDW / polytypism | p. v | matches | medium |

Background, low priority (records match): [1]-[28], [31], [32], [37], [39]-[44], [48]-[51], [53]-[55], [58]-[61], [63], [64]. Not looked up: [36], [38], [52], [56].

Incomplete or placeholder citations: none. The data statement has no Zenodo identifier.

Relevant work not cited: Scarfato et al., arXiv:2406.03294, on the set-point effect in constant-current spectroscopic imaging [C-003]; a reader would expect the point to be addressed where constant-current dI/dV is read as LDOS.
