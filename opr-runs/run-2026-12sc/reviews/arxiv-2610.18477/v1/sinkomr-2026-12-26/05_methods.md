# Phase 5: Methods deep-dive

## Topic 1: Spectroscopy and circuit fit

**What the paper does.** Pulsed spectroscopy (Fig. 2a-c), a three-mode fit (App. D) and a three-junction circuit model (Eq. D1, Table II).

**What standard practice requires.** A model that reproduces the measured spectrum, with fitted values and uncertainties [C-003].

**Assessment.** Sound for the curves; gap: no uncertainties, the coupler junction capacitance and total capacitance are not given, and C1 in Table II is inconsistent with the transmon anharmonicity.

**Claims affected.** A-04, A-05, A-06.

**What would close it.** The full capacitance matrix, fit uncertainties and the measured coupler 1-2 transition.

## Topic 2: Coupler anharmonicity against flux (this review's calculation)

**What the paper does.** Quotes one value, 703 MHz, and uses it in Sec. V as a constant.

**What standard practice requires.** The anharmonicity of a flux-tunable mode at the bias where it is used [C-003, C-005].

**Assessment.** Gap. Calculation: H = 4 E_C n² - E_J [2 cos φ + α_J cos(2φ - 2πΦ/Φ0)], charge basis |n| ≤ 30, E_J/h = I_c/(4πe) = 58.6 GHz from I_c = 118.04 nA, the charging energy E_C^(φ)/h of Eq. (D1) set so that f01(0.5) = 4.00 GHz (0.0838 GHz for α_J = 0.443, a node capacitance of about 58 fF).

| f_c (GHz) | Φ/Φ0 | α_c/2π (GHz), α_J = 0.443 | range over 6 variants (GHz) |
|---|---|---|---|
| 6.63 | 0.437 | -0.42 | -0.45 to -0.30 |
| 6.10 | 0.449 | -0.36 | -0.38 to -0.27 |
| 5.55 | 0.460 | -0.23 | -0.23 to -0.19 |
| 5.38 | 0.464 | -0.17 | -0.18 to -0.15 |
| 5.03 | 0.470 | -0.03 | -0.04 to -0.01 |
| 4.80 | 0.475 | +0.09 | +0.05 to +0.12 |
| 4.00 | 0.500 | +0.65 | +0.50 to +0.70 |

Variants: α_J = 0.435, 0.443, 0.450, each with E_J from I_c or rescaled by up to 1.6 (rescaling to approach 0.703 GHz at half flux). The flux column is for α_J = 0.443 and E_J from I_c. The model's f_c(Φ) agrees with the branch in Fig. 2(b). A second, independent check in Phase 7 added fits that put the resonance at 0.47 or give 703 MHz at half flux: α_c at 0.460 is -0.10 to -0.43 GHz, and at f_c = 5.55 GHz it is negative for all α_J = 0.40-0.49 and E_J/h = 10-250 GHz. Assumptions: single active coupler mode (as the paper, App. C), bare coupler, no inductance. The sign would change the conclusions only if the true circuit departed strongly from the fitted one.

```python
import numpy as np
EJ, aJ = 58.63, 0.443                 # GHz
n = np.arange(-30, 31)
def levels(ec, flux):
    H = np.diag(4*ec*n**2).astype(complex)
    t1, t2 = np.eye(len(n), k=-1), np.eye(len(n), k=-2)
    ph = np.exp(-2j*np.pi*flux)
    H -= EJ*(t1 + t1.T) + EJ*aJ/2*(t2*ph + t2.T*np.conj(ph))
    w = np.linalg.eigvalsh(H)
    return w[1]-w[0], w[2]-2*w[1]+w[0]   # f01, anharmonicity
# levels(0.0838, 0.50) -> (4.00, +0.65); levels(0.0838, 0.46) -> (5.55, -0.23)
```

**Claims affected.** A-02, A-03, B-07, E-01, E-03.

