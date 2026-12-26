# Review of "Pulse Shape Model for a Light Enhanced Phonon Detector"

| | |
|---|---|
| Paper | arXiv:2610.28161v1 |
| Notices on the paper | none found on the arXiv page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper extends the two-node pulse-shape model for cryogenic calorimeters to a NaI absorber, carrier and TES, with a second fast source from scintillation light absorbed in the carrier. It says this explains two anomalies of early COSINUS detectors, that Bayesian fits validate it and yield physical parameters, and that the fitted light-to-phonon ratio can discriminate particles. The mathematics is correct and the reading that carrier light absorption adds a fast component is plausible. The quantitative conclusions are not yet established. The main reason, found by recomputing from the paper's own Table 4, is that the waveform does not determine several fitted quantities: there is an exact parameter degeneracy that leaves the collection efficiencies open, and the quoted 3 s phonon lifetime is several times longer than the records. Separately, the neutron and electron events used to show discrimination do not overlap in energy.

**In plain language.** A detector part may be catching the flash of light from a particle and turning it into extra heat signal. The idea is reasonable. But many of the numbers extracted from the signal shape could take other values and fit just as well. The test of telling particle types apart compares particles of different energies, so it is not yet a fair test.

## 2. What the paper establishes

- The general two-node model did not describe the NaI composite pulse in earlier work, which the cited paper shows (A-03).
- The three-node model and its closed-form solution are sound, and Table 4 reproduces Fig. 5 (B-01, B-02). The appendix solution of the older model checks numerically (B-04).
- Within the model, a second thermal exponential appears without any light absorption (B-06), light can dominate the peak even if little energy goes into it (B-08), and a light-dominated phonon channel would give a particle-independent light yield (B-07).
- The fitted peak ratio is larger for the CdWO4 module, in the direction the carrier optics predict (C-09), and follows S (D-02); S alone does not separate the event classes (D-03).
- Only source amplitudes differ clearly between the two example fits (C-11), and fits were done with BAT.jl (E-05).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a weaker form.

### 3.2 Major

#### I-1: Most fitted physical parameters are not determined by the data (C-01, C-03, C-04, C-05, C-06, C-08, E-07)

Only the sum of the light and absorber pulses is measured. By this review's calculation from Eq. 4.11 and Table 4, with onset and source times fixed, one waveform fixes 7 combinations of 10 unknown rates and source terms. Identical pulses follow for the collection efficiency ε anywhere from 0 to 1, even with all thermal rates at their quoted values. ξ varies by a factor of five and the NaIce6 scintillation fraction S by a factor of four over equivalent solutions. The lifetime τn′ ≈ 2960 ms is 5–9 record lengths; model pulses are reproduced below the noise from about 100 ms to 10^5 ms, and NaIce2 S then depends on the choice (0.17 at 2960 ms, 0.006 at 10^5 ms). The same detector type was earlier fitted with a 3.12 ms non-thermal lifetime [C-001]. The paper says the parameters are strongly degenerate and samples them in a Bayesian fit, but reports no priors, and its narrow errors cannot come from the waveform. The efficiencies, time constants, "five orders of magnitude" and absolute S values are therefore not established. The ratio of S between modules assumes equal τn′, and 17 % exceeds the light fractions measured earlier in other geometries (3.7 % and 13.1 %) [C-001, C-002]. No residuals or model comparison support "validate".

What survives: the light-to-phonon peak ratio, which is nearly the same for all equivalent solutions, and a large separation between the fast and slow source times. Resolution: priors and posteriors, long records, independent heat-capacity or conductance measurements, and recovery of injected parameters.

#### I-2: Particle discrimination is not yet demonstrated (D-01, D-04, E-08)

All ten neutron events have Efit of about 170–240 mV; all ten e−/γ events have about 310–2100 mV. The separation in A/B is therefore also a separation in energy and signal-to-noise.

![Fitted light-to-phonon ratio against energy proxy for NaIce6](figures/fig6a_energy_ranges.png)

*The two colours occupy different ranges on the horizontal (energy) axis. From Fig. 6a of the COSINUS Collaboration, arXiv:2610.28161v1; cropped.*

The NaIce2 evidence is one untagged outlier, read as the only non-neutron among ten, with no stated reason why the other nine would be neutrons. What survives: a promising non-overlap in 20 events. Resolution: e−/γ events in the neutron energy window, with leakage and acceptance.

