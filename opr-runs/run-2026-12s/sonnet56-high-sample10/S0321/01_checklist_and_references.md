# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (1) triple-axis inelastic neutron scattering with resolution-convoluted peak fitting; (2) assignment of CF, phonon and hybrid modes; (3) DFT finite-displacement phonon calculations. Ad hoc items were written for all three. No user concerns (standard review).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | p. 3–4 |
| P-3 | Do fitted energies, intensities and widths carry uncertainties with a stated origin? | C-UNCERTAINTY 1 | Figs. 2, 4 |
| P-4 | Are uncertainties carried into statements of shift, dispersion and narrowing? | C-UNCERTAINTY 2 | p. 4–10 |
| P-5 | Are energy transfer, resolution and monitor calibration described? | C-UNCERTAINTY 3 | p. 3–4 |
| P-6 | Is there a comparison where coupling should be absent (another Q, another temperature, a non-magnetic analogue, background run)? | C-CONTROLS 1 | p. 4–10 |
| P-7 | Are ordinary alternatives (excited-state CF transitions, thermal population, other phonon branches, spurions, fit model) tested? | C-CONTROLS 3 | p. 4–10 |
| P-8 | Is every processing step (background, fit function, peak count) described? | C-PROCESSING 1 | p. 4 |
| P-9 | Do the features survive other background and peak-count choices? | C-PROCESSING 3 | Figs. 1, 3 |
| P-10 | Is the evidence strong enough for the tier-3 claim of peaks re-emerging against thermal depopulation? | C-EVIDENCE 1 | abstract, p. 5 |
| P-11 | Does more than one independent kind of evidence support the headline claims? | C-EVIDENCE 2 | whole paper |
| P-12 | Do abstract and conclusion match specific results? | C-EVIDENCE 3 | p. 1, 10–11 |
| P-13 | Are values the same in text, figures and abstract? | C-CONSISTENCY 1 | whole paper |
| P-14 | Can stated numbers be recovered from the figures? | C-CONSISTENCY 2 | p. 4–9 |
| P-15 | Do figures show what the text says, with consistent legends? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-16 | Are unfitted, omitted or absent points disclosed? | C-STATISTICS 3 | Figs. 1, 2, 4 |
| P-17 | Are claimed differences larger than the error bars? | C-STATISTICS 2 | Figs. 2, 4 |
| P-18 | Is CF–phonon hybridisation shown by an anticrossing or bound state resolved in the dispersion, with the sign of the shift matching level repulsion? | ad hoc (technique 2); benchmark Čermák et al. 2019, doi:10.1073/pnas.1819664116 | Figs. 2a, 4a |
| P-19 | Are CF intensities compared with a calculation of level populations, including excited-state transitions? | ad hoc (technique 2); benchmark Čermák et al. 2019 (calculated temperature dependence of CF and bound-state intensity) | p. 5, 8, 10 |
| P-20 | Are the magnetic and lattice characters of each peak separated by their Q dependence (form factor vs. phonon structure factor) or another independent test? | ad hoc (technique 2); unverified judgement (standard texts not opened) | p. 4–10 |
| P-21 | Is the resolution function accounted for, and are widths reported as intrinsic with the resolution stated? | ad hoc (technique 1); benchmark Deng and McIntyre, arXiv:2506.18216 (preprint of ref. 16) | p. 4, Figs. 2c, 4c |
| P-22 | Are spurious peaks excluded? | ad hoc (technique 1); unverified judgement | Figs. 1, 3 |
| P-23 | Do the calculated phonons agree with the measured ones where no coupling is expected? | ad hoc (technique 3); benchmark Čermák et al. 2019 (ab initio phonons compared with measured dispersion) | Figs. 2a, 4a |
| P-24 | Are the DFT inputs (magnetic order, 4f treatment, lattice, supercell) stated? | ad hoc (technique 3); unverified judgement | p. 4 |

Core items dropped: C-CONTROLS 2 (randomisation and blinding, not applicable to a single-crystal spectroscopy study); C-PROCESSING 2 is merged with P-1; C-STATISTICS 1 (number of independent samples: one crystal, stated) and 4 (no suspicious lack of scatter) raise nothing beyond P-16/P-17; C-EVIDENCE 4 is covered by P-13 (the one value outside established limits is the Néel temperature); C-CONSISTENCY 4 is merged with P-15 (the panels of Figs. 1 and 3 show distinct data).

## Part B: Reference triage

Record checks were run with `verify_citations.py` (Crossref) on 2026-12-23; abstracts and retraction flags were read from OpenAlex. No retraction is flagged on any record checked.

| Ref | Role | Cited | Record check | Priority |
|---|---|---|---|---|
| 14 (Deng 2026) | Sole cited source for the CF scheme and the CF1/CF2 energies | p. 3 | matches | high |
| 16 (TasVisAn/InsPy) | Basis of the fitting method | p. 4 | matches | medium |
| 8 (Gaudet 2018) | Support for vibronic bound states in Ho pyrochlores | p. 2 | matches | medium |
| 9 (Matsuhira 2000) | Cited for CF-phonon hybrid excitations in Ho2Sn2O7 | p. 2 | matches | medium (suspected mis-citation) |
| 10 (Zhou 2012) | Cited for CF-phonon hybrid excitations in Ho2Ge2O7 | p. 2 | matches | medium (suspected mis-citation) |
| 1 (Loewenhaupt 1979) | Background: first observation in CeAl2 | p. 2 | matches | low |
| 2 (Thalmeier & Fulde 1982) | Background: vibronic bound state theory | p. 2 | matches (abstract record read; lookup by script returned HTTP 429) | low |
| 3 (Witte 2002) | Background: CeCu2 | p. 2 | matches: doi:10.1007/s003390201607 | low |
| 4–7, 11–13 | Background: other CF-phonon systems | p. 2 | all match | low |
| 15 | Instrument description | p. 4 | matches | low |
| 17–25 | DFT methods and codes | p. 4 | 19, 22, 25 match; 17, 18, 20, 21, 23, 24 not checked (no identifier given) | low |

Incomplete or placeholder citations: none. The PDF prints a stray superscript "2" after "changes in the excitation linewidth." (p. 5) where reference 2 appears intended.

Relevant work not cited:
- O'Brien, Deng, et al., "Giant Shifts of Crystal-field Excitations in ErFeO3 Driven by Internal Magnetic Fields", arXiv:2109.07667. Gives the Er3+ level scheme in ErFeO3 (0, 5.79, 13.43, 20.47, 25.64 meV) and reports an excited-state transition near 7.5 meV that grows on heating. A reader would expect it because it bears directly on the 7 meV peak.
- Bhosale et al., "Magnetic excitation spectrum and hierarchy of magnetic interactions in ErFeO3", arXiv:2604.27857. Gives T_N(Fe) = 620 K, CF levels and Er–Er dispersion of CF excitations at low temperature.

Both are preprints.