**What would close it.** Two-tone spectroscopy of the coupler's second transition against flux.

## Topic 3: Conditional Ramsey, swaps and the idle point

**What the paper does.** Extracts ζ from I/Xπ Ramsey maps and g_eff from chevrons; compares with model curves (Fig. 2).

**What standard practice requires.** ζ and g_eff stated at the operating bias, a stated phase-to-frequency conversion and model curves computed from the stated parameters [C-004].

**Assessment.** Gap. τ_eff and qubit frequencies during the scans are missing, the phase axis is mislabelled, the plotted second-order term does not follow from Table I, the quoted -5.2 MHz is not plotted, and the exchange and ZZ zeros are at different biases. The three-mode diagonalisation behind B-06 used transmon Duffing ladders (4 levels), 6 coupler levels with charge matrix elements from the circuit, g_ic = 101, 105 MHz referenced to a coupler frequency of 5.38 GHz and g12 = 7.5 MHz; it gives ζ = 0.11 MHz at Φ = 0 (0.52 MHz with flux-independent g_ic; 0.1-0.7 MHz also without counter-rotating terms).

**Claims affected.** B-01, B-02, B-04, B-05, B-06, B-07.

**What would close it.** A table of qubit frequencies, ζ and g_eff at the idle and gate biases, and the parameters of the plotted curves.

## Topic 4: Benchmarking

**What the paper does.** Single-qubit and CZ IRB with statistical errors (Fig. 3).

**What standard practice requires.** IRB bounds or a cross-check [C-001]; leakage treatment where gates leave the computational space [C-002]; numbers of sequences and shots.

**Assessment.** The decays are shown with data spread and error bars, and simultaneous and individual results are compared, which is sound. Gaps: no sequence or shot numbers, no systematic bound, no measured leakage.

**Claims affected.** C-01, D-01, D-02.

**What would close it.** Leakage RB, state the sequence and shot numbers, purity benchmarking.

## Topic 5: Error budget and simulation

**What the paper does.** T1-only Lindblad simulation with a fixed pulse (Sec. IV C).

**What standard practice requires.** Measured T2 and T1 at the relevant biases.

**Assessment.** The model is stated and its limits are named; gap: no T2 for any mode, coupler T1 bias unstated, pulse not given.

**Claims affected.** D-03, D-04.

**What would close it.** Coupler T1 and T2 against flux; the simulated pulse.

## Topic 6: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main results in a repository, or a reason.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit the Fig. 2 and 3 data and the model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topics 3, 5 |
| P-3 | Uncertainties on quantities | departs | Topic 1; A-04 |
| P-4 | Uncertainty into derived values | departs | A-05, E-01 |
| P-5 | Flux, amplitude, phase calibration | not enough detail to tell | Topic 3 |
| P-6 | Comparison conditions | complies | C-02 |
| P-7 | Alternatives measured | departs | D-04 |
| P-8 | Processing and raw data | departs | D-02; B-05 |
| P-9 | Conclusions no stronger than results | departs | F-03, E-01 |
| P-10 | Independent agreement | complies | A-01, D-02 |
| P-11 | Values beyond limits | departs | A-06 |
| P-12 | Values agree across the paper | departs | B-02, B-04 |
| P-13 | Numbers recomputable | departs | B-06, A-06; D-01 and C-03 recompute |
| P-14 | Figures and labels | departs | B-05 |
| P-15 | Panels are distinct data | complies | Fig. 3(a-e) decays differ point by point |
| P-16 | Sequences and shots stated | departs | Topic 4 |
| P-17 | Scatter against error bars | not enough detail to tell | Topic 4 |
| P-18 | Anharmonicity at the used bias | departs | Topic 2 |
| P-19 | ZZ and exchange at operating bias | departs | Topic 3 |
| P-20 | IRB assumptions and bounds | departs | D-01 |
| P-21 | Leakage measured | departs | D-01 |
| P-22 | Dephasing in error budget | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
