# Phase 5: Methods deep-dive

## Topic 1: SHG microscopy as the phase probe

**What the paper does.** Reflection SHG with a 1064 nm picosecond laser, ~10 mW, 100× objective, fixed polarizer and analyzer, sample rotation for polar plots (p. 13–14). SHG maps (Figs 1g, 2c, 3a, 4f, 5c) on log or linear scales; spectra confirm a 532 nm peak; substrate and bare-AgNW spectra are shown as controls (Figs 2d, 4g–h).

**What standard practice requires.** Pump parameters at the sample (pulse width, repetition rate, spot size, intensity), signal shown to scale quadratically with pump power, substrate measured alone, polarization dependence compared with the tensor symmetry, and stability at the operating power [card T-NONLINEAR-OPTICS 4, 6, 7].

**Assessment.** Sound for detecting SHG and mapping its contrast: the 532 nm peak, substrate controls and polar plots are shown. Gap: pulse width, repetition rate, spot size, integration time and detector are not stated, and no power-law dependence is shown. Because intensities are compared across figures (FE regions ~10^4 a.u. versus induced signals of ~20–45 a.u.), unstated integration conditions prevent judging how large the strain- and field-induced signals are relative to the FE phase. Heating by a 10 mW picosecond beam through a 100× objective is not addressed, which matters because the competing high-temperature phase is SHG-silent (C-004).

**Claims affected.** B-02, E-05, E-08, F-04, F-08, D-12.

**What would close it.** Full pump parameters; SHG vs pump power on log axes; acquisition conditions for every map and spectrum, so intensities can be compared; SHG at two powers on an SHG-silent region.

## Topic 2: Raman spectroscopy as the phase criterion

**What the paper does.** 532 nm, ~2 mW, 100× objective, WITec alpha300R; point spectra (Fig. 3c), maps of P1H, P1L and their ratio (Fig. 3d–f), peak fitting (Fig. S4, not supplied), power dependence 0.1–3 mW (Fig. S5, not supplied). The P1L=AFE assignment is taken from refs 39 and 41.

**What standard practice requires.** Calibration and resolution of the shift axis relative to the claimed shift; fitted lineshapes with residuals and uncertainties; assignment by comparison with a reference spectrum of known structure, with competing phases' bands shown absent; alternative causes of a band change separated [card T-VIBRATIONAL-SPECTROSCOPY 1–4, 6–7].

**Assessment.** Partly sound: the spatial Raman–SHG correlation is a genuine second technique and the strongest result of the paper (D-08), the two P1 components are visibly separated in the spectra (D-04), and a power test is described (D-05). Gap: no calibration or resolution; fits not shown; the assignment of P1L to AFE comes from a different regime (heated flakes, C-001) and is not tied to a structural measurement on these samples; the paper's own mention of a 156 cm-1 band in air-aged flakes (D-02) is left unaddressed.

**Claims affected.** D-03, D-07, D-10, D-11, D-12, D-13.

**What would close it.** Raman of a P1L-rich region before and after controlled air exposure and heating cycles; a reference spectrum of AFE NbOCl2 of known structure (e.g. high-pressure or 500 K, as in C-004) measured on the same instrument; Fig. S4 fits with residuals.

## Topic 3: Structural and compositional characterisation of the samples

**What the paper does.** CVT growth recipe given; optical photo, AFM, Raman. No XRD, electron diffraction, STEM, EDS or XPS in the main text (p. 13; Fig. S1 not supplied).

**What standard practice requires.** Phase identity and purity of the crystals; composition measured, not assumed; for a new ferroic state, structural evidence for the claimed symmetry on the measured specimen [cards T-CRYSTAL-GROWTH 3, 5, 8; CL-EXOTIC-GROUND-STATES 2, 5]. For NbOCl2 specifically, single-crystal XRD resolves FE and AFE structures (C-004).

**Assessment.** Gap, and the decisive one: the paper's central claim is about crystal symmetry, yet no structural measurement is made on any sample. This affects every AFE claim at once.

