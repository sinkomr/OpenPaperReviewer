# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and replication

**What the paper does.** Deposition and annealing are described completely enough to repeat (SI S20): target, substrate cleaning, distance, pressures, RF power, pre-sputter, furnace geometry, O2 flow, ramp rates, temperature-uniform zone. Thickness is measured by AFM step height for the 5 and 10 min films (SI S1). One film per annealing condition (Table 1: eleven films at 110 nm, more at 60 and 210 nm without a table). Devices D1–D6, one per geometry.

**What standard practice requires.** Growth parameters complete (T-THIN-FILM-GROWTH 1, sound here); replicate films from independent runs and a statement of how many were made and how many worked (T-REPRODUCIBILITY 1–2).

**Assessment.** Sound for the recipe; gap for replication. With one film per condition and no uncertainties, the ranking of neighbouring conditions (860 °C/3 h vs 870 °C or 4 h, 3–5 K apart) and the ΔTc comparison (C-11, 0.4 K) cannot be separated from run-to-run scatter. The 210 nm thickness is not shown to be measured.

**Claims affected.** A-08, C-10, C-11, C-12, E-01, F-02.

**What would close it.** Two or three films per condition near the optimum, with mean and spread of Tc, ΔTc and FWHM; device yield per route.

## Topic 2: X-ray diffraction analysis

**What the paper does.** Symmetric θ–2θ scans (Figs. 1a, 2a); FWHM from peak fits with instrumental broadening "determined from a standard reference sample and subtracted" (SI S2); Williamson–Hall microstrain from a single film thickness; lattice parameter c from 00l peaks; phase percentages from ratios of summed peak intensities (SI Eqs. 2–4).

**What standard practice requires.** Angular calibration for lattice-parameter shifts (T-XRD 4); size/strain separation from several orders of reflection (T-XRD 5); texture-corrected quantitative phase analysis with detection limits (T-XRD 2, 7); for films, more than a symmetric scan for texture (T-XRD 8).

**Assessment.** Gap. Phase identification is reasonable and the multiphase nature is stated (A-09). But the wavelength, step size and fit uncertainties are not given; the Williamson–Hall equation separates size and strain only when several reflections are fitted, while the SI describes fits of one 2212 and one 2201 peak per film and assumes the size term constant because thickness is constant, which does not follow (coherence length need not equal thickness); phase percentages from intensities of differently textured phases are not quantitative (A-10); texture is not measured; strain claims have no in-plane parameter (A-04, A-07).

**Claims affected.** A-02, A-03, A-04, A-06, A-07, A-10.

**What would close it.** Rocking curves, reciprocal-space maps (a and c), FWHM with uncertainties, a stated wavelength and calibration, and quantitative phase analysis with detection limits.

## Topic 3: XPS acquisition and O 1s fitting

**What the paper does.** Kratos AXIS Ultra DLD, monochromatic Al Kα; C 1s at 284.6 eV for referencing; 30 s Ar⁺ etch to ~7 nm before measurement; CasaXPS fits with three O 1s components (lattice ~529.8 eV, Ox⁻+OH⁻ ~531.5 eV, "satellite" ~527/526 eV) (SI S9; Fig. 3). Bi 4f and Cu 2p spectra shown (Figs. S8, S9) without quantification.

**What standard practice requires.** A charge reference that survives the sample preparation and an independent check of it (T-PES 2); constrained fits with stated backgrounds, line shapes and residuals (T-PES 3; C-010); assignments justified by references (T-PES 4); quantification relative to the sampling depth and the homogeneity assumption (T-PES 5); assessment of sputter-induced reduction (T-PES 6).

**Assessment.** Gap, and the main methodological weakness of the chemical argument. The C 1s reference is used after an Ar⁺ etch that removes adventitious carbon, and no check of the energy scale (e.g. Au 4f, Fermi edge) is given. The "satellite" share varies from 12 % to 32 % between films, which an instrumental satellite cannot do (B-01), and its position is given three ways (527, 526, 525 eV). Background type, line-shape constraints and residuals are not given. The probed volume (~7 nm after etching) of a multiphase film mixes Bi2O3, 2201 and 2212 oxygen. Ar⁺ etching preferentially removes oxygen, which the paper itself raises for FIB (p. 3) but not for XPS. The binding energies quoted in SI S9 (Bi 4f5/2 at 155 eV, Cu 2p3/2 at 930.2 eV) were not checked against references in this run and are left as an open question (Q-18).

**Claims affected.** B-01, B-02, B-03, B-04, B-05, D-04, D-05.

**What would close it.** Fits with a fixed satellite ratio from a reference oxide on the same instrument, residuals and uncertainties; spectra without etching and with a gentler (cluster) etch; an independent energy reference.

## Topic 4: Transport and the definition of Tc

**What the paper does.** Four-probe dc measurements with Keithley 6221/2182 in a cryogen-free system (SI S20); normalized R(T) curves (Fig. 4); ΔTc as the FWHM of a Gaussian fit to dR/dT (Fig. S14); Tc tabulated without a stated criterion (Table 1).

