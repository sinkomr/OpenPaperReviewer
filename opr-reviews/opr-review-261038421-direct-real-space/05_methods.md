# Phase 5: Methods deep-dive

## Topic 1: The SJTM signal and its regime

**What the paper does.** Uses a Pb-coated PtIr tip at 48–151 mK; identifies the fluctuation-dominated Josephson signature (Fig. 1E–F); shows Im ∝ gJ (fig. S3); takes gJ ∝ Ic² from P(E)/IZ theory (p. 3); lock-in at 983 Hz with Vmod = 50 µV.

**What standard practice requires.** Showing the signal is Josephson (antisymmetric I–V with a current maximum at µV bias) and that it is in the phase-diffusive regime; commonly also that gJ or Im scales as the square of the normal-state conductance as the tip approaches [C-005, C-009].

**Assessment.** Sound, with a small gap. The Josephson signature and Im ∝ gJ are shown. The GN² scaling is not shown although Fig. 1E–F contain the data for it. Vmod = 50 µV is comparable to the width of the Josephson peak (±100 µV), which broadens gJ but does so equally everywhere and does not affect the spatial pattern.

**Claims affected.** B-01, B-02.

**What would close it.** A plot of gJ (or Im) against the normal-state junction conductance from the Fig. 1E–F approach series.

## Topic 2: Setpoint effects and normalization

**What the paper does.** Most maps stabilize at Vs = 5 mV (Fig. 3, Fig. 2, S7, S16) where, with a >10 meV sample gap plus a 0.92 meV tip gap, the single-particle conductance is small (fig. S4A); one repeat at 14 mV/80 nA (fig. S6, S17); site spectra at 14 mV (fig. S4); bias-dependent maps in the same field (fig. S17). No normalization of gJ by a normal-state conductance.

**What standard practice requires.** Setpoints for every map and a demonstration that interpreted features do not change with them (T-STM-STS item 4; Macdonald et al. on setpoint effects, card source); in Josephson STM, normalization by RN so that tip-height variation does not enter the map [C-005].

**Assessment.** Sound in substance. Stabilizing at 5 mV inside the gap makes the tip height depend on sub-gap current, whose spatial form is not shown, and the 2Q-vs-Q argument (C-04) does not by itself exclude a setpoint effect. The out-of-gap repeat (S6), the site spectra (S4A) and the bias maps (S17) do exclude it. One alternative setpoint is a minimum; normalization was not used.

**Claims affected.** C-04 (Partially Supported, Minor), C-05, C-08.

**What would close it.** A gJ map normalized pixel by pixel by the conductance above Δs + Δt, or maps at two or more out-of-gap setpoints.

## Topic 3: Tip characterization and junction symmetry

**What the paper does.** Pb-coated PtIr tips (preparation not described); tip gap 0.92 meV from Pb/Si(111) with a tip "prepared using the same recipe" (SM p. 22); repeat with a "different microscopic tip" (fig. S7); bulk Fe(Te,Se) and Pb maps with the same kind of tip show no 2Q.

**What standard practice requires.** Characterizing the tip on a known superconductor, repeating key maps with different tips (T-STM-STS item 2) [C-005]; for a symmetry argument, establishing that the junction respects the symmetry used (Choubey and Hirschfeld assume a point-like s-wave tip) [C-001].

**Assessment.** Mostly sound. Two tip apexes give the same pattern, and control samples rule out a generic tip artefact. Whether the Pb/Si(111) characterization used the same tip as the monolayer maps is not stated. The assumption that the junction (apex orbital) is σd-symmetric is used but not stated; the zero lines themselves suggest it holds.

**Claims affected.** B-03, B-05, C-07, D-01.

**What would close it.** Stating the tip history (which apex for which figure, and its characterization), and a remark on the apex-symmetry assumption.

## Topic 4: Map acquisition, registry and processing

**What the paper does.** Simultaneous topography and gJ with pixel-to-pixel registry (Fig. 3, S6, S7); 816 px/nm² in Fig. 3; atoms placed from the top Te/Se lattice; Fourier transforms; constant background g0 ≈ 0.064 µS subtracted in fig. S18; BSCCO Josephson signal = g(0) − mean g(±140 µV); colour scales stated.

**What standard practice requires.** Calibration, drift correction, levelling and FT procedures stated; features visible before processing (T-STM-STS item 8; T-IMAGE-ANALYSIS items 3–5).

**Assessment.** Sound for the claims made. The features are visible in raw line cuts and maps; the g0 subtraction is small and described. Not stated: scanner calibration, drift correction, FT window or symmetrization, pixel density for maps other than Fig. 3. The registry of Fe and bottom Te/Se sites is geometric (from the top-layer lattice), which is standard.

