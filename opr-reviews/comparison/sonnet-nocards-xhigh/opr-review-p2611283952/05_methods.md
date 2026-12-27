# Phase 5: Methods deep-dive

Nine topics. No technique cards are installed (ablation); the standards below come from the ad hoc benchmarks of Phase 1 and from the sources opened in Phase 4, and are marked where only an abstract was read.

## Topic 1: Specimens and sample identity

**What the paper does.** Flux-grown Sr2IrO4 single crystals (Sec. II) were used for resonant diffraction and XPCS; ground crystals from the same batch (particle size below 20 µm) were used for high-energy powder diffraction and total scattering. The transition temperatures from the two routes are close (structural 243.26 +/- 2.26 K and 240.38 +/- 1.87 K; magnetic 244 +/- 0.8 K, Tables I and II). Number of crystals, composition and magnetic characterisation of the crystals are not reported.

**What standard practice requires.** Show that the specimens used by different probes are the same material, since preparation changes the link between structure and properties in Sr2IrO4 [C-018, abstract level] and defects affect critical scattering [C-001].

**Assessment.** Gap. Single crystal and single powder batch, no replicate, and no bulk characterisation (magnetisation, composition, defect content). The agreement of the transition temperatures is supportive but is itself tied to the fit choices of Topic 3.

**Claims affected.** A-01, A-02, B-03, B-09, C-08.

**What would close it.** Magnetisation of the crystal and of the powder with the weak-ferromagnetic transition, composition, and a second crystal.

## Topic 2: Resonant diffraction measurement and reflection assignment

**What the paper does.** Unfocused beam, about 200 µm, 100-300 K, near the Ir L3 edge; (1 2 0) said to probe in-plane order and (3 2 -4) three-dimensional order (Sec. IV.A, [18, 31]). SM Figs. 2 and 3 show fluorescence and energy scans. Energy of the edge is given as 11.215 (Fig. 4(b)), 11.218 (SM Fig. 2(a)) and 11.229 keV (SM Fig. 3(a), with a note on monochromator calibration). The (1 2 0) rocking-curve peak at 11.229 keV is about 1.4-1.5 times that 10 eV away, while the SM caption speaks of strong resonant enhancement.

**What standard practice requires.** Energy calibration traceable to a reference edge, polarisation analysis or an energy lineshape that identifies magnetic scattering, and a structure-factor argument for the sensitivity of each reflection. The ad hoc benchmark P-26 [C-001] shows the kind of analysis expected of critical scattering at this edge.

**Assessment.** Gap. The measurement is reasonable in design (resonant, two reflections), but the sensitivity assignment on which every 2D and 3D label rests is asserted, no polarisation analysis is shown, and the energy values disagree between sections.

**Claims affected.** A-03, B-01, B-03, B-07.

**What would close it.** Polarisation analysis at (1 2 0) and (3 2 -4), a fine energy scan at (1 2 0), and a structure-factor calculation.

## Topic 3: Critical-scaling analysis of the diffraction intensities

**What the paper does.** Eq. 3 (seven parameters) is fitted to the integrated intensity of the (1 2 0) rocking curve from 100 to 250 K; the intensity at the highest measured temperature is subtracted from every point (Sec. IV.A.1); about 19 points for (1 2 0), about 11 for (3 2 -4). Table I gives beta1 = 0.25 +/- 0.06, beta2 = 0.36 +/- 0.08, beta = 0.334 +/- 0.007, TN = 244 +/- 0.8 K, T3D = 225 +/- 0.03 K and 227 +/- 0.03 K. The fit window (100-227 K for (3 2 -4)) reaches a reduced temperature of 0.56.

**What standard practice requires.** Exponents from a stated critical window, with the fit shown against the chosen transition temperature and its uncertainty [C-001, its Fig. 1(b)], and comparison with published order-parameter exponents 0.195(4) [C-001] and 0.18(1) [C-003].

**Assessment.** Gap. The subtraction of the highest-temperature intensity fixes the baseline by construction (the reference temperature is not stated; the last plotted (1 2 0) points lie at about 0.03-0.04), and the fitted transition temperatures coincide with the last plotted temperatures; the quoted uncertainties (+/-0.03 K on T3D, and 225 against 227 K) cannot be statistical at the temperature spacing; the scatter in the (3 2 -4) inset is 0.15-0.2 against error bars of about 0.02. The published exponents are not discussed. Sound features: the fit and the parameters are shown, and uncertainties are given in Table I.

**Claims affected.** B-02, B-03, B-04, B-05, B-06, B-07, C-09.

**What would close it.** Fits over windows below a reduced temperature of 0.1 with a fixed transition temperature, exponent against assumed TN, and realistic uncertainties.

## Topic 4: Powder diffraction and Rietveld-derived structural quantities

