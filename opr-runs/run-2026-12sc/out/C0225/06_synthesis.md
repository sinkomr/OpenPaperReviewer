# Review of "Quantitative characterization of superconducting qubits as particle detectors"

| | |
|---|---|
| Paper | arXiv:2609.35850, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper runs two transmons and a germanium thermistor on one substrate with a decaying ²²⁴Ra source, and reports detection efficiencies of about 30–40% per qubit, about 50% combined, an upper limit of 70 keV on an effective threshold, and a heater test. The single-qubit efficiencies are supported. The energy threshold is not: by the paper's own method and spectrum, 91% of source hits lie above 70 keV, while 51% are detected. In the plotted spectrum 62% of hits are above 3 MeV, mostly α particles, which by itself exceeds the combined efficiency, so a low threshold cannot explain the losses. The combined efficiency is hard to reconcile with the described coincidence selection, and the heater test does not match the time structure of particle deposits.

**In plain language.** The experiment checks how often a quantum bit notices a particle hitting its chip, using a separate heat sensor to count the hits. The counting of roughly one in three hits holds up. The claim that the qubits see anything above a fairly small energy does not: they also miss a good share of the most energetic hits.

## 2. What the paper establishes

- A-02: a thermistor on the qubit substrate gives an interaction rate, mostly measured directly above 3 MeV, that agrees with the simulated spectrum. This is a real improvement over rates taken from simulation alone.
- C-01: each of Q1 and Q2 registers about 30–40% of source interactions, more than the 8% for γ sources (up to 19% for background) of the earlier work (B-02).
- E-02, E-04: 15 ms heater pulses produce no triggered excess; the events track the source and fit the phonon picture.
- B-01: simultaneous readout with conditional reset works. Tuning the selection cut and estimating its efficiency on separate event halves is good practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The energy thresholds do not follow from the efficiencies and spectra shown (D-01, D-02, D-04)

The method (Sec. V) sets the efficiency equal to the fraction of simulated hits above threshold. The histograms in Figs. 4 and S2 are vector graphics; integrating them reproduces the total rate (0.39 s⁻¹ against A0 = 0.40 s⁻¹ for Fig. S2) and gives:

| Threshold | Fraction of ²²⁴Ra hits above it | Paper's efficiency |
|---|---|---|
| 70 keV | 0.91 | 0.51 (Q1+Q2) |
| 320 keV | 0.72–0.73 | 0.34–0.39 (Q2) |
| 3 MeV | 0.62 | |

Efficiencies of 0.51 and 0.39 are reached only near 5.6–6.2 MeV, so under the paper's own assumption the upper limit would be about 5.6 MeV, not 70 keV. The text is consistent with this (about 60% of the source's emissions are 5–9 MeV α particles), though the fraction of chip hits comes from the plotted spectra. The quoted threshold errors are also far smaller than the efficiency errors allow. One possible explanation, not confirmable from the paper, is that total rates including the constant background were matched to a source-only spectrum: the day-2.4 totals in Fig. 3 (0.207 and 0.170 s⁻¹) are close to the Fig. 4 cumulative rates at 70 and 320 keV (0.209 and 0.167 s⁻¹). The Th-source cross-check (400 keV) cannot be combined with a 39% Ra efficiency either.

![Fraction of simulated source hits above a threshold energy, with quoted thresholds and measured efficiencies](figures/cumulative_fraction.png)

*What to look at: the dotted vertical lines cross the black curve far above the dashed measured efficiencies. Redrawn from the histogram in Fig. S2 of De Dominicis et al., arXiv:2609.35850v1; cumulative integral and overlay added.*

Resolution: state the run, rate and background treatment used; with the source-only rate, only a limit in the MeV range results.

### 3.2 Major

#### I-2: The combined efficiency conflicts with the described selection (C-03)

A combined event needs a Q2 trigger and a Q1 coincidence (Supp. G), so it is a subset of Q2 triggers. With 92% Q2 selection survival, Q2 triggers from source events are at most about 37–42% of the source rate, below 51%. Either Q2's own cut loses far more real events than stated (the likeliest reply, since summing is meant to recover weak signals), or the live time or procedure differs from the description.

#### I-3: The heater does not exclude a temperature-driven response (E-01, E-03)

Pulses of 15 ms are compared with near-instantaneous particle deposits; the 240 mK rise is calculated, not measured; the burst algorithm uses the preceding 6 ms as baseline; the population null has no data; and no positive control is shown.

#### I-4: Missed events are not shown to be independent of noise and trigger losses (B-04)

Fig. S5 concerns only triggered events. The fitted constant term (0.033–0.077 s⁻¹) is 6–15 times the stated lab interaction rate.

#### I-5: The priority claim overlooks a detector-referenced result it cites (C-04)

Harrington et al. [C-002] compared coincidence data with the measured muon flux and concluded that their qubits likely detected all cosmic-ray impacts. The present data are also source-driven, not environmental.

#### I-6: Energy dependence and the energy-to-response link are not established (D-03, F-01)

