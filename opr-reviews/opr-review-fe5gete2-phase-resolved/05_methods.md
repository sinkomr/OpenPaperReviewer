# Phase 5: Methods deep-dive

## Topic 1: Sample provenance, composition and thermal history

**What the paper does.** One commercial crystal (HQ Graphene) of nominal Fe5GeTe2, exfoliated in UHV for each measurement (p.2). A bulk Fe4GeTe2 reference crystal of unstated origin (p.3). No composition, X-ray diffraction, magnetization or thermal-history information.

**What standard practice requires.** Measured composition and phase purity on the measured specimen, and the thermal history where it is known to matter (T-CRYSTAL-GROWTH 1, 5, 6, 8). For Fe5−xGeTe2 the thermal history controls T_C, the ~100 K first-order transition [C-002] and the scale of phase separation [C-006].

**Assessment.** Gap. The amount of Fe deficiency the paper says is "accommodated" is not known, the result rests on one crystal, and the thermal history that determines whether segregation occurs is unknown.

**Claims affected.** E-03, B-05, D-06.

**What would close it.** EDS/ICP composition, powder XRD, and magnetization of the same crystal; supplier's growth and cooling information; a second crystal.

## Topic 2: STM imaging and phase assignment

**What the paper does.** RT and 4 K topography, bias/current given per image; FFT of the smooth region; 2 nm insets with overlaid unit cells; a histogram mentioned but not shown (Fig. 1).

**What standard practice requires.** Statement of what the height signal represents and its bias dependence, image processing steps, and calibration (T-STM-STS 1, 4, 8; T-IMAGE-ANALYSIS 3, 5).

**Assessment.** Sound for the observation of √3 and 1 × 1 areas; gap for the height value (not shown, single bias) and for the chemical identity of the dark patches, which STM topography alone cannot fix [C-003].

**Claims affected.** B-04, B-05.

**What would close it.** Histogram and bias-dependent heights; STS of dark patches compared with an Fe4GeTe2 surface; FFT of a dark-only region.

## Topic 3: Spatially resolved core-level spectroscopy

**What the paper does.** Ge 3d at hν = 160 eV, ΔE = 20–25 meV, spot < 10 × 15 µm; maps from two integration windows; high-statistics spectra compared with bulk Fe4GeTe2 (Fig. 2a,b,e,h).

**What standard practice requires.** Binding-energy referencing, background and fitting procedure if components are discussed, assignment by reference compound, and the information depth relative to the claim (T-PES 2, 3, 4, 6).

**Assessment.** Sound for detecting two spectral types and assigning one to Fe4GeTe2 via a reference measured on the same instrument — the strongest element of the paper. Gaps: no E_F referencing statement, no ratio map, and the information depth (a few Å at ~130 eV kinetic energy) is not related to the bulk claim.

**Claims affected.** C-01, C-02, C-04, E-03.

**What would close it.** Photon-energy (depth) dependence of the Ge 3d components; ratio or fitted-component maps.

## Topic 4: Micro-ARPES comparison of domains

**What the paper does.** Fermi surfaces at 145 eV and cuts at 108 eV of both domains and the Fe4GeTe2 reference at 20 K (Fig. 2c–j).

**What standard practice requires.** Same k_z (same hν) for comparisons; awareness of matrix-element effects; quantitative band comparison where similarity is claimed (T-ARPES 3, 4).

**Assessment.** Sound: domain and reference are compared at the same photon energies and polarizations; the 90° rotation of Fig. 2i is disclosed. Qualitative only.

**Claims affected.** C-03.

**What would close it.** Overlay of extracted band positions for domain and reference (optional).

## Topic 5: Temperature-dependent ARPES

**What the paper does.** Fe5GeTe2 domain: Γ̄–M̄ cuts at 58 eV (24, 68, 101, 143 K) and constant-energy maps at 145 eV (24, 57, 85, 125 K) and 58 eV (unlabelled), two ramps. Fe4GeTe2 domain: Γ̄–K̄ cuts at 93 eV s-pol, 20–200 K (Fig. 3).

**What standard practice requires.** Temperature steps fine enough for the claimed sharpness; quantitative intensity/width versus T; the control measured in the same geometry; a check that the beam stays on the same domain on warming; stated thermometry (CL-PHASE 2, 7; T-ARPES 4; T-LARGE-FACILITIES 2).

**Assessment.** Gap. The loss of a band is visible in two ramps, but steps of 33–42 K do not resolve abruptness; no quantification; the Fe4GeTe2 control is in a different direction, photon energy and polarization; no position check on warming; thermometry not described; Fig. 3d lacks temperature labels.

**Claims affected.** D-01, D-02, D-03, D-04, D-06.

**What would close it.** Same-geometry control on Fe4GeTe2; 5 K steps 80–140 K with fitted intensity and width; Ge 3d checked at each temperature to confirm the domain.

## Topic 6: Consistency between techniques and length scales

**What the paper does.** Links nm-scale STM patches (Fig. 1f) to 10–100 µm photoemission domains (Fig. 2), stating that domain sizes vary across the sample and between cleaves (p.3).

**What standard practice requires.** Evidence that the objects identified by each technique are the same (C-EVIDENCE 2; T-LARGE-FACILITIES 2).

