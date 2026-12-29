# Review of "Scanning nanowire quantum dot with radio-frequency read-out"

| | |
|---|---|
| Paper | arXiv:2611.30427v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2611.30427v1) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts a gated InAs/InP nanowire quantum dot on the apex of a non-contact AFM cantilever, images a four-gate test structure topographically and electrostatically, and reads the dot out by rf reflectometry. The device, the topograph, the potential maps with their agreement in shape and height trend with simulation, and the rf Coulomb-blockade signal are established. The quantitative side is weaker, chiefly because the lever arm that sets the volt scale was calibrated far from the gate voltages the measurement appears to need, and the operating height is a fitted number without an uncertainty. Separately, the quoted 290 kHz resonator bandwidth does not match Fig. 3b, which shows a width of several MHz; this is a clear error, but no conclusion rests on it.

**In plain language.** The authors built a tiny, very sensitive voltage probe on the tip of a scanning microscope and showed that it can see which nearby electrodes are positive or negative. How accurately it measures the voltage, and how close it sits to the surface, are less certain than the text suggests. One number describing how fast the high-frequency readout could respond is much smaller than what the paper's own plot shows.

## 2. What the paper establishes

- A working quantum-dot sensor integrated on a force-microscopy cantilever after transfer and lithography (A-01, B-01), with self-consistent dot parameters and electron temperature (B-02) and a lock-in voltage sensitivity of 30 µV/√Hz at 1.25 kHz under the stated conditions (B-04).
- Topographic imaging of the gates (C-01) and potential maps with the expected signs and height dependence, using a reference scan as a null and confirmed qualitatively by an ac method (C-02, C-07).
- Agreement with electrostatic simulation in shape, sign and height trend (C-03). One height is fitted; the two upper planes then follow with no further free parameter, within about 30 % or better.
- Coulomb-blockade features seen through an LC resonator (D-01).
- The deviations from simulation are stated openly in the text, and the rf sensitivity is described as modest.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute scale of the potential and the height are not independently established (C-04, C-05)

*Established from the paper:* the height (170 nm) is obtained from the same comparison that is then offered as quantitative agreement; α = 8.9 ± 1.8 % was extracted near V_G = 0-0.1 V; extrema at the lowest plane are 16-29 % below simulation.

*Calculation:* a 0.2 V potential with V = αΔV_G needs ΔV_G ≈ 2.2 V, about 30 Coulomb periods of 70 mV. Fig. 3d, at V_G = 0.8-1.45 V, shows a period near 0.16 ± 0.02 V. The simulated amplitude falls roughly as h^-1.3 near the lowest plane, so the ±20 % lever-arm error alone moves the fitted height by about ±25 nm.

*Hypothesis:* α varies with V_G, or Fig. 3 is a different dot configuration. Either would be resolved by stating the V_G range of the scans and measuring the period across it. If α is constant there and Fig. 3 is another cooldown, the concern reduces to the fitted height and the missing uncertainty.

*What speaks for the paper:* the ratios of amplitudes between the three planes do not depend on α, and they are roughly as simulated, though the measured fall-off is weaker (about 1.6 and 2.6 against 1.8 and 3.1 on one linecut).

"Quantitative agreement" should read as agreement at the 20-30 % level with height as a fitted parameter, and 100 nm as a model estimate with an uncertainty.

## 4. Minor and cosmetic points

- **Resonator bandwidth (D-02, Contradicted).** The paper states 290 kHz as the full width at half maximum. Digitising Fig. 3b, about 0.3 MHz is the width 3 dB **above the bottom** of the dip. The usual definition, the width of the reflected-power dip about 3 dB below the off-resonance level [C-001], gives about 8.5 MHz here (at least 5 MHz by any half-maximum reading in power or linear amplitude). No conclusion depends on the number, and the correction favours the paper; the remarks on a modest bandwidth and the value should be revised. It implies a loaded Q of order 40 or lower. A complex-S11 fit, or SNR against modulation frequency, would settle the usable readout bandwidth.

![Fig. 3b with two width measures](figures/fig3b_width.png)

*Red: the width that matches the quoted 290 kHz. Black: the width 3 dB below a straight line joining the plot ends. From Fig. 3b of Kamber et al., arXiv:2611.30427v1; cropped, with baseline, width bars and labels added.*

- **dc-slope sensitivity (B-03).** 4.5 µV/√Hz divides noise at 1.25 kHz by the dc slope, while the signal at 1.25 kHz is about 6.7 times smaller. It is not shown to be achievable there. The paper calls it a "dc-slope-derived limit" and gives the measured 30 µV/√Hz beside it (p. 3); a noise spectrum and gain against frequency would decide what is reachable.
- A-02: "reliable" fabrication rests on one demonstrated probe; give attempts and yield.
- A-03: compatibility with other devices is an untested outlook.
- C-06: the three causes of discrepancy are untested; lever-arm error is missing from the list.
- D-03: 55 × 10⁻³ e/√Hz cannot be recomputed without SNR, resolution bandwidth and rf power.
- D-04: substrate loss is a hypothesis; the cited work concerns silicon of 50 Ω cm and above [C-003].
- D-05: the cited AlOx loss tangent of 10⁻³ [C-004] is too small to explain a resonator with Q of order 40 (it would allow about 1000).
- E-01: whether the earlier cantilever SET of ref. 19 scanned a sample could not be checked [C-005].
- E-02: no evidence that the nanowire dot is more sensitive than metallic SETs.
- E-03: robustness on complex relief is not tested, and height is not regulated during potential scans.
- Fig. 2e has no position axis; "resitivities" on p. 1.
- Worth citing: scanning quantum dot microscopy [C-009].

