# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, version v2 |
| Notices on the paper | none found (arXiv abstract page, read 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in the layered antiferromagnet CrPS4 (ordering temperature about 38 K) spin, lattice and electronic degrees of freedom stay coupled up to T* of about 120 K, through a local distortion of the CrS6 octahedra, and that this is passed into an In2Se3 flake placed on top. The Raman data do show phonon behaviour that ordinary anharmonic decay does not explain well above the ordering temperature, to roughly 100 K, and outside work finds short-range spin correlations over a similar range. The further steps are not established. No distortion is measured, the reported rise in electron-phonon coupling is a step between 140 and 170 K that compares resolved spectral replicas with broad bands, and the heterostructure data show no resolved difference from the control where a magnetic effect is claimed. The most important reason is the last: the paper's own In2Se3 linewidths on and off CrPS4 coincide at low temperature, and the frequencies depart from a high-temperature extrapolation equally in both regions.

**In plain language.** The crystal's atomic vibrations do behave unusually well above the temperature where it becomes magnetic. The paper's explanations for this, a change of local atomic structure and a stronger link between electrons and vibrations, are not demonstrated by its measurements. The claim that the effect spreads into a neighbouring non-magnetic material is not supported: the low-temperature changes credited to the magnet cannot be told apart from what the same material does without it.

## 2. What the paper establishes

- The crystals are ordered and oriented, with uniform Cr, P and S over the areas examined, and show the expected phonon anisotropy (A-04, A-05, A-06). Nineteen Raman modes are tabulated (narrower form of A-07).
- A susceptibility maximum at the known Néel temperature near 38 K (B-01, A-03).
- No new Raman mode appears between 4 and 300 K (C-02).
- Several phonons, most clearly B1 and B3, which harden on warming up to about 100 K, depart from anharmonic behaviour well above TN (narrower forms of C-03 and C-10). This is the most solid new observation, and it is visible in the data without a model.
- The A3 mode has the largest low-temperature anomaly, about 4 cm⁻¹ (C-09).
- Outside work supports ferromagnetic short-range correlations up to 100 K and the exchange hierarchy that makes them expected (G-04, G-05).
- The resistance rises on cooling (D-01), and the PL is the Cr³⁺ doublet emission (E-01, A-02).
- The In2Se3 peaks differ by about 0.3 cm⁻¹ between the two room-temperature spots (F-01), and shifts persist in the temperature series, so the layers are not independent (narrower form of F-02; not evidence of magnetic coupling).

The Raman temperature series is dense and the unprocessed spectra are shown. Using an uncovered part of the same In2Se3 flake as the control is a good design.

## 3. Main problems

### 3.1 Critical

#### I-1: The heterostructure data do not show a proximity effect (F-04, F-06, F-07, G-06)

Read from Fig. 8, the low-temperature linewidths of In2Se3 on CrPS4 equal those of the isolated flake: mean over 10-40 K of 1.97 against 2.01 cm⁻¹ for the ~90 cm⁻¹ mode and 1.10 against 1.17 cm⁻¹ for the ~104 cm⁻¹ mode. The "deviation" on CrPS4 is relative to curves that drop to 1.2 and 0.87 cm⁻¹, below anything measured on the isolated flake. Fitting both regions from 130 K up also gives the isolated ~104 cm⁻¹ mode the same low-temperature width excess as the one on CrPS4; for the ~90 cm⁻¹ mode the excess is larger on CrPS4, by less than the high-temperature scatter. For the frequencies (Fig. 7), the same fit for both regions gives low-temperature residuals that match mode by mode, and over the whole range both regions are fitted about equally well (calculations in Group F). The best case for the authors is that two modes on CrPS4 turn down by about 0.1 cm⁻¹ below 30 K while the isolated ones do not; this is no larger than the scatter of the on-minus-off difference.

The shift of about 0.3 cm⁻¹ at room temperature has ordinary explanations (strain, substrate, heating). The Raman signal comes from a 96 nm flake, while magnetic proximity is usually short-ranged [C-010]. A published thick-flake proximity study used an hBN spacer as a control [C-011]; none is used here.

**Resolution.** On-minus-off differences of frequency and width against temperature, on several devices with thin In2Se3, with and without an hBN spacer. A difference that appears below TN and vanishes with the spacer would support the claim.

#### I-2: A local CrS6 distortion, and the causal chain built on it, are not demonstrated (C-07, D-05, E-07, G-02)

The distortion is inferred from phonon shifts. Spin-phonon coupling through exchange modulation produces such shifts without any distortion [C-014]. The cited diffraction result is an anomaly in an average lattice parameter, attributed there to magnetostriction, lattice dynamics or crystal-field effects, not to a local rearrangement [C-002] (A-01). No bond length or angle is measured. The later links, that the distortion changes electron hopping and enhances electron-phonon coupling, rest on it, and the relation ΔQ = √6 m Δr is not dimensionally a mass-weighted coordinate.

**Resolution.** A local structural probe (pair distribution function or EXAFS) from 10 to 200 K. A Cr-S distance change confined to the onset region would support the distortion; its absence within the probe's resolution would remove it.

#### I-3: Stronger electron-phonon coupling at T* is not established (E-03, E-04)

The Huang-Rhys factor in Fig. 5(f) is flat through 120 K and steps between 140 and 170 K, just above the paper's own T* range of 120-140 K. The step compares unlike things: below it the fits use replicas about 29 meV apart; for the high side the only decomposition shown (300 K) is two broad bands about 85 meV apart, and the 170 and 200 K spectra are featureless. The emitting state may also change there: a published study finds doublet emission giving way to quartet emission above about 150 K [C-004]. Sharper structure on cooling shows that vibronic coupling exists, not that it grows. A later analysis calls the coupling weak (S about 0.5) and assigns much of the fine structure to magnon sidebands [C-013].

**Resolution.** One line-shape model at all temperatures, dense points from 100 to 200 K, and lifetimes to identify the emitting state.

### 3.2 Major

#### I-4: The baseline, the 120 K onset and the single coupled state (C-03, C-10, G-01, G-03)

Several curves in Fig. 2 cannot come from Eq. [1] with the mode's own wavenumber: the B1 curve is flat to 120 K, where Eq. [1] requires it to have already fallen 0.11 cm⁻¹, and reproducing it needs an effective wavenumber near 1360 cm⁻¹. Refitting above 140 K with correct wavenumbers keeps clear departures below 80-100 K; the smaller ones at 120 K depend on the fit window, so no onset at 120 or 130 K is fixed. The other probes change at different temperatures (about 110 to 150 K), with no uncertainties and no measured link between them.

**Resolution.** Documented fits over several windows, and residuals plotted against a measured short-range spin correlation.

#### I-5: The split between CrS6 and PS4 modes does not hold (C-05, C-06)

Fig. S5 shows the PS4 breathing mode A10 and the P-S modes A4 and B5 departing from about 90-100 K, while the Cr-S breathing modes A5 and B6 follow their curves. A8 linewidths also depart well above TN. The narrower statement that stands is that four Cr-S-related modes depart from their drawn curves well above TN and A8, A9 follow theirs.

**Resolution.** Residuals for all modes from one baseline, set against the calculated Cr-S participation of each eigenvector.

#### I-6: Spin-phonon coupling constants (C-08)

Eq. [3] is undefined above TN, yet its curves run to about 100 K. No γ, TN, units or uncertainties are given, and several values (B1, A3, B4, A6, A11) differ by about 20-45% from the plotted low-temperature residuals divided by S².

**Resolution.** State the function, parameters and ranges actually used.

#### I-7: Transport and photoconductivity anomalies (D-02, D-04)

R(T) is one cooling trace with a plateau near 115-145 K and saturation below 45 K; contact geometry, repeats and warming runs are not given, and the change in R is far weaker than the published activated behaviour [C-007]. The photocurrent has no points between 100 and 150 K, so a "sudden" drop at T* cannot be resolved; it falls gradually from 150 to 50 K.

**Resolution.** A second device, warming and cooling, with 5 K steps from 80 to 170 K.

#### I-8: XAS does not show a ligand-field change (D-06)

The plotted Cr L3 peak is near 585.7 eV against 576.2 eV reported for CrPS4 [C-009], so the energy axis is off by about 9.5 eV. Two single spectra, one at a nominal 100 K, differ by about as much as their oscillations.

**Resolution.** Referenced, repeated scans at several temperatures with difference spectra.

#### I-9: The B4 assignment of the vibronic progression (E-05)

The fitted spacings spread over about 25-36 meV, which includes several modes. B4 is not totally symmetric, so it does not give an ordinary Franck-Condon progression [C-012], and other studies assign different modes [C-004, C-013].

**Resolution.** Polarised, high-resolution PL at 4 K.

#### I-10: Onset of short-range order from the susceptibility (B-03)

The fitted line crosses zero at about 66 K, above TN, so the data must leave it somewhere; where depends on the fit window, which is not given. Published fits give θ of 19 to 40 K [C-002, C-007].

**Resolution.** A χ0 + C/(T − θ) fit with stated windows and residuals.

## 4. Minor and cosmetic points

- The plotted susceptibility is over ten times smaller than Cr³⁺ with S = 3/2 requires (about 4.6×10⁻⁴ against 7×10⁻³ emu/mol at 300 K); shapes are unaffected (B-02).
- The cusp at TN is weakened at 2 T but still visible in Fig. S3, so "suppressed" holds only in that sense (B-04).
- The study cited for the 19 Raman modes reports 16 peaks; shared frequencies agree (A-07).
- The In2Se3 shift on CrPS4 shows that the layer underneath has some effect, not what kind of coupling it is (F-02).
- The band-gap slope change and the earlier S enhancement attributed to ref. 30 could not be checked (A-08, E-06).
- B1 and B3 harden on warming below 100 K, against the general statement of softening (C-01). Only some modes change at TN (C-04).
- The reason given for the low-temperature resistance saturation is untested (D-03).
- A weak PL at 300 K may reflect emission moving out of the measured range (E-02).
- The isolated ~90 cm⁻¹ In2Se3 mode departs from its curve too, and the "marginal deviation" of that mode on CrPS4 is not specific to it (F-03, F-05).
- The outlook on multifunctionality has no measured functionality behind it (G-07).
- B1 is 84.8 cm⁻¹ in Table S1 and about 85.6-86.0 cm⁻¹ in Fig. 2; B4 is 231 cm⁻¹ in the table and 234 cm⁻¹ in the text.
- The STEM paragraph names In2Se3 where CrPS4 appears to be meant; the Fig. S2 caption calls a HAADF image optical; the Fig. 8 caption says 120 K and the line is near 110 K; the Fig. S6 legend reads "anharmonic fit − exp" while the plotted sign is experiment minus fit; a stray "[45,46]" stands on p. 5; "vibrionic" appears in the abstract.
- There is no PL experimental section and no data or code statement.
- Ref. 7 is listed with an author list that does not match the record of the article with that title.
- The CrPS4 Raman map in Fig. S9 has bright patches that do not obviously match the flake outline in the optical image.

## 5. Concerns raised at intake

Not a focused review: no concerns were given.

## 6. References

Deep-dives were made of refs. 28, 29, 30, 31, 45, 59, 52 and 60. Refs. 31 and 59 support their use (59 to 100 K). Ref. 52 supports the semiconducting behaviour (its resistivity covers 175-300 K only). Ref. 43 reports fewer modes than the paper [C-018]. Ref. 29 supports a b-lattice anomaly with a 140 K minimum but not a local rearrangement. Refs. 28 and 45 were read as abstracts and support their use in part. Ref. 30 could not be judged from its abstract. Ref. 60 is a CrPS4 L-edge study whose energies show the paper's XAS axis to be offset. Of 62 references, 61 records matched; ref. 7 did not: the article with its title and pages is by Fang and co-authors [C-017]. No correction or retraction was found.

Two uncited works bear on the claims: an analysis of the CrPS4 PL fine structure assigning it largely to magnon sidebands [C-013], and a layer-resolved study of magnetic proximity describing it as usually short-ranged [C-010].

## 7. Methods

Crystal growth and structural characterisation are adequate for what is claimed of them. The CrPS4 Raman series is dense and shown raw; its baselines are not documented and do not all follow the stated equation. The heterostructure has a sensible control that is not compared directly with the sample. PL has no described set-up and its decomposition changes with temperature. Transport rests on one trace and a sparsely sampled photocurrent. The susceptibility scale and the XAS energy axis are miscalibrated or mis-converted. The onset temperatures differ between probes by some 40 K. No data or code are available.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first three.

1. Heterostructure: on-off difference curves on several thin-In2Se3 devices with and without an hBN spacer.
2. A local structural probe of the Cr-S geometry from 10 to 200 K.
3. PL with one fit model, dense points from 100 to 200 K, lifetimes and polarisation.
4. Raman refits with stated baselines, checked for laser heating, compared with a measured spin correlation.
5. Transport on a second device with warming and cooling runs.
6. Calibrated, repeated XAS; corrected susceptibility units with a stated Curie-Weiss fit.
7. Deposited spectra, peak tables and fit scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: intercoupled spin-phonon-electronic state far above TN | established in part |
| C-10: spin-phonon coupling up to T* ~120 K | established in part |
| C-05: CrS6 modes change at T*, PS4 modes at TN | established in part |
| C-07: isostructural CrS6 distortion around T* | not established |
| E-03: enhanced electron-phonon coupling from vibronic features | established in part |
| E-04: sudden rise of the Huang-Rhys factor at T* | not established |
| D-02: resistance anomalies at T* and TN | established in part |
| D-04: photoconductivity drop around T* | established in part |
| G-02: distortion from short-range correlations enhances coupling | not established |
| F-04: In2Se3 frequencies deviate at TN on CrPS4 | not established |
| F-06: In2Se3 linewidth anomaly only on CrPS4 | contradicted |
| F-07: proximity effect from CrPS4 magnetism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the b-lattice anomaly suggests a local structural rearrangement | 1 | Partially Supported | Minor | High |
| A-02 | fluorescence dominates the PL above 130 K | 1 | Supported | none | Medium |
| A-03 | CrPS4 is an A-type antiferromagnet with TN about 38 K | 1 | Supported | none | Medium |
| A-04 | STEM shows an ordered structure without significant defects | 1 | Supported | none | Medium |
| A-05 | EDS shows uniform Cr, P and S | 1 | Supported | none | Medium |
| A-06 | angle-resolved polarised Raman shows phonon anisotropy | 1 | Supported | none | Medium |
| A-07 | 19 Raman-active modes observed, as in earlier work | 1 | Partially Supported | Minor | High |
| A-08 | the absorption edge changes slope around 120-140 K | 1 | Cannot Evaluate | Minor | Low |
| B-01 | the feature near 40 K is the antiferromagnetic transition | 1 | Supported | none | High |
| B-02 | the measured susceptibility | 1 | Contradicted | Minor | High |
| B-03 | 1/χ departs from Curie-Weiss at T* ~120 K, showing short-range order | 2 | Partially Supported | Major | Medium |
| B-04 | the cusp at TN is suppressed at 2 T | 1 | Partially Supported | Minor | Medium |
| C-01 | modes soften with increasing temperature through anharmonicity | 1 | Partially Supported | Minor | High |
| C-02 | no new peaks, so no structural transition | 1 | Supported | none | Medium |
| C-03 | the anharmonic fit holds to 130 K and fails below | 2 | Partially Supported | Major | High |
| C-04 | a sudden change at TN from long-range order | 1 | Partially Supported | Minor | Medium |
| C-05 | CrS6 modes deviate at T*, PS4 modes at TN | 2 | Partially Supported | Major | High |
| C-06 | linewidths deviate at T* for CrS6 modes, near TN for PS4 modes | 2 | Partially Supported | Major | Medium |
| C-07 | the phonon data imply a CrS6 distortion around T* | 2 | Unsupported | Critical | Medium |
| C-08 | spin-phonon coupling constants from Eq. [3] | 2 | Unsupported | Major | High |
| C-09 | A3 has the largest coupling constant | 1 | Supported | none | Medium |
| C-10 | spin-phonon coupling persists up to T* ~120 K | 2 | Partially Supported | Major | Medium |
| D-01 | resistance rises on cooling, as for a semiconductor | 1 | Supported | none | Medium |
| D-02 | two resistance anomalies, at T* and at TN | 2 | Partially Supported | Major | Medium |
| D-03 | long-range order makes the resistance temperature-independent | 2 | Unsupported | Minor | Medium |
| D-04 | photoconductivity drops suddenly around T* | 2 | Partially Supported | Major | High |
| D-05 | octahedral distortion changes transport | 2 | Unsupported | Major | High |
| D-06 | XAS shows a changed ligand field at low temperature | 2 | Unsupported | Major | High |
| E-01 | the PL is the 2E to 4A2 transition of Cr3+ | 1 | Supported | none | Medium |
| E-02 | at 300 K non-radiative decay dominates, so the PL is weak | 1 | Partially Supported | Minor | Medium |
| E-03 | overtones on cooling show strong, enhanced electron-phonon coupling | 2 | Partially Supported | Major | Medium |
| E-04 | the Huang-Rhys factor rises suddenly at T* | 2 | Unsupported | Critical | Medium |
| E-05 | the 29 meV progression is carried by the B4 shear mode | 2 | Unsupported | Major | High |
| E-06 | earlier absorption work showed a similar rise of S at T* | 1 | Cannot Evaluate | Minor | Low |
| E-07 | distortion changes the Cr-S length and the configuration coordinate | 2 | Unsupported | Major | High |
| F-01 | the In2Se3 peaks are shifted on CrPS4 at room temperature | 1 | Supported | none | Medium |
| F-02 | the shift establishes coupling between the layers | 2 | Partially Supported | Minor | Medium |
| F-03 | isolated In2Se3 shows no anomaly and follows the anharmonic model | 1 | Partially Supported | Minor | Medium |
| F-04 | In2Se3 frequencies on CrPS4 deviate from anharmonicity at TN | 3 | Unsupported | Critical | Medium |
| F-05 | the ~90 cm⁻¹ mode deviates marginally from T* | 3 | Unsupported | Minor | High |
| F-06 | linewidth anomalies from T* appear only on CrPS4 | 3 | Contradicted | Critical | High |
| F-07 | the anomalies are a proximity effect from CrPS4 magnetism | 3 | Unsupported | Critical | High |
| G-01 | a strongly intercoupled spin-phonon-electronic state far above TN | 2 | Partially Supported | Major | Medium |
| G-02 | distortion from short-range correlations enhances electron-phonon coupling | 2 | Unsupported | Critical | High |
| G-03 | correlations persist above TN and the distortion is coupled to them | 2 | Partially Supported | Major | Medium |
| G-04 | in-plane exchange is stronger and persists above TN | 1 | Supported | none | Medium |
| G-05 | consonance with pair distribution function analysis | 1 | Supported | none | High |
| G-06 | a rare demonstration that a distortion in one layer affects its neighbour | 2 | Unsupported | Major | High |
| G-07 | new possibilities for correlated multifunctionality | 1 | Unsupported | Minor | High |

## Appendix B: Sources

Status as set in Phase 7.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pandey et al., ACS Appl. Mater. Interfaces 18, 19797 (2026), ref. 28 | abstract | confirmed |
| C-002 | Fąs et al., arXiv:2407.17912, ref. 29 | full_text | confirmed |
| C-003 | Budniak et al., Small 16, 1905924 (2020), ref. 30 | abstract | confirmed |
| C-004 | Kim et al., arXiv:2206.04194, ref. 31 | full_text | confirmed |
| C-005 | Balkanski et al., Phys. Rev. B 28, 1928 (1983), ref. 45 | abstract | confirmed |
| C-006 | Baral et al., arXiv:2605.16541, ref. 59 | full_text | confirmed |
| C-007 | Pei et al., arXiv:1602.08174, ref. 52 | full_text | corrected |
| C-008 | Peng et al., Adv. Mater. (2020), ref. 24 | abstract | confirmed |
| C-009 | Buccoliero et al., arXiv:2602.16083, ref. 60 | full_text | confirmed |
| C-010 | Zhong et al., arXiv:2001.03861 | full_text | confirmed |
| C-011 | Maity et al., arXiv:2212.12772, ref. 35 | full_text | confirmed |
| C-012 | Wójcik et al., arXiv:2510.22388 | full_text | confirmed |
| C-013 | Baillie et al., arXiv:2512.09838 | full_text | confirmed |
| C-014 | Granado et al., Phys. Rev. B 60, 11879 (1999), ref. 48 | abstract | confirmed |
| C-015 | Lockwood and Cottam, J. Appl. Phys. 64, 5876 (1988), ref. 49 | abstract | confirmed |
| C-016 | Riesner et al., J. Chem. Phys. 156 (2022), ref. 55 | abstract | confirmed |
| C-017 | Fang et al., arXiv:1508.07414 (record for ref. 7) | abstract | confirmed |
| C-018 | Li et al., ACS Omega 10, 31179 (2025), ref. 43 | full_text | corrected |
| C-020 | Nguyen et al., J. Mater. Chem. C 12, 12468 (2024), ref. 40 | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from rendered figures; no numerical data were available. Refits and recomputations in this review carry that reading error.
- The frequency and linewidth error bars in the figures have no stated origin.
- Refs. 24, 28, 30, 40, 45, 48, 49 and 55, and the record for ref. 7, were read only as abstracts; ref. 30's two specific statements could not be checked.
- The supplementary information is part of the PDF and was complete; there are no ancillary files.
- Heating, strain and calibration questions can only be raised, not tested, from the paper.
- The PL set-up is not described, so response correction could not be assessed.
