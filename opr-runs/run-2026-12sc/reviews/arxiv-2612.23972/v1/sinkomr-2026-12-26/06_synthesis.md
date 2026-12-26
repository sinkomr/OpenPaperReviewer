# Review of "Photon Number Resolved Hong Ou Mandel Interference of Two Independent Weak Coherent Sources using Pixelated Superconducting Single Photon Detector"

| | |
|---|---|
| Paper | arXiv:2612.23972v1 |
| Notices on the paper | none found on the arXiv landing page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper interferes weak coherent pulses, reads each output with a pixelated nanowire detector at two voltage thresholds, and discards coincidences in which either detector reports two or more photons. Against a reference taken 3000 ps from zero delay, the selected data give a deeper and wider dip (visibility 52.4 % against 46.3 %, width 461 against 358 ps at μ = 0.56), and the effect grows with intensity. Those measurements stand. What does not follow is that the interference has improved. The two input pulses can add up electrically in one detector only when they arrive close together, so the discard rate is higher near zero delay whether or not the light interferes. The paper's own HIGH fractions have the size a simple counting estimate gives for light that does not interfere at all, and values above 50 % exceed the limit for coherent states. No distinguishable-input control is shown in the main text. The tighter decoy-state bound (77.7 % to 90.9 %) is a legitimate consequence of the veto in principle, but it sharpens an estimate rather than the interference; it and the simulated key-rate gains rest partly on a supplement that was not available.

**In plain language.** The authors throw away detection events where a detector seems to have caught two photons, and the interference signature then looks sharper and broader. But the detector is more likely to register "two" when the two light pulses arrive together, for simple electrical reasons. So the sharper shape need not mean the light interferes any better. A comparison with light that cannot interfere would settle it.

## 2. What the paper establishes