**Assessment.** Gap. STM shows no large pure 1 × 1 region; photoemission does not resolve the nm patches. The two lines of evidence are consistent but do not refer demonstrably to the same regions. The smooth/mottled distinction in STM and the majority/minority distinction in photoemission are also not mapped onto each other quantitatively.

**Claims affected.** B-05, E-03.

**What would close it.** STM (or photoemission electron microscopy) on the region identified as Fe4GeTe2 by micro-XPS, e.g. by navigation markers.

## Topic 7: Data availability, uncertainties and reporting

**What the paper does.** No data statement; no uncertainties on 0.5 Å or on the transition window; resolutions and photon energies are given in captions (good practice); pressure, time after cleave, and thermometry are not given.

**What standard practice requires.** C-AVAILABILITY 1–2; C-UNCERTAINTY 1, 3; T-VACUUM 1, 6.

**Assessment.** Gap for availability and uncertainties; sound for stating resolution and photon parameters.

**Claims affected.** A-02, B-04, D-01.

**What would close it.** Deposited raw data; uncertainties; vacuum and thermometry details.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis detail | departs | Topics 3, 5, 7 |
| P-3 | One value per quantity | departs | D-02 (T≈100 K vs 100–125 K vs 120 K) |
| P-4 | Recomputable numbers | complies | B-04 (Δc = 0.09 Å) |
| P-5 | Figures match text | departs | F-02; D-03 (Fig. 3d unlabelled) |
| P-6 | Separate panels separate data | complies | Figs. 2, 3 show distinct noise and features |
| P-7 | Control comparison | complies | C-02, C-03 (reference crystal); D-04 partial |
| P-8 | Protection against expectation | departs | C-05 ("purest examples" selected) |
| P-9 | Alternatives tested | departs | B-05, C-04, D-06 |
| P-10 | Independent lines of evidence | complies | C-04 (XPS + ARPES) |
| P-11 | Conclusions match results | departs | E-04, E-05 |
| P-12 | Values beyond limits | complies | lattice parameters, T_C ordinary |
| P-13 | Processing described | departs | Topic 3, 5 |
| P-14 | Unprocessed data shown | complies | raw intensity maps and spectra shown |
| P-15 | Robustness to processing | not enough detail to tell | C-01 |
| P-16 | Sample size/replication | departs | Topic 1; C-05 |
| P-17 | Effect sizes with uncertainty | departs | B-04, D-01 |
| P-18 | Representative data disclosed | complies | C-05 (selection disclosed) |
| P-19 | Scatter fits measurement | not enough detail to tell | Fig. 3b MDCs only |
| P-20 | Uncertainty stated | departs | Topic 7 |
| P-21 | Calibration described | departs | Topics 5, 7 |
| P-22 | E_F and resolution | complies | resolutions stated; E_F referencing not described but features ≫ resolution |
| P-23 | Surface vs bulk bands | departs | C-04, E-03 |
| P-24 | k_z handling | complies | C-03 same hν |
| P-25 | Matrix elements for vanishing band | departs | D-03, D-04 |
| P-26 | BE calibration | not enough detail to tell | Topic 3 |
| P-27 | Peak fitting | not applicable | no fits reported |
| P-28 | Reference compounds | complies | C-02 |
| P-29 | Information depth vs claim | departs | C-04, E-03 |
| P-30 | Sample history, beam damage | not enough detail to tell | A-02 |
| P-31 | STM height as geometry | departs | B-04 |
| P-32 | Tip independence | not enough detail to tell | B-01 (different setpoints/cleaves) |
| P-33 | STM surface vs bulk | departs | B-05 |
| P-34 | Setpoint effects | not enough detail to tell | B-04 |
| P-35 | STM calibration/processing | not enough detail to tell | Topic 2 |
| P-36 | Growth route | departs | Topic 1 |
| P-37 | Measured composition | departs | Topic 1; E-03 |
| P-38 | Homogeneity | departs | the paper's subject; only surface probes |
| P-39 | Specimen per dataset | departs | reference crystal; cleave per figure not stated |
| P-40 | Order-parameter coupling | departs | D-06 |
| P-41 | Transition vs crossover | departs | D-02 |
| P-42 | Bulk thermodynamic signature | departs | D-06 |
| P-43 | Broadening/inhomogeneity | not enough detail to tell | D-01 |
| P-44 | Beam damage | not enough detail to tell | Topic 5 |
| P-45 | Region the beam sees | departs | Topic 6 |
| P-46 | Resolution vs features | complies | captions |
| P-47 | Instrument configuration | departs | beamline only in acknowledgement |
| P-48 | Pressure | departs | A-02 |
| P-49 | Cleaving/cleanliness check | departs | A-02 |
| P-50 | Ageing in vacuum | not enough detail to tell | D-01, D-03 |
| P-51 | Yield, best vs typical | departs | C-05 |
| P-52 | Independent preparations | departs | one crystal |
| P-53 | Thermal cycling/history | not enough detail to tell | D-03 |
| P-54 | FFT/filtering processing | not enough detail to tell | B-02 |
| P-55 | Choice of fields of view | not enough detail to tell | B-01 |
| P-56 | Height calibration/histogram | departs | B-04 |

## Effect on verdicts

No verdict changed.