## 6. References

Deep-dives: the sideband method and bandwidth definition are in the cited review (ref. 22, preprint read). Refs. 28 and 29 support loss in silicon and in AlOx only in part. Ref. 30 supports the line-shape fit. Refs. 19 and 20 were read as abstracts only.

## 7. Methods

Sound: in-situ varactor matching, reference-scan subtraction, three scan planes with known offsets, uncertainties on the dot parameters. Gaps: calibration range of α, fitted height, resonator width, sensitivity inputs, no device count and no data statement.

## 8. What would settle the open questions

1. V_G traces from the scans and the Coulomb period across that range; which device and cooldown each figure shows. (With item 2, resolves I-1.)
2. An independent tip height, and a simulation that includes the probe.
3. A complex-S11 fit and SNR against modulation frequency (D-02).
4. Noise and gain spectra under imaging conditions (B-03).
5. SNR, resolution bandwidth and power for Eq. 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: scanning SET on an NC-AFM cantilever | established |
| C-01: NC-AFM topography | established |
| C-02: potential mapping of the gates | established |
| C-03: agreement with simulations | established |
| C-04: quantitative 3D mapping | established in part |
| C-05: operating height near 100 nm | established in part |
| D-01: rf reflectometry read-out | established |
| E-04: route to high-bandwidth scanning electrometry | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | scanning SET on a cantilever | 2 | Supported |  | High |
| A-02 | reliable protocol | 2 | Partially Supported | Minor | High |
| A-03 | compatibility with other devices | 2 | Unsupported | Minor | Medium |
| B-01 | dot works after processing | 1 | Supported |  | High |
| B-02 | electron temperature and lever arm | 1 | Supported |  | High |
| B-03 | dc-slope sensitivity | 2 | Unsupported | Minor | Medium |
| B-04 | lock-in sensitivity | 2 | Supported |  | Medium |
| B-05 | RC roll-off as cause | 2 | Supported |  | Medium |
| C-01 | topographic imaging | 1 | Supported |  | High |
| C-02 | potential mapping of gates | 2 | Supported |  | High |
| C-03 | agreement with simulation | 2 | Supported |  | Medium |
| C-04 | quantitative 3D mapping | 2 | Partially Supported | Major | Medium |
| C-05 | operating height near 100 nm | 2 | Partially Supported | Major | Medium |
| C-06 | causes of the discrepancies | 2 | Partially Supported | Minor | Medium |
| C-07 | ac map | 1 | Supported |  | High |
| D-01 | rf read-out demonstrated | 2 | Supported |  | High |
| D-02 | resonance bandwidth 290 kHz | 1 | Contradicted | Minor | High |
| D-03 | rf sensitivity | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | substrate loss | 2 | Unsupported | Minor | Medium |
| D-05 | AlOx loss tangent | 2 | Unsupported | Minor | Medium |
| E-01 | no earlier scanning use | 2 | Cannot Evaluate | Minor | Low |
| E-02 | more sensitive than metallic SETs | 2 | Unsupported | Minor | Medium |
| E-03 | robust height control | 2 | Partially Supported | Minor | High |
| E-04 | route to high-bandwidth electrometry | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vigneau et al. 2023 (preprint) | full_text | confirmed |
| C-002 | Beenakker 1991 | abstract | confirmed |
| C-003 | Schöllhorn et al. 2003 | abstract | confirmed |
| C-004 | Pappas et al. 2011 | abstract | confirmed |
| C-005 | Brenning et al. 2006 | abstract | confirmed |
| C-006 | Su et al. 2016 | abstract | confirmed |
| C-009 | Wagner et al. 2015 | full_text | confirmed |
| C-010 | Shapir et al. 2019 (preprint) | full_text | removed |
| C-011 | Forrer et al. 2023 (preprint) | full_text | confirmed |
| C-012 | Ares et al. 2016 (preprint) | full_text | confirmed |

The method's checklist benchmarks are not relied on by any finding and are not listed.

## Appendix C: Limits of this review

- Full text of ref. 19 (Brenning) not reachable, so E-01 is Cannot Evaluate. Refs. 20, 28, 29, 30 read as abstracts.
- C-010 was described wrongly in the draft and was dropped.
- Refs. 22, 25, 27 and Wagner et al. read as arXiv preprints.
- No raw data; values from Figs. 2e, 3b and 3d were read or digitised from the PDF. The 8.5 MHz width depends on the baseline drawn and on a region where curves overlap.
- Not every background reference was opened.