**Claims affected.** A-05, D-03, D-11, D-12, G-03, G-05, G-07.

**What would close it.** Micro-diffraction or STEM on SHG-silent regions; XRD of the bulk crystals; EDS/XPS maps across stripes.

## Topic 4: Sample history, air exposure and stability

**What the paper does.** Exfoliation onto SiO2/Si, gel-film transfer, graphene contacts; measurements in air at room temperature. Time between exfoliation and measurement, storage atmosphere and repeat measurements over time are not stated.

**What standard practice requires.** Processing history and air exposure stated; property shown stable over time [cards T-VAN-DER-WAALS 7; T-SAMPLE-ENVIRONMENT 5; T-REPRODUCIBILITY 5; T-VACUUM-SURFACES 5].

**Assessment.** Gap. "Intrinsic" and "stable" are central words in the title and conclusion, and the paper itself raises air-ageing as a source of the same Raman band. Without sample history these words are untested.

**Claims affected.** D-12, G-05, G-07.

**What would close it.** SHG and Raman maps of freshly cleaved flakes (or flakes cleaved in inert atmosphere and encapsulated), repeated over days to weeks in air.

## Topic 5: Strain determination in the AgNW hybrid

**What the paper does.** Strain estimated with Eq. (1) from AFM heights (Fig. 4e); stated as an upper estimate (p. 10).

**What standard practice requires.** Strain measured in the sample, not inferred from geometry alone, with its spatial variation and uncertainty [cards T-SAMPLE-ENVIRONMENT 4; T-VAN-DER-WAALS 5].

**Assessment.** Gap. The arithmetic is correct, but the bump height (92 nm) exceeds the wire diameter (56 nm), no strain is measured, and the value is not compared with the threshold of ref. 39 (0.65%, FE→AFE, C-002). Near-field enhancement, which the paper raises itself, is not controlled.

**Claims affected.** E-04, E-08, E-09.

**What would close it.** Raman strain map over the wire; dielectric-nanowire control; P1 map at the bend.

## Topic 6: Electrical device and in-situ SHG

**What the paper does.** Two-terminal graphene-contacted device, ~5 µm channel along b, Keysight B1500A, SHG during voltage sweeps (Fig. 5). No current, contact characterisation, sweep rate or cycling data; one device.

**What standard practice requires.** For a field-driven ferroic switching claim: polarization–field loops or an equivalent, with non-switching (charge injection, electrochemical, electrostatic) contributions separated; sweep rate and dwell; both directions [cards CL-EXOTIC-GROUND-STATES 5; T-SAMPLE-ENVIRONMENT 3; T-VAN-DER-WAALS 6].

**Assessment.** Gap. The SHG response is clearly shown with its thresholds and hysteresis, which is the paper's most direct demonstration of stimulus control. But the unipolar response, unexplained by the AFE picture, and the absence of I–V data leave EFISH from built-in fields, charge injection and contact effects untested. Ion migration is less likely for a b-axis device (C-007).

**Claims affected.** F-04, F-07, F-08, F-09, G-06.

**What would close it.** Simultaneous I–V; devices with several channel lengths and symmetric contacts; in-situ Raman of P1 under bias.

## Topic 7: Replication, selection and uncertainty

**What the paper does.** One flake per experiment in the main text (three flakes in Figs 1–3, one hybrid, one device); representative points S1–S7 chosen by hand; Fig. 3g uses "most of the mapped points"; no uncertainties on any quantity.

**What standard practice requires.** Number of samples and how many showed the effect; selection rules; uncertainties [cards C-STATISTICS 1, 3, 4; C-UNCERTAINTY 1; T-REPRODUCIBILITY 1–2].

**Assessment.** Gap. Stripes recur in three flakes, which is some replication of the basic observation, and Fig. S3 is said to show more. The strain and field results rest on one specimen each.

**Claims affected.** B-02, B-03, D-07, D-09, E-09, F-07, F-08.

**What would close it.** Counts of flakes/hybrids/devices measured and showing the effect; uncertainties on period, peak positions, strain and threshold field.