**What the paper does.** High-energy (75 keV) powder diffraction at 15-375 K in 5 K steps, Rietveld refinement; SM Table I lists goodness of fit 61.8-66.4 and Rwp 14.2-15.5 %, a negative Sr displacement parameter at 15 K, O1 and O2 displacement parameters constrained to be equal, and a non-monotonic O1 x. Figs. 2(c,d) and 3 give lattice parameters, octahedral rotation, Ir-O1 bond length and Ir-O-Ir angle, without error bars on the oxygen-derived quantities. The rotation 9.2 deg at 150 K, the basal bond 1.9645 A and the apical bond about 2.09-2.11 A differ from the neutron values 11.8 deg at 4 K, 1.981 A and 2.055 A [C-003]. The apical bond scatters by 0.01-0.02 A (SM Fig. 5(c)).

**What standard practice requires.** Standard uncertainties of refined parameters and interpretation of R values [C-021, C-020, abstract level], and checks of oxygen positions against an oxygen-sensitive probe [C-003].

**Assessment.** Gap for the quantities claims rest on. The lattice parameters are well determined and smooth (sound); the oxygen-derived rotation, angle and bond are small changes (0.9 deg, 0.002 A) from X-ray data weakly sensitive to oxygen (unverified judgement), shown without error bars and with a constrained model.

**Claims affected.** C-02, C-03, C-04, C-05, C-07, C-08, C-12.

**What would close it.** Refinement uncertainties at every temperature, and comparison with neutron data across the same range.

## Topic 5: Baselines and fits for the magnetoelastic scaling

**What the paper does.** The rotation change is fitted by (TN - T)^(2 beta) above an unstated baseline (Fig. 3(a)); the c-axis strain uses a linear baseline fitted to T > 340 K and extrapolated about 140 K (Sec. IV.B.2, [37]). Fig. 3(c) is labelled Delta(dc/dT) in A/K but plots a dimensionless ratio of about 1.0-1.3, and the fit is of the form 1 + A t^0.52.

**What standard practice requires.** A justified non-magnetic baseline, with uncertainties, and a plot of the distortion against the measured order parameter (P-26; Topic 3).

**Assessment.** Gap. The exponent depends on baseline and range, neither is varied; the quadratic relation is built into the fit function and is not tested by plotting distortion against intensity. Sound feature: the Landau derivation behind the form is correct (E-01).

**Claims affected.** C-07, C-08, C-09, C-10.

**What would close it.** Distortion against measured I(T) for the same crystal, with baselines varied.

## Topic 6: XPCS acquisition and controls

**What the paper does.** Focused 50 µm beam, Eiger 1M with 75 µm pixels at 150 cm, 1 h equilibration, 1 Hz frames for 30 min at each temperature (Sec. II). No static reference, no check of flux, attenuation or beam heating, no test of drift, and no cooling-and-warming or repeat of any temperature were found in the text or the SM. The scale bar of 0.004 inverse angstrom in Fig. 4(d) spans about 4.8 pixels by my reading, whereas 75 µm at 1.5 m and 11.215 keV gives about 2.8 x 10^-4 inverse angstrom per pixel (about 14 pixels per 0.004); the factor of about 3 is unexplained and may be a reading or geometry issue (an open question, not a finding).

**What standard practice requires.** A static reference measured under the same conditions [C-005, which shows a Bragg speckle static over 5 h], and two-time analysis for non-equilibrium dynamics [C-019, abstract level].

**Assessment.** Gap. The slow times (1-3 x 10^3 s) are comparable with or longer than the series length, so they rest on extrapolation; the absence of controls leaves drift as an unexcluded explanation. Sound features: Q-resolved ROIs and stated acquisition parameters.

**Claims affected.** A-04, D-01, D-03, D-05, F-02, F-05.

**What would close it.** A static-reference series of the same length, and repeated series at one temperature.

## Topic 7: XPCS processing and model fitting

**What the paper does.** Savitzky-Golay high-pass filtering of the time-averaged image and percentile ROIs (85-98th percentile) (SM Sec. I); g2 normalised and the ISF obtained as (g2 - g_inf)/beta, with g_inf "taken to be unity" when no plateau is reached; a double stretched exponential with five parameters, a single term for (3 2 -4). SM Fig. 9 gives g2(1)/beta/g2(infinity) of 1.0936/0.00886/1.0847 at 200 K and 1.0846/0.01177/1.0728 at 210 K, so the baseline offset is about 9.5 and 6.2 times the contrast; at 215 and 220 K the contrast is 0.003 and 0.005. The plotted lag windows lengthen with temperature (my estimates from the axes, about 0.48, 0.80, 0.92 and 1.45 x 10^3 s, with about 10 % uncertainty), and tau/maximum lag is about 0.43 to 0.45 at every temperature. SM Fig. 11 calls the model a stretched exponential. The fit tables printed in SM Fig. 6(c-e) at 200 K list parameter uncertainties, several of them comparable with the fitted values (my reading of small print).

**What standard practice requires.** Baseline, window and model sensitivity of fitted times and exponents, with uncertainties [C-019, abstract level; P-25].

