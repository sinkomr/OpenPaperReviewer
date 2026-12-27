# Phase 1: Checklist and reference triage

## Part A: Checklist

No concerns were given (standard review), so there are no `user` items.

### Core cards (all seven in `references/checklists/INDEX.md` apply)

| Item | Card | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, and is the place and form stated? | Data statement, p. 5 |
| P-2 | C-AVAILABILITY 2 | Is the analysis described well enough to write it again (peak fitting, k assignment, parabola fit, η2 extraction)? | Figs. 1c, 1d, 2a; Eqs. 3, 4 |
| P-3 | C-UNCERTAINTY 1 | Does each reported quantity carry an uncertainty and a stated way of obtaining it (peak frequencies, Dω, ratio of about 100, ℓη)? | Figs. 1c, 2; pp. 3, 4 |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (vg, η2, ℓη, ratio to the exchange value)? | Fig. 2b; Eqs. 3, 4 |
| P-5 | C-UNCERTAINTY 3 | Is the calibration of the frequency axis, of k and of the field described? | Methods, p. 5; Figs. 1, 2 |
| P-6 | C-CONTROLS 1 | Is there a comparison where the effect should be absent, and is it shown (k ∥ M geometry; control sample)? | Fig. 1e; control sample, pp. 3, 4 |
| P-7 | C-CONTROLS 3 | For each headline interpretation, is every ordinary alternative tested by a measurement (precessional standing waves, phonons, instrument artefact, non-DE origin of the asymmetry, other origin of the k-dependence)? | pp. 2 to 4 |
| P-8 | C-PROCESSING 1 | Is each step from raw spectra to the plotted peak and fit described (background, fit function, error bars)? | Figs. 1c, 1d, 1e, 2a |
| P-9 | C-PROCESSING 2 | Are unprocessed data shown or available for the headline results? | Figs. 1d, 2a |
| P-10 | C-PROCESSING 3 | Do the features survive reasonable changes of processing (fit range, window, functional form)? | Fig. 2a (parabola) |
| P-11 | C-EVIDENCE 1 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | H3, H5, H6, H7 |
| P-12 | C-EVIDENCE 2 | Does more than one independent kind of measurement support each headline claim? | H2 to H6 |
| P-13 | C-EVIDENCE 3 | Does each concluding statement correspond to a result in the body, stated no more strongly? | Abstract, Conclusions |
| P-14 | C-EVIDENCE 4 | Does any value lie beyond an established limit (group velocity, linewidth, intensity)? | Fig. 2b; p. 2 |
| P-15 | C-CONSISTENCY 1 | Does each quantity have the same value wherever it appears? | f0 about 0.5 THz; Dω; ℓη; ratio about 100 |
| P-16 | C-CONSISTENCY 2 | Can the derived numbers be recomputed from the inputs given? | Fig. 2b; Eqs. 3, 4 |
| P-17 | C-CONSISTENCY 3 | Does each figure show what the text says, with labelled axes and units? | Figs. 1, 2 |
| P-18 | C-CONSISTENCY 4 | Do panels shown as separate measurements show different data? | Fig. 1d versus 1e; Fig. 2a Stokes versus anti-Stokes |
| P-19 | C-STATISTICS 1 | Is the number of independent samples and repeats stated? | Whole paper |
| P-20 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties? | Fig. 2; p. 4 |
| P-21 | C-STATISTICS 3 | Are the analysis choices and the choice of the examples shown disclosed? | Figs. 1d, 2a |
| P-22 | C-STATISTICS 4 | Does the scatter fit the measurement? | Figs. 1c, 1d, 2a |

Dropped: C-CONTROLS 2 (randomization and blinding), which does not apply to an instrumental spectroscopy measurement of a single sample.

### Techniques the paper uses, and where ad hoc items were written

Techniques: (1) tandem Fabry-Pérot BLS in backscattering with variable incidence angle; (2) peak fitting and dispersion fitting for f(k) and group velocity; (3) analysis within the inertial Landau-Lifshitz-Gilbert model (secular equation, dipole-exchange spin-wave theory, nonlocal parameters); (4) determination of exchange stiffness from standing spin waves (inside 2). Items were written for (1), (2) and (3). Each names its benchmark; the benchmark sources go through Phase 7.

