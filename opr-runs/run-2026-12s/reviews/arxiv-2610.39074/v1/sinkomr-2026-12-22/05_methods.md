# Phase 5: Methods deep-dive

## Topic 1: Stacking-order identification by SdH frequencies

**What the paper does.** Counts SdH frequencies in a Landau fan, then uses cyclotron mass as a second test (Sec. S3).

**What standard practice requires.** A record long enough in 1/B for the light frequency and fine enough for the highest one, compared with band-structure values [C-001] [C-005].

**Assessment.** Sound in design; gap in the trilayer conclusion. The fan behind it (1.6 to 5 T) held about one period of the light frequency. The paper says so and counted it unresolved. No fan or spectrum of the tetralayer device is shown, so the device 2 conclusions cannot be inspected from the paper.

**Claims affected.** B-01, B-03, B-06, B-07.

**What would close it.** Show the tetralayer fans and spectra, and the fitted frequencies with uncertainties.

## Topic 2: Trial design and pre-specification

**What the paper does.** Frozen system, hashed sealed conclusions, public sessions (Sec. III, Methods).

**What standard practice requires.** Pre-specified endpoints all reported; controls of each class.

**Assessment.** Sound sealing procedure. Gaps: (i) no rhombohedral device was judged by the expert, so a Bernal prior is not excluded; (ii) Methods name a fused Raman verdict and an expert adjudication as secondary endpoints; the paper reports no result of the first and says the second was replaced by the sealed conclusion; (iii) verdicts per contact pair, the protocol's endpoint, are not listed; (iv) the date conflict of A-02. The four corpus × model sessions ran after the trial and outside its protocol.

**Claims affected.** A-02, B-01, F-01.

**What would close it.** Report both secondary endpoints and the per-contact verdicts; add devices of each stacking class.

## Topic 3: Cyclotron mass and electron temperature

**What the paper does.** Lifshitz-Kosevich fit at 2.86 T over 1.25 to 15.1 K with the sample thermometer as temperature; the rig card puts the electron temperature near 8 K at base.

**What standard practice requires.** Thermometry that reflects the carriers, or a model of the saturation; this is reviewer judgement.

**Assessment.** Gap in the stated uncertainty. Reviewer's estimate. Amplitude A = X / sinh X with X = 2 pi^2 k_B T m / (hbar e B) = 14.69 (K^-1 T) × T × (m/m_e) / B. Assumed: seven evenly spaced temperatures from 1.25 to 15.1 K (the spacing is not given), B = 2.86 T. Synthetic amplitudes were generated at an electron temperature Te and fitted against thermometer T.

| Floor model | true m | fit, all points | fit, two lowest dropped |
|---|---|---|---|
| Te = sqrt(T^2 + 64 K^2) | 0.060 | 0.053 | 0.054 |
| Te = sqrt(T^2 + 64 K^2) | 0.110 | 0.084 | 0.090 |
| Te = max(T, 8 K) | 0.060 | 0.039 | 0.048 |
| Te = max(T, 8 K) | 0.110 | 0.049 | 0.067 |

The paper reports 0.049 (all) and 0.051 (without the two points below 4 K). That small change argues against a hard 8 K floor, and under a smooth floor 0.11 still does not fit as 0.049. The ABC exclusion therefore survives; the value and its ±0.002 carry an unstated systematic.

**Claims affected.** B-04, B-05.

**What would close it.** Plot amplitude against temperature; calibrate the electron temperature.

## Topic 4: LLM and expert grading

**What the paper does.** Claims extracted by an LLM, pooled and shuffled, graded by one expert, a subset by a second; whole sessions graded by the first (Methods).

**What standard practice requires.** Graders independent of the system and blind to condition, with agreement reported (reviewer judgement).

**Assessment.** Sound: locking before grading, sealed predictions, reported κ, and publication of the failed first prediction. Gap: the first grader co-wrote the recipes and supervised the work (author contributions); the whole-session read was not blind to the device and probably not to the corpus; the ablated sessions used a different confidence vocabulary; κ is 0.38 and negative for one session.

