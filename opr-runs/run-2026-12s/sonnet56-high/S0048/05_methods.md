# Phase 5: Methods

## Topic 1: Temperature-dependent Raman of CrPS4 and its baseline

**What the paper does.** 632.8 nm, 3-4 mW, 4-300 K, Lorentzian fits; three-phonon curves (Eqs. [1], [2]); the residual is called the spin contribution (Figs. 2, 3, S5, S6; section 3B).

**What standard practice requires.** A baseline with physically fixed phonon energies, a stated high-temperature window and parameters, with four-phonon terms where needed [C-005]; spin-phonon terms derived from exchange modulation [C-014, C-015] and followed against a spin correlation function or order parameter.

**Assessment.** Sound: 19 modes are followed densely from 4 to 300 K, and the raw stack is shown (Fig. S4); the low-temperature departures of several modes, in particular the non-monotonic B1 and B3, are visible in the data themselves. Gap: fit windows and parameters are absent; several plotted curves do not have the shape of Eq. [1] at the mode's own wavenumber; Eq. [2] as printed lacks the constant the curves contain; no laser-power series at 4 K; wavenumber calibration and instrument deconvolution are not described.

**Claims affected.** C-03, C-05, C-06, C-08, C-10.

**What would close it.** Tabulated peak positions and widths, a documented fit script, window and parameters, and a power series at base temperature.

## Topic 2: Controls in the heterostructure measurement

**What the paper does.** One stack, one spot per region, uncovered part of the same In2Se3 flake as control; separate extrapolation curves for each region (Figs. 6-10, S10).

**What standard practice requires.** Identical analysis of sample and control, a spacer or non-magnetic reference stack, and attention to the short range of magnetic proximity [C-010, C-011].

**Assessment.** Sound: the control is on the same flake and measured over the same temperatures, which is a good design. Gap: the two regions are compared through separately drawn curves and not with each other. Compared directly (widths) or with one fit rule (frequencies), they agree where the effect is claimed, apart from a slight low-temperature turn-down of two modes on CrPS4 that is within the scatter. No spacer, field dependence, thickness series or repeat device; spectrometer, laser power and cryostat details for 532 nm are incomplete; 96 nm of In2Se3 is probed.

**Claims affected.** F-02, F-04, F-05, F-06, F-07, G-06, G-07.

**What would close it.** On-minus-off difference curves, several devices with thin In2Se3, with and without hBN.

## Topic 3: PL acquisition and vibronic fitting

**What the paper does.** Gaussian decomposition of spectra; S taken as the 0-1 to 0-0 intensity ratio at each temperature (Fig. 5).

**What standard practice requires.** A stated set-up with response correction, one line-shape model across temperatures, and symmetry and resolution tests for mode assignment [C-012].

**Assessment.** Gap: no PL methods section; the 300 K spectrum is decomposed differently from the low-temperature ones; no constraints or uncertainties; the change of emitting state reported for this material [C-004] is not considered; magnon sidebands, proposed for the same fine structure [C-013], are not considered.

**Claims affected.** E-03, E-04, E-05, E-07.

**What would close it.** Set-up description, full fit parameters, polarisation and lifetime data.

## Topic 4: Transport and photoconductivity

**What the paper does.** Four-probe R(T) on cooling at 0.1 µA; two-probe I-V dark and at 632.8 nm, 2 mW (Figs. 4, S7).

**What standard practice requires.** Stated geometry and dimensions, more than one device or cycle, dense sampling where an anomaly is claimed.

**Assessment.** Sound: four-probe geometry for R(T) and dense R(T) points. Gap: one trace, no warming curve, jumps at 230-270 K, range ends at 272 K, resistance change far below the published activated behaviour [C-007]; photocurrent has no points between 100 and 150 K, a smooth curve through sparse points, and contact-dominated I-V curves.

**Claims affected.** D-02, D-03, D-04, D-05.

**What would close it.** Second device, warming and cooling, temperature steps of 5 K through 80-170 K.

## Topic 5: Magnetometry

**What the paper does.** SQUID-VSM, ZFC, 100 Oe and 2 T, H perpendicular to c; straight-line fit to 1/χ (Figs. 1(f), S3).

**What standard practice requires.** Sample mass, χ0 + C/(T − θ) with a stated window, comparison of the moment with Cr³⁺.

**Assessment.** Sound: two fields, 4-300 K, TN as published [C-008]. Gap: absolute χ is over ten times below the Cr³⁺ spin-only value; no C, θ or window; the onset depends on the line drawn.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Mass and unit check, fitted parameters and residuals.

