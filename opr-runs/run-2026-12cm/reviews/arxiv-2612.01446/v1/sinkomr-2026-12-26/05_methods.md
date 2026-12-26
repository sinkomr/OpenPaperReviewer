# Phase 5: Methods deep-dive

## Topic 1: Raman thermometry
**What the paper does.** Coefficients from uniform-stage calibration and Stokes/anti-Stokes checks; WSe2 monolayer as thermometer; 2D offsets applied in Fig. 4c-g.
**What standard practice requires.** Separation of stress and temperature [C-006] and a zero-power check.
**Assessment.** Sound in calibrating each material and in noting strain; gap: zero-power maps show 20-45 K position-dependent offsets, and strain is separated only for HS3.
**Claims affected.** A-02, A-03, A-04, C-03, C-04, C-05, C-08.
**What would close it.** In-situ calibration of each device, zero-power subtraction, two-peak analysis everywhere.

## Topic 2: Heat flow and finite-element fitting
**What the paper does.** COMSOL fit of kSi, k2D and interface conductivity to 2-6 temperatures, with P used to set σSi.
**What standard practice requires.** An independent heat current or a closed heat balance, stated geometry, a marginalised uncertainty.
**Assessment.** Gap. With the stated P, the fitted k implies more heat through the flake than identical cantilevers allow (HS1: about 5.4-6 mW with the model line's slope, about 9 mW with 12 K over 9 µm, against ≤2.2 mW; HS2: 6.2 mW against ≤0.9 mW). The 26 mW at 6 V of p.3 does not sit with P = 4.6-6.2 mW at the same or higher bias. Widths and lengths are only drawn (Fig. 2-3), and input files are not given.
**Claims affected.** B-01, B-05, B-08, D-01.
**What would close it.** Power measured per cantilever with and without the flake; the COMSOL files.

## Topic 3: Controls
**What the paper does.** Zero-bias maps, heating without a flake (S6-18), bath monitoring, direction reversal, laser-power series.
**What standard practice requires.** A null that is flat within noise; a reference of known conductance.
**Assessment.** S6-18 (parasitic path small) and the reversal are useful. Gap: the zero-bias null is not flat; no reference sample.
**Claims affected.** A-06, B-02, C-08, C-09.
**What would close it.** A known-conductance reference; a flat or subtracted null.

## Topic 4: Statistics, replication and uncertainty
**What the paper does.** One device per result; acceptance region |Tmes - Tsim| < δT.
**What standard practice requires.** Propagation of thermometry, geometry, interface, out-of-plane and Si-conductivity uncertainties.
**Assessment.** Gap: the quoted k ranges come from the acceptance region only.
**Claims affected.** B-05, B-08, B-13.
**What would close it.** A budget and repeat devices.

## Topic 5: Consistency
**What the paper does.** See claims.
**What standard practice requires.** One value and label per quantity.
**Assessment.** Gap. Tbath for HS1 is 109 K (p.5) but -109 °C (p.18); HS3 isotope is h11BN (p.4) against h10BN in Methods; HS and LMM labels are mixed; Fig. 1e caption calls the WSe2 mode E2g (text: A1g); S6-16a is labelled HS1 although its length axis resembles HS2.
**Claims affected.** B-06, C-06, C-10, C-13.
**What would close it.** A sample table with conditions.

## Topic 6: Availability
**What the paper does.** Data on request; simulation files announced but not present in the arXiv files.
**What standard practice requires.** Deposited maps, spectra and model files.
**Assessment.** Gap.
**Claims affected.** none directly.
**What would close it.** A repository with identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties carried to k | departs | Topic 4; B-05 |
| P-3 | Calibration in measured configuration | departs | Topic 1; A-02 |
| P-4 | Flat zero-power control | departs | A-03, C-08 |
| P-5 | Alternatives tested | departs | C-05, C-09 |
| P-6 | Processing described | not enough detail to tell | C-04; offsets chosen by eye not specified |
| P-7 | Evidence proportional | departs | C-05 |
| P-8 | Values beyond limits addressed | departs | B-05, B-12 |
| P-9 | Internal consistency | departs | Topic 5 |
| P-10 | Numbers recomputable | departs | B-05, B-08, C-02 |
| P-11 | Independent devices | departs | Topic 4; B-13 |
| P-12 | Scatter fits noise | departs | A-03, C-07 |
| P-13 | Heat flow bounded independently | departs | Topic 2 |
| P-14 | Stress separated where T is read | departs | A-04 |
| P-15 | Comparison with bulk and theory | departs | B-05, B-07 |
| P-16 | Hydrodynamic scaling tested | departs | C-12 |

## Effect on verdicts
No verdict changed.