**What standard practice requires.** The Tc criterion stated and applied consistently (CL-SUPERCONDUCTIVITY 4); residual resistance and its resolution (item 1); excitation current and geometry (T-TRANSPORT 2, 6).

**Assessment.** Gap. The Tc criterion is never stated, and two tabulated Tc values (49 K, 48 K) lie ~10 K below where the plotted resistance has already vanished (C-06). Measurement current and film/bar geometry are not given, so "lowest normal-state resistance" cannot be assessed (C-04). The Gaussian fit to dR/dT is reasonable as a width measure but fits poorly where dR/dT is asymmetric (Fig. S14a), and no uncertainty is given, which matters for C-11.

**Claims affected.** C-04, C-06, C-11, D-01, D-03.

**What would close it.** State the criterion; recompute Table 1 from the plotted data; give currents, geometry and resistivity; give fit uncertainties.

## Topic 5: Hole-concentration estimate

**What the paper does.** p from the Presland relation with Tc,max = 69 K (the best film) and popt = 0.16; the underdoped branch chosen from a downward deviation of R(T) from linearity (SI S12). The SI states that p was not measured and that the Tc–p plot is not an independent demonstration of the dome.

**What standard practice requires.** An independent p (Hall, thermopower [C-004]) when a doping dependence is claimed; Tc,max equal to the material's optimal Tc (≈90 K for Bi-2212 [C-005]); a modified Z, or no use of the parabola, for disordered samples [C-007].

**Assessment.** Gap. The SI's own caveat is correct and frank, but the main text and abstract present the dome as a result (D-03), and the anchoring of p = 0.16 contradicts the SI's conclusion that all samples are underdoped (D-01). The Tc inputs are themselves partly inconsistent (C-06).

**Claims affected.** D-01, D-02, D-03, D-04, C-02, C-07.

**What would close it.** Room-temperature thermopower or Hall coefficient on each film; otherwise remove the dome claim from the abstract and main text.

## Topic 6: Device measurements and the weak-link claim

**What the paper does.** Lift-off and FIB microbridges (SI S20) with R(T) (Figs. 5b, 6); a constriction D3 with I–V at 2 K and 55 K and an I–V–B map at 55 K (Fig. S16), and Ic(B⊥) at 55 K (Fig. 5d).

**What standard practice requires.** Zero resistance shown in R(T) (CL-SUPERCONDUCTIVITY 1); a stated Ic criterion (item 5; P-58); for interference, a period compared with a stated geometry, repeated sweeps and periodic features separated from background (T-QUANTUM-TRANSPORT 3; P-59, P-60).

**Assessment.** Sound for the demonstration that patterned devices superconduct (E-01, E-02, E-08, E-09). Gap for the weak-link claim: at 55 K the device is resistive (Fig. 5c; Fig. S16a), so the plotted "Ic" is a current at an unstated voltage criterion and exceeds the 2 K switching current; one field sweep; width not given; no Shapiro steps or Ic(T) (E-04, E-06, E-07). Storage conditions for the 60-day test are not stated.

**Claims affected.** E-04, E-06, E-07, E-10, F-02, F-03.

**What would close it.** Ic(B) at low temperature where a zero-voltage state exists, both sweep directions, several temperatures, Shapiro steps; the constriction width; storage conditions.

## Topic 7: Consistency between tables, figures and text

**What the paper does.** The same films appear in Table 1, Tables S1–S2, Figs. 1–4 and S14.

**What standard practice requires.** One value per quantity throughout (C-CONSISTENCY 1).

**Assessment.** Gap. Found: Table 1 FWHM values at 840 and 870 °C where Table S1 has "–" (A-03); c(2201) and microstrain for the 860 °C/3 h film differ between Tables S1 and S2 (A-07); the 2h lattice-oxygen value is 63.39 % in Fig. 3(b) and ~69 % in Fig. 3(c)(ii) (B-03); Tc for 880 °C and 1 h in Table 1 versus the R(T) curves (C-06); "narrowest transition" versus Table 1 (C-11); satellite position 527/526/525 eV (B-01); main text p. 4 "≈ 860◦" lacks the unit C (cosmetic). Separate panels were compared for duplicated data (P-19) and none was found: the R(T) traces and dR/dT fits have distinct noise.

**Claims affected.** A-03, A-07, B-01, B-03, C-06, C-11, F-01.

**What would close it.** A single corrected master table generated from the data.

## Topic 8: Availability of data and code

**What the paper does.** No data or code availability statement; Supplementary Text included in the PDF.

**What standard practice requires.** Data behind the main results deposited or a stated reason (C-AVAILABILITY 1, 2).

**Assessment.** Gap. The raw R(T), XRD and XPS data would allow the inconsistencies of Topic 7 to be resolved directly.

**Claims affected.** C-06, B-01, B-02.

