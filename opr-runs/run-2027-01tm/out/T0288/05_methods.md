# Phase 5: Methods deep-dive

## Topic 1: Scanning photocurrent microscopy

**What the paper does.** Unbiased, chopped SPCM at 635 nm and 7-13 µm with two linear polarizations; reflection maps recorded alongside (Figs. 2, 3H, 5; Methods C).

**What standard practice requires.** Power dependence and a calibrated instrument response when a thermal origin is argued against a nonlinear one [C-006].

**Assessment.** Sound: reflection maps as a check on absorption, two polarizations, five IR wavelengths. Gap: no power dependence, no input gain or bandwidth, no repeats.

**Claims affected.** A-01, C-04, C-05, D-06.

**What would close it.** Power sweeps at edge and contact in both bands; a frequency sweep with a fast reference detector.

## Topic 2: Photothermal and Shockley-Ramo modelling

**What the paper does.** Laser heating (2D, and 3D COMSOL), anisotropic S and σ, collection with a weighting field (SI S5); sensitivity grids (Figs. S7, S8).

**What standard practice requires.** Same collection framework as prior work [C-008]; inputs measured on the material, and absolute comparison where a size is claimed.

**Assessment.** Sound: weighting-field treatment and a disclosed sensitivity study. Gap: outputs are in arbitrary units; S, σ, κ come from three other works' samples; boundary conductances are borrowed from other materials [C-015] or assumed.

**Claims affected.** B-08, C-03, E-02, E-05, E-08.

**What would close it.** Absolute currents and temperature rise; measured boundary conductance.

## Topic 3: Optical modelling

**What the paper does.** Ellipsometry in the visible (isotropy assumed from equal reflectance); IR permittivity from another work; RCWA, transfer matrix, FDTD.

**Assessment.** Sound: the reviewer's independent transfer-matrix estimate reproduces the IR absorption anisotropy at 130 nm and its reversal in thin films. Gap: IR permittivity not measured on these flakes; one optical interpretation conflicts with Fig. 3C (D-03).

**Claims affected.** D-02, D-03, D-10.

**What would close it.** Polarized IR reflectance of the measured flakes.

## Topic 4: Controls

**What the paper does.** Compares off-axis and on-axis edges within device A; step and flat regions within device B.

**Assessment.** Sound: these within-device comparisons are informative. Gap: no device without anisotropy-active edges, no flat evaporated-oxide control, one device per geometry, thin-flake case modelled only.

**Claims affected.** A-02, E-05, D-10.

## Topic 5: Extraction, uncertainties and consistency

**What the paper does.** Reports fit errors for τ; ratios in Figs. 3J and 4C and maps carry none, and their extraction is not described.

**Assessment.** Gap. Also inconsistent: step height 320/360 nm; Fig. 3I axis in nA against maps in pA; wavelength range stated as 7-13, 7-12 and 7.7-12 µm with data at 7.84-12.5 µm; "E∥a and E∥a" (Fig. 3 caption); "E ∥ a than E ∥ a" (p. 10); "(ℓ00)" against (00ℓ).

**Claims affected.** D-04, D-06, E-01, B-04.

## Topic 6: Availability

**What the paper does.** No data or code availability statement; simulation parameters are tabulated (Table S2).

**Assessment.** Gap: maps, sweeps and model files are not available.

**Claims affected.** None directly.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Models and processing repeatable | not enough detail to tell | Topics 2, 5 |
| P-3 | Uncertainties on headline numbers | departs | B-08, D-06 |
| P-4 | Power and frequency calibration | departs | C-04, C-05 |
| P-5 | Control where effect absent | departs | Topic 4 |
| P-6 | Alternatives tested by measurement | departs | A-01, D-06 |
| P-7 | Extraction of ratios stated | departs | Topic 5 |
| P-8 | Independent lines of evidence | complies | A-01, D-07 |
| P-9 | Abstract matched to results | departs | A-01, A-02, A-04 |
| P-10 | Internal consistency | departs | Topic 5, D-04, E-01 |
| P-11 | Number of devices | departs | Topic 4 |
| P-12 | Power linearity | departs | Topic 1 |
| P-13 | Time response against model and electronics | departs | C-04 |
| P-14 | Boundary conductance measured | departs | E-02 |
| P-15 | Absolute current comparison | departs | Topic 2 |
| P-16 | Permittivity measured on samples | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
