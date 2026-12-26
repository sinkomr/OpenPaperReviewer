# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: Ni L3-edge RIXS (magnetic dispersion); effective spin-model fitting; O K-edge RIXS (phonons, EPC); O K and Ni L XAS and RIXS maps. Ad hoc items are written for the first three. No user concerns (standard review). No core card was dropped. C-CONTROLS item 2 (randomization, blinding) is read here as "was the analysis fixed independently of the expected answer".

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 11, Ref. [91] |
| P-2 | Do values and sample lists agree throughout? | C-CONSISTENCY | all |
| P-3 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 2–5 |
| P-4 | Is there a comparison where each claimed effect should be absent? | C-CONTROLS | §III–VI |
| P-5 | Are ordinary alternatives tested by measurement or analysis? | C-CONTROLS | headline interpretations |
| P-6 | Is evidence in proportion to the claim (tier 3), and are conclusions matched to results? | C-EVIDENCE | abstract, §VI, §VII |
| P-7 | Are processing steps (background, fits, self-absorption, subtraction) described and robust? | C-PROCESSING | SM S3, S6; Figs. 2–5 |
| P-8 | Is the number of samples and repeats stated; are comparisons backed by effect sizes with uncertainties? | C-STATISTICS | all |
| P-9 | Do reported quantities carry uncertainties, including model and energy-zero uncertainty, and is energy calibration described? | C-UNCERTAINTY | Figs. 2–5 |
| P-10 | Is the magnetic origin of the Ni L3 feature separated from phonons and charge (polarization analysis or equivalent)? Benchmark: Chen et al., doi:10.1038/s41467-024-53863-5 | ad hoc (Ni L3 RIXS) | p. 5 |
| P-11 | Is a claimed ordering wavevector established by a bracketed peak, distinguished from elastic background? Benchmark: Ament et al., Rev. Mod. Phys. 83, 705, doi:10.1103/RevModPhys.83.705 | ad hoc (Ni L3 RIXS) | p. 6 |
| P-12 | Does the fitted spin model have a ground state consistent with the order it assumes (stability of the expansion, condensation threshold for coupled dimers)? Benchmark: Ganesh, Isakov, Paramekanti, arXiv:1109.2646 | ad hoc (spin modelling) | §V |
| P-13 | Is the model compared with data on the same axes, with goodness of fit and a comparison with the competing model? Benchmark: C-CONTROLS alternatives; Chen et al. LSWT fit (P-10 source) | ad hoc (spin modelling) | §V |
| P-14 | Are exchange constants compared like for like (same Hamiltonian, same spin normalization, same bond)? Benchmark: Chen et al. (P-10 source) | ad hoc (spin modelling) | §V, §VII |
| P-15 | Is an EPC-strength statement based on an analysis that removes incident-energy, matrix-element and self-absorption differences (detuning or cross-section model)? Benchmark: Ament, van Veenendaal, van den Brink, EPL 95, 27008, doi:10.1209/0295-5075/95/27008 | ad hoc (O K RIXS) | §VI |
| P-16 | Are phonon peak energies, intensities and overtones obtained by fits with uncertainties, relative to the noise and resolution? Benchmark: same as P-15 | ad hoc (O K RIXS) | Fig. 5 |

## Part B: Reference triage

Record checks: every reference with a DOI or arXiv link in the PDF (94 of 100) was run through `verify_citations.py`. "Title not found" results there come from markup in registry titles; first author and year agreed, so they count as matches. Year differences for [18], [26] and [86] reflect first-posting or online dates and are not citation errors. Correction notices are attached to [8], [10], [15], [17], [67] and [86]; only [17]'s was opened (it adds an acknowledgement and changes no result).

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [17] Chen 2024, LNO-2222 RIXS | source of the 2222 data fitted and compared; magnetic-origin argument; competing spin-wave model | §III–VII | matches | author correction (acknowledgement only) | high |
| [54] Chen, neutron scattering on La3Ni2O7 | gap constraint, spin-charge stripe, bilayer modulation | §V, §VII | matches (arXiv title differs from the cited one) | none | high |
| [89] Chen, La4Ni3O10 RIXS | "dispersions consistent with the data here" | §VII note | matches | none | high |
| [90] Chan, La4Ni3O10 RIXS | same | §VII note | matches | none | high |
| [51] Zhang 2020, density waves in La4Ni3O10 | ordering wavevector, inner-layer node | §IV, §V | matches | none | high |
| [52] Samarakoon 2023 | spin-density wave in La4Ni3O10 | §IV, §V | matches | none | medium |
| [85] Au-Yeung, ARPES | outer-outer coupling in LNO-1313 | §VII | matches | none | high |
| [84] Guan, infrared | interlayer decoupling supports dimer picture | §VII | matches | none | medium |
| [71] Hong, apical phonon overtones | precedent for high-order overtones | §VI | matches | none | medium |
| [24] TenHuisen, Nd4Ni3O10 film | energy comparison | §IV | matches | none | medium |
| [32] Fabbris 2017 | La2−xSrxNiO4 analogy for 3d8L | §III | matches | none | medium |
| [31] Bisogni 2016 | RNiO3 analogy for 3d8L, metallicity | §III | matches | none | medium |
| [37] Dong, EELS | ligand-hole sites | §III | matches | none | medium |
| [75] LaBollita, DMFT on LNO-1313 | d8 Mott monolayer | §VII | matches | none | medium |
| [86] Wang, ARPES | 70 meV kink | §VII | matches (year) | correction, not opened | medium |
| [88] Jia, inelastic x-ray scattering | no phonon softening | §VII | matches | none | medium |
| [11] Chen 2024, 1313 polymorph | crystals, structure | §I, §II | matches | none | medium |
| [30] Miao 2017 | self-absorption correction | §II | matches | none | low |
| [65]–[69] cuprate phonon RIXS | phonon energies | §VI | match; [67] has a correction | not opened | low |

Background, low priority (records match; no other notices beyond those above): [1]–[10], [12]–[16], [18]–[23], [25]–[27], [29], [33]–[36], [38]–[49], [53], [56]–[64], [70], [72]–[74], [76]–[83], [87], [92]–[100] (where a link exists). Not checked for lack of a link: [28], [50], [55], [91] (notes and placeholders, not works).

### Incomplete or placeholder citations

- [50]: "URL will be inserted by publisher".
- [91]: the data repository, "placeholder: repository DOI and URL to be inserted before submission".

### Relevant work not cited

- arXiv:2509.20727 (posted September 2025): O K-edge XAS, RIXS and Raman on La4Ni3O10. It reports three low-energy phonons in O K RIXS, a feature near 100 meV assigned to a bimagnon (with biphonons at 90 and 105 meV in Raman), and estimates SJz of about 56 meV. It bears on the "first time" phonon claim, on features near 106 meV and on the interlayer exchange scale.
- arXiv:2512.22371: muon spin rotation on LNO-1313, reporting magnetic order. A reader would expect it where the paper infers spin order in LNO-1313 from an elastic line.
