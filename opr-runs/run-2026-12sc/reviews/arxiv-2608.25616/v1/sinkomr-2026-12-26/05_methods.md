# Methods deep-dive

## Topic 1: Zero-field resistivity under pressure

**What the paper does.** Four-probe measurements in a constant-load cubic-anvil cell with Sn, Bi, Pb calibration and a Fluorinert medium (Sec. II).

**What standard practice requires.** Stated pressure uncertainty, contact-geometry uncertainty and number of specimens.

**Assessment.** Sound in design: the load-regulated multi-anvil cell is well suited, and three current directions are measured separately. Gap: no uncertainty on pressure or ρ, and independent loadings differ in pressure values.

**Claims affected.** C-01, C-02, E-04.

**What would close it.** Pressure and geometry uncertainties; specimen count.

## Topic 2: Exponent and residual-resistivity extraction

**What the paper does.** 0.5 K averaging, ρ0 + ATⁿ from 5 K, and a log-derivative map (Sec. II, Fig. 4).

**What standard practice requires.** Windows, values, uncertainties and a window-dependence test; disorder crossovers considered [C-002].

**Assessment.** Gap. No n or A values are given. A refit of curves digitized from Fig. 2d-f (colour extraction from the embedded image, 0.5 K bins, local outlier rejection) gives:

| Current, pressure | n, 5-10 K | 5-15 K | 5-20 K | 5-30 K |
|---|---|---|---|---|
| a, 9.7 GPa | 1.45 | 0.86 | 0.74 | - |
| a, 10 GPa | 1.08 | 1.04 | 1.02 | 1.07 |
| a, 11 GPa | 1.49 | 1.43 | 1.41 | 1.45 |
| b, 9.9 GPa | 1.33 | 1.24 | 1.18 | 1.15 |
| b, 10.4 GPa | 1.25 | 1.10 | 1.11 | 1.12 |
| b, 11.2 GPa | 1.43 | 1.54 | 1.53 | 1.52 |
| c, 9.7 GPa | 1.33 | 1.22 | 1.22 | - |
| c, 10 GPa | 1.48 | 1.45 | 1.43 | 1.37 |
| c, 10.5 GPa | 1.96 | 1.66 | 1.71 | 1.80 |

Digitization uncertainty on n is of order 0.1 for the smooth curves and larger for the 5-10 K window (an independent extraction in Phase 7 gave 1.01, not 1.25, for b at 10.4 GPa over 5-10 K; the wider windows agree).

**Claims affected.** C-01, C-02, C-03, C-04, C-05.

**What would close it.** A table of n, A, ρ0 and windows from the raw data.

## Topic 3: Upper critical field

**What the paper does.** Fields to 9 T, extrapolation said to use the WHH form (Fig. 3c).

**What standard practice requires.** Stated criterion and formula; the dirty-limit relation as in [C-011].

**Assessment.** Gap. The plotted curves match H0(1 - t²)/(1 + t²); the criterion is not stated and is close to the onset. WHH fits (this review): paper points 16.6 and 13.2 T; 90 % criterion about 14 and 13 T; midpoint about 10 and 11 T.

**Claims affected.** D-04, D-06.

**What would close it.** Name the formula; show several criteria.

## Topic 4: Field-dependent normal state

**What the paper does.** Separate palm-cell loadings per field direction, to 20 mK.

**What standard practice requires.** A fitted normal state over a stated range, and agreement between cells at the same pressure.

**Assessment.** Sound: low base temperature and clear monotonic suppression. Gap: ρ(4 K) of about 44 and 51 μΩ cm against about 32 in Fig. 2e at 10.4 GPa is not discussed.

**Claims affected.** D-01, D-03.

**What would close it.** In-field fits and an explanation of the offsets.

## Topic 5: Sample characterization and consistency

**What the paper does.** Susceptibility, magnetization and ambient resistivity (Fig. 1).

**What standard practice requires.** The same values across figures and text.

**Assessment.** Sound apart from the ambient b-axis ρ0 (5.02 in the text and Fig. 1c, 11.4 in Fig. 3d) and TK at 11 GPa (text against Fig. 4a).

**Claims affected.** A-04, C-02, B-02.

**What would close it.** Correct the value or name the second specimen.

## Topic 6: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main figures, or a stated reason.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit ρ(T,H,P) data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on reported values | departs | Topics 1-3 |
| P-2 | Pressure and geometry calibration | departs (pressure method stated, no uncertainties) | Topic 1 |
| P-3 | Same value everywhere | departs | A-04, C-02, B-02 |
| P-4 | Derived numbers reproduce | departs for Hc2; complies for RRR | D-04, A-04 |
| P-5 | Figures match text | departs | B-02, D-01 |
| P-6 | Separate panels, separate data | complies (visual and digitized curves differ) | Figs. 2, 3 |
| P-7 | Specimen and loading numbers | not enough detail to tell | Topic 1 |
| P-8 | Processing steps described | departs | C-04, B-06 |
| P-9 | Robust to processing choices | departs | C-01, D-04 |
| P-10 | Alternatives tested | departs | E-02, E-05, E-06 |
| P-11 | Conclusions matched to results | departs | D-07, E-04, E-08 |
| P-12 | Limits exceeded and discussed | complies (Pauli field stated) | D-05 |
| P-13 | Data and code | departs | Topic 6 |
| P-14 | Window dependence and disorder crossover | departs | Topic 2, E-01 |
| P-15 | Further valence signatures | departs | E-06 |
| P-16 | Hc2 formula and criterion | departs | D-04 |
| P-17 | Pressure gradients | not enough detail to tell | C-02 |

## Effect on verdicts

No verdict changed.
