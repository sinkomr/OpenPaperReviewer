# Phase 5: Methods deep-dive

## Topic 1: On-chip photoconductive sampling and time resolution

**What the paper does.** LT-GaAs switch, 680 nm, about 100 fs pulses, lock-in detection (pp. 4, 12-13).

**What standard practice requires.** A statement or measurement of the circuit's impulse response and RC limits, as in time-resolved photocurrent work on TMDC devices [C-006].

**Assessment.** Gap. The design can reach picosecond timing and the recorded transients have good contrast, but no impulse response, reference trace or deconvolution is shown, and measured rises take several picoseconds.

**Claims affected.** A-01, A-04, B-01, B-02.

**What would close it.** Reference measurement of the chip response; published deconvolution.

## Topic 2: Contacts and samples

**What the paper does.** Exfoliated flakes, EBL, evaporated Ni/Au or Ag; AFM thickness (p. 12).

**What standard practice requires.** Electrical characterization of each contact; deposited metals on MoS2 are reported to pin and damage [C-004, C-003].

**Assessment.** Gap. No I-V, contact resistance, channel dimensions, device count or thickness of the devices in Figs. 1-3. The WSe2 control device is not described.

**Claims affected.** A-02, A-03, C-03, C-10, D-09.

**What would close it.** I-V and barrier data; a sample table.

## Topic 3: Fits, baselines and Fourier transforms

**What the paper does.** Exponential and bi-exponential fits; FFT of the transients; decomposition into fast and slow parts.

**What standard practice requires.** Fit functions, windows, constraints, baselines and uncertainties.

**Assessment.** Gap. No fit parameters or constraints; Fig. 1c uses the half-amplitude level for a 3-dB value; the 165 ps window of Fig. 1b resolves about 6 GHz unless longer records exist; the -0.3 V fit misses the data.

**Claims affected.** B-01, B-02, B-03, C-07, C-08, C-12.

**What would close it.** Raw traces, scripts, residuals.

## Topic 4: Spatial mapping

**What the paper does.** Spot scanned ±6 µm; peak current and decay time per position (Fig. 2c,d).

**What standard practice requires.** Stated spot size and edge registration; a direct measure of carrier spreading for a diffusion claim [C-010].

**Assessment.** Gap. Spot size not stated; Fig. 2c and 2d disagree at one position; signal persists with the spot 4-5 µm onto the metal. The dense position sampling is useful.

**Claims affected.** C-04, C-05, C-06, C-10.

**What would close it.** All traces, reflection map, spot profile.

## Topic 5: Bias dependence

**What the paper does.** Bias from -1 to +1 V (Fig. 3).

**What standard practice requires.** Model-free odd/even decomposition, or a constrained global fit.

**Assessment.** Partly sound: the linear, odd slow component is a good identification of photoconduction. Gap: the fast-component invariance depends on the fit, and the lifetime is not plotted.

**Claims affected.** C-07, C-08, C-12, C-09.

**What would close it.** I(+V) + I(-V) of the raw traces compared with I(0).

## Topic 6: Pump-probe and the thickness correlation

**What the paper does.** 400 nm pump, 680 nm probe, bi-exponential fits for three thicknesses (pp. 9-10, 13).

**What standard practice requires.** Assignment of decay components, with the possibility of exciton recombination and trapping examined [C-009, C-008].

**Assessment.** Gap. The plotted kinetics order the thicknesses opposite to the extracted values; no assignment to phonon-phonon scattering is tested; excitation differs from the electrical experiment (400 vs 680 nm).

**Claims affected.** D-05, D-06, D-07, D-04, E-05.

**What would close it.** Data, parameters, matched excitation, and a phonon-resolved probe (time-resolved Raman).

## Topic 7: Statistics, uncertainty and availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; error bars on τPTE from exponential fits.

**What standard practice requires.** Number of devices, repeatability, uncertainties on headline values.

**Assessment.** Gap. No device count; no uncertainty on 48.5, 14.2, 4.4, 7.5 or τph-ph; no code.

**Claims affected.** B-01, B-02, D-06.

**What would close it.** Deposited data and a device-level table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 7 |
| P-2 | Headline numbers have uncertainties | departs | B-01; Topic 7 |
| P-3 | Baselines carried into bandwidth | departs | B-02 |
| P-4 | Control without the effect | departs | C-02, C-03 |
| P-5 | Alternatives tested by measurement | departs | C-10 |
| P-6 | Processing steps described | departs | Topic 3 |
| P-7 | Robust to fit choices | not enough detail to tell | C-08; Topic 3 |
| P-8 | Tier-3 evidence strength | departs | C-10, D-04 |
| P-9 | Independent methods agree | departs | D-05, D-06 |
| P-10 | Conclusions within results | departs | E-05, E-06 |
| P-11 | Consistent with established values | departs | E-01, E-02, D-02 |
| P-12 | Same samples and values everywhere | departs | B-01, A-03 |
| P-13 | Derived numbers recompute | departs | B-02 |
| P-14 | Figures show what text says | departs | C-04, C-08, D-01, D-05 |
| P-15 | Separate data for separate panels | complies | Fig. 1b and 2b show the same MoS2 device, consistent with one trace replotted |
| P-16 | Number of devices stated | departs | Topic 7 |
| P-17 | Scatter fits uncertainties | not enough detail to tell | C-05, C-08 |
| P-18 | Analysis choices disclosed | departs | Topic 3 |
| P-19 | Impulse response measured | departs | A-01 |
| P-20 | Transport separated from recombination | departs | B-05, C-10 |
| P-21 | Diffusion length or diffusivity measured | departs | C-10, C-11 |
| P-22 | Cooling time reconciled with lifetime | departs | D-03, D-04 |
| P-23 | Decay components assigned by test | departs | D-05, D-06 |
| P-24 | Ohmic contacts demonstrated | departs | A-02, A-03 |

## Effect on verdicts

No verdict changed.
