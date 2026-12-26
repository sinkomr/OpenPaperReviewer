# Phase 5: Methods

All numbers marked "refit" come from marker coordinates of the vector figures in the PDF, fitted in this run.

## Topic 1: Device fabrication and selection

**What the paper does.** 25 nm YBCO on MgO, 4 um bars, 30 kV He line doses on one substrate; rounded-I-V devices excluded (p. 2-3).

**What standard practice requires.** A statement of how many devices were made and excluded, and Ic(B) to check uniformity [C-002] [C-001].

**Assessment.** Sound: bars on one substrate, alignment-mark positioning that avoids imaging the bars, four-terminal measurement, a film Tc and Jc stated. Gap: exclusion count, no Ic(B), one device per dose, no unirradiated control, and no statement of the Au-removal width or of ageing between irradiation and measurement.

**Claims affected.** A-02, A-07, B-06, B-10, C-09.

**What would close it.** A device table and Ic(B) patterns.

## Topic 2: Extraction of Ic and Rn

**What the paper does.** RSJ fits; RCSJ tried and rejected for instability (p. 3).

**What standard practice requires.** Thermal-noise rounding considered where the Josephson energy E_J = hbar Ic/2e is comparable to kT [C-007].

**Assessment.** Sound at low T: the RSJ form follows Fig. 1 and Ic x Rn recombines to the plotted IcRn. Gap at high T for the two higher doses. E_J/kT = hbar Ic/(2 e kB T), with hbar = 1.055e-34 J s, e = 1.602e-19 C: 421 ions/nm gives 11 (41 K), 4.9 (49 K), 2.2 (57 K), 0.9 (63 K); 382 ions/nm gives 16 (49 K), 7.2 (57 K), 3.0 (63 K). Apparent Ic values at the lower end of these ratios can be biased, and they enter Fig. 5 and the 63 K decay doses.

**Claims affected.** A-03, B-07, C-02.

**What would close it.** Refit with a noise-rounded RSJ form, or drop points with small E_J/kT and show the change.

## Topic 3: The Eq. 2 fit and its window

**What the paper does.** Fits IcRn = a T^(3/2) exp(-sqrt(2 pi kT/ET)) to points from 10 to 45 K (p. 6).

**What standard practice requires.** First-term form only for kT > 5 ET; numerics below [C-003].

**Assessment.** Gap. Refit results (ET in meV; rms is of ln IcRn):

| Window (K) | 268 | 382 | 421 |
|---|---|---|---|
| 11-41, first term | 0.68 (rms 0.015) | 0.47 (0.049) | 0.47 (0.050) |
| 3-41, first term | 0.55 | 0.44 | 0.44 |
| 11-57, first term | 0.60 | 0.39 | 0.37 |
| all T, first term | 0.46 | 0.38 | 0.37 |
| 11-41, sum of linearized Matsubara terms | 0.82 | 0.51 | 0.51 |
| 11-41, ln(IcRn) = a - (T/T0)^2 (no ET) | rms 0.005 | rms 0.008 | rms 0.008 |

The relative order (268 above the other two) is stable in the 11-41 K windows; the absolute values are not. The low-temperature departure of the first-term curve largely disappears when the sum of linearized terms is fitted from 3 K; the departure above 45 K does not. Sound: excluded points are shown as open symbols in Fig. 6, and the paper states that kT >> ET is poorly satisfied.

**Claims affected.** C-04, C-05, C-06, C-07, C-08, C-13.

**What would close it.** Full numerical Usadel Ic(T) with Delta(T) and an interface parameter, fitted to all data.

## Topic 4: Separating interface, density of states, D and L

**What the paper does.** Infers N(0) from 1/(ET Rn) and names interface transparency as a cause of low IcRn (p. 8-9).

**What standard practice requires.** A model with interface resistance in series when transparency is in question [C-005].

**Assessment.** Gap. Rn = R_N + 2 R_b: the two explanations are not independent, and three devices with one geometry cannot separate N(0), D, L and R_b.

**Claims affected.** D-02, D-03, D-04, D-05, E-01.

**What would close it.** A length or width series, or dI/dV spectroscopy.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** No uncertainties on any value; data on request.

**Assessment.** Gap: three devices, one cool-down as far as stated, no repeatability. Sound: the raw I-V curves with fits are shown at selected temperatures.

**Claims affected.** C-08, C-13, D-04.

**What would close it.** Fit uncertainties, replicate devices, data in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs (on request only) | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 2, 3 |
| P-3 | Uncertainties | departs | Topic 5; C-08 |
| P-4 | Instrument and dose calibration | not enough detail to tell | Topic 1 |
| P-5 | Unirradiated control | departs (film values only) | Topic 1 |
| P-6 | Alternatives measured | departs | D-02, C-09 |
| P-7 | Window and model robustness | departs | Topic 3 |
| P-8 | Independent measurements | departs for headline interpretation | D-05, E-02 |
| P-9 | Conclusions match results | departs | C-07, C-09 |
| P-10 | Values consistent | departs | C-08, C-11, B-04 |
| P-11 | Device and exclusion numbers | departs | A-02 |
| P-12 | Fit inside asymptotic regime | departs | C-04 |
| P-13 | Finite transparency tested | departs | Topic 4 |
| P-14 | Thermal-noise rounding | departs | Topic 2 |
| P-15 | Ic(B) uniformity | departs | A-07 |
| P-16 | Like-for-like dose comparison | departs for IcRn | B-11 |

## Effect on verdicts

No verdict changed.
