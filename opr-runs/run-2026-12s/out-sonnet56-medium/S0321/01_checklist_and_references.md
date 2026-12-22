# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: thermal-neutron triple-axis inelastic scattering (CF and phonon spectroscopy) and DFT finite-displacement phonons. Ad hoc items were written for both.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do positions, intensities and widths carry uncertainties, and is their derivation stated? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Is instrumental calibration and resolution stated? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison in which the coupling signature should be absent (other Q, other compound, low T)? | C-CONTROLS | Figs. 1, 3 |
| P-5 | Is each ordinary alternative for the spectral changes excluded by a measurement? | C-CONTROLS | III.A–C |
| P-6 | Are fit model, background, line shape and fixed parameters stated? | C-PROCESSING | Figs. 1–4 |
| P-7 | Do features survive reasonable fit choices? | C-PROCESSING | Figs. 2, 4 |
| P-8 | Is the evidence in proportion to "strong coupling", and do conclusions match results? | C-EVIDENCE | Abstract, IV |
| P-9 | Do text, figures and legends agree on values and labels? | C-CONSISTENCY | whole paper |
| P-10 | Are the claimed differences larger than the fit uncertainties? | C-STATISTICS | Figs. 2, 4 |
| P-11 | Is the |Q| dependence used to separate phonon (rising with Q²) from CF (magnetic form factor) intensity? | ad hoc; Gaudet et al., arXiv:1805.08909 | III |
| P-12 | Is the temperature dependence compared with Boltzmann populations (CF) and Bose factors (phonons)? | ad hoc; Gaudet et al., arXiv:1805.08909 | III |
| P-13 | Are transitions between excited CF levels accounted for at 300–750 K? | ad hoc; O'Brien et al., arXiv:2109.07667 | III.A, III.B |
| P-14 | Is hybridisation shown by an anticrossing or a coupled CF-phonon model? | ad hoc; Čermák et al., doi:10.1073/pnas.1819664116; Gaudet et al. | III.C |
| P-15 | Is the DFT phonon calculation validated against the measured branches before it is used for assignments? | ad hoc; Čermák et al. (benchmark from abstract only) | Figs. 2a, 4a, 5 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Deng, Physica B 726, 418310 (2026) | prior CF energies (5.5, 12.5 meV), sole support | p. 3 | matches | none found | high |
| [8] Gaudet 2018 | one support for vibronic states in Ho pyrochlores | p. 2 | matches | none found | medium |
| [9] Matsuhira 2000 | cited for vibronic states in Ho2Sn2O7 | p. 2 | matches (DOI 10.1088/0953-8984/12/40/103) | none found | medium |
| [10] Zhou 2012 | cited for vibronic states in Ho2Ge2O7 | p. 2 | matches | none found | medium |
| [1], [2] | historical theory of CF-phonon bound states | p. 2 | matches | none found | low |
| [15], [16] | instrument and fitting software | p. 4 | matches | none found | low |

Background, low priority (records looked up, no mismatch noted unless stated): [3]–[7], [11]–[13], [17]–[25]. [20] is cited for PBEsol and is the 1992 Perdew–Wang paper on the local correlation energy, which is background for the functional rather than the PBEsol definition ([22]).

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** the paper does not cite O'Brien et al., arXiv:2109.07667, which gives the full Er3+ level scheme of ErFeO3 and reports an excited-state CF transition near 7.5 meV that grows on heating. A reader would expect it because it bears directly on the features near 7 meV and 12 meV.