#### I-3: The explanation of the two observations is not tested (A-04, B-05, C-02, E-01, E-06)

The model is never fitted to the average pulse that showed the deviation; its NaIce2 time scales (0.62, 3.5, 14.8 ms and a τn′ of 2960 ms that the data do not fix, I-1) differ from the earlier fit of that kind of pulse (0.71, 10.5, 75 and 3.12 ms) [C-001]. The paper itself says the extra thermal component appears with a fully transparent carrier, so that observation is not explained by light absorption. No neutron-run light-yield data are shown, and in NaIce6 the absorber part is comparable to the light part (A/B 0.85–2.15 for neutrons). Assuming peak-amplitude reconstruction, Eq. 4.18 then predicts a neutron band at roughly 0.8 of the e−/γ band, reduced but not removed. The superposition idea was already stated in the cited remoTES paper [C-003]. Resolution: refit the earlier average pulse, show the light-yield data and compute the predicted bands.

#### I-4: The light contribution and its time scale are not isolated (C-07, E-03)

No control removes carrier absorption, and the NTD traces are not shown. The fitted τℓ of 23–40 µs is the scale that undoped NaI scintillation slows to at low temperature [C-004], measured down to 4 K; the model has no emission time, so τℓ cannot be read as a phonon time without it. The reference cited for frequency-dependent phonon decay reviews superconductivity theory [C-006]. Resolution: include the emission time, and calibrate the carrier with direct X-rays.

#### I-5: The priority claim does not hold as written (E-04)

Particle identification from the heat channel alone of scintillating bolometers was reported in 2010–2011 for α against β/γ [C-005]. A narrower priority for nuclear recoils via carrier light might hold; this review did not check it.

## 4. Minor and cosmetic points

- Interface material differs from the cited description of the NaIce2 measurement (A-01).
- NaIce6 face is 30×30 mm² in the text and 20×20 mm² in Table 1 (A-02).
- Al2O3 is not opaque at 300 nm in the paper's Fig. 3 (A-05).
- The stated limit to the original model also needs G_ac = 0 (B-03); Eq. 4.10 drops "t" in one matrix.
- "About a factor of 40" is 28 or 49 by event class (C-10).
- The fall of A/B with energy is a loose trend among correlated fit outputs (D-05).
- remoTES: the cited paper credits the concept to earlier work (E-02).

## 6. References

[16] supports the pulse-shape observation but states a silicon-oil interface [C-001]. [19] names carrier reabsorption as a drawback that remoTES avoids [C-003]. [22] supports the light-yield method [C-008]; a correction is registered on it and was not read. [32] does not support the statement it is cited for [C-006]. [33] concerns NaI(Tl) at room temperature and supports the point only in part [C-007]. [18] was not opened.

## 7. Methods

Sound: the analytic solution, parameterization by rates, shared priors between classes, and an independent NTD tag. Gaps: identifiability and priors; records shorter than the fitted lifetime; no residuals; unmatched energies; no control for light absorption; no calibration or data statement. The quoted values also imply an absorber heat capacity close to the carrier's (Ca/Cc 0.64–1.4; 0.6–4 over equivalent solutions), which looks low for sapphire; this rests on unverified recalled constants and is only a flag for an expert.

## 8. What would settle the open questions

