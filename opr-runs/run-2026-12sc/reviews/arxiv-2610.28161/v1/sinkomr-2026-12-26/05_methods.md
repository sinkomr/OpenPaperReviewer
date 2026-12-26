# Phase 5: Methods

## Topic 1: Detectors and the two starting observations

**What the paper does.** Describes NaIce2 and NaIce6 (Sec. 2, Table 1) and reports a pulse-shape deviation and a missing nuclear-recoil band (Sec. 3).

**What standard practice requires.** The assembly and run behind each data set, and the data behind each observation [C-001].

**Assessment.** Gap. The interface differs from the cited account [C-001] (A-01), the NaIce6 face size is given two ways (A-02), and no neutron light-yield data are shown (A-04). Sampling rate, run conditions and the origin of the NaIce2 events are not stated.

**Claims affected.** A-01, A-02, A-04, D-04.

**What would close it.** A table of runs, sources, sampling rates and assemblies, and the neutron-run light-yield plot.

## Topic 2: Waveform model and parameter inference

**What the paper does.** Fits 13 parameters (Table 2) to single waveforms by MCMC with BAT.jl, and derives efficiencies, S, Efit and six time constants (Tables 3–4). Parameterizing by rates and source terms, and sharing priors between event classes, are sensible choices. The closed-form solution is correct and Table 4 reproduces Fig. 5 (B-02).

**What standard practice requires.** Stated priors and likelihood, convergence and residual checks, identifiability, and records that cover the fitted decay times [C-001].

**Assessment.** Gap. The following is this review's calculation from Eq. 4.11 and Table 4 (rounded values), on noise-free model pulses. The paper states that there are "strong parameter degeneracies" (Sec. 5) but does not say which quantities they leave open.

1. *Exact degeneracy.* With t_onset, τℓ and τn′ fixed, only the sum of Parts A and B is observed, and both use the same three thermal exponentials. The pulse therefore fixes the 3 poles of the rate matrix and 4 independent amplitude numbers: 7. The unknowns are 10 (Gec/Ce, Gec/Cc, Gac/Ca, Gac/Cc, Geb/Ce, a1, a2, b1, b2, b3), and the numerical rank is 7. So a three-parameter family of parameter sets gives the same pulse. With all five rates at their quoted values, one direction remains: a1+b1 is fixed, and ε runs from 0 to 1. Over the whole family with non-negative sources (differences below 1e-12 of the peak):

| | NaIce2 | NaIce6 e−/γ | NaIce6 n |
|---|---|---|---|
| ε | 0–1 | 0–1 | 0–1 |
| η | 0.01–1 | 0.02–1 | 0.03–1 |
| ξ | 0.012–0.069 | 0.008–0.042 | 0.004–0.019 |
| S (τn′ fixed) | 0.169–0.173 | 0.008–0.032 | 0.009–0.033 |
| peak A/B | 82–84 | 3.0–3.2 | 1.6–1.8 |

2. *Unconstrained τn′.* Refitting all five rates and five sources, all kept positive, with τn′ replaced: at 10^4 and 10^5 ms the largest residual is 0.03 % of the peak (NaIce2) and at most 0.45 % (NaIce6), below the noise of Fig. 5. Values down to about 100 ms also reproduce the pulses, to 1.6 % of the peak or better. S follows τn′: NaIce2 S = 0.35, 0.17, 0.059, 0.006 at 10^3, 2960, 10^4, 10^5 ms.

So the peak ratio A/B is well determined, and so is NaIce2 S at a given τn′. The quoted standard deviations of ε, η, ξ, a2, b1–b3, τn′, Efit, τa, τc and τfilm cannot come from the waveform alone.

Heat capacities: the quoted values imply Ca/Cc = Gac/Cc ÷ Gac/Ca = 0.64 (NaIce2) and 1.4 (NaIce6 e−/γ); the equivalent solutions span 0.6–4. From Debye-temperature values recalled but not verified, a much larger ratio is expected for sapphire unless the interface layer dominates; this is a flag for an expert and no verdict rests on it.

**Claims affected.** C-01, C-03, C-04, C-05, C-06, C-08, E-07.

**What would close it.** Publish priors and posteriors; fix or measure heat capacities and conductances (heater pulses); fit long traces; recover injected parameters from simulated pulses.

## Topic 3: Discrimination test and statistics

**What the paper does.** Fits ten tagged events per class in NaIce6 and ten untagged NaIce2 events, and states that a larger sample is needed for NaIce2.

**What standard practice requires.** Matched energy and signal-to-noise, a stated selection rule, and leakage and acceptance figures.

**Assessment.** Gap. NaIce6 classes do not overlap in energy (Fig. 6a); NaIce2 has one untagged outlier. The independent NTD tag is a sound idea. The NaIce2 points scatter in S by much more than their error bars, which may be real event-to-event variation or underestimated errors.

**Claims affected.** D-01, D-04, D-05, E-08.

**What would close it.** A matched-energy sample, blind to the tag.

## Topic 4: Controls for the light contribution

**What the paper does.** Compares two carriers and computes a light term.

**What standard practice requires.** A measurement where absorption is absent, or an independent read-out of the same events; a source model with the measured emission time [C-004].

**Assessment.** Gap. NTD traces are not shown, the two modules differ in more than transmittance, and the scintillation time is not in the model.

**Claims affected.** C-02, C-07, E-03, E-06.

**What would close it.** NTD and TES traces for the same events; a reflective-carrier or remoTES comparison; a carrier-only X-ray calibration.

## Topic 5: Calibration, data and code

**What the paper does.** Fits in volts, states that no voltage-to-temperature or energy calibration is applied, assumes linearity, and gives no data or code statement.

**Assessment.** Gap, partly disclosed. Without calibration, S, ξ and Efit have no external check; linearity up to the 0.44 mV spike is assumed.

**Claims affected.** C-08, D-05.

**What would close it.** Calibration against the 241Am line and release of the fitted waveforms and priors.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties include priors | departs | Topic 2 |
| P-3 | Voltage and energy calibration | departs | Topic 5 (absence is stated) |
| P-4 | Control without light absorption | departs | Topic 4 |
| P-5 | Alternatives tested by measurement | departs | C-07, D-04 |
| P-6 | Priors and fit choices stated | departs | Topic 2 |
| P-7 | Evidence proportional to claim | departs | E-04, E-08 |
| P-8 | Conclusions match results | departs | E-06 |
| P-9 | Values against earlier measurements | departs | C-03, C-08 |
| P-10 | Same samples and dimensions | departs | A-01, A-02 |
| P-11 | Derived numbers recomputable | complies | B-02; exception C-10 |
| P-12 | Event selection stated | departs | D-01 |
| P-13 | Scatter against uncertainties | not enough detail to tell | Topic 3 |
| P-14 | Record covers time constants | departs | C-03 |
| P-15 | Residuals and simpler models | departs | E-07 |
| P-16 | Parameter identifiability | departs | Topic 2 |
| P-17 | Classes at matched energy | departs | D-01 |
| P-18 | Scintillation emission time | departs | C-07 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 corrected the calculation in Topic 2; C-04 and C-06 changed as a result (see 07_verification.md).