| Item | Source | Question | Applies to | Benchmark |
|---|---|---|---|---|
| P-23 | ad hoc (BLS) | Is the wave vector assigned from the incidence angle (k = 4π sinθ/λ for backscattering) with the angular aperture, calibration and resolution stated, and is the angle range consistent with the k values shown? | Methods; Fig. 2a (k up to about 23 rad/µm; 4π/λ = 23.6 rad/µm) | Demokritov, Hillebrands, Slavin, Phys. Rep. 348, 441 (2001), doi:10.1016/s0370-1573(00)00116-2 ([21] of the paper) |
| P-24 | ad hoc (BLS) | Is the peak position shown to be independent of interferometer settings (mirror spacing, free spectral range, order overlap), so the peak cannot be an instrumental ghost or alias? | Methods (mirror spacing 0.20 mm; free spectral range 750 GHz) | F. Scarponi et al., Phys. Rev. X 7, 031015 (2017), doi:10.1103/physrevx.7.031015 ([23]); Nizzoli and Sandercock chapter ([51], no identifier, unverified judgement) |
| P-25 | ad hoc (BLS) | Is the Stokes/anti-Stokes asymmetry compared with the calculated cross-section for the mode profile claimed, and is it separated from the magneto-optic asymmetry that an absorbing film gives for any mode with k ⊥ M? | p. 3; Fig. 1d | R. E. Camley, P. Grünberg, C. M. Mayr, Phys. Rev. B 26, 2609 (1982), doi:10.1103/physrevb.26.2609 ([33]) |
| P-26 | ad hoc (BLS) | Are laser power, spot heating and its dependence on incidence angle stated, and is the frequency shown independent of power? | Methods; Fig. 2a | No verified benchmark: unverified judgement |
| P-27 | ad hoc (BLS) | Are phonon contributions excluded by polarization-resolved spectra and stated polarization settings? | p. 3; Methods | S. Demokritov and E. Tsymbal, J. Phys.: Condens. Matter 6, 7145 (1994), doi:10.1088/0953-8984/6/36/002 ([27]) |
| P-28 | ad hoc (fitting) | Is the functional form of f(k) tested against alternatives, and does the curvature carry a fit uncertainty? | Fig. 2a, 2b | JCGM 100:2008, doi:10.59161/JCGM100-2008E |
| P-29 | ad hoc (fitting) | Is the exchange stiffness extracted from standing-wave spectra with mode indices, field, boundary conditions and an uncertainty, and is it consistent with the spectrum in Fig. 1b? | p. 3; Fig. 1b | B. A. Kalinikos and A. N. Slavin, J. Phys. C 19, 7013 (1986), doi:10.1088/0022-3719/19/35/014 ([24]) |
| P-30 | ad hoc (theory) | Is the dipolar contribution to the inertial dispersion calculated and shown to be negligible, not asserted? | p. 3 ("minuscule effect") | [24]; S. V. Titov et al., Phys. Rev. B 105, 214414 (2022), doi:10.1103/physrevb.105.214414 ([32]) |
| P-31 | ad hoc (theory) | Is the secular-equation fit in Fig. 1c specified (η, α, Ms, g, anisotropy, fixed or free) and is the agreement quantified? | Fig. 1c | M. Cherkasskii et al., Phys. Rev. B 106, 054428 (2022), doi:10.1103/physrevb.106.054428 ([25]) |
| P-32 | ad hoc (theory) | Are the linewidth of the inertial peak and the implied propagation length compared with the previous measurement of the inertial resonance and with what "propagating" requires? | Fig. 1d; p. 2 | K. Neeraj et al., Nat. Phys. 17, 245 (2021), doi:10.1038/s41567-020-01040-y ([19]) |
| P-33 | ad hoc (theory) | Is a wave-vector-dependent inertial parameter separated from the wave-vector-dependent Gilbert damping that the paper itself calls established, and from other k² contributions? | p. 4 | R. Mondal and L. Rózsa, Phys. Rev. B 106, 134422 (2022), doi:10.1103/physrevb.106.134422 ([38]); F. Reyes-Osorio and B. K. Nikolić, Phys. Rev. Lett. 135, 246701 (2025), doi:10.1103/sl4k-pcvq ([9]) |

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on all 46 references that have a DOI or arXiv identifier (output saved in the work folder as `verify_refs.txt`). All 46 records exist and agree with the reference text on first author, year and title (for [8] and [36] the title was compared by hand and agrees). Ref. [51] (a book chapter) has no identifier: not checked. DOIs were found by Crossref title search and then confirmed; volume and article numbers of [9], [14], [31], [44] and [37] were also read from Crossref and agree with the paper's list. Notice: [37] (Wang et al., PRL 130, 096701) carries a publisher correction (erratum PRL 131, 079903, confirmed on the APS page; its content is not shown there).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] Neeraj et al., Nat. Phys. 17, 245 (2021) | Comparison or benchmark for the peak frequency; the only prior measurement the identification is compared with; the "uniform limit" prior | p. 1 (abstract context), p. 2 (frequency), p. 5 | matches | none found | high |
| [25] Cherkasskii et al., PRB 106, 054428 | Basis of the secular equation used in Fig. 1c | p. 2, p. 3 | matches | none found | high |
| [14] Rodriguez et al., PRL 132, 246701 | Theoretical basis (secular equation, nutation frequency) | pp. 1, 2, 3 | matches | none found | high |
| [38] Mondal and Rózsa, PRB 106, 134422 | Theoretical basis of the inertial dispersion and what "current theory" predicts for vg | p. 4 | matches | none found | high |
| [9] Reyes-Osorio and Nikolić, PRL 135, 246701 | Sole microscopic support for spatially nonlocal inertia and memory description | p. 4 (several times), p. 5 | matches | none found | high |
| [33] Camley, Grünberg, Mayr, PRB 26, 2609 | Basis for the asymmetry explanation (optical overlap with surface-localized waves) | p. 3 | matches | none found | high |
| [32] Titov et al., PRB 105, 214414 | Theoretical basis for inertial analog of Damon-Eshbach waves (with [30, 31]) | p. 3 | matches | none found | high |
| [37] Wang et al., PRL 130, 096701; [36]; [35] | Comparison: group velocities of antiferromagnetic magnons | p. 4 | matches | [37]: correction (erratum), not shown to touch the velocity | medium (read abstracts; short deep-dive on [37]) |
| [31] d'Aquino and Hertel, PRL 135, 216705 | Theory: nonreciprocal inertial spin waves (support for Eq. 2) | p. 3 | matches | none found | medium |
| [24] Kalinikos and Slavin, J. Phys. C 19, 7013 | Basis of the dipole-exchange formalism extended in the theory | p. 3 | matches | none found | medium |
| [34] Stashkevich et al., JAP 102, 103905 | Cited for increasing asymmetry with k | p. 3 | matches | none found | medium |
| [26] Zhang et al., PRB 67, 075407 | Support for thickness-dependent acoustic resonances | p. 3 | matches | none found | medium |
| [27] Demokritov and Tsymbal, JPCM 6, 7145 | Support for polarization selection of phonons | p. 3, p. 5 | matches | none found | medium |
| [43] Hartmann et al., arXiv:2512.07378; [44] Hartmann et al., Commun. Phys. 9, 292 | Support for retarded-damping expansion yielding the Gilbert and inertial terms | p. 4 | matches | none found | medium |
| [45] Tserkovnyak et al.; [46] Nembach et al.; [47] Li and Bailey; [48] Hankiewicz et al. | Support for nonlocal Gilbert damping (precedent) | p. 4 | matches | none found | medium |
| [28] Ciornei et al.; [29] Wegrowe and Ciornei | Basis of Eq. 1 | p. 3 | matches | none found | medium |
| [11] De et al.; [20] Unikandanunni et al. | Support for "all observations ... uniform excitations"; prior observations | p. 1 | matches | none found | medium |
| [30] Damon and Eshbach; [21], [22], [23] | Background and method references | pp. 2, 3 | matches | none found | low |

