# Methods deep-dive

## Topic 1: second-harmonic transport

**What the paper does.** AC drive at 71.7 Hz, lock-in 2ω voltage on FIB crossbars; quadratic fit in J (p. 4, 6).

**What standard practice requires.** Tensor components compared with the point group [C-003]; thermal and contact contributions tested [C-001].

**Assessment.** The quadratic signal and lead-reversal checks are sound. Gap: no longitudinal 2ω, no angle dependence, no phase or third-harmonic data, no contact resistances. Joule-heating thermoelectric voltages share all shown signatures.

**Claims affected.** B-04, B-05, E-08.

**What would close it.** Hall bars along several in-plane directions; signals must follow cos3ψ and sin3ψ with equal amplitude; thermal controls.

## Topic 2: geometry, orientation and conversion to χ

**What the paper does.** χ = σ³a2 (p. 6), J from device cross-section; axes at about 15° from [0-11] (p. 3).

**What standard practice requires.** Device dimensions, ρ(T), and a measured orientation.

**Assessment.** Gap. Cross-section, ρ(T) and conversion are not given. Fig. 2(d) with literature resistivity implies χ at least ten times (for single components about 170 times) above Fig. 2(e) [C-001]. Fig. 1(c) shows 10 µm against ~30×30 µm in the text and places θ differently from the caption. The 1/√3 factor itself is correct.

**Claims affected.** C-01, C-04, E-07, A-03.

**What would close it.** Publish ρ(T), width, thickness and one worked conversion.

## Topic 3: data processing and presentation

**What the paper does.** Polynomial fits; symmetric and antisymmetric combinations; Fig. 2(d) raw curves.

**What standard practice requires.** Signed raw data, fit terms and uncertainties.

**Assessment.** Gap. The component plotted in Fig. 2(e) is not named. Fig. 2(d) curves are all positive though the derived χ changes sign; linear and constant fit terms are not reported; temperatures of Figs. 2(a-c) and 3(c) are missing; Fig. 2(a) values (0.085 V/m) exceed every Fig. 2(d) curve at the same J (at most about 0.07 V/m).

**Claims affected.** C-02, D-04.

**What would close it.** Signed in-phase and quadrature data with temperatures.

## Topic 4: magnetotransport of the 2ω signal

**What the paper does.** Field sweeps at ±6 T and 1-8 T (Fig. 3).

**What standard practice requires.** Separation of Nernst and linear-Hall-angle mixing from a field-induced nonlinear conductivity.

**Assessment.** Field-parity check is sound. Gap: odd-in-field thermomagnetic voltages are not addressed [C-001]. The text calls an out-of-plane field "B ⊥ [111]"; for a (111) face it is B ∥ [111].

**Claims affected.** D-02, D-03, D-05.

**What would close it.** Device Hall and MR data, Nernst estimate, thermal control.

## Topic 5: theory and band structure

**What the paper does.** DFT (PBE) with Wilson loops; two-band sign argument; dimensional estimate.

**What standard practice requires.** Spin-orbit coupling stated, all nodes counted [C-005], anisotropy in the response model [C-004].

**Assessment.** The Chern-number calculation and the triple-product sign step are sound. Gap: no χ(T) is calculated, no node dispersion is given, and an isotropic node would give zero response.

**Claims affected.** E-03, E-04, E-05, E-06, E-07.

**What would close it.** Boltzmann calculation of χ_xyz(T) on the Wannier model.

## Topic 6: samples, statistics and availability

**What the paper does.** Two devices in Fig. 2(e); supplement cited as ref. 39.

**What standard practice requires.** Device identification per figure; uncertainties; data availability.

**Assessment.** Gap: other figures name no device; Samp2 shows no error bars; no data or code statement; the supplement was not available.

**Claims affected.** B-03, C-03, E-02.

**What would close it.** Supplement and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | C-01; Topic 2 |
| P-3 | Control with effect absent | departs | B-04; Topic 1 |
| P-4 | Ordinary alternatives measured | departs | B-05, D-05 |
| P-5 | Processing and raw data | departs | C-02; Topic 3 |
| P-6 | Evidence proportionate to mechanism | departs | E-05, E-08 |
| P-7 | Conclusions matched to results | departs | F-01 |
| P-8 | Values against prior values | not enough detail to tell | C-04 |
| P-9 | Internal consistency | departs | C-01, A-03; Topics 2, 3 |
| P-10 | Sample numbers and scatter | not enough detail to tell | C-03 |
| P-11 | Components match point group | departs | B-04, B-07 |
| P-12 | Thermoelectric voltages excluded | departs | B-05 |
| P-13 | Scaling analysis | departs | E-01, E-08 |
| P-14 | Anisotropy in skew estimate | departs | E-04, E-07 |
| P-15 | All nodes counted, SOC stated | departs | E-03 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed B-04 to Partially Supported and lowered E-03 and E-04 to Minor.)
