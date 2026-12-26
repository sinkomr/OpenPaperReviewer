# Methods deep-dive

## Topic 1: Gate-driven and antenna-driven Rabi control

**What the paper does.** Chevrons at P1 for both drives (Fig. 2); best gate per site chosen from a Rabi map (S7, missing); antenna given 10 dB more source-to-device power.

**What standard practice requires.** Rabi frequency against amplitude before rescaling between lines [C-001].

**Assessment.** Sound for the occupancy dependence at fixed line and power. Gap: no linearity or line-transmission data for the cross-line comparison, and no uncertainties on Tπ/2.

**Claims affected.** B-05, A-03, B-12.

**What would close it.** Power sweeps on both lines and measured transmission at 17.4 GHz.

## Topic 2: Relaxation and coherence

**What the paper does.** T1, stretched-exponential echo, Ramsey with exponential envelope; 1σ fit-covariance errors; 500, 50 and 80 shots per point.

**What standard practice requires.** Fit forms and exponents reported; repeated runs for T2* (unverified judgement).

**Assessment.** Sound for the large T1 and echo changes. Gap: α not reported; T2* differences near 2σ without repeats.

**Claims affected.** C-04, D-03.

**What would close it.** Repeated interleaved Ramsey runs; α values.

## Topic 3: Randomized benchmarking

**What the paper does.** 24 Cliffords, 1.875 primitives each, 100 shots per sequence, Apᵐ + c; curves affinely rescaled for display.

**What standard practice requires.** Number of random sequences, fidelity uncertainties, raw data (unverified judgement).

**Assessment.** The rescaling is disclosed and leaves p unchanged. Gap: the drawn one-electron fit (p ≈ 0.961) disagrees with the quoted 95.80 %; sequence number and uncertainties absent; raw contrast only about 0.10–0.28.

**Claims affected.** D-01, D-02, D-05.

**What would close it.** Raw return probabilities and fit outputs.

## Topic 4: Gate-set tomography

**What the paper does.** pyGSTi 0.9.14.3, Lmax 64, 100 shots, TP model, Hessian intervals.

**What standard practice requires.** Goodness of fit, gauge choice and, where non-physical estimates appear, a CPTP comparison [C-005]. Average gate fidelity depends on gauge [C-004].

**Assessment.** Gap: no model violation; metric called gauge-invariant but not named; plotted matrices carry a large translation that no physical channel at this fidelity can have; drift is acknowledged.

**Claims affected.** D-04, D-06, D-07, D-08.

**What would close it.** The pyGSTi report.

## Topic 5: Consistency between RB, GST and coherence times

**What the paper does.** Compares RB and GST at five electrons.

**What standard practice requires.** Agreement, or an explanation, at every condition compared.

**Assessment.** Five electrons: agreement within a few tenths of a percent. One electron: GST 96.09 % against RB 97.76 % in the text and about 98.96 % from Fig. 4a. Both estimate primitive-gate error.

**Claims affected.** D-05.

**What would close it.** Interleaved RB and GST at one electron.

## Topic 6: Availability and supplement

**What the paper does.** Data and code on request, with a stated reason; supplement referred to but not included.

**What standard practice requires.** Public data and the supplement with the preprint.

**Assessment.** Gap: leakage, gate independence, drift, line wiring and site parameters cannot be checked.

**Claims affected.** A-03, B-10, B-11, D-09.

**What would close it.** Upload the supplement and the data behind Figs 2–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | analysis described | departs | Topic 4; D-06 |
| P-3 | uncertainties on headlines | departs | Topics 1, 3; D-05 |
| P-4 | calibration carried through | departs | A-03, B-05 |
| P-5 | control without effect | not enough detail to tell | B-11 |
| P-6 | alternatives measured | not enough detail to tell | B-01, B-11 |
| P-7 | selection of best values | complies | D-10, D-13 |
| P-8 | processing described | complies | Topic 3 |
| P-9 | robust, raw data shown | departs | Topic 3 |
| P-10 | evidence proportionate | departs | D-05, E-01 |
| P-11 | conclusions match results | departs | D-14, E-01 |
| P-12 | benchmarks and limits | departs | B-07, D-07 |
| P-13 | consistent values | departs | D-01, D-12, D-14, C-03 |
| P-14 | numbers recompute | departs | D-01, C-03, D-08 |
| P-15 | figures show what text says | departs | D-12; panel letters in C-06 |
| P-16 | separate data in panels | complies | Figs 2–4 show distinct noise |
| P-17 | sample and sequence numbers | departs | Topic 3 |
| P-18 | differences with uncertainties | departs | C-04 |
| P-19 | scatter fits noise | complies | Figs 3, 4a |
| P-20 | Rabi linearity | departs | B-05 |
| P-21 | crosstalk measured | departs | B-12, E-01 |
| P-22 | RB reporting | departs | Topic 3 |
| P-23 | GST model violation | departs | Topic 4 |
| P-24 | gauge and physicality | departs | D-06, D-07 |

## Effect on verdicts

No verdict changed.
