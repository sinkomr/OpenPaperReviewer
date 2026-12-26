# Phase 0: Extraction

## Bibliographic header

- Title: Observation of Conditional Hydrodynamic Brownian Motion
- Authors: Jason Boynewicz, Michael C. Thumann, Mark G. Raizen
- Server: arXiv (cond-mat.stat-mech), arXiv:2612.06118v1, submitted 3 Dec 2026; 15 pages, 7 figures. Publicly available.
- Notices on the arXiv abstract page (opened 2026-12-26): no correction, withdrawal or concern shown. No ancillary files.

## Batch scope

The paper reports experimental results (conditional mean trajectories and fluctuation differences, Figs 3 to 5) newly extracted from an optical-trap record that the authors describe as collected and calibrated in their earlier work [41]. No new data acquisition is stated; the analysis and the reported conditional quantities are new. It was treated as in scope.

## Abstract (verbatim)

"We present experimental results for the dynamics of a non-Markovian Langevin system conditioned at multiple moments. By sub-sampling an equilibrium trajectory for specific velocities at multiple moments in time, we observe and mathematically describe the non-equilibrium relaxation of both a Brownian probe particle and its surrounding bath. We derive the necessary theoretical expressions to compute the mutual information between the history of a non-Markovian Langevin process and its future statistics. At the center of this analysis is the cross correlation between the thermal force and velocity of the Brownian particle. The resulting formalism is then applied to experimental data for a Brownian particle in an incompressible Newtonian fluid. The presented results should prove useful for the development of more sophisticated control protocols in non-Markovian environments and help explore stochastic environments in systems with more complex rheology."

The arXiv listing abstract is the same apart from line breaks.

## Figures, tables and equations

- Fig. 1 (p. 2): sketch of simulated trajectories of a non-Markovian GLE crossing one phase-space point.
- Eqs 1-10 (pp. 1-3): Langevin, GLE, fluctuation-dissipation theorems, initial-value representation, thermal-velocity function (Eq. 8), history force H(t).
- Eqs 11-17 (pp. 3-4): Gaussian conditional mean and covariance of R+H given past velocities.
- Eqs 18-19 (p. 4): mutual information, written with log base 2.
- Fig. 2 (p. 4): exponential kernel, A = T = m = kBT = 1. Mean trajectory (orange) and mutual information (blue), theory lines and simulation symbols. MI at t = 0.005: 0.345 ± 0.005; mean peak 0.545 ± 0.01 near t = 4. Right-axis label says v(-1) ≈ 0.5; caption says ≈ -0.5.
- Eqs 20-24 (p. 5): hydrodynamic GLE, initial-value form, hydrodynamic thermal-velocity function.
- Eqs 25-28 (pp. 5-6): position-conditioned mean (Eq. 25), half-normal mean of v(-t*) (Eq. 26), conditional mean (Eq. 27), Φ^h (Eq. 28).
- Fig. 3 (p. 6): mean displacement given v(0) ≈ 0 and sign of v(-6 µs). Theory: 2.5 ± 0.2 pm at 0.75 µs, peak 380 ± 10 pm near 150 µs. Data (positive branch, log panel): 0.55, 4.8, 9.8, 15 pm at 0.75, 1.5, 2.25, 3 µs; about 72 pm at 10.5 µs; about 370 pm near 130 µs. Error bars exceed ±100 pm beyond 150 µs.
- Eqs 29-30 (p. 7): predicted trajectory subtracted for the fluctuation analysis.
- Fig. 4 (p. 7): top, Var(x) for conditioning on 1 and on 3 velocities (indistinguishable); bottom, their difference with theory. Data/line: 6.3e-23/1.1e-22 m² at 1.5 µs, 1.6e-21/2.6e-21 at 5.25 µs (reading uncertainty ±10 %), peak about 3e-19. Error bars reach the axis floor beyond about 2e-4 s. No difference point at 0.75 µs.
- Fig. 5 (p. 8): difference between 2 and 4 velocities. Data/line: 1.0e-23/1.7e-23 at 1.5 µs, 2.9e-22/5.5e-22 at 5.25 µs; peak about 1.3e-19; error bars reach the floor beyond about 1.3e-4 s. No point at 0.75 µs.
- Eqs A1-A9 (pp. 10-11): derivation of the conditional moments.
- Eqs B1-B15, Fig. 6 (pp. 12-13): exponential-mode formulas and simulation; simulated force and velocity autocorrelations against theory.
- Eqs C1-C6, D1, Fig. 7 (pp. 14-15): hydrodynamic Green's functions; numerical integration step test (10^-9.5 s within 2.2 % of 10^-10 s).