**Claims affected.** C-02, C-03, C-06, C-10, E-03, E-05.

**What would close it.** A processing paragraph covering calibration, drift correction, FT procedure and pixel sizes for every map.

## Topic 5: Modelling of Ic(r)

**What the paper does.** Symmetry analysis to lowest harmonics (fig. S13); tight-binding calculation with the FeSe/STO five-orbital model of ref. 55, hydrogen-like Fe 3d Wannier functions (Zeff = 3.7) evaluated 0.5 nm above the Fe plane, Δ0 = 10 meV, Δt = 1 meV, interband SOC and pairing neglected (fig. S14); extended s± with four gap ratios (fig. S15).

**What standard practice requires.** Realistic Wannier functions including the orbitals that dominate tunneling (here the surface chalcogen p states), tests of robustness to model parameters, and code or enough detail to reproduce [C-001 uses DFT-derived Wannier functions].

**Assessment.** Gap for the exclusion of s±. For the d-wave case the symmetry fixes the zero lines, so the model's crudeness matters little. For s±, where no symmetry forces zeros, the conclusion depends on the spatial form of each pocket's channel, which the model approximates with Fe 3d hydrogenic orbitals only, for FeSe rather than Fe(Te,Se), at one height and four gap ratios. No code is given.

**Claims affected.** D-06 (Partially Supported, Major), D-07, D-11, D-12.

**What would close it.** s± calculations with DFT-derived Wannier functions including Te/Se p orbitals, over tip heights and gap ratios, and the code.

## Topic 6: Controls and comparison materials

**What the paper does.** Measures four further systems (Fig. 5; figs. S8–S11): FeSe/STO, bulk Fe(Te,Se), Pb/Si(111), BSCCO.

**What standard practice requires.** A control in which the effect should be absent and is absent, and a positive reference with known symmetry (C-CONTROLS item 1), ideally under matched conditions.

**Assessment.** Sound in design and a real strength of the paper: the bulk Fe(Te,Se) control shares the top chalcogen lattice with the monolayer and shows no 2Q, and Pb shows none, which together rule out a generic tip or surface artefact. Limits: conditions are not matched (setpoints from 5 mV/6 nA to −8 mV/20 nA), and the d-wave reference is a 1 nm BSCCO field.

**Claims affected.** E-03, E-04, E-05, E-07 (Partially Supported, Minor).

**What would close it.** Larger BSCCO maps and controls at the same setpoint and junction resistance as the monolayer maps.

## Topic 7: Replication, uncertainty and statistics

**What the paper does.** Shows two tip apexes and two setpoints on 1-UC Fe(Te,Se); one field per comparison material. No numbers of films, tips or fields; no uncertainties on any quantity; no measure of zero-line depth or model agreement.

**What standard practice requires.** Sample counts and how representative fields were chosen (C-STATISTICS items 1, 3; T-REPRODUCIBILITY item 1); uncertainties (C-UNCERTAINTY item 1).

**Assessment.** Gap. The headline observation is reproduced under the conditions shown and by an independent group on FeSe/STO [C-010], so the gap does not undermine it, but the reader cannot tell how many films or fields were examined or whether any lacked the pattern, and "almost vanishes" and "very good agreement" are not quantified.

**Claims affected.** C-06, C-07, D-07, D-12.

**What would close it.** Numbers of films, tips and fields measured and showing the pattern; on-line and off-line gJ statistics with a noise floor.

## Topic 8: Samples and growth

**What the paper does.** MBE recipe (Methods); thickness from step height; x ≈ 0.3 via ref. 34; in-situ transfer to the STM; gap-closing at 58 K.

**What standard practice requires.** Repeatable growth conditions, thickness on the measured films, measured composition (T-THIN-FILM-GROWTH items 1, 2, 4).

**Assessment.** Sound for the purpose. Fluxes and temperature measurement are not given; composition is inferred, not measured; neither affects a conclusion. Preparation of the comparison samples (bulk Fe(Te,Se) composition and cleave, BSCCO doping and cleave, Pb film growth) is not described.

**Claims affected.** A-01, A-02.

**What would close it.** Growth fluxes, temperature measurement, and preparation details of all samples.

## Topic 9: Availability of data and code

**What the paper does.** "All data are available in the main text or the supplementary materials." No raw maps, spectra or model code.

**What standard practice requires.** Data for the main results in a repository and code or a reproducible description (C-AVAILABILITY items 1, 2).

**Assessment.** Gap. Figures are not data; the maps on which the zero-line claim rests cannot be re-analysed (for example by drawing an on-line profile).

