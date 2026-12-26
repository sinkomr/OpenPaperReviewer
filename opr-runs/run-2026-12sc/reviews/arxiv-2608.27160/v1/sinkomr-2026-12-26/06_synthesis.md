# Review of "Diamond quantum-sensing platform with integrated boron-doped diamond microwave antenna and thermometer"

| | |
|---|---|
| Paper | arXiv:2608.27160v1 |
| Notices on the paper | none found (abstract page checked) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (cloud session, Claude Agent SDK) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a boron-doped diamond (BDD) microwave antenna and a BDD resistance thermometer on a diamond with a layer of nitrogen-vacancy (NV) centres, and images magnetic screening by cuprate crystals. The central demonstration holds: the antenna drives ODMR, screening appears and disappears with temperature, and the film thermometer sees laser heating that the stage sensor misses. The weak part is what is read into the thermometer signal under microwaves. The one Major problem is that the comparison offered to show that microwave heating is harmless uses a crystal of a different transition temperature, and no transition temperature is measured. Separately, the isolated spikes recur on a fixed cycle in five runs and point both up and down, which indicates a disturbance tied to the acquisition more than a temperature change; this calls for a caveat and leaves the headline claims standing.

**In plain language.** The device works: it can make magnetic pictures of superconductors and has its own small thermometer. The thermometer does notice warming from the laser. Some of the jumps it shows while the microwaves are being swept are probably electrical glitches, not real temperature changes.

## 2. What the paper establishes