Background, low priority, record and notices checked, all matching with no notice: [1], [2], [3], [4], [5], [6], [7], [8], [10], [12], [13], [15], [16], [17], [18], [35], [36], [39], [40], [41], [42], [49], [50]. [51] is not checked (no identifier). Refs. [15] to [18] are cited for "established techniques of material, device, and spin-torque engineering"; their topics (interlayer coupling, CoFeB/Ta/MgO phases, Fe-Si anisotropy, Co-stripe FMR) bear on that sentence only loosely.

### Incomplete or placeholder citations

None found: every bracketed number in the text has an entry in the reference list (1 to 51) and no "[ref]" placeholder appears. The 2026 references ([2], [10], [35], [44], [49], [50]) all resolved in the registries.

### Relevant uncited work

- M. Cherkasskii, M. Farle, A. Semisalova, "Dispersion relation of nutation surface spin waves in ferromagnets", Phys. Rev. B 103, 174435 (2021), doi:10.1103/physrevb.103.174435. The record exists (Crossref, confirmed in this run). A reader would expect it because the paper's Eq. 2 and its surface-localized inertial waves in a film are the subject of its title, and because ref. [32], which the paper does cite, describes it as having predicted "the surface nature of nutation waves and their relatively low group velocity ... in ferromagnetic films". Only that secondary description was read, so what it predicts is unverified judgement.

## Reading list for Phase 4 (fixed after Phase 2)

[19], [25], [38], [9], [33], [32], [14]; plus [37] as the support for a headline-adjacent comparison.
