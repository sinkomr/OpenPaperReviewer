# Phase 5: Methods deep-dive

## Topic 1: On-chip photoconductive sampling as it was used

**What the paper does.** A femtosecond pump (680 nm, 1 mW, 80 MHz) is focused on the metal edge of the flake; a delayed probe gates an LT-GaAs switch in the readout line; a lock-in records the sampled current (pp. 4, 11; Fig. 1a). The switch lifetime is given as "<2 ps".

**What standard practice requires.** A measured instrument response, the electrical layout from device to switch, an estimate of the device's own RC time, the spot size and the fluence, and a check that the response is linear in pump power. C-001 addresses device resistance and capacitance explicitly before assigning its response time to the material, and reports fluences (1 to 16 µJ/cm²) and fluence dependence.

**Assessment.** Gap, with a sound core. The technique is appropriate and the traces show that it resolves a rise of 5 to 7 ps, so decays of 14 to 70 ps are within reach. Missing: the instrument response; how a switch grown on GaAs is integrated with flakes on SiO2/Si; device resistance and capacitance; spot size; fluence. If the focus is diffraction limited (about 0.7 µm for NA 0.5), 12.5 pJ per pulse gives a fluence of order 1 mJ/cm², roughly a hundred times the highest fluence in C-001; no power dependence is shown, so linearity and the absence of heating or damage are not established. Both traces in Fig. 1b sit above zero before the pulse, which indicates either an offset or a component that outlasts the 12.5 ns between pulses.

**Claims affected.** A-03, A-04, B-02, B-03, D-02.

**What would close it.** The instrument response, a device RC estimate, the spot size and fluence, and transients at several pump powers.

## Topic 2: Contacts and device characterisation

**What the paper does.** Evaporates Ni/Au on MoS2 and Ag on MoSe2 at stated rates and pressure and calls the contacts Ohmic; presents a WSe2/Au device as a Schottky contact (pp. 4, 6, 11).

**What standard practice requires.** Output and transfer curves, ideally against temperature, for the devices measured (P-30); a control that changes only the contact. C-003 describes disorder and Fermi-level pinning as typical of metal-semiconductor interfaces.

**Assessment.** Gap. No electrical characterisation of any device is shown. The Schottky control differs in semiconductor and is not described in the Methods. Channel lengths, flake thicknesses for Figs. 1 to 3, and device counts are not given. The fabrication parameters themselves are stated clearly enough to repeat.

**Claims affected.** A-01, A-02, C-01, C-03, D-01.

**What would close it.** Current-voltage curves with temperature for each device, device geometry and thickness, and a same-material contact control.

## Topic 3: Position scan

**What the paper does.** Moves the pump across the Au/MoS2 edge and records transients, peak current and fitted lifetime at each position (Fig. 2c, 2d).

**What standard practice requires.** The spot size, so that the profile can be separated from the beam; a statement of what lies under the metal; a null with the pump on metal away from any flake (P-6, P-24).

**Assessment.** Gap, with a sound core. The scan is the right experiment and the lifetime inset is informative. Three things limit it. The spot size is not given. A signal of 100 to 200 pA appears with the pump on the opaque Au electrode, with the same lifetime, and is not discussed; it suggests that heating of the contact region, or light reaching the edge, produces the transient without photoexciting the MoS2 at the spot. And the panels disagree at +4 µm (85 pA in Fig. 2c, 12 pA in Fig. 2d), with the text giving a ±4 µm range against ±5 and ±6 µm plotted.

**Claims affected.** C-04, C-05, C-06, D-02.

**What would close it.** Spot size, a finer scan with error bars, a metal-only null, and a channel-length series at fixed spot position.

## Topic 4: Fitting, decomposition and the FFT

**What the paper does.** Obtains lifetimes by "deconvolution" (Fig. 1b), bandwidths by FFT of "background-subtracted" pulses (Fig. 1c), fast and slow components by "bi-exponential fitting" (Fig. 3), and optical time constants by a "bi-exponential relaxation function" (Fig. 4a).

**What standard practice requires.** Each step described well enough to repeat, with parameters and uncertainties, and a check that the conclusions survive reasonable changes (P-8, P-10, P-26, P-27).

**Assessment.** Gap. None of the four procedures is specified. The steps interact: the lifetimes come from one treatment of the trace and the bandwidths from another, and the two do not agree with each other for MoSe2/Ag (7.5 GHz against 11 to 19 GHz expected from 14.2 ps). The half-amplitude criterion in Fig. 1c is a 6 dB point. The spectral point spacing of 0.7 GHz implies a 1.4 ns record or zero padding that is not described. The two-component fits miss the data by up to 40 pA at −0.3 V, and the fast components drawn at +0.3 V and −0.3 V differ. For Fig. 4, the choice of which bi-exponential component to report is not stated, and the reported values run opposite to the visible trend of the kinetics. Fits are drawn on the data in Figs. 2c, 3 and 4a, which lets a reader see their quality; that is sound practice.

**Claims affected.** B-02, B-03, C-08, C-09, C-10, E-04, E-05.

**What would close it.** Fit functions, all fitted parameters with uncertainties, residuals, the FFT record and criterion, and a table of both optical time constants per flake.

## Topic 5: Transient reflectance and its comparison with the photocurrent

**What the paper does.** Measures ΔR/R with a 400 nm pump and a 680 nm probe on flakes of 5, 13 and 30 nm, and compares a fitted time constant with the photocurrent decay time (Fig. 4; p. 12).

**What standard practice requires.** An assignment of the signal to a population on evidence (P-28; C-006 uses fluence and temperature dependence for such an assignment), and matched conditions for the two experiments: the same flakes, comparable photon energy and fluence (P-29).

