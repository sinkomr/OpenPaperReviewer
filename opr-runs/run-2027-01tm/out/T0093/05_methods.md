# Phase 5: Methods deep-dive

## Topic 1: Magnetometry and phase diagram
**What the paper does.** VSM M(H) and χ(T); transition points from derivatives (Fig. 2b,c,e).
**What standard practice requires.** Sample shape and demagnetizing correction stated when fields are compared across specimens (unverified judgement).
**Assessment.** Sound for the phase sequence; gap: no shape or demagnetization information.
**Claims affected.** A-01, A-02, E-06.
**What would close it.** Crystal dimensions and internal-field axis.

## Topic 2: Neutron diffraction
**What the paper does.** Four (h k 0) reflections tracked from 0 to 8 T at 2 K on a 10 mg crystal thinned to about 0.05 mm; 25 K subtraction; refinements in the supplement.
**What standard practice requires.** Refinement against more than a few reflections in each state, and a coexistence model inside transition windows (unverified judgement).
**Assessment.** Sound: field dependence shown with models and correlated with M(H); isotopic ¹¹B used against absorption. Gap: intensities inside a window do not separate a canted phase from a mixture; demagnetization of the thin plate not discussed; the wavelength is given as both "~1 Å" and 1.486 Å.
**Claims affected.** A-03, A-04.
**What would close it.** Tables S1, refinements with uncertainties, and a two-phase comparison.

## Topic 3: Density-functional calculations
**What the paper does.** PBE+U+SOC, Wannier interpolation, Weyl charges from Wilson loops, AHC on a 201³ mesh (§8).
**What standard practice requires.** Any rigid Fermi-level or electron-count shift stated with its size (unverified judgement).
**Assessment.** Sound: parameters and mesh given. Gap: shift size not given; no calculation for in-plane magnetization; "Dy-4d" should read 5d.
**Claims affected.** B-01, B-02, B-05, C-05.
**What would close it.** Quantified shift and in-plane calculations.

## Topic 4: Magnetoresistance
**What the paper does.** Four-probe ρ(T,B) in three field directions on 0.15 mm plates; longitudinal data replotted with the maximum set to zero (Fig. 4f).
**What standard practice requires.** Jetting tests [C-003], angle dependence, and unmodified longitudinal curves.
**Assessment.** Sound: large transverse MR shown as raw ρ(T) and MR(H); spine/edge test reported. Gap: ρ0, RRR, symmetrization and contact dimensions not stated; the "recal." presentation shows positive MR as negative values.
**Claims affected.** C-01, C-04, C-05, C-06.
**What would close it.** Raw longitudinal ρ(B,θ), ρ0 with uncertainty, contact geometry.

## Topic 5: Multi-carrier Hall fitting
**What the paper does.** Fits ρxy alone, over |H| ≤ 4 T at low temperature, with two or three carriers (Fig. 5b–e).
**What standard practice requires.** The fitted carriers reproduce the measured ρxx(B) as well as ρxy(B) (unverified judgement from two-band Drude algebra).
**Assessment.** Gap: the printed 2 K values give ρ0 = 3.2×10⁻⁶ Ω cm (measured about 1.1–2.5×10⁻⁷), MR(14 T) = 2 % and ρxy(14 T) = −1.48 µΩ cm.
**Claims affected.** D-02 to D-05, E-01.
**What would close it.** Joint σxx, σxy fit with residuals and parameter correlations.

## Topic 6: Anomalous and topological Hall decomposition
**What the paper does.** ρT = ρxy − ρOHE − Rs·M; σA = −ρA/(ρxx² + ρA²).
**What standard practice requires.** Same-specimen or demagnetization-corrected M; sensitivity to the background; allowance for a phase-dependent coefficient [C-002].
**Assessment.** Gap on all three. The conversion to σA puts ρA² rather than ρxy² in the denominator; at 14 T this changes σA by only about 2 % (calculation). The decomposition also assigns one σA to a multiband metal with very large ordinary MR, where σA = ρA/ρxx² is not a simple additive term.
**Claims affected.** E-01 to E-09.
**What would close it.** Decomposition with alternative backgrounds and same-crystal M.

## Topic 7: Availability and uncertainties
**What the paper does.** Data on request; no code; fit standard errors in the text.
**What standard practice requires.** Data behind figures, sample count, propagated uncertainty (unverified judgement).
**Assessment.** Gap: no uncertainties on AHC, ρT or MR; number of crystals per result is S#1–S#3 with no repeats shown; supplement not posted with the preprint.
**Claims affected.** A-06, C-06 and the quoted values generally.
**What would close it.** Posting the supplement and numerical data.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 7 |
| P-2 | uncertainties propagated | departs | E-02, E-06; Topic 7 |
| P-3 | null controls | not enough detail to tell | C-05, E-07 |
| P-4 | processing described | departs | C-04, E-01; Topic 4 |
| P-5 | alternatives excluded | departs | C-05, D-05, E-07 |
| P-6 | numbers reproducible | departs (14 T AHC complies) | D-02, E-01, E-02 |
| P-7 | text and figures agree | departs (minor) | Fig. 2 caption d/e swapped; C-04 |
| P-8 | sample numbers | departs | Topic 7 |
| P-9 | fit reproduces ρxx and ρxy | departs | D-02; Topic 5 |
| P-10 | THE robustness | departs | E-06; Topic 6 |
| P-11 | negative MR tests | not enough detail to tell (jetting); departs (other origins) | C-05, C-06 |
| P-12 | AHE scaling | departs | E-03 |
| P-13 | coexistence in window | not enough detail to tell | A-03; Topic 2 |

## Effect on verdicts
No verdict changed.