**Assessment.** Gap. The quantities the headline claims use (gamma above 1, time rising towards T3D) are the ones most sensitive to baseline and window, and none of that sensitivity is shown. Sound feature: SM shows raw g2 for several ROIs and temperatures, including flat 205 K curves.

**Claims affected.** D-01, D-02, D-04, D-05, D-07, D-08.

**What would close it.** Fits with baseline free and fixed and several windows; uncertainties on every plotted time and exponent.

## Topic 8: Link from theory to data

**What the paper does.** Landau minimisation (Eqs. 1-2, SM Sec. II) and a first-order linear-response result (Eq. 4, SM Sec. III); the text then asserts that g = 0 forces gamma = 1, that g > 0 makes elastic-dipole networks, and that the model of Cipelletti and Bouchaud forces gamma about 1.5.

**What standard practice requires.** A calculation that yields a prediction to compare with data; the cited theory [C-006] gives gamma = 3/2 and 5/4 in regimes of an elastic medium, not for a magnetic lattice.

**Assessment.** The two derivations are correct as algebra (sound). The step to the dynamics is asserted: Eq. 4 is a cross-correlation of spin and displacement, no response function or coupling constant is modelled, and no prediction is compared with Fig. 4.

**Claims affected.** E-01, E-03, E-04, E-05, E-06, E-07, F-02.

**What would close it.** A model ISF or timescale, with an estimate of g from the measured magnetostriction.

## Topic 9: Consistency across the paper and availability of data

**What the paper does.** TN appears as about 240 K (text), 244 K (Table I), 243.3 K and 240.4 K (Table II); T3D as 225, 226 and 227 K, and "T3D" for 210 K in the Fig. 3 caption; the Ir L3 energy as in Topic 2; main-text cross-references to SM Fig. S6 point to a figure at 200-205 K, and SM Fig. 9 contains "Fig. ??". Text states the Pk2 peak disappears above 225 K while its widths are fitted to 237 K. No data availability statement and no code were found; the SM was available as an arXiv ancillary file.

**What standard practice requires.** One value per quantity (or an explanation), complete cross-references, and a statement of where data and analysis code can be found (the cards on availability and consistency).

**Assessment.** Gap, mostly minor in effect: the inconsistencies do not change a conclusion by themselves but make the transition-temperature scale ambiguous at the 5-20 K level. The SM is detailed and is a strength.

**Claims affected.** B-04, B-06, B-08, C-04, C-05.

**What would close it.** A single table of transition temperatures with realistic uncertainties; corrected cross-references; a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and location | departs | Topic 9 |
| P-2 | Analysis code or detail | departs | Topics 3, 7; claims D-01, D-05 |
| P-3 | Uncertainties stated | departs | Topics 3, 4; claims B-04, C-03 |
| P-4 | Uncertainties carried through | departs | Topic 5; claims C-08, C-10 |
| P-5 | Calibration described | departs | Topics 2, 6; claim A-03 |
| P-6 | Control where effect absent | departs | Topic 6; claims D-01, B-03 |
| P-7 | Protection against expectation | not enough detail to tell | Topics 3, 6 |
| P-8 | Alternatives tested by measurement | departs | claims B-03, C-08, F-02 |
| P-9 | Every processing step described | departs | Topics 3, 7 |
| P-10 | Unprocessed data available | departs | Topic 9; claims B-02, D-04 |
| P-11 | Robustness to processing choices | departs | Topics 3, 5, 7 |
| P-12 | Evidence matched to claim size | departs | claims F-02, F-03 |
| P-13 | Independent lines of evidence | departs | claims C-08, F-02, F-03 |
| P-14 | Conclusions match results | departs | claims F-02 to F-07 |
| P-15 | Values beyond established limits | departs | claims B-05, C-03; Topics 3, 4 |
| P-16 | Same quantity, same value | departs | Topic 9; claim B-04 |
| P-17 | Numbers recomputable | complies | claim D-08; 07_verification.md (mean gamma recomputed; exponent and tau-window comparisons recomputed) |
| P-18 | Figures show what text says | departs | Topic 5; claims C-10, B-08 |
| P-19 | Separate measurements, separate data | complies | panels of Fig. 4(e-g) and SM Figs. 7, 8 show different data |
| P-20 | Sample size, unit of replication | departs | Topic 1 |
| P-21 | Effect sizes with uncertainties | departs | claims B-07, C-09 |
| P-22 | Analysis choices disclosed | departs | Topics 3, 5, 7 |
| P-23 | Scatter fits measurement | departs | Topic 3; claims B-05, C-07 |
| P-24 | Static XPCS reference | departs | Topic 6; claim D-01 |
| P-25 | g2 baseline, window, two-time | departs | Topic 7; claims D-04, D-05 |
| P-26 | Critical window, TN sensitivity | departs | Topics 3, 5; claims B-02, C-07 |
| P-27 | Rietveld uncertainties, oxygen check | departs | Topic 4; claim C-03 |
| P-28 | Same material across probes | not enough detail to tell | Topic 1; claim A-01 |

## Effect on verdicts

No verdict changed.