## Topic 6: X-ray absorption

**What the paper does.** Cr L edges by total electron yield at room temperature and a nominal 100 K (Fig. S8).

**What standard practice requires.** Calibrated energy, repeated scans, measured sample temperature, difference spectra.

**Assessment.** Gap: the energy axis lies about 9.5 eV above the published Cr L3 position for CrPS4 [C-009]; one spectrum per temperature; differences comparable to the oscillations in the traces.

**Claims affected.** D-06.

**What would close it.** Referenced, repeated scans at several temperatures.

## Topic 7: Consistency between techniques

**What the paper does.** Calls every anomaly T*: 120 K (text, Figs. 2, 3), about 133 K (Fig. 4(a)), about 147 K (Fig. 4(b)), about 150 K (Fig. 5(f)), about 110 K (Fig. 8).

**What standard practice requires.** One criterion per probe, an uncertainty for each onset, and agreement within those.

**Assessment.** Gap: the onsets range over some 40 K, none has an uncertainty, and the gradual changes in several probes have no defined onset. A crossover range is possible; a single temperature is not established.

**Claims affected.** G-01, C-10, D-02, D-04, E-04.

**What would close it.** Onsets determined with stated criteria on the same crystals.

## Topic 8: Samples, replication and data availability

**What the paper does.** CVT crystals characterised by XRD, STEM, EDS; one heterostructure; numbers of crystals and devices not stated; no data or code statement.

**What standard practice requires.** Counts of independent samples; deposited data.

**Assessment.** Sound: the crystal characterisation is direct and adequate for the structural claims. Gap: replication unstated; no numerical data or fit code available, so the fits cannot be reproduced except by reading figures.

**Claims affected.** D-02, D-04, F-04, F-06, F-07.

**What would close it.** A repository with spectra, peak tables, R(T) and fit scripts, and a statement of sample numbers.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Fitting procedures reproducible | departs | Topics 1, 3, 5; C-03, C-08 |
| P-3 | Uncertainties stated | departs | C-08, E-04, E-05, Topic 7 |
| P-4 | Uncertainties propagated | departs | C-08 |
| P-5 | Calibrations described | departs | D-06, B-02, Topic 1 |
| P-6 | Control where effect absent | departs | F-04, F-06 (control present, not compared directly); C-05 |
| P-7 | Alternatives tested | departs | claims C-07, D-02, E-04, F-07, G-02 |
| P-8 | Processing steps described | departs | Topics 1, 3, 6 |
| P-9 | Unprocessed data shown | complies | Figs. S4, S10, S11; C-02 |
| P-10 | Robust to processing choices | departs | B-03, C-03, F-04 |
| P-11 | Evidence matches claim size | departs | F-07 |
| P-12 | Independent lines of evidence | departs | C-07, G-01, G-02 |
| P-13 | Conclusions match results | departs | G-01, G-02, E-05, G-06 |
| P-14 | Values beyond established limits | departs | B-02, D-06, C-03 |
| P-15 | Same samples and values | departs | A-07, Topic 7, A-04 |
| P-16 | Numbers follow from inputs | departs | C-03, C-08 |
| P-17 | Figures show what text says | departs | F-06, D-06; B-04 (wording) |
| P-18 | Separate panels, separate data | complies | no repeated traces seen in Figs. 7, 8, S4, S10, S11 by eye |
| P-19 | Number of samples stated | departs | Topic 8 |
| P-20 | Effect sizes with uncertainties | departs | F-01, D-04 |
| P-21 | Analysis choices disclosed | departs | B-03, C-03, E-04 |
| P-22 | Scatter fits resolution and noise | not enough detail to tell | C-06; error bars of unstated origin |
| P-23 | Sound anharmonic baseline | departs | C-03 |
| P-24 | Residual tied to spin correlation | departs | C-08, C-10 |
| P-25 | Non-magnetic causes excluded | departs | C-10; laser heating not tested |
| P-26 | Proximity separated from artefacts | departs | F-02, F-07 |
| P-27 | Probed volume fits interface effect | departs | F-07 |
| P-28 | Effect exceeds scatter and control | departs | F-04, F-05, F-06 |
| P-29 | Mode assignment test | departs | E-05 |
| P-30 | S extracted consistently | departs | E-04 |
| P-31 | PL set-up stated | departs | Topic 3 |
| P-32 | Electrical anomalies well located | departs | D-02, D-04 |
| P-33 | Susceptibility magnitude and fit | departs | B-02, B-03 |
| P-34 | XAS calibration and significance | departs | D-06 |

## Effect on verdicts

No verdict changed.