- The two-threshold read-out separates zero, one and two-or-more detections with near-diagonal response up to two photons (A-01, A-02).
- The PNR-selected, far-normalized curve is deeper and wider than the threshold curve in three runs and at five intensities, and both metrics rise with μ (C-01, C-07, C-08). Both analyses use the same recorded events, which is a clean comparison of the two processing rules.
- The HIGH fraction peaks near zero delay and grows with intensity, and this rejection accounts arithmetically for the trends (C-04, C-05, C-09). The threshold metrics stay roughly constant (C-06).
- The form of the decoy-state visibility bound is correct (E-01).
- The quoted key-rate, delay-window and distance numbers, apart from the accumulated key length, agree with the plotted model curves (F-02, F-03, F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The deeper and wider dip does not show improved interference (D-01, D-02, D-03, D-04)

The visibility and width are referenced to ±3000 ps, where pulses from the two inputs cannot pile up in the read-out. Because Q_pnr = Q_th(1 − f_HIGH), V_pnr = 1 − (1 − V_th)(1 − f_dip)/(1 − f_far). At μ = 0.56 the second factor alone turns 46.3 % into 52.4–52.5 %, and would give an 11.5 % "dip" with no interference. A counting estimate with one parameter fixed from the far-delay value (methods, Topic 2) predicts the zero-delay HIGH fraction for distinguishable light within 0.01 at all five intensities, and gives the same value with interference. The paper's data show the same thing directly: at ±550 ps the threshold curve is at baseline while f_HIGH is still 0.18–0.19 against 0.131 far away (Fig. 2b, 2d).

With ideal number resolution, phase-randomized coherent inputs cannot give an interference visibility above 50 % against distinguishable inputs at the same delay [C-001, C-002]. So the values of 52–56 %, the broadening presented as apparent coherence, and the increased tolerance to mismatch are not established. The attribution in the abstract holds only in the sense that a delay-dependent veto removes more events near zero delay.

![Vertex values of Fig. 2b and the derived HIGH fraction](figures/fig2_ratio.png)

*Look at the edges of the scan: the threshold curve has returned to about 1 while the PNR-to-threshold ratio is still below 1. Redrawn (ratio added) from the vector coordinates of Fig. 2b of Agasthilingam and Raghunathan, arXiv:2612.23972v1.*

The decoy-state bound does not share the reference mismatch, because the veto cannot remove a single-pair coincidence. It tightens the estimate of an unchanged quantity (E-02), which is why the conclusion on an improved profile (D-02) stands only in that narrower form.

What would resolve it: the same scan with crossed polarizations, analysed both ways, with the PNR curve referenced to it.

#### I-2: Sources, fibre and intensities are not as described or not shown (B-01, B-02)

One laser is described and both inputs are derived from it; no phase randomization or independence test is given (B-01). The HIGH fraction far from zero delay (0.131 at μ = 0.56) implies about 0.26 detected photons per detector per pulse pair. With 50 km of fibre at the paper's assumed 0.2 dB/km it would be about 0.056 at most, and the fraction about 0.03. The single-pair yields of 0.45 also require near-lossless paths if μ is defined before the fibre (B-02). Either μ is defined elsewhere, the fibres were not in the path, or the analysis uses detected photon numbers; the text needs to say which.

#### I-3: The decoy-bounded visibilities cannot be checked (E-02)

The table arithmetic is correct and vetoing multi-photon events can legitimately tighten the dip bound. But v, w, the gains, the photon statistics and any uncertainty are absent from the main text. The result is a tighter lower bound, not a higher measured visibility.

#### I-4: The models that are said to validate and extend the result are not available (E-05, F-01)

The detector-pulse model (S4) and the key-rate model (S5) were not supplied. The simulated gains are physically plausible but their size cannot be assessed.

## 4. Minor and cosmetic points

- A-03: D1 response rows for k=2 and k≥3 are identical, unlike the expectation for 8 pixels; no uncertainties.
- C-02: Fig. 2 (u = 0.56) and Fig. 3 (μ = 0.55) differ by more than the quoted scatter (threshold width 358 vs 395 ps).
- C-03: the sources cited for visibility above 50 % give 50 % as the limit.
- E-03: model and data dip bounds differ by 25 % for PNR.
- E-04: it is the upper bound on the dip yield that tightens.
- F-05: the figure gives 20.9 Mbit (+19 %), the text 23 Mbits (+31.2 %).
- F-06: a 16 ps wider window does not show synchronization can be dropped.
- G-02: the cited work concerns number resolution without multiplexing.
- Fig. 5 panels (b) and (c) are interchanged relative to text and caption; the Fig. 2(d) model curve is called red and drawn orange.
- Reference entries 21, 25, 27, 32, 33, 35, 36 are not cited in the text; reference 13 does not treat phase-error estimation, for which it is cited.

## 6. References

### Citation verification

All 15 outside sources were opened and confirmed (13 in full text, C-005 and C-006 as abstracts); see `citations.json` and `07_verification.md`.


Deep-dives: [17], [34], [12], [11], [15], [14], [28], [18], [19], [29] support their use (some read only as abstracts). [31], [30], [16], [26] support in part. [13] does not support the sentence it is attached to. No notices were found on the 35 journal records checked.

## 7. Methods

Sound: two analyses of one set of events; randomly interleaved intensities; repeated runs; a detector characterization with clear steps; a correct decoy construction. Gaps: no matched HOM reference; source and loss budget unclear; no uncertainties on bounds or simulations; models and reconstruction only in an unavailable supplement; data on request only.

## 8. What would settle the open questions

1. **(Resolves I-1.)** A crossed-polarization delay scan analysed with and without the veto, at two or more intensities.
2. The S4 model evaluated for distinguishable inputs.
3. A source diagram, phase-randomization statement and loss budget from laser to detector.
4. Supplement 1, with v, w, gains, counts and uncertainties on the decoy bounds.
5. Code and parameters for the MDI-QKD simulation; a corrected key-length figure or text.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two independent WCP sources | established in part |
| C-01: PNR-selected curve deeper and wider | established |
| C-07: width and visibility rise with μ | established |
| D-01: attribution to resolving single-photon coincidences | established in part |
| D-02: PNR rejection improves the HOM profile | established in part |
| E-02: bounded visibility 77.7 % to 90.9 % | established in part |
| E-05: findings validated by models | not established |
| F-01: key rate, distance and tolerance gains in the model | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Threshold steps show number resolution | 1 | Supported | none | High |
| A-02 | Outcomes track photon number | 1 | Supported | none | Medium |
| A-03 | Multi-photon class of the response matrix | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Independence of the two inputs (headline) | 2 | Partially Supported | Major | Medium |
| B-02 | Where the mean photon numbers are defined | 2 | Contradicted | Major | Medium |
| C-01 | PNR curve is deeper and wider (headline) | 2 | Supported | none | High |
| C-02 | Quoted widths and visibilities | 1 | Partially Supported | Minor | High |
| C-03 | Earlier values above 50 % | 2 | Partially Supported | Minor | High |
| C-04 | HIGH fraction against delay | 1 | Supported | none | High |
| C-05 | HIGH fraction against intensity | 1 | Supported | none | High |
| C-06 | Threshold metrics against intensity | 1 | Supported | none | High |
| C-07 | Trends with intensity (headline) | 2 | Supported | none | High |
| C-08 | Relative increases | 1 | Supported | none | High |
| C-09 | Rejection produces the trend | 2 | Supported | none | Medium |
| D-01 | Attribution to resolving single-photon coincidences (headline) | 2 | Partially Supported | Major | Medium |
| D-02 | Improvement of the HOM profile (headline) | 3 | Partially Supported | Major | Medium |
| D-03 | Apparent increase in coherence | 3 | Unsupported | Major | Medium |
| D-04 | Tolerance to timing mismatch | 2 | Unsupported | Major | Medium |
| E-01 | Form of the visibility bound | 1 | Supported | none | High |
| E-02 | Decoy-bounded visibility (headline) | 2 | Partially Supported | Major | Medium |
| E-03 | Model against decoy bounds | 1 | Partially Supported | Minor | High |
| E-04 | Which bound tightens | 2 | Partially Supported | Minor | High |
| E-05 | Validation by models (headline) | 2 | Cannot Evaluate | Major | High |
| F-01 | Modelled MDI-QKD gain (headline) | 2 | Cannot Evaluate | Major | Medium |
| F-02 | Zero-delay key rate | 1 | Supported | none | Medium |
| F-03 | Positive-rate delay window | 1 | Supported | none | Medium |
| F-04 | Distance at 120 ps | 1 | Supported | none | Medium |
| F-05 | Accumulated key length | 2 | Contradicted | Minor | High |
| F-06 | Need for synchronization | 2 | Unsupported | Minor | Medium |
| G-01 | The 50 % limit | 1 | Supported | none | High |
| G-02 | Citation for pixelated resolution | 1 | Partially Supported | Cosmetic | High |
| G-03 | Prior theoretical proposal | 1 | Supported | none | Medium |
| G-04 | Novelty | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aragoneses et al., Opt. Lett. 43, 3806 (2018), arXiv:1806.05012 | full_text | confirmed |
| C-002 | Jin et al., Nat. Commun. 4, 2386 (2013), arXiv:1302.2177 | full_text | confirmed |
| C-003 | Moschandreou et al., J. Lightwave Technol. 36, 3752 (2018), arXiv:1804.02291 | full_text | confirmed |
| C-004 | Sun et al., Phys. Rev. A 94, 032324 (2016), arXiv:1609.02653 | full_text | confirmed |
| C-005 | Chen et al., Chin. Phys. B 25, 020305 (2016), doi:10.1088/1674-1056/25/2/020305 | abstract | confirmed |
| C-006 | Zhang, Wei and Xu, Phys. Rev. A 101, 033823 (2020), doi:10.1103/PhysRevA.101.033823 | abstract | confirmed |
| C-007 | Navarrete et al., New J. Phys. 20, 043018 (2018), arXiv:1710.08495 | full_text | confirmed |
| C-008 | Chan et al., Opt. Express 22, 12716 (2014), arXiv:1204.0738 | full_text | confirmed |
| C-009 | Curty et al., Nat. Commun. 5, 3732 (2014), arXiv:1307.1081 | full_text | confirmed |
| C-010 | Kim et al., Phys. Rev. A 87, 063843 (2013), arXiv:1303.0207 | full_text | confirmed |
| C-011 | Schapeler et al., Phys. Rev. Applied 22, 014024 (2024), arXiv:2310.12471 | full_text | confirmed |
| C-012 | Zhu et al., Nano Lett. 20, 3858 (2020), arXiv:1911.09485 | full_text | confirmed |
| C-013 | Di Giuseppe et al., Phys. Rev. A 68, 063817 (2003), arXiv:quant-ph/0306131 | full_text | confirmed |
| C-014 | Rubenok et al., Phys. Rev. Lett. 111, 130501 (2013), arXiv:1304.2463 | full_text | confirmed |
| C-015 | Lundeen et al., Nat. Phys. 5, 27 (2009), arXiv:0807.2444 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplement 1 was not available; it mentions a "HIGH response control experiment" (S2) that could bear directly on I-1 and was not seen.
- The counting estimate of methods Topic 2 is the reviewer's own simplified calculation, not a simulation of the detector's pulses or coincidence logic.
- Values read from figures come from the PDF's vector coordinates.
- Two sources (C-005, C-006) were read only as abstracts; full texts opened were searched and read in the relevant passages.
- No raw data or code were available.
