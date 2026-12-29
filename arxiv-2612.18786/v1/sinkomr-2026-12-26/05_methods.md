# Phase 5: Methods deep-dive

## Topic 1: tr-2PPE and state assignment

**What the paper does.** Three pump energies on 10 ML, 120 K, coverage calibrated by desorption (pp. 4-5); 1 ML reference (SI).

**What standard practice requires.** A sub-resonant control and an adsorbate-free or wetting-layer reference.

**Assessment.** Sound. Both controls are present. Pump fluences at each photon energy are not stated.

**Claims affected.** B-01, B-02, B-05.

**What would close it.** List fluences.

## Topic 2: Data processing

**What the paper does.** Exponential correction of a 20 % intensity loss using background points; single-colour background subtraction; a linear background under the exciton peak up to 1 ps, rescaled at 0.8-1.0 ps (SI pp. 1-3).

**What standard practice requires.** Stated steps and a check that results survive other choices.

**Assessment.** The steps are described with raw data shown, which is good practice. The linear background is called approximate by the paper and sets the early-time amplitude that fixes the annihilation term; its effect on R_ee or k_CT is not shown.

**Claims affected.** B-04, C-02, C-03, D-04.

**What would close it.** Fits with and without the subtraction, and with the 1 ML transient as a reference component.

## Topic 3: Identification of annihilation

**What the paper does.** One excitation density; model with and without annihilation (Fig. 3a, Fig. S8).

**What standard practice requires.** A fluence series; Daniel et al. use one [C-005].

**Assessment.** Gap.

**Claims affected.** C-03, C-04, D-04, D-08.

**What would close it.** Three or more fluences over about a decade.

## Topic 4: Model construction and fitting

**What the paper does.** Layer rate equations (Eqs. 1, 2) with a bulk-form annihilation rate, derived in the SI following Förster-theory treatments [C-010, C-011]. Layer-weight sensitivity is tested (Fig. S9).

**What standard practice requires.** Kernel matched to geometry; fixed and free parameters listed; fit criterion and uncertainties.

**Assessment.** The full derivation and the weight test are strengths. Gaps: k_CT is not given; no fit criterion or uncertainty; the top-surface boundary and normalization are unstated; the three-dimensional kernel is used in a film thinner than R_ee; with the SI's stated A and B and Eq. 1 as printed, the reviewer's 10 ML curve does not match the data. Smaller slips: the hopping-time arithmetic; the printed depth weight; the sign of Eq. S35-S36 (the second-derivative term should enter with +D_eff); A and B quoted at one third of the formula values without saying the 1/3 layer weight is included.

**Claims affected.** C-04, D-01, D-02, D-04, D-09.

**What would close it.** Code release and a global fit.

**Reviewer's re-implementation.** Units nm and ps; d = 0.3 nm; k_i = 0.004/((i-0.5)·0.3)^3 + 1/700; D = 0.06 nm^2/ps; hopping to N1 = N2 = 0; reflecting top layer (assumed); k_CT = 20 ps^-1 (from the 50 fs quoted); Poisson total heights (mean 15 or 12, heights below 3 carry no signal); weight exp(-0.1 × layers below the surface); uniform initial n_e = 5·10^-3 nm^-3; k_Q from the main-text formula with R_ee = 15 nm (A = 24.3 nm^3/ps, B = 474 nm^3/ps^(1/2)); Runge-Kutta in √t; 80 fs Gaussian convolution, normalised to the peak.

| 10 ML signal at | 5 ps | 20 ps | 45 ps |
|---|---|---|---|
| Re-implementation, convolved and peak-normalised | 0.23 | 0.10 | 0.054 |
| Data read from Fig. 3a | 0.23 | 0.10 | 0.055 |

Unconvolved and normalised at t = 0, without any annihilation the model gives 0.50 at 50 ps (Fig. S8 reads 0.55); with only the diffusive term at one-third value, 0.28 (Fig. S8 reads 0.27). Share of exciton losses due to annihilation: 90, 82 and 57 % (10 ML) and 87, 76 and 47 % (6 ML) in the windows 0.05-1, 1-10 and 10-50 ps. With the SI's A and B the 10-50 ps shares are 53 and 43 %, but the 10 ML curve then reads 0.40, 0.20 and 0.11 at 5, 20 and 45 ps, above the data. The re-implementation therefore matches the plotted fit only with the main-text A and B, and the dashed curve of Fig. S8 only with the SI's A. The 6 ML curve is reproduced less well (0.090 and 0.042 at 20 and 45 ps against about 0.055 and 0.02) unless the mean height is lowered to 8-9.

Slab estimate: for the kernel (R_ee/r)^6 k_S exp(-(R_ee/r)^6 k_S t), partners were drawn by Monte Carlo (200 000 samples) with isotropic direction and source height uniform in a slab of 3.9 nm (13 layers, the 10 ML crystallites above the wetting layer); the fraction falling inside the slab is 0.43, 0.30, 0.20, 0.15 at 0.1, 1, 10, 50 ps.

## Topic 5: Consistency of quantities

**What the paper does.** Density, fraction, lengths and constants in text and SI.

**What standard practice requires.** One value per quantity, recomputable.

**Assessment.** Gap: n_e 5 against 6·10^18 cm^-3; 0.6 % against 0.34 %; five against six molecules; 9 against 6·10^-4 cm^2/s; dotted against dashed curves named for the same thing; wrong SI figure numbers on p. 5.

**Claims affected.** D-02, D-05, D-06, D-07.

**What would close it.** Corrections.

## Topic 6: Availability and replication

**What the paper does.** Raw data for one measurement shown (Fig. S1). No data or code statement; number of films per coverage not stated.

**What standard practice requires.** Deposited data and code, stated repeats.

**Assessment.** Gap.

**Claims affected.** D-01.

**What would close it.** A repository with traces and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable from text | departs | Topic 4 |
| P-3 | Uncertainties on parameters | departs | D-04, Topic 4 |
| P-4 | Uncertainty propagation | departs | D-05 |
| P-5 | Calibrations described | complies for coverage, departs for fluence series | Topic 1 |
| P-6 | Control with effect absent | complies | B-01 |
| P-7 | Alternatives measured | departs | C-02, C-03 |
| P-8 | Processing steps stated | complies | Topic 2 |
| P-9 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-10 | Evidence proportional | departs | D-08 |
| P-11 | Independent support | complies for assignment, departs for mechanism | B-01, C-03 |
| P-12 | Conclusions match results | departs | C-04, E-01, E-02 |
| P-13 | Values beyond usual range | departs | D-04 |
| P-14 | Same values everywhere | departs | Topic 5 |
| P-15 | Numbers recompute | departs | D-02, D-06, D-09 |
| P-16 | Figures show what text says | departs | C-04, E-01, D-11 |
| P-17 | Sample numbers stated | departs | Topic 6 |
| P-18 | Choices disclosed | departs | C-04, D-01 |
| P-19 | Density dependence | departs | Topic 3 |
| P-20 | Dimensionality and radius plausibility | departs | D-04 |
| P-21 | Time constant near resolution | departs | C-02 |
| P-22 | Spectral shifts excluded | departs | C-03, C-08 |
| P-23 | Fixed and fitted parameters stated | departs | D-01 |

## Effect on verdicts

No verdict changed.
