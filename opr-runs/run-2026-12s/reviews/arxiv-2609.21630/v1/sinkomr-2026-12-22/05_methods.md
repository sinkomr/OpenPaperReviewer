# Methods deep-dive

## Topic 1: ODMR inversion and transverse fields

**What the paper does.** |Bz| = √(E_eff² − E0²)/γ (Eqs. 5-7) with a 10 mT field applied in the plane.

**What standard practice requires.** The spin Hamiltonian contains Zeeman terms for all field components [C-004]; the axial formula applies when transverse shifts are negligible against the splitting.

**Assessment.** Gap. Calculation (D = 3480, E = 61.5 MHz, all E orientations): error at Bz = 11.2 mT is within ±0.3 mT for 10-20 mT transverse; at Bz = 0 the formula returns up to 1.4 mT (10 mT transverse) or 3.0 mT (20 mT). The same term moves (f+ + f−)/2 by about +34 MHz at 10 mT, a check the D map at 10 mT could provide.

**Claims affected.** C-02, C-04, D-02.

**What would close it.** Full-Hamiltonian fit with the known in-plane field, or a stated bound.

## Topic 2: Baseline, filtering and bias subtraction

**What the paper does.** Per-pixel E0 from the zero-field map, adaptive filtering, 0.9 mT bias removal (pp. 10-11).

**What standard practice requires.** Co-registered baseline, defined filter, calibrated bias [C-002] [C-003].

**Assessment.** Gap. The two maps have different extents and no registration is given; the filter is undefined; the bias value rests on S7; the maps and quoted extrema disagree (values and which edge is larger). Sound: a zero-field map was recorded and is flat, a useful null.

**Claims affected.** B-04, C-03, C-04, C-07.

**What would close it.** Publish raw f± cubes, registration, filter code.

## Topic 3: Model comparison

**What the paper does.** Fits three models to 24 angular points (Fig. 4c).

**What standard practice requires.** Alternatives that could win, with stated free parameters and a null.

**Assessment.** Gap. Constant: RMS 2.20 mT; A 6.46; B 3.28; C 1.67; free-floor version of C 0.97 mT.

**Claims affected.** D-02, D-03, D-04, D-08.

**What would close it.** Definitions in the main text, residuals, a null model, predicted amplitude.

## Topic 4: Standoff and field amplitude

**What the paper does.** Derives μ0 Meff from the edge profile (p. 14, S9).

**What standard practice requires.** A known standoff before amplitudes are converted [C-002] [C-003].

**Assessment.** Gap in the main text. Calculation: sidewall charge μ0M cos θ, R = 2 µm, t = 50 nm, 0.51 T, Gaussian blur 300 nm (assumed optical spot). Peak Bz (mT) at height h above the Py: 20 nm 31; 50 nm 26; 100 nm 21; 200 nm 15; 300 nm 11; 400 nm 8.5; 600 nm 5.7. With blur 200-500 nm the value at 50 nm is 18-34 mT, at 300 nm 9-11 mT. Blurring the field, rather than the spectrum, is an approximation. The model width at 300 nm is about 0.76 µm, similar to the observed rim.

**Claims affected.** A-03, C-05, D-06.

**What would close it.** AFM step height of the stacked flake, or a joint fit of h and Meff with their correlation.

## Topic 5: MFM

**What the paper does.** Zero-field MFM in lift mode (Fig. 3b).

**What standard practice requires.** Positive identification of the vortex, e.g. the core [C-007], or contrast separated from topography.

**Assessment.** Sound for excluding domains; gap for identifying a vortex, as the paper partly says. Rim contrast follows topography.

**Claims affected.** B-01.

**What would close it.** Core image or field-reversal MFM.

## Topic 6: Replication and availability

**What the paper does.** One disk, one field; data on request; supplement not supplied.

**What standard practice requires.** Deposited data and code; a second field or device.

**Assessment.** Gap.

**Claims affected.** E-01, A-06, C-03, D-06.

**What would close it.** Repository deposit; field series.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code access | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | C-05, C-04, D-06 |
| P-3 | Null measurement | complies | B-02, Topic 2 |
| P-4 | Alternatives tested | departs | Topic 3 |
| P-5 | Processing described | departs | Topic 2 |
| P-6 | Figures match text | departs | C-07, D-04, A-07 |
| P-7 | Conclusions match results | departs | D-08, E-01 |
| P-8 | Devices and statistics | departs | Topics 3, 6 |
| P-9 | Transverse fields | departs | Topic 1 |
| P-10 | Standoff | not enough detail to tell | Topic 4 |
| P-11 | Sign measured or modelled | complies | C-06 (stated as model-assisted; wording still overreaches) |
| P-12 | Positive vortex signature | departs | B-01 |

## Effect on verdicts

No verdict changed.
