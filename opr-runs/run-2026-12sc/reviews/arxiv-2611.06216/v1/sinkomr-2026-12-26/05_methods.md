# Phase 5: Methods

## Topic 1: Process tomography and what ε measures

**What the paper does.** QPT of the n-round cycle, readout-corrected, with the same reset applied before the correction calibration (p.4, SM pp.12–13).

**What standard practice requires.** Calibration of readout that does not depend on the operation being tested [C-004].

**Assessment.** Gap. Derivation. The ideal reset has Kraus operators |0⟩⟨0| and |0⟩⟨1|. In the normalised Pauli basis their vectors are v1 = (1,0,0,1)/2 and v2 = (0,1,i,0)/2, so χ_ideal = v1v1† + v2v2†, with |v1|² = |v2|² = 1/2 and Tr χ_ideal² = 1/2. The Choi matrix of the ideal reset is |0⟩⟨0|(out) ⊗ I(in), so Tr(χ χ_ideal) = [p(0|0) + p(0|1)]/4, where p(0|j) is the output ground-state probability for input j. Hence F = [p(0|0) + p(0|1)]/2 and ε = [p(1|0) + p(1|1)]/2. For readout with errors e0, e1 and a calibration state carrying population p_ref, correction returns (p_out − p_ref)/(1 − 2 p_ref) (claim C-06). Falsifiable: an independently calibrated measurement giving an absolute residual equal to ε would show p_ref is negligible against 0.003. The metric also does not see population left in |2⟩ except through how readout classifies it.

**Claims affected.** C-05, C-06, C-08, C-10, D-05.

**What would close it.** Calibrate with states prepared independently of the reset (long wait plus measured thermal population, or heralding); report p_ref, the assignment matrix and the uncertainty of ε; measure |2⟩.

## Topic 2: Effective temperature from single-shot counts

**What the paper does.** Tq from raw P(1|0) by Eq. (3); 1024 shots per point; bootstrap; median of nine repeats (Fig. 3(d)).

**What standard practice requires.** Enough counts for the population measured, readout error separated, interleaved reference [C-008, C-011].

**Assessment.** Gap. At P ≈ 0.3 % a 1024-shot point holds about 3 counts, a relative statistical error of about 60 % (1/√3). Bootstrapping resamples these counts and adds no information. The logarithm in Eq. (3) compresses the error in T but points still span tens of mK. The nine-point median with mixed settings has no stated uncertainty.

**Claims affected.** C-01, C-03, C-11, D-02.

**What would close it.** About 10⁵–10⁶ interleaved shots per setting, or a Rabi-population measurement.

## Topic 3: Robustness scan

**What the paper does.** n and T scans, one offset each in A and t (Fig. 4).

**What standard practice requires.** A two-sided scan of each parameter that shows where performance fails.

**Assessment.** Gap for the generality of the claim; the n and T data are informative. The duplicated point at n = 6 in the Δt = −2 ns curve should be corrected.

**Claims affected.** C-10.

**What would close it.** ε over a grid of (A, t).

## Topic 4: T1 comparison

**What the paper does.** Six qubits with dissipators, two without (Table S3, Fig. S2); Purcell simulation (Fig. S1).

**What standard practice requires.** A comparison able to detect the effect size that matters, or T1 versus frequency against a model [C-002].

**Assessment.** Gap in power (interval about ±22 µs on a 48 µs reference). The finite-element Purcell estimate is sound and matches this review's order-of-magnitude estimate.

**Claims affected.** B-01, B-02.

**What would close it.** More reference qubits or a frequency-resolved T1 comparison.

## Topic 5: Spectroscopy, swap calibration and circuit model

**What the paper does.** Spectrum, chevrons, damped swaps, static decay, circuit quantisation (Fig. 2, SM).

**What standard practice requires.** Independent routes to the same coupling and decay values, and a reproducible model.

**Assessment.** Mostly sound: splitting and oscillation period agree, the static decay rate matches simulation, and frequencies are reproduced by an independent linear solve. Gaps: Cr missing; an unexplained turn-on delay of about 27 ns.

**Claims affected.** A-03, A-06, C-04.

**What would close it.** Give Cr and the flux step response.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for headline results in a repository.

**Assessment.** Gap.

**Claims affected.** C-01, C-05.

**What would close it.** Deposit shot records and calibration matrices.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | C-05, C-09 |
| P-3 | Calibration uncertainty propagated | departs | Topics 1, 2 |
| P-4 | No-reset or off-resonant control | departs | C-01, D-01 |
| P-5 | Alternative readings tested | departs | C-05, D-01 |
| P-6 | Processing steps described | not enough detail to tell | C-03 |
| P-7 | Evidence proportionate | departs | C-10, D-05 |
| P-8 | Abstract matches results | departs | C-01, C-10 |
| P-9 | Values agree across paper | departs | C-01, C-11, B-02 |
| P-10 | Numbers recompute | departs | C-01, C-04, A-06 |
| P-11 | Sample size and selection disclosed | departs | B-01, C-05 |
| P-12 | Scatter matches shot noise | not enough detail to tell | C-03, Topic 2 |
| P-13 | Reset error separated from SPAM | departs | C-05, C-06 |
| P-14 | Compared with published resets | departs | D-05 |
| P-15 | Leakage measured | departs | D-05, Topic 1 |
| P-16 | Purcell and T1 checked against model | complies | B-03 |

## Effect on verdicts

No verdict changed.