## Methods

- Sample: one barium-titanate microsphere in acetone, counter-propagating optical trap (p. 5). Radius 3.4 ± 0.1 µm, trap strength 78 ± 4 µN/m (p. 5). Data, calibration and analysis "described in [41]".
- Sample list: the abstract says "a Brownian particle in an incompressible Newtonian fluid"; Section III says one microsphere; Figs 3-5 show data for it; the conclusion adds no sample.
- Time series: 6 records; first and last 5000 points of each discarded (p. 6). Time step 0.75 µs, implied by "next data point x(0.75µs)".
- Velocity: "finite differencing scheme" (p. 6); standard deviation 98 % of Maxwell-Boltzmann, v(ti) scaled accordingly (p. 7).
- Selection for Fig. 3: "v(0) < 0.1∆v", sign of v(-6 µs); subtraction of the trajectory predicted from the average starting position; 6 per-record averages, "variance" between them sets error bars.
- Fluctuation analysis: every point with enough future points; theoretical mean subtracted; blocking-method error bars [68].
- Theory curves: scipy.integrate.simpson with step 10^-9.5 s.
- Not stated: particle density, viscosity, fluid density, temperature, record length, finite-difference stencil, meaning of Δv, number of selected events, detector noise, how calibration uncertainties enter the curves.

## Supplementary material

None supplied and none referred to; Appendices A-D are part of the PDF.

## Data and code availability

"The data used in this study are available at Ref. [70]" (Dryad, doi:10.5061/dryad.pvmcvdnz4). No code statement.

## Headline claims

| Claim | Location | Tier |
|---|---|---|
| Conditioning on two velocities gives a nonzero mean bath-plus-history force | Sec. II | 2 |
| Conditional covariance of the effective force | Sec. II, Eq. 17 | 2 |
| Mutual information between history and future statistics is derived | Abstract | 2 |
| Non-equilibrium relaxation of particle and bath is observed | Abstract | 2 |
| Formalism applied to experimental data | Abstract | 1 |
| Conditional mean trajectories are seen and follow Eq. 27 | Sec. III | 2 |
| Double conditioning accesses nontrivial fluid states | Sec. III | 2 |
| More past velocities model the fluid better | Sec. III, IV | 2 |
| Knowledge of the past gives more accurate predictions | Sec. IV | 1 |

## Open questions

- Q-1: Does the theory, computed independently, reproduce the black curves of Figs 3-5? (pp. 6-8)
- Q-2: Could finite-difference velocities alone, with a memoryless bath, produce Fig. 3? (p. 6)
- Q-3: Are the MI values of Fig. 2 in the units of Eqs 18-19? (p. 4)
- Q-4: Are Eqs 25, 29 and C2 consistent in sign with each other and with [41]? (pp. 5, 7, 14)
- Q-5: Does Eq. 30 have the dimensions of a length? (p. 7)
- Q-6: Is Eq. B12 the conditional variance? (p. 13)
- Q-7: Why are there no difference points at 0.75 µs in Figs 4 and 5? (pp. 7-8)
- Q-8: Do the short-time points that miss the theory by about a factor of 2 lie within their error bars? (pp. 7-8)
- Q-9: What is Δv, and is the condition one-sided as written? (p. 6)
- Q-10: Figs 4-5 show position variance; where is the velocity prediction the text mentions? (p. 7)
- Q-11: Is the v(-1) sign in the Fig. 2 axis label or in the caption correct? (p. 4)
- Q-12: Does neglecting the correlation of x(0) with past velocities change the fluctuation theory? (p. 7)
- Q-13: Does [42] show what it is cited for, and does this work "validate" it? (pp. 1-2, 8)

No text addressed to a reviewer or AI system was found.