## Topic 8: Availability of data and supplementary material

**What the paper does.** No data or code availability statement; Figs S1–S6 referred to but not supplied, and no ancillary files on arXiv.

**What standard practice requires.** Data behind main results available; supplementary material provided with the paper [card C-AVAILABILITY 1–2].

**Assessment.** Gap. Four claims could not be evaluated because their evidence is only in the missing figures.

**Claims affected.** B-03, D-05, D-07, E-01.

**What would close it.** Supplying Figs S1–S6 and depositing the map and spectral data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Fitting analysis described | not enough detail to tell | D-07; Topic 2 |
| P-3 | Uncertainties on quantities | departs | B-02, E-04, F-07; Topic 7 |
| P-4 | Raman calibration and resolution | not enough detail to tell | D-04; Topic 2 |
| P-5 | Null controls present | complies | B-01, E-05, F-05 |
| P-6 | Selection of flakes and points | not enough detail to tell | D-04, D-09; Topic 7 |
| P-7 | Alternatives tested by measurement | departs | D-11, D-12, E-08, F-04 |
| P-8 | Tier-3 evidence strength | departs | D-12, G-05 |
| P-9 | Independent second method for AFE | departs | D-11, D-12; Topic 3 |
| P-10 | Conclusions match results | departs | E-09, F-08, G-07, G-08 |
| P-11 | Values beyond established limits | complies | F-07 (20 kV/cm below theoretical bound) |
| P-12 | Same value everywhere | departs | F-06 |
| P-13 | Recomputable numbers | complies | E-04, F-07 |
| P-14 | Figures match text | departs | F-06, B-02 |
| P-15 | Duplicated panels | complies | no duplicated panels seen in Figs 1–5 |
| P-16 | Raw data and processing shown | not enough detail to tell | D-08; Topic 1 |
| P-17 | Number of samples | departs | B-03, E-09, F-08; Topic 7 |
| P-18 | Scatter and full data in Fig. 3g | not enough detail to tell | D-09 |
| P-19 | Long-range bulk order | departs | D-12 |
| P-20 | Degradation or secondary phase excluded | departs | D-03, D-12 |
| P-21 | Structural symmetry evidence | departs | D-11, D-12; Topic 3 |
| P-22 | Order-parameter probe | departs | D-12, E-08 |
| P-23 | Sweep conditions for hysteresis | not enough detail to tell | F-03, F-04 |
| P-24 | Coexistence characterised | complies | D-08, D-10 (spatial maps shown) |
| P-25 | Laser heating excluded | not enough detail to tell | D-05, D-06; Topic 1 |
| P-26 | Peak fit justified | not enough detail to tell | D-07 |
| P-27 | Band assignment basis | departs | D-03 |
| P-28 | Intensity ratio validity | not enough detail to tell | D-07, D-09 |
| P-29 | Polarization geometry for axes | complies | A-03, E-02, F-01 |
| P-30 | Thickness determination | complies | A-04, E-03 (few-layer flakes only in S3: B-03) |
| P-31 | Bubbles and wrinkles located | departs | E-04 (bump exceeds wire diameter) |
| P-32 | Strain measured | departs | E-04; Topic 5 |
| P-33 | Contacts characterised | departs | F-04; Topic 6 |
| P-34 | Processing history and air exposure | departs | D-12; Topic 4 |
| P-35 | Signal identified as SHG | complies | B-01, E-05 (532 nm peak, substrate controls) |
| P-36 | Pump parameters at sample | departs | Topic 1 |
| P-37 | EFISH separated | departs | F-04 |
| P-38 | Angle-resolved SHG calibration | departs | C-02, C-03 |
| P-39 | Near-field and flexoelectric SHG excluded | departs | E-08 |
| P-40 | Induced SHG vs FE magnitude | departs | E-05, F-04 |
| P-41 | Crystal phase purity and composition | departs | A-01, A-05; Topic 3 |
| P-42 | AFM heights consistent | departs | E-04 |

## Effect on verdicts

No verdict changed.
