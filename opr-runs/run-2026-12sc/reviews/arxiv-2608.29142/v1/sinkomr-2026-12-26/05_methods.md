# Phase 5: Methods deep-dive

## Topic 1: ZF-µSR fitting

**What the paper does.** Fits Eq. 1 (Kubo–Toyabe × exponential) and reads onsets from ∆(T) and λ(T) (p. 2, Fig. 1).

**What standard practice requires.** Error bars on λ and ∆, a check of their correlation, and a stated onset criterion. Shan et al. fixed ∆ to test this on the Cs data [C-005].

**Assessment.** Sound: the model is the usual one and high-statistics K data are new. Gap: no λ error bars visible; no correlation test; no onset criterion; the λ steps near 150 K (both compounds) are not discussed although they are comparable to the low-temperature changes; extra widths are combined linearly, not in quadrature.

**Claims affected.** A-01, A-02, A-04, A-05, B-11.

**What would close it.** Fit table with uncertainties and correlations; fits with ∆ fixed.

## Topic 2: ALC resonance fitting and processing

**What the paper does.** Integrates asymmetry over 3–31 µs, fits Eq. 2 to each spectrum, normalizes by G0 (p. 3, SM S1); repeats K and Rb with relaxation rates (SM S2). Data from a second run (120, 140 K) are left out of the main TI analysis because of an offset (ref. [4]).

**What standard practice requires.** Fit parameters with uncertainties, background parameters, and stability of the areas under other background and width choices. The authors' earlier work used a field-differential method to suppress beam instability [C-001]; here integral data are used on purpose, to compare absolute depths (ref. [63]).

**Assessment.** Sound: the large effects (dip depth, Cs field shift) are visible in the unfitted spectra, and the K areas are confirmed by a second analysis. The run offset and its handling are disclosed. Gap: τ, n, G0 and χ² are not given; scatter in K B2 and Cs 30 K points exceeds the error bars; widths described as constant are not.

**Claims affected.** B-04, B-07, B-08.

**What would close it.** Parameter table, residuals, fits with fixed widths and alternative backgrounds.

## Topic 3: Muon site and spin-Hamiltonian simulation

**What the paper does.** DFT+µ sites, GIPAW gradients, Celio-method spectra (pp. 4–5, SM S3–S5).

**What standard practice requires.** Stated clusters, a goodness-of-fit measure, convergence with cluster size.

**Assessment.** Sound: parameter-free comparison, sites and energies tabulated, a second cluster tested (Fig. S4). This reproduces the dip positions and is a real strength. Gap: depth agreement is uneven (K, Rb), the scaled one-V model overshoots, and anharmonic or zero-point motion is not computed for Cs and K.

**Claims affected.** C-02, C-04, C-07.

**What would close it.** Residual plots; muon zero-point calculation for Cs and K.

## Topic 4: Exclusion of alternatives

**What the paper does.** Random static fields (Fig. 5), ZF bound on muon motion, LF recovery, a two-site mixture (SM S7).

**What standard practice requires.** A measurement or calculation for each alternative: static field, fluctuating field, muon motion or site change, muon-induced gradient change.

**Assessment.** Static fields: handled well (C-06, D-02). Displacement of site 1: supported by an estimate (C-05). Fluctuating fields: no quantitative bound (D-01). Muon diffusion, site redistribution and muon-local gradient changes: open. SM S6 B itself names "dynamical effect involving the muon" as a possibility.

**Claims affected.** D-01, D-05, D-06, D-08.

**What would close it.** Wide-range LF decoupling scans; temperature-dependent site and hopping analysis.

## Topic 5: Consistency with other techniques

**What the paper does.** Uses NMR to bound V fields and Fig. 6 to collect anomaly temperatures.

**What standard practice requires.** Compare the size of the inferred quadrupole change with NMR/NQR on the same compound [C-003, C-004].

**Assessment.** Gap: the Cs shift implies a 13–17 % change of the muon-sensed V quadrupole splitting below 50 K; bulk NMR shows about 1 % in the c-axis component [C-003] and a few percent splitting at 65 K [C-004]. The comparison is one projection of the tensor, so a change of asymmetry could reconcile them; that is not examined. NMR does report other changes near 40–45 K [C-002, C-010].

**Claims affected.** D-05, D-08, D-09.

**What would close it.** Angle-resolved NMR of the full V gradient tensor below 60 K.

## Topic 6: Samples, replication and availability

**What the paper does.** One powder sample per compound; literature TCDW values (p. 1). ISIS experiment links are given (p. 7).

**What standard practice requires.** Characterization of the measured powders; data and analysis identifiers.

**Assessment.** Sound: raw-data DOIs/links for the beamtimes. Gap: no TCDW, Tc or phase purity for the powders; no analysis code or fit files; no repeat run for the new ALC data. The links were not opened in this review.

**Claims affected.** none directly.

**What would close it.** Susceptibility curves of the powders; deposit of fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties carried into onsets | departs | Topics 1, 2 |
| P-3 | Sample TCDW and Tc | departs | Topic 6 |
| P-4 | Controls and alternatives tested | departs | Topic 4; D-05, D-06 |
| P-5 | Processing described and robust | not enough detail to tell | Topic 2 |
| P-6 | Evidence against claim size | departs | D-08, D-09 |
| P-7 | Abstract and conclusion match body | departs | D-08, D-10 |
| P-8 | Numbers consistent and recomputable | departs | A-04, B-08, D-03 |
| P-9 | Figures show what text says | departs | A-02, A-07, B-04 |
| P-10 | Scatter against error bars | departs | B-05, B-07 |
| P-11 | Onset criterion stated | departs | B-03, B-05 |
| P-12 | Shift consistent with NMR | departs | D-05; Topic 5 |
| P-13 | Stability of area, width, background | not enough detail to tell | B-04; Topic 2 |
| P-14 | Field addition and LF decoupling | departs | A-05, D-01 |
| P-15 | Robustness of λ, ∆ changes | not enough detail to tell | A-01, B-11 |
| P-16 | Simulation metric and second site | departs | C-02, D-11 |

## Effect on verdicts

No verdict changed.
