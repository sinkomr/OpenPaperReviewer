# Phase 5: Methods deep-dive

## Topic 1: Sample comparison

**What the paper does.** Compares one newer crystal with the authors' earlier one through normal-state NQR widths and ac susceptibility (Fig. 1), measured the same way.

**What standard practice requires.** The same estimator for every compared quantity, and more than one crystal before attributing trends to disorder.

**Assessment.** Sound for the line widths and transition sharpness. Gap for the internal-field comparison (zero-field splitting against an in-field estimate) and for the number of crystals (not stated).

**Claims affected.** A-01, A-02, B-02, B-05, B-07.

**What would close it.** Both crystals analysed with one lineshape model; crystal count and masses.

## Topic 2: Temperature under RF pulses

**What the paper does.** Immerses the sample and runs a phase-detection heat-up test (SM II, Fig. S2), finding 0.35 K < T < TSC at a thermometer reading of 0.3 K.

**What standard practice requires.** The heating test at the pulse power used for each dataset, with the corrected scale applied to temperature axes [C-013].

**Assessment.** The test itself is a strength. Gap: Fig. 2 uses thermometer temperatures; the pulse power for Fig. 2 and its I·T, T2 and Hint data is not stated; no test at 0.2-0.25 K; the inversion rests on a dashed guide across a steep step. A spread of temperature through the skin depth is not considered.

**Claims affected.** A-05, B-03, B-08, B-09, B-10, B-11, E-02.

**What would close it.** Pulse power per dataset, heating against power at each temperature, and a corrected axis.

## Topic 3: Intensity and relaxation

**What the paper does.** Reads I(T)T and 1/T2 (As(2) only) as a sign of growing fluctuations.

**What standard practice requires.** Intensity extrapolated to zero echo delay, with 1/T1 or a correlation time before naming the fluctuating quantity.

**Assessment.** Gap for this crystal (the early-crystal 1/T1T rises from T0 [C-001]). Calculation: 1/T2 rises by 0.16 ms^-1 from 0.6 to 0.4 K, while I·T (As(2)) falls to 0.44/0.95 = 0.47 of its value. exp(-2τ × 0.16 ms^-1) = 0.47 requires 2τ = ln(2.1)/0.16 ms^-1 = 4.7 ms (about 4.4 ms with 0.17). The delay is not stated; at a delay of 0.1 ms the change would be under 2%. No 1/T1 data are shown.

**Claims affected.** E-02, E-05.

**What would close it.** Delay, repetition time, T2-corrected intensity, 1/T1.

## Topic 4: Lineshape simulation (independent recalculation)

**What the paper does.** Dipole-field sum, q1, q2 = 0.07π, in-plane component half the c-axis moment, Gaussian broadening 0.002 or 0.03 MHz (Figs. 4, S3, S4).

**What standard practice requires.** Stated moments, coupling and coordinates sufficient to repeat the sum; a fit or residual; a test against other field distributions.

**Assessment.** Gap. The review repeated the calculation. Inputs: a = 4.2801 Å, c = 9.8616 Å; Ce 2c (z = 0.25469), As(1) at (3/4, 1/4, 1/2), As(2) 2c (z = 0.86407) (from arXiv:2101.09522 [C-015], used as input only); point dipoles summed within 55 Å; c moment m_c = 26 mT / 0.1311 T/µB = 0.198 µB; envelope cos(qπx/a)cos(qπy/a); NQR and NMR lines from exact diagonalization of the I = 3/2 Hamiltonian.

| In-plane amplitude / m_c | Largest field at As(1) | As(1) line extent | As(1) FWHM at w = 30 kHz (taken as σ) |
|---|---|---|---|
| 0.5 (as stated) | 5.1 mT | ±37 kHz | 85 kHz |
| 0.8 | 8.1 mT | ±59 kHz | 103 kHz |
| 1.27 (matches label) | 12.9 mT | ±94 kHz | 143 kHz |
| 1.45 (matches plot) | 14.7 mT | ±107 kHz | 159 kHz |
| plotted (Fig. 4(d)) | label about 13 mT | about ±107 kHz | data about 157 kHz |

Other readings of "half the size" do not reach the plot: equal components along a and b give 7.2 mT; the same with the in-plane part not staggered between Ce layers gives 8.7 mT. At 1.27-1.45 the in-plane part also puts up to 16-18 mT in plane at As(2). Line positions are ±γB (first order; exact diagonalization agrees to 1 kHz). Phase 7 repeated these sums with its own code.

For scale: the uniform staggered in-plane structure gives 0.052 T/µB at As(1), so 0.5 × 0.198 µB × 0.052 = 5.1 mT. As(2) labels (26, 28 mT) are reproduced with the stated ratio. With q = 0.93 the As(1) field is 6.7 mT along c and 0.9 mT in plane, which supports the paper's reason for rejecting that structure.

NMR shift at As(2), 0.8 T along [110], field h along c: h = 16 mT gives -12.4 kHz (the earlier paper quotes 11.5 kHz [C-002]); 25 mT gives -29.8 kHz; 26 mT gives -32 kHz. Observed: 9.548 - 9.491 = 57 kHz.

Limits of the recalculation: point dipoles only; the meaning of w and of "half the size" may differ from the authors'.

**Claims affected.** C-03, D-01, D-04, D-05, D-06, D-09.

**What would close it.** Release of the code and moment values.

## Topic 5: Extraction of fields, exponent and uncertainties

**What the paper does.** Field from peak splitting (As(2)) and from FWHM change (As(1)); a power-law curve with β = 0.025.

**What standard practice requires.** Stated fit functions, errors on derived quantities, points near the transition for an exponent.

**Assessment.** The estimator definitions are given (Fig. 2 caption), which is good. Gap: how peaks and widths were found is not said; FWHM change is not a field for a non-split distribution (it maps to a peak field only through a model); β has no uncertainty. β bound: ln(0.94 ± 0.11)/ln(0.2 to 0.26) = 0.04, upper about 0.15.

**Claims affected.** B-02, B-08, B-09, C-01.

**What would close it.** Fit parameters and errors.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Spectra and simulation code, or a full description.

**Assessment.** Gap.

**Claims affected.** D-04.

**What would close it.** A repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | simulation detail or code | departs | Topic 4; D-04 |
| P-3 | uncertainties on derived values | departs | Topic 5; B-09 |
| P-4 | temperature under measurement | not enough detail to tell | Topic 2 |
| P-5 | effect-absent comparison | complies | normal-state spectra, B-06 |
| P-6 | alternatives measured | departs | D-01, B-10, E-03 |
| P-7 | processing described | not enough detail to tell | Topic 5; C-01 |
| P-8 | evidence matches claims | departs | E-02, E-03 |
| P-9 | consistent samples and values | departs | TN 0.35 vs 0.37 K; B-02 |
| P-10 | recomputable numbers | departs | C-03, D-04, B-07 |
| P-11 | figures show text | departs | B-07, C-01, D-06 |
| P-12 | crystal count | departs | Topic 1 |
| P-13 | scatter against errors | complies | Fig. 2(d) scatter is within bars |
| P-14 | heating test per dataset | departs | Topic 2 |
| P-15 | exact diagonalization for shifts | not enough detail to tell | C-03 |
| P-16 | same method across samples | departs | B-02 |
| P-17 | uniqueness of structure | departs | D-01, D-03 |
| P-18 | parameters reproduce plots | departs | D-04, D-05 |

## Effect on verdicts

No verdict changed. Phase 7 lowered the severity of C-03 and D-05 to Minor.