1. Priors against posteriors, and simulation-recovery tests (smallest set for I-1, with item 2).
2. Long records or heater and carrier-X-ray calibrations to fix τn′, G/C and the light time.
3. A matched-energy NTD-tagged sample with leakage and acceptance (I-2).
4. A fit of the earlier average pulse and the neutron-run light-yield plot with predicted bands (I-3).
5. A control without carrier absorption, or NTD and TES traces of the same events (I-4).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: model explains the extra thermal component | established in part |
| C-02: phonon signal dominated by carrier light absorption | established in part |
| D-01: fitted ratio depends on particle type | established in part |
| E-01: model explains the observations | established in part |
| E-03: prototypes are light-enhanced phonon detectors | established in part |
| E-06: both observations explained by light absorption | established in part |
| E-07: fits validate the model and give physical parameters | established in part |
| E-08: TES pulse shape alone discriminates particles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | NaIce2 construction | 1 | Contradicted | Minor | Medium |
| A-02 | NaIce6 absorber size | 1 | Contradicted | Cosmetic | High |
| A-03 | Pröbst model misfit | 2 | Supported | none | High |
| A-04 | No nuclear-recoil band seen | 2 | Cannot Evaluate | Major | High |
| A-05 | Carriers opaque to NaI light | 1 | Contradicted | Minor | High |
| B-01 | Three-body thermal network | 1 | Supported | none | High |
| B-02 | Analytical solution | 1 | Supported | none | High |
| B-03 | Reduction to the original model | 1 | Partially Supported | Minor | High |
| B-04 | Appendix A solution of the original model | 1 | Supported | none | Medium |
| B-05 | Model explains the extra thermal component | 2 | Partially Supported | Major | High |
| B-06 | Second component without light absorption | 1 | Supported | none | High |
| B-07 | Light-dominated limit of the light yield | 1 | Supported | none | High |
| B-08 | Light can dominate at small S | 1 | Supported | none | High |
| C-01 | Parameters recoverable from the fit | 2 | Unsupported | Major | High |
| C-02 | Signal dominated by scintillation light | 2 | Partially Supported | Major | High |
| C-03 | Non-thermal lifetime of about 3 s | 2 | Unsupported | Major | High |
| C-04 | Ordering of time constants and inefficient film | 2 | Unsupported | Major | High |
| C-05 | Five orders of magnitude between time constants | 2 | Unsupported | Major | High |
| C-06 | Interface efficiency comparable | 2 | Unsupported | Major | High |
| C-07 | Frequency-dependent phonon dynamics | 2 | Unsupported | Major | High |
| C-08 | Absorbed scintillation fraction | 2 | Partially Supported | Major | Medium |
| C-09 | Consistency with carrier optics | 1 | Supported | none | Medium |
| C-10 | Factor of 40 between peak ratios | 1 | Partially Supported | Cosmetic | High |
| C-11 | Only source amplitudes differ between classes | 1 | Supported | none | Medium |
| D-01 | Peak ratio depends on particle type | 2 | Partially Supported | Major | High |
| D-02 | Peak ratio scales with S | 1 | Supported | none | High |
| D-03 | S does not separate the classes | 1 | Supported | none | High |
| D-04 | NaIce2 outlier as discrimination | 2 | Unsupported | Major | High |
| D-05 | Ratio falls with energy in NaIce2 | 2 | Partially Supported | Minor | Medium |
| E-01 | New model explains the observations | 2 | Partially Supported | Major | High |
| E-02 | Foundation for remoTES | 1 | Partially Supported | Minor | Medium |
| E-03 | Light-enhanced phonon detector demonstrated | 2 | Partially Supported | Major | Medium |
| E-04 | First single-channel discrimination | 3 | Contradicted | Major | High |
| E-05 | BAT.jl fitting method used | 1 | Supported | none | Medium |
| E-06 | Both observations explained by light absorption | 2 | Partially Supported | Major | High |
| E-07 | Fits validate the model | 2 | Partially Supported | Major | High |
| E-08 | Pulse shape alone can discriminate | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | COSINUS, JINST 12 P11007 (2017), arXiv:1705.11028 | full_text | confirmed |
| C-002 | COSINUS, arXiv:1711.01482 | full_text | confirmed |
| C-003 | COSINUS remoTES, arXiv:2111.00349 | full_text | confirmed |
| C-004 | Clark et al., arXiv:2112.11688 | full_text | confirmed |
| C-005 | Arnaboldi et al., arXiv:1011.5415 | full_text | corrected |
| C-006 | Marsiglio, arXiv:1911.05065 | full_text | confirmed |
| C-007 | Carlin et al., arXiv:2409.13226 | full_text | confirmed |
| C-008 | COSINUS remoTES with NaI, arXiv:2307.11066 | full_text | confirmed |

## Appendix C: Limits of this review

- [18] (Pröbst 1995), [31] (thesis), [25]–[27] and the other background references were not read.
- All sources were read as arXiv copies, searched for the relevant passages rather than read cover to cover.
- Scintillation timing is from a 4 K measurement, not mK.
- The degeneracy and τn′ tests use the rounded values of Table 4 and noise-free model pulses; the waveforms, priors and code were not available. Noise levels are read from Fig. 5.
- Debye temperatures and sapphire reflectance are recalled, not verified.
- No data or supplementary material was supplied.