**What would close it.** Deposit the raw R(T), XRD and XPS data and the fit files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 3, 5 |
| P-3 | Uncertainties stated | departs | A-03, B-02, C-11; Topics 2–4 |
| P-4 | Uncertainties propagated | departs | Topic 5; E-05 |
| P-5 | Calibration described | departs | Topics 2, 3 |
| P-6 | Control comparisons | departs | Topic 3 (no reference oxide); Topic 2 (no bare substrate) |
| P-7 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-8 | Alternatives tested by measurement | departs | C-02, C-07, D-04, E-07 |
| P-9 | Processing steps described | not enough detail to tell | Topics 3, 4 |
| P-10 | Unprocessed data shown | complies | Fig. 3 raw points; Fig. S10, S14 raw |
| P-11 | Robustness to processing | departs | B-01, B-02 |
| P-12 | Evidence in proportion | departs | D-03, D-04, E-07 |
| P-13 | Independent lines of evidence | departs | D-03, D-04 |
| P-14 | Conclusions match results | departs | D-03, F-01, F-03 |
| P-15 | Values beyond limits | departs | D-01 (Tc,max 69 K vs ≈90 K) |
| P-16 | Same value everywhere | departs | Topic 7 |
| P-17 | Recomputable numbers | complies | E-05; D-01 (p arithmetic); A-04 (c from 2θ) |
| P-18 | Figures show what text says | departs | A-06, B-03, C-04 |
| P-19 | Separate data in separate panels | complies | Topic 7 |
| P-20 | Number of samples stated | departs | Topic 1 |
| P-21 | Effect sizes with uncertainties | departs | C-11, A-03 |
| P-22 | Choice of examples disclosed | not enough detail to tell | Fig. 3(b) shows 0.5–2 h only; Fig. 4(b) 860–880 °C only |
| P-23 | Scatter fits measurement | departs | D-03 (points on calculated curve by construction) |
| P-24 | Zero resistance, residual given | departs | E-01; Fig. 5(c) residual at 55 K |
| P-25 | Shielding fraction | departs | not measured; optional here (note only) |
| P-26 | Thermodynamic signature | not applicable | dropped in Phase 1 |
| P-27 | Tc criterion stated | departs | C-06; Topic 4 |
| P-28 | Ic criterion; field response | departs | E-04, E-07 |
| P-29 | Which phase superconducts | not enough detail to tell | A-09 (2212 assumed; 2201 Tc is low, so plausible) |
| P-30 | Growth conditions complete | complies | A-01; Topic 1 |
| P-31 | Thickness measured | complies | A-01 (60, 110 nm); 210 nm not shown |
| P-32 | Film composition measured | departs | A-05, C-09 |
| P-33 | Strain state measured | departs | A-04, A-07 |
| P-34 | Interdiffusion measured | departs | invoked p. 3, p. 9 without data |
| P-35 | Substrate contribution excluded | not enough detail to tell | Topic 2 |
| P-36 | Peaks assigned | complies | Figs. 1(a), 2(a) |
| P-37 | Detection limits for phases | departs | A-10 |
| P-38 | Preferred orientation and intensities | departs | A-10 |
| P-39 | Angular calibration | departs | A-04 |
| P-40 | Instrumental broadening; size vs strain | departs | Topic 2 |
| P-41 | Phase-fraction accuracy | departs | A-10 |
| P-42 | More than symmetric scan for texture | departs | A-02 |
| P-43 | Charging control | not enough detail to tell | Topic 3 |
| P-44 | Energy reference checked | departs | Topic 3 |
| P-45 | Constrained fits with residuals | departs | B-01, B-02 |
| P-46 | Basis of assignments | departs | B-01, B-05 |
| P-47 | Quantification and homogeneity | departs | B-02, D-04 |
| P-48 | Depth and sputter artefacts | departs | B-02 |
| P-49 | Sample history, survey spectra | not enough detail to tell | SI S9 mentions survey; not shown |
| P-50 | Terminal configuration | complies | SI S20 (collinear four-probe) |
| P-51 | Geometry and resistivity | departs | C-04 |
| P-52 | Excitation current and heating | departs | Topic 4 |
| P-53 | Interference period vs area | departs | E-06 |
| P-54 | Yield, best vs typical | departs | Topic 1; E-01 |
| P-55 | Independent replicates | departs | F-02 |
| P-56 | Spread related to sample properties | not enough detail to tell | no spread reported |
| P-57 | Ageing and storage stated | departs | E-09 (storage not stated) |
| P-58 | Josephson switching at measurement temperature | departs | E-07 |
| P-59 | Interference form, repeat sweeps | departs | E-04 |
| P-60 | Area vs geometry incl. flux focusing | departs | E-06 |
| P-61 | p independent of Tc | departs | D-03; Topic 5 |
| P-62 | Tc,max equals material optimum | departs | D-01 |

## Effect on verdicts

No verdict changed.