**Assessment.** Gap. The experiment is standard and the raw kinetics are shown with their fits. The assignment of a decay to optical-to-acoustic phonon scattering is asserted. The pump photon energies differ (3.1 eV against 1.82 eV), fluences are not given, and it is not stated that the optical and electrical data come from the same flakes. No pump-probe data are shown for MoSe2. The quantities being compared differ in kind as well as in definition.

**Claims affected.** E-04, E-05, E-06, E-09.

**What would close it.** Both experiments on the same flakes at the same pump wavelength and stated fluence, with fluence and temperature dependence, and the same for MoSe2.

## Topic 6: Replication, sample size and uncertainty

**What the paper does.** Shows one device or flake for each result. Error bars appear only on τPTE in Fig. 4c, "extracted from exponential fits".

**What standard practice requires.** The number of independent devices per result, device-to-device spread, and uncertainties on each quoted value (P-3, P-19, P-21).

**Assessment.** Gap. No device counts or repeat measurements are given. The MoS2/Au lifetime appears as 48.5 ps, about 44.6 ps, about 38 ps and 29 to 70 ps in different figures, without a statement of which devices these are. The headline lifetimes and bandwidths carry three and two significant figures and no uncertainty. The fit-derived error bars in Fig. 4c do not include device-to-device variation. The scatter in Fig. 2c's inset (± 13%) and Fig. 3e (± 6%) is of a size consistent with the visible noise; nothing looks too smooth.

**Claims affected.** B-02, B-03, C-05, C-08, E-05, E-09.

**What would close it.** Several devices per condition with the spread reported.

## Topic 7: Agreement between text, captions and figures

**What the paper does.** Refers in the text to figure panels and values.

**What standard practice requires.** That each reference points to what is shown (P-15, P-17).

**Assessment.** Gap. Fig. 4 has three panels; the text cites a phonon dispersion in "Fig. 4a" and a correlation in "Fig. 4d", neither of which exists, and its panel letters are shifted by one against the figure. The caption of Fig. 3e describes a response time, the axis shows a current. The text cites Fig. 2d for the lifetime, which is in the inset of Fig. 2c. The WSe2/Au device is absent from the Methods. Figs. 1b, 2b and 2c show different traces for MoS2/Au (different noise and levels), so no panel repeats another (P-18).

**Claims affected.** C-04, C-05, C-09, E-01, E-04, E-05.

**What would close it.** Corrected panel references and captions, and a lifetime-against-bias panel.

## Topic 8: Availability of data and code

**What the paper does.** States that data are available from the corresponding author on reasonable request; no code statement; no supplementary material.

**What standard practice requires.** Deposited data for the main results and enough analysis detail to repeat it (P-1, P-2).

**Assessment.** Gap. The raw transients would resolve several questions above (bandwidth, decomposition, Fig. 4 time constants) and are not deposited.

**Claims affected.** none directly.

**What would close it.** The transients and kinetics behind Figs. 1 to 4 in a repository, with the fitting scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topics 4, 8 |
| P-3 | Uncertainty on each quantity | departs | B-02, B-03, C-05, E-05; Topic 6 |
| P-4 | Uncertainty carried through | departs | B-03, E-05 |
| P-5 | Instrument calibration | not enough detail to tell | A-03; Topic 1 |
| P-6 | Control where effect absent | departs | C-01, C-03, E-09; Topics 2, 3 |
| P-7 | Alternatives tested by measurement | departs | B-05, D-01, D-02, E-06 |
| P-8 | Processing steps described | departs | Topic 4 |
| P-9 | Unprocessed data shown | complies | B-01, E-03; Topic 4 (transients and kinetics are plotted with their fits; Fig. 1b, 2b and 4a are normalised) |
| P-10 | Robustness to processing | departs | C-10, E-04; Topic 4 |
| P-11 | Evidence for tier-3 claims | departs | B-05, D-02, E-06 |
| P-12 | Independent lines of evidence | departs | D-02, E-06 |
| P-13 | Conclusions matched to results | departs | F-03, F-04, F-05 |
| P-14 | Values beyond limits | complies | B-03, F-03 (no value exceeds a known limit; the bandwidths are below those in C-001) |
| P-15 | Same values everywhere | departs | B-02, C-04; Topics 6, 7 |
| P-16 | Numbers recomputable | departs | B-03, B-04, D-02 |
| P-17 | Figures show what text says | departs | C-02, C-09, E-01; Topic 7 |
| P-18 | Separate panels, separate data | complies | Topic 7 |
| P-19 | Number of independent samples | departs | Topic 6 |
| P-20 | Analysis choices disclosed | not enough detail to tell | Topic 6 |
| P-21 | Scatter fits the measurement | complies | C-05, C-08; Topic 6 |
| P-22 | Instrument response and device RC | departs | A-03, A-04; Topic 1 |
| P-23 | Transport against lifetime | departs | B-05, D-02 |
| P-24 | Spot size stated | departs | C-04, D-02; Topic 3 |
| P-25 | Thermoelectric against built-in field | departs | D-01, D-02 |
| P-26 | Fit function and uncertainties | departs | C-08, C-09, C-10; Topic 4 |
| P-27 | Bandwidth criterion and resolution | departs | B-03; Topic 4 |
| P-28 | Pump-probe signal assignment | departs | E-04, E-06; Topic 5 |
| P-29 | Matched excitation conditions | departs | E-05; Topic 5 |
| P-30 | Contact type by current-voltage curves | departs | A-01, A-02; Topic 2 |

## Effect on verdicts

No verdict changed. The methods review confirmed the Phase 3 verdicts; the gaps found are those already recorded in the claim blocks.
