# Phase 5: Methods deep-dive

## Topic 1: On-chip photoconductive sampling

**What the paper does.** An LT-GaAs switch on the readout line samples the photocurrent (pp. 4, 11–12; Fig. 1a).

**What standard practice requires.** A measured impulse response for the line and switch, since dispersion and device RC add to the switch lifetime. Time-resolved photocurrent has reached 5.5 ps in TMDC devices [C-007].

**Assessment.** Sound in principle, with a gap. The method removes the slow external electronics, and a 14 ps decay on the platform shows that it does not limit a 48.5 ps one. The rise of about 10 ps is unexplained, no response function is given, and "deconvolution" (p. 4) is not described.

**Claims affected.** A-02, A-03, B-01, B-02.

**What would close it.** The impulse response, the device resistance and capacitance, and the deconvolution procedure.

## Topic 2: Contacts and devices

**What the paper does.** Evaporated Ni/Au on MoS2 and Ag on MoSe2 (p. 11), called Ohmic; WSe2/Au called Schottky (p. 6).

**What standard practice requires.** I–V curves against gate voltage. The balance of photovoltaic and photothermoelectric current at MoS2 contacts depends on the gate [C-011].

**Assessment.** Gap. The Ohmic–Schottky distinction carries the argument against a built-in field and is not supported by any electrical data. Flake thickness, channel size and device numbers are missing for Figs. 1–3. A gate exists and is held at 0 V.

**Claims affected.** A-01, C-07, C-08, C-09, D-08.

**What would close it.** I–V curves and the gate dependence of the transient on one flake.

## Topic 3: Spectra, windows and fits

**What the paper does.** FFT of background-subtracted traces for bandwidth (p. 4); a fast and a slow component fitted at each bias (p. 6); bi-exponential fits to ΔR/R (p. 12).

**What standard practice requires.** Equations, parameters, uncertainties and residuals for each fit, and the bandwidth criterion.

**Assessment.** Gap. The threshold of the FFT is half amplitude, and an undescribed background is subtracted; an offset of 10% of the peak is enough to move the 14.2 ps result from 19 to 4 GHz. The bias fits miss the data by up to about 40 pA at −0.3 V, and their fast components do not match the summary plot. The steps interact: the choice of baseline sets the lifetime, the bandwidth and the slow component together.

**Claims affected.** B-02, B-03, C-04, C-05, D-04, D-05.

**What would close it.** Raw traces to at least 1 ns with a table of fit parameters.

## Topic 4: Scanning measurements

**What the paper does.** Transients at eleven positions across the MoS2/Au edge (Fig. 2c, d).

**What standard practice requires.** A measured spot profile, and arrival times as well as decays. Direct images of the spread are the established evidence for fast hot-carrier diffusion [C-006].

**Assessment.** The scan is a useful test and shows a stable decay constant. It has two gaps. Signals with the spot 2–5 µm inside an opaque electrode need an explanation such as scattered light. The 4 µm amplitude differs sevenfold between Fig. 2c and Fig. 2d.

**Claims affected.** C-01, C-02, C-03, C-08.

**What would close it.** Spot profile, rise time against position, and an explanation of the 4 µm values.

## Topic 5: Transient reflectance as a phonon probe

**What the paper does.** 400 nm pump, 680 nm probe on the A exciton; a fitted constant is named the optical-to-acoustic phonon scattering lifetime (pp. 9, 12).

**What standard practice requires.** Tests that separate carriers from phonons. Pump–probe decays in MoS2 have been assigned to defect recombination from fluence, temperature and layer dependence [C-002]. Optical phonon dephasing has been measured directly at about 7 ps [C-003], and calculated lifetimes run from 5 to 38 ps [C-004].

**Assessment.** Gap. No fluence, temperature or spectral dependence is reported, the fluence is not given, and the plotted decays run against the plotted lifetimes.

**Claims affected.** D-03, D-04, D-05, D-06.

**What would close it.** Fluence and temperature series, and a phonon-specific probe such as time-resolved Raman or electron diffraction.

## Topic 6: Matching the two experiments

**What the paper does.** Compares photocurrent decays (680 nm pump) with ΔR/R decays (400 nm pump) at three thicknesses (Fig. 4c).

**What standard practice requires.** The same excitation and density in both, and enough points for a correlation.

**Assessment.** Gap. Photon energies differ (1.82 and 3.1 eV), densities are not given, there is one device per thickness, and the 5 and 30 nm photocurrent traces are not shown. There are no optical uncertainties.

**Claims affected.** D-05, D-06, E-01.

**What would close it.** Both transients for each device under matched pumping, with several devices per thickness.

## Topic 7: Availability

**What the paper does.** Data on reasonable request (p. 13). Code is not mentioned.

**What standard practice requires.** A repository (P-1).

**Assessment.** Gap. The conflict between Fig. 4a and Fig. 4c could be settled at once with the raw traces.

**Claims affected.** D-04, D-05 indirectly.

**What would close it.** Deposit the traces and fits.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with an identifier | departs | Topic 7 |
| P-2 | Analysis repeatable from the text | departs | Topic 3; D-04 |
| P-3 | Uncertainties on headline values | departs (only τ(PTE) in Fig. 4c has them) | B-01, B-02, D-05 |
| P-4 | Readout time response stated | departs | Topic 1; A-02 |
| P-5 | Control where effect is absent | departs (control changes the material) | C-07, D-08 |
| P-6 | Ordinary alternatives tested | departs | C-08, C-09, D-06 |
| P-7 | Raw data and robustness shown | departs | Topic 3; B-02, C-04 |
| P-8 | Evidence fits tier-3 claims | departs | C-08, D-05, D-06, E-01 |
| P-9 | Conclusions match specific results | departs | E-01, E-03 |
| P-10 | Known limits and best values | departs | A-04, D-02, E-03 |
| P-11 | Same samples and values throughout | departs (WSe2 not in Methods; Fig. 2c and 2d) | C-01, C-04, C-07 |
| P-12 | Derived numbers recomputable | departs | B-02, D-04 |
| P-13 | Figures show what text says | departs (Figs. 2b, 2d, 3e, 4a) | B-03, C-02, C-05, D-01 |
| P-14 | Separate panels, separate data | complies (Figs. 1b and 2b appear to show one MoS2/Au device under one label) | Topic 3 |
| P-15 | Number of devices stated | departs | B-01, D-05, D-08 |
| P-16 | Choices disclosed, scatter plausible | not enough detail to tell | C-05; Topic 3 |
| P-17 | Super-diffusion shown by spatial spread | departs | C-03, C-08, C-10 |
| P-18 | ΔR/R shown to track phonons | departs | D-04, D-06 |
| P-19 | Phonon lifetime against known values | departs | D-02, D-04 |
| P-20 | Ohmic contact shown by I–V | departs | A-01 |
| P-21 | Earlier picosecond work compared | departs | A-04, E-02, E-03 |

## Effect on verdicts

No verdict changed.