The Th efficiency (23%) has no uncertainty or run description, and no NTD event is matched to a qubit event.

## 4. Minor and cosmetic points

- A-01: no method for the 5.3×10⁻³ s⁻¹ lab rate.
- A-03: the NTD threshold here is 96 keV, so "full keV–MeV" overstates it.
- B-03: more events on old data is not shown to be more radiation events.
- C-02: χ²/ndf of 3.1 and 2.6 are not good fits.
- D-05: [63] performs event-by-event energy and position reconstruction.
- D-06: the sub-eV figure of [39] is energy absorbed in the qubit.
- D-07: no data for the energy-independence of signal duration.
- Fig. 5: the day-5.75 heater prediction is some 40 times below the others, unexplained.
- Fig. S5 caption says noise rejection efficiency; the axis is background acceptance.
- Ref. [44] prints the first author as "B. Mustafa"; the record gives Mustafa Bal.
- Ref. [8] has a published correction whose content was not retrieved; no finding rests on it.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[13] supports the earlier efficiency for γ sources (published version read); the 100 keV average deposit was not found in it. [24] supports the muon-tagging citation and weakens the priority claim. [63] and [39] support their sentences only in part.

## 7. Methods

The NTD rate reference and the split-sample cut tuning are sound. Gaps: no time matching with the NTD, unmeasured trigger efficiency and residual noise, threshold inversion with unstated inputs, an unmatched heater control, no live times, counts, data or code.

## 8. What would settle the open questions

1. (Resolves I-1) Efficiency and zero count against NTD energy from time-matched events; or at least the run, rate and calculation behind each threshold.
2. (Resolves I-2) Trigger, coincidence and selection counts with identical live time.
3. A source-free run through the same pipeline.
4. Measured thermal transients for heater and particle pulses, and population data without trace cuts.
5. The Th-run efficiency with uncertainty.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: absolute interaction rate from the calorimeter | established |
| C-01: single-qubit efficiencies of 30–40% | established |
| C-03: about 50% combined | established in part |
| C-04: first direct efficiency measurement | established in part |
| D-01: threshold upper limit 70 keV | contradicted |
| D-03: lower efficiency for softer spectrum | established in part |
| E-03: not explained by temperature alone | established in part |
| F-01: framework linking energy deposition and response | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Residual lab interaction rate | 1 | Unsupported | Minor | Medium |
| A-02 | Absolute interaction rate from the NTD | 2 | Supported | none | Medium |
| A-03 | NTD calibrated over keV–MeV | 1 | Partially Supported | Minor | High |
| B-01 | Multiplexed four-qubit protocol | 1 | Supported | none | Medium |
| B-02 | Previous efficiency below 10% | 1 | Supported | none | Medium |
| B-03 | More than 40% gain on earlier data | 2 | Partially Supported | Minor | Medium |
| B-04 | Missed events not lost to noise | 2 | Unsupported | Major | High |
| C-01 | Single-qubit efficiencies 30–40% | 2 | Supported | none | Medium |
| C-02 | Fit quality | 1 | Contradicted | Minor | High |
| C-03 | Two-qubit efficiency about 50% | 2 | Partially Supported | Major | Medium |
| C-04 | First direct efficiency measurement | 2 | Partially Supported | Major | Medium |
| D-01 | Combined threshold 70 keV | 2 | Contradicted | Critical | High |
| D-02 | Q2 threshold 320 keV | 2 | Contradicted | Major | High |
| D-03 | Lower efficiency for softer spectrum | 2 | Partially Supported | Major | Medium |
| D-04 | Thresholds consistent across sources | 2 | Unsupported | Major | High |
| D-05 | What [63] says | 1 | Partially Supported | Minor | High |
| D-06 | Projected thresholds in [39] | 1 | Partially Supported | Minor | Medium |
| D-07 | Response duration independent of energy | 2 | Unsupported | Minor | Medium |
| E-01 | No population change under heating | 2 | Unsupported | Major | High |
| E-02 | No triggered excess from heater | 2 | Supported | none | Medium |
| E-03 | Not temperature alone | 2 | Partially Supported | Major | Medium |
| E-04 | Consistent with non-equilibrium phonons | 2 | Supported | none | Medium |
| F-01 | Framework linking deposition to response | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | De Dominicis et al., EPJ Quantum Technology 13, 47 (2026) | full_text | confirmed |
| C-002 | Harrington et al., Nature Communications 16, 6428 (2025) | full_text | confirmed |
| C-003 | Celi et al., arXiv:2604.13176 | full_text | confirmed |
| C-004 | Linehan et al., Phys. Rev. D 111, 063047 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Curves were integrated from the PDF vector paths with an axis calibration read from the rendered page; fractions are good to about 0.01–0.02.
- [39] and [63] were read as preprints. [66], [47], [48], [38] and other background references were checked only as records or not at all, so E-01's thermometry citation was not judged.
- The novelty search was one web search plus the cited works.
- No raw data, live times or event counts are available.
- The content of the correction to Ref. [8] was not retrieved.