**Claims affected.** C-07, C-08, C-09.

**What would close it.** Outside graders, with confidence words normalized.

## Topic 5: Ablation design

**What the paper does.** Two models by two corpora on one device; one or two sessions per cell.

**What standard practice requires.** Replication per cell and one factor changed at a time.

**Assessment.** Gap: many components removed together, the brief and the output scale also changed, and session-to-session spread is comparable with the corpus effect on verdict grade (0.43 full repeat, 0.40 ablated).

**Claims affected.** C-09, C-10, C-11.

**What would close it.** Replicates, more devices, component-wise ablations.

## Topic 6: Replay benchmark and grader

**What the paper does.** 300 replays from one archived state; a deterministic grader; four metrics pre-registered; permutation tests; cutoff sensitivities (Methods, Table S6).

**What standard practice requires.** A surrogate score validated against outcomes; all attempts counted.

**Assessment.** Sound: frozen grader, pre-registered sensitivity analyses, per-model table, and the grid-design caveat stated. Gap: replays without a fan dropped unevenly (59 of 178 against 2 of 122); metrics selected on development data; no measured validation; one device and one pair of stacking orders.

**Claims affected.** D-01, D-02, D-05, D-06.

**What would close it.** Per-model results with all replays; measure a sample of designs.

## Topic 7: Domain transfer

**What the paper does.** Six sessions on one known superconductor while the recipe was amended (Sec. VI, Table S5).

**What standard practice requires.** A frozen protocol before the test, and a criterion for success fixed in advance.

**Assessment.** The superconductivity data are sound for session 6 and the failures are reported openly in the body. Gap: development and test are the same device, and one amendment supplied the location. No interference pattern of the critical current was seen (Sec. S7).

**Claims affected.** E-01, E-02, E-05.

**What would close it.** Run the frozen recipe on a new device.

## Topic 8: Availability

**What the paper does.** States that archives, code, gradings and sealed documents are deposited.

**What standard practice requires.** Data and code with identifiers.

**Assessment.** Sound as stated; contents not examined in this review.

**Claims affected.** F-03, E-04.

**What would close it.** Not applicable.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | complies | Topic 8; F-03 |
| P-2 | Code availability | complies | Topic 8; E-04 |
| P-3 | Uncertainties stated | departs | B-05; E-02 |
| P-4 | Calibration uncertainty carried | departs | Topic 3 |
| P-5 | Calibrations described | not enough detail to tell | Topic 3; D-06 |
| P-6 | Controls of each class | departs | Topic 2 |
| P-7 | Blinding and pre-specification | departs | Topics 2, 4, 7 |
| P-8 | Alternatives tested | departs | Topics 5, 6 |
| P-9 | Processing described | not enough detail to tell | Topic 1 |
| P-10 | Robustness to settings | departs | D-01, D-04 |
| P-11 | Evidence against claim size | departs | F-01 |
| P-12 | Independent lines | complies | Topic 1; F-02 |
| P-13 | Conclusions match results | departs | C-06, D-05 |
| P-14 | Internal consistency | departs | A-02, E-02, E-06 |
| P-15 | Numbers recomputable | complies | Verification log; C-07 |
| P-16 | Figures match text | complies | B-07, D-07 |
| P-17 | Replication | departs | Topic 5 |
| P-18 | Exclusions disclosed | complies | D-01 (exclusions disclosed; per-model effect not tabulated) |
| P-19 | All endpoints reported | departs | Topic 2 |
| P-20 | SdH frequency discrimination | departs | B-06 |
| P-21 | Neutrality behaviour | departs | C-03 |
| P-22 | Mass fit robustness | departs | Topic 3 |
| P-23 | Superconductivity criteria | complies | E-05 |
| P-24 | LLM evaluation protections | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
