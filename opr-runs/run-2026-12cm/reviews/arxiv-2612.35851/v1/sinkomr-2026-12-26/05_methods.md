# Phase 5: Methods

## Topic 1: Synchrotron FTIR photocurrent measurement

**What the paper does.** Focuses synchrotron IR through a Bruker 80v onto the device and Fourier-transforms the current-amplifier output (Methods p.15). Noise compared with a Globar in two ways (Fig. 1b, ED Fig. 1).

**What standard practice requires.** Stated source–drain bias, incident power, resolution and averaging time, and a check that the signal tracks absorption; photocurrent spectroscopy of this kind has been normalized and checked against raw data [C-011].

**Assessment.** Gap. The noise improvement is well shown. Bias, power on the sample, beam heating, spectral resolution and averaging time for the device spectra are not stated, and the photocurrent mechanism is not discussed.

**Claims affected.** A-01 to A-03, C-02, C-03, C-05.

**What would close it.** A parameter table; a power-dependence or thermometry test.

## Topic 2: Normalization and extraction of energies

**What the paper does.** Divides by a small-gap reference (typically 0.24–0.25 V/nm), smooths (Savitzky–Golay, 3.5 and 5.6 meV windows) and takes second-derivative minima above 50% of the maximum (pp.16–17).

**What standard practice requires.** Stated parameters, raw data, and robustness to the choices.

**Assessment.** Sound for the normalization (three references, raw spectra shown; ED Figs. 4, 5). Gap for the threshold: it removes a shoulder near 16 meV at D ≈ 0 that recurs in both devices, and its effect is not tested. No uncertainties on extracted energies; E2 is a shallow minimum. The 0.402 V/nm point shown in Fig. 3a (about 30 meV) is not plotted in Fig. 3d, and no reason is given.

**Claims affected.** A-04, A-05, D-02, D-03.

**What would close it.** Extraction without the threshold, with error bars, and all points in Fig. 3d.

## Topic 3: Transport

**What the paper does.** Two- and four-terminal resistance at 300 mK to 5 K (p.15, ED Fig. 2).

**What standard practice requires.** Exclusion of edge-channel states from resistance, ideally with field dependence [C-001] [C-002].

**Assessment.** Sound for insulation; no magnetic-field data on these devices.

**Claims affected.** B-01, B-02, E-01, E-03.

**What would close it.** Field dependence of resistance and of the optical branches.

## Topic 4: Temperature control

**What the paper does.** Quotes the cryostat thermometer (4–5 K at base) under synchrotron illumination.

**What standard practice requires.** An estimate of sample heating when temperature dependence is interpreted.

**Assessment.** Gap. The optical edge washes out by about 20 K, below the ~30–40 K to which transport on a similar device stayed insulating [C-001] and below the calculated Tc [C-010]. Heating is one possible reason and is not addressed. The temperature sets for CI (5, 10, 15, 19, 21 K) and BI (5, 16, 20 K) differ without comment.

**Claims affected.** C-02, C-03, C-05.

**What would close it.** In-situ thermometry from the device resistance with the beam on and off.

## Topic 5: Modelling

**What the paper does.** Two-band model checked against ten-band (ED Fig. 9); Hartree–Fock with ε = 27; Kubo absorbance.

**What standard practice requires.** Stated reason for interaction parameters and their sensitivity; other mean-field work ties them to first-principles values [C-010].

**Assessment.** Gap: ε = 27 is not justified or varied; the Kubo prefactor as printed is dimensionally wrong; the broadening η is not stated; D is not mapped to Δ.

**Claims affected.** F-01, F-03, F-05.

**What would close it.** An ε scan, η, a corrected equation and code.

## Topic 6: Samples, replication and availability

**What the paper does.** Two pentalayer devices and one bilayer device for the noise test.

**What standard practice requires.** Devices and cooldowns stated; data and code available.

**Assessment.** Two devices agree, which is a strength. No data or code availability statement; Supplementary Table 1 is cited but not supplied; cooldown count not stated.

**Claims affected.** A-05, E-04.

**What would close it.** A data statement with a repository and the supplementary table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 6 |
| P-2 | Code or analysis detail | departs | Topics 5, 6 |
| P-3 | Same samples and scope throughout | departs | E-04 (RMG vs pentalayer) |
| P-4 | Numbers and equations recomputable | departs | A-01 (ok), F-05 |
| P-5 | Figures show what text says | departs | C-02, D-03 |
| P-6 | Panels are distinct data | complies | D-05 |
| P-7 | Control where effect absent | complies | BI and BLG spectra; C-04 |
| P-8 | Alternatives tested by measurement | departs | B-05, E-04 |
| P-9 | Evidence strength for tier-3 claims | departs | E-04 |
| P-10 | Independent lines of evidence | complies | transport and optics; E-03 |
| P-11 | Conclusion matches results | departs | E-04 |
| P-12 | Values far from prior or expected | departs | C-05 |
| P-13 | Processing described | complies | Topic 2 |
| P-14 | Raw data for headline results | complies | ED Figs. 4, 7 |
| P-15 | Robust to processing choices | departs | D-03 (threshold) |
| P-16 | Numbers of devices and spectra | not enough detail to tell | Topic 6 |
| P-17 | Effect sizes with uncertainties | departs | B-03, C-03 |
| P-18 | Selection rules disclosed | departs | D-03, Topic 2 |
| P-19 | Scatter consistent with noise | not enough detail to tell | D-02 |
| P-20 | Uncertainty on headline values | departs | B-03 |
| P-21 | Uncertainty through models | departs | F-03 |
| P-22 | Calibration of D, n, T, energy | not enough detail to tell | Topics 1, 4 |
| P-23 | Photocurrent tracks absorption | complies | A-04, Topic 1 |
| P-24 | Beam heating addressed | departs | Topic 4 |
| P-25 | Edge states and spin probes | departs | E-01, E-04 |
| P-26 | Theory parameters justified | departs | F-03, Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
