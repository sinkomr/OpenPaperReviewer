# Phase 5: Methods deep-dive

## Topic 1: Thermometry

**What the paper does.** SINIS secondary thermometers, calibrated with the cooler unbiased against the refrigerator's resistance thermometer, read at constant current (p. 11, Figs. 9, 10).

**What standard practice requires.** A shown calibration curve and attention to saturation from sub-gap leakage and Andreev current at low temperature [C-001].

**Assessment.** Gap. Calibration against a reference and the use of a floating island for phonons are sensible, and raw sweeps at nine temperatures are shown. But no V(T) curve, no sensitivity and no uncertainty are given; the phonon thermometer is SIS-like at 50 mK and below and has an Andreev peak up to 125 mK; Fig. 8a reads about 115 mK at zero current with a 120 mK bath.

**Claims affected.** B-01, B-04, C-01.

**What would close it.** V(T) calibration with scatter for both thermometers, including the zero-bias point of every sweep.

## Topic 2: Minima, averaging and uncertainty

**What the paper does.** The coldest value is the single lowest sample of one sweep (Fig. 8b); optimum points in Fig. 12a have no error bars.

**What standard practice requires.** Stated uncertainties and their sources [C-013].

**Assessment.** Gap. No temperature or power in the paper carries an uncertainty.

**Claims affected.** C-01, C-02, D-04, D-06, D-07.

**What would close it.** Repeated sweeps, a stated rule for the optimum, error bars.

## Topic 3: Hot-side temperature

**What the paper does.** Calibrates the hot-chip boundary resistance on a separate, thermally shorted pair and applies it to the working cooler (pp. 13-15).

**What standard practice requires.** Thermometry on the device under test, or a stated transfer uncertainty (unverified judgement).

**Assessment.** Gap, with a sound core: the T^4 data at four bath temperatures give a consistent constant (0.51 mW/K^4). The text quotes 1.80; Fig. 13a's temperatures do not follow from either.

**Claims affected.** C-02, D-01, D-07, D-08.

**What would close it.** A hot-chip thermometer on the measured device.

## Topic 4: Heat-load measurement

**What the paper does.** Over-biases an on-chip SINIS thermometer as heater (p. 15).

**What standard practice requires.** A heater whose whole power enters the load (unverified judgement).

**Assessment.** Gap. An NIS junction far above the gap heats both electrodes; the split is not addressed. Nulling against the bath is a clear operating definition.

**Claims affected.** D-04, D-06, D-07, D-10, D-11, D-12.

**What would close it.** A resistive heater on the cold chip.

## Topic 5: Thermal model

**What the paper does.** COMSOL 2D and 3D with AMM phonon leak, Eq. 2 electron leak with fitted RcA, literature or assumed Sigma (pp. 8-11).

**What standard practice requires.** Parameters listed, fit and test data separated, as in published diffusion models [C-009] (unverified judgement on the separation).

**Assessment.** Gap. Eq. 2 is consistent with the BCS low-temperature form. But one bath temperature, one fitted parameter, unlisted recombination inputs and no stated hot-side boundary condition.

**Claims affected.** E-01, E-03, E-05, E-08.

**What would close it.** A parameter table and a fixed-parameter comparison with Fig. 12a.

## Topic 6: Replication, availability and reporting

**What the paper does.** Data appear to come from one working chip pair; which pair each figure uses is not said. No data or code statement. Fig. 12b axis reads mW for nW; Fig. 13 caption swaps panels; refs 2/14, 21/27, 23/42 are duplicates.

**What standard practice requires.** Stated sample numbers and reusable data [C-014].

**Assessment.** Gap. Cross-section images and two cool-down temperatures of Figs. 9-10 are useful disclosures.

**Claims affected.** A-04, A-05, C-04, D-08.

**What would close it.** A device list mapped to figures and the sweep data in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | Topic 2 |
| P-3 | Calibrations shown | departs | Topics 1, 3 |
| P-4 | Geometry control | departs | F-01, A-10 |
| P-5 | Alternatives tested | departs | B-04, C-01 |
| P-6 | Selection steps described | departs | Topic 2 |
| P-7 | Independent support | not enough detail to tell | C-01, A-05 |
| P-8 | Abstract and summary match body | departs | C-03, D-05, F-03 |
| P-9 | Derived numbers recompute | departs | D-01, D-08, D-11 |
| P-10 | Figures, units, labels | departs | C-04, D-08 |
| P-11 | Device numbers stated | departs | Topic 6 |
| P-12 | Thermometer validity | not enough detail to tell | Topic 1 |
| P-13 | Heater power deposited | not enough detail to tell | Topic 4 |
| P-14 | Hot temperature on same device | departs | Topic 3 |
| P-15 | Model independently tested | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