- One substrate carries the NV ensemble, antenna and thermometer, and they work together (A-01, C-01, B-05, E-01). The ODMR splitting of about 65 MHz corresponds to the stated 2.0 mT.
- The thermometer reads 4.3 K of laser heating at 300 mW that the stage sensor does not show (B-03), and about 1 K at 1 W of microwave power at 2.87 GHz (D-01, D-06).
- Screening is imaged, weakens with temperature and vanishes at about 105 K, a useful null (C-02, C-03, C-04, C-06).
- The calibration method, the non-monotonic range limit and the caveat on spikes are stated correctly (B-01, B-07, D-02, D-05). Supporting background and hedged outlook statements stand (A-03, B-02, B-06, B-08, E-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement with earlier imaging does not test microwave heating (C-08)

The paper argues that because Bi-2223 screening persisted to 94.3 K, as in ref. [31], microwave heating did not significantly affect "the transition temperature determined". No transition temperature is determined here. In the ambient-pressure data of [31] (read as the preprint) the authors place the onset near 94 K, with about ±3 K temperature bars and a shift of about 1 MHz still at 100 K, on a crystal annealed to a nominal Tc of about 110 K, with a different sensor and field; the crystals here have Tc about 98–100 K. What the paper does support is narrower: near 15 K, at 2.87 GHz and 100 mW, the steady rise is at most about 0.1 K (Fig. 2b), and screening at 94.3 K limits the sample's excess over the thermometer to roughly 6 K. A screening onset measured at several microwave powers on one crystal would settle it.

## 4. Minor and cosmetic points

- D-03, D-04: the spikes during imaging are read as thermal events. In traces the reviewer extracted from the vector graphics of Figs. 3i–l and 4b (linear baseline removed), 37 of 38 BDD excursions larger than 1 K fall in a 7 s window that repeats every 26.3 s, half of a 52.6 s cycle; 33 are in the first half; 15 point up and 23 down (up to +2.1 and −2.6 K). The same times recur across runs at 60–105 K. The best single period is 26.5 s (phase coherence 0.94); 2000 sets of 38 random times, searched over the same periods, reached at most 0.54, and shifting each run by a random offset at most 0.92. Thresholds from 0.8 to 2.0 K give the same period. The stage bumps in Figs. 3i and 3j recur once per 52.6 s. Short dips of 1–2.6 K are not expected from a drive whose steady effect at this power is about 0.1 K (Fig. 2b), so the spikes look electrical; they do not show frequency-dependent heating (D-04) or demonstrate monitoring of fast events (D-03). The slow ramp is tracked, the text says the spikes may include electrical perturbations, and no abstract or conclusion statement depends on them. Traces with the microwaves off, and readings stamped with drive frequency and state, would settle it.

![BDD temperature residuals in five runs with the recurring windows shaded](figures/fig1_bdd_residuals.png)

*Excursions cluster in the shaded windows (20–27 s of each 52.6 s cycle, darker; and half a cycle later, lighter) in all five runs. Redrawn by the reviewer from the data points of Figs. 3i–l and 4b of Ohkuma et al., arXiv:2608.27160v1: a linear baseline was subtracted and shading added. Cycle length and windows were chosen from these data.*

- A-04: Bi-2223 with Tc about 98 K is called nearly optimally doped, citing [30], whose optimum is 107 K (zero resistance); Fig. 1c itself reads about 100 K.
- C-07: the agreement with [31] is between different samples and temperature scales.
- C-05: "94.3 ± 1.1 K" is the mean and spread of the trace (ramp, noise and spikes) over a 3 K ramp, not an uncertainty of the temperature.
- B-04: the 0.3 K zero-power offset is attributed to calibration without a stated calibration uncertainty.
- A-02: the versions of [17] and [18] read show high-temperature and high-pressure NV operation with a BDD antenna, not cryogenic operation.
- Not stated: cooling and field history, ODMR fit and B0, microwave sweep settings, thermometer current, thermometer distance from the field of view, and which map feature is which crystal.

## 6. References

All 39 records match; [1] carries an erratum (a background citation). [23], [33] and [34] support their use. [30], [31], [17] and [18] support part of it (above). [32] could not be opened. [17], [23], [30], [31], [33] and [34] were read as preprints. The other references are background and were checked only as records.

## 7. Methods

Sound: four-terminal thermometry over a monotonic range, an ODMR splitting consistent with the applied field, an above-Tc null map, and temperature traces shown for every map. Gaps: no thermometer accuracy or residuals; no test of microwave pickup; no bound on the gradient to the sample; no cooling protocol or fit description; single runs; data on request only.

## 8. What would settle the open questions

Smallest set for the Major finding: screening onset against BDD temperature at two or more microwave powers on one crystal. Next: thermometer traces with drive frequency and state logged, plus a microwave-off run.

Then: calibration residuals and current dependence; thermometer position and a gradient bound; crystal labels on the maps; annealing details for the Bi-2223 crystals; deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: integrated platform on one substrate | established |
| B-03: laser heating seen by the film, not the stage | established |
| B-05: thermometer monitors the environment near the NV region | established |
| C-01: antenna provides ODMR excitation | established |
| C-03: temperature-dependent Meissner imaging | established |
| E-01: practical approach for cryogenic imaging | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Integrated platform | 2 | Supported |  | High |
| A-02 | Antenna verified in three regimes | 1 | Partially Supported | Minor | Medium |
| A-03 | Bi-2212 doping and Tc | 1 | Supported |  | Medium |
| A-04 | Bi-2223 nearly optimal at 98 K | 1 | Contradicted | Minor | Medium |
| B-01 | Calibration fit | 1 | Supported |  | High |
| B-02 | NV thermometry weak when cold | 1 | Supported |  | High |
| B-03 | Laser heating detected | 2 | Supported |  | High |
| B-04 | Offset due to calibration | 1 | Unsupported | Minor | High |
| B-05 | Monitors near NV region | 2 | Supported |  | Medium |
| B-06 | Close thermal coupling | 1 | Supported |  | Medium |
| B-07 | Non-unique over 10–300 K | 1 | Supported |  | High |
| B-08 | Doping gives monotonic R(T) | 1 | Supported |  | Medium |
| C-01 | Antenna drives ODMR | 1 | Supported |  | High |
| C-02 | Ramp with cold head off | 1 | Supported |  | High |
| C-03 | Meissner imaging | 2 | Supported |  | High |
| C-04 | Fading order follows Tc | 2 | Supported |  | Medium |
| C-05 | 94.3 ± 1.1 K | 1 | Partially Supported | Minor | High |
| C-06 | Bi-2223 screening at 94.3 K | 2 | Supported |  | Medium |
| C-07 | Consistent with [31] | 2 | Partially Supported | Minor | Medium |
| C-08 | Heating did not affect Tc | 2 | Unsupported | Major | High |
| D-01 | Steady microwave heating at high power | 2 | Supported |  | Medium |
| D-02 | ±2 K fluctuations | 1 | Supported |  | High |
| D-03 | Continuous monitoring shown by transients | 2 | Partially Supported | Minor | High |
| D-04 | Heating depends on frequency | 2 | Unsupported | Minor | High |
| D-05 | Spikes may be electrical | 1 | Supported |  | High |
| D-06 | Detects laser and microwave changes | 2 | Supported |  | Medium |
| E-01 | Practical approach | 2 | Supported |  | Medium |
| E-02 | Potential for high throughput | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [30] Adachi et al., JPSJ 2015 (preprint) | full_text | confirmed |
| C-002 | [31] Ohkuma et al., APL 2026 (preprint) | full_text | confirmed |
| C-003 | [17] Ohkuma et al., APL 2026 (preprint) | full_text | confirmed |
| C-004 | [18] Ohkuma et al., arXiv 2026 | full_text | confirmed |
| C-005 | [23] Cambria et al., PRB 2023 (preprint) | full_text | confirmed |
| C-006 | [33] Matsumoto et al., APL 2021 (preprint) | full_text | confirmed |
| C-007 | [34] Matsumoto et al., Chem. Mater. 2025 (preprint) | full_text | confirmed |
| C-008 | [32] Takano, JPCM 2009 | metadata | unverified |

## Appendix C: Limits of this review

- [32] was not opened; B-08 rests on a related preprint.
- [17], [23], [30], [31], [33], [34] were read as preprints; published versions were not opened. For [17] and [31] a repository copy exists that this session's network settings did not allow.
- Trace values and the periodicity come from the reviewer's extraction of the figure graphics, with axis calibration from plot readings (about ±0.1 K); raw data were not available. The cycle and window were chosen after seeing the data; the random-time and run-shift tests allow for the period search but not for every choice made.
- Raw images, sweep settings and calibration data were not available.
- The assignment of map features to crystals is the reviewer's inference.