**Claims affected.** C-06, D-06, D-07.

**What would close it.** Deposit of the gJ maps and spectra (Figs. 2, 3, S5–S8) and the model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 9 |
| P-2 | Code or reproducible analysis | departs | Topic 5; Topic 9; D-06 |
| P-3 | Uncertainties stated | departs | Topic 7; A-02, A-04, B-03 |
| P-4 | Uncertainties propagated | departs | Topic 7 |
| P-5 | Instrument calibration | not enough detail to tell | Topic 4 |
| P-6 | Control where effect absent | complies | Topic 6; E-03, E-04 |
| P-7 | Protection against expectation | not enough detail to tell | not stated; no blinding reported |
| P-8 | Alternatives tested by measurement | complies | C-05, C-08 (setpoint, junction); s± only by model, D-06 |
| P-9 | Processing steps described | complies | Topic 4; C-10 |
| P-10 | Unprocessed data shown | complies | raw line cuts Fig. 2D; maps Fig. 3 |
| P-11 | Robust to processing | complies | C-10 (g0 small) |
| P-12 | Tier-3 evidence strength | departs | D-06, D-11, D-12 |
| P-13 | Independent lines of evidence | departs | D-01 (sign structure from SJTM only); full gap from STS |
| P-14 | Conclusions matched to results | departs | D-11, D-12 (title and conclusion stronger than body) |
| P-15 | Values beyond limits | complies | gap, Tc, Δt within known ranges |
| P-16 | One value per quantity | complies | ξ 1.7 nm, gap, x consistent |
| P-17 | Recomputable numbers | complies | 0.14 nm, 0.19 nm, Δt = 0.92 meV, g0 (verification log) |
| P-18 | Figures match text | complies | Figs. 1–5, S1–S18 |
| P-19 | Separate measurements are separate data | complies | Fig. 3B reproduced in S13C/S14C, stated; Fig. 2D and S18B stated as the same data with g0 removed; S6 and S17 stated as same field |
| P-20 | Sample size stated | departs | Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | Topic 7; C-06, D-07 |
| P-22 | Representative choices disclosed | not enough detail to tell | Topic 7 |
| P-23 | Scatter fits measurement | not enough detail to tell | C-02 (±20% between maxima, no noise figure) |
| P-24 | Recorded signal justified | complies | B-01, B-02 |
| P-25 | Different tips | complies | C-07; Topic 3 |
| P-26 | Surface identified | complies | top Te/Se of monolayer; BiO of BSCCO; bulk cleave not described |
| P-27 | Setpoints stated and varied | complies | Topic 2; C-05 |
| P-28 | Energy resolution | complies | Topic 1 (Vmod 50 µV, mK) |
| P-29 | Gap extraction | not enough detail to tell | A-04 ("larger than 10 meV", no method) |
| P-30 | Calibration, drift, processing | not enough detail to tell | Topic 4 |
| P-31 | Growth repeatable | not enough detail to tell | Topic 8 (no fluxes) |
| P-32 | Thickness on measured films | complies | fig. S2 |
| P-33 | Composition measured | departs | A-02 (inferred) |
| P-34 | Signal from film, not substrate | complies | pattern registered to the film lattice and gap of the film (fig. S2, S4); a substrate contribution is not discussed |
| P-35 | Number of samples | departs | Topic 7 |
| P-36 | Independent preparations | not enough detail to tell | Topic 7 |
| P-37 | Variation related to properties | not enough detail to tell | Te/Se disorder not discussed (Q-4) |
| P-38 | Sample history | complies | in-situ transfer (Methods) |
| P-39 | Comparison with other laboratories | complies | E-03 vs ref. 37 [C-005] |
| P-40 | Pixel sampling adequate | complies | Fig. 3 (≈0.035 nm); not stated for Fig. 5 maps |
| P-41 | Drift and probe effects on positions | not enough detail to tell | Topic 4 |
| P-42 | Filtering or masking | complies | features visible in raw maps; FT procedure unstated |
| P-43 | Choice of fields | not enough detail to tell | Topic 7 |
| P-44 | gJ ∝ Ic² regime shown | complies | Topic 1 (Im ∝ gJ; GN² scaling not shown) |
| P-45 | RN normalization or setpoint independence | complies | Topic 2 (repeat at 14 mV; no normalization) |
| P-46 | Tip characterized on s-wave reference | complies | B-03; Topic 3 (same recipe; same tip not stated) |
| P-47 | Junction symmetry established | departs | B-05; Topic 3 |
| P-48 | Conflicting experiments reconciled | departs | D-05, E-02; ref_14 |

## Effect on verdicts

No verdict changed.
