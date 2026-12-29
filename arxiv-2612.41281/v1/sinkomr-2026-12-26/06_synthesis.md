# Review of "A hidden stage of magnetic recovery revealed by the transition profile"

| | |
|---|---|
| Paper | arXiv:2612.41281, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sweeps temperature through the Néel transition of FePSe3 at fixed pump-probe delays and reports that the high-temperature edge of the photoinduced magneto-optical signal shifts down and broadens, moves back over a nanosecond while staying broad, and is narrow again before the next pulse. It reads this as the mark of slowly coarsening zigzag domains. The measured persistence of the edge width holds: digitizing Fig. 2(e) reproduces the mean of 0.59 ± 0.02 K against 0.34 ± 0.04 K before the pulse. What is weaker is what the width means. The measured profile is a difference whose edge can broaden from a shift alone, the comparisons with thermal and slowed-relaxation models are all in a supplement that is not posted, the dependence on how a state was reached rests on one pair and one non-monotonic fluence series, and the domain reading is one of several the data allow. The most important single point is that the paper does not show that the edge width of the difference signal is the rounding of the photoexcited transition.

**In plain language.** The experiment heats a magnet briefly with a laser and watches how the temperature at which it loses its order changes over time. The signal that marks this temperature stays smeared out for at least a billionth of a second, which the data support. The paper's explanation is that the magnet breaks into small patches that take time to merge, but no patches are seen and other explanations remain open.

## 2. What the paper establishes

- The pump shifts the edge of the difference signal to lower temperature and broadens it (B-01). The position and the demagnetization deep in the ordered phase recover by more than half within 1 ns (B-05, B-03, B-04).
- The edge is broader than before the pulse at every positive delay, with no resolved narrowing up to 1 ns (C-01, slope +0.03 ± 0.02 K per decade of delay); the mean width reproduces (C-02, C-04).
- It is narrow again 6.67 µs after a pulse, in agreement with the static derivative (A-03, A-04).
- Deep order has recovered at 1 ns while suppression near the transition remains (A-06). Recovery and demagnetization slow towards TN (D-06).
- Temperature-swept pump-probe is a well-designed observable, and the single-variable test W = g(Δedge) is a clean idea (D-01, A-01, E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The thermal and slowed-relaxation comparisons cannot be checked (D-02, D-03, D-04, D-05, D-08, D-09)

Every model prediction behind "contrary to the predictions of the thermal and critically slowed relaxation models" is in Supplementary Figs. S12–S13 and Notes 8–12, which are not posted. The thermal prediction rests on a reconstructed profile Su that the main text never shows. As a check, this review shifted the static fit curve of Fig. 1(d) (digitized; it reproduces the 106.98 K static edge) and analysed the differences as the paper does. The displacement stayed below 0.8 K for any temperature rise up to 11 K (below 0.65 K up to 5 K, where the result does not depend on how the curve is continued), short of the 1.0–1.1 K measured at early delays, and at Δedge ≈ 0.5 K the heated width was ≈0.7 K, not the quoted 0.46 K. This does not show the paper wrong: Su may be sharper than the fit, and the assumption is stated in D-03. It does show that the comparison cannot be reproduced from what is posted. **Resolve by** posting Su, the predicted profiles and the code.

#### I-2: A broad edge of the difference signal is not yet a rounded transition (F-01, F-03)

The signal is Su − Sd(τ). The paper itself says that for heating alone, with no extra rounding, the difference edge broadens as the shift grows (p. 4). That the transition is "not yet sharp" therefore rests on measured widths exceeding what a shifted, equally sharp profile would give, and on Supplementary Note 4. The predicted widths are not posted, and this review's reconstruction gives about 0.7 K at the 1 ns displacement, close to the measured 0.68 K (I-1; assumptions in D-03). The profile also contains the pre-pulse signal Su − Sd(pre); by this review's estimate that cannot explain the width at 1 ns (A-05, Minor). **Resolve by** giving the width of the reconstructed Sd against delay beside the heated-profile widths.

#### I-3: Dependence on how the state was reached rests on little data (C-05, C-06, F-02)

The model-free test compares one pair: 0.59 ± 0.03 K and 0.40 ± 0.03 K at matched displacement. Fig. 2(e) plots ±0.052 K for the first, which lowers the separation from 4.5σ to about 3σ. The narrow value is the single lowest-fluence point; with an error like that of the delay series the difference is about 2σ. The four-fluence series is non-monotonic (0.40, 0.57, 0.50, 0.62 K) with a step down several times its plotted error bars, so those bars probably understate the reproducibility. **Resolve by** repeated, matched pairs taken in one run.

#### I-4: The domain reading is not singled out (E-01)

No domain or wall is observed, and the minimal model takes its magnitude and time scale from the data. The paper itself lists phase coexistence, magnetoelastic inhomogeneity and a changed free energy as not excluded, and says the measurements do not resolve the texture; yet pp. 2 and 4 present the edge width as what separates a domain texture from slowing down. Also open: a temperature-dependent redistribution of zigzag orientations or strain-coupled nematic response near TN (the dichroism of FePSe3 is very strain sensitive [C-001]; the paper argues only against the temperature-independent and homogeneous versions), and a shift without rounding (I-2). The abstract sentence holds as "consistent with domains", not as an identification. **Resolve by** polarization-resolved sweeps, strain control, or a direct probe of domains.

## 4. Minor and cosmetic points

- Single-delay widths are quoted with ±0.02–0.03 K (Figs. 2(b), 4(a)) while Fig. 2(e) plots ±0.06–0.09 K for the same points (C-03, Contradicted).
- Accumulated heating is rigid only in the part common to pump-on and pump-off. The differential (pre-pulse) part is covered by matching displacement in the heating comparison; showing W with the −2 ps profile subtracted would settle its size (A-05).
- The "1.1 K within a picosecond" includes 0.16 K present before the pulse (B-02).
- Ref. [31] shows a sharp zero-strain onset on a ~2 K scale, not sub-kelvin (A-02).
- The slowed model underpredicts the concentration at 700 ps and before 10 ps; its delay-trace recovery time (≈0.7 ns) differs from the 1.4 ns sweep decay (D-07). The trace fluence is not stated.
- The Methods do not say how the absolute scale κ is fixed: the −2 ps integral also scales with an unknown temperature difference. The 16 % and 4 % values are taken as stated; ratios are unaffected (Methods Topic 2; B-03, A-06).
- The bounds on t* and L0/ξ hold at about one standard deviation (E-04).
- The strain argument rests on a missing note (E-02).
- Not stated: modulation frequency, smoothing kernel, number of sweeps, temperature reproducibility.

## 6. References

Five references were read in preprint form. [28], [9], [23], [24] support their use. [31] supports the N² sensitivity and a sharper unstrained onset, but not sub-kelvin sharpness. No other reference of the paper was opened. The one outside benchmark, JCGM 100:2008 [C-006], is used only in the methods assessment.

## 7. Methods

The temperature-swept design, the explicit edge definitions and the single-variable test are sound. Gaps: the pre-pulse component's amplitude is not reported; uncertainties differ between figures; model inputs and predictions are absent; inhomogeneity of the excitation (80 µm probe in a 200 µm pump spot) is treated only in a sentence; data, code and supplement are not posted.

## 8. What would settle the open questions

1. W of the reconstructed Sd against delay, beside heated-profile widths, and the amplitude of the −2 ps signal (I-2).
2. The supplement, Su and model code (I-1).
3. Repeated matched pairs and fluence series with sweep-to-sweep errors (I-3).
4. Polarization-resolved or strain-controlled sweeps, or a direct domain probe (I-4).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pump shifts and broadens the edge | established |
| C-05: broadening increases with excitation | established in part |
| B-05: edge and deep order largely recover | established |
| C-01, C-02: edge stays broad | established |
| A-04: sharp again by the next pulse | established |
| D-09: contrary to thermal and slowed models | not established |
| E-01: signature of zigzag domains | established in part |
| C-06, F-02: depends on how the state was reached | established in part |
| F-01, F-03: a hidden stage of recovery | established in part |
| A-06: deep order recovered, near-TN suppressed | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | θ ∝ N² | 1 | Supported | none | Medium |
| A-02 | sharp onset in unstrained flakes | 1 | Partially Supported | Minor | Medium |
| A-03 | −2 ps width matches static | 1 | Supported | none | High |
| A-04 | sharp by next pulse | 2 | Supported | none | Medium |
| A-05 | heating cannot change width | 2 | Partially Supported | Minor | Medium |
| A-06 | deep recovered, near TN not | 2 | Supported | none | Medium |
| B-01 | shift and broadening | 1 | Supported | none | High |
| B-02 | 1.1 K within 1 ps | 1 | Partially Supported | Minor | High |
| B-03 | 16 % near 30 ps | 1 | Supported | none | Medium |
| B-04 | 1.4 and 1.3 ns | 1 | Supported | none | High |
| B-05 | largely recovers | 1 | Supported | none | High |
| C-01 | broader, no narrowing | 2 | Supported | none | High |
| C-02 | mean 0.59 K | 2 | Supported | none | High |
| C-03 | ±0.02 K | 1 | Contradicted | Minor | High |
| C-04 | twice as broad | 1 | Supported | none | High |
| C-05 | grows with excitation | 2 | Partially Supported | Major | Medium |
| C-06 | same shift, different width | 2 | Partially Supported | Major | Medium |
| D-01 | single-variable premise | 1 | Supported | none | High |
| D-02 | heating narrows 1.1–1.3 K/K | 2 | Cannot Evaluate | Major | Medium |
| D-03 | heated edges differ | 2 | Cannot Evaluate | Major | Low |
| D-04 | 30 % loss needed | 2 | Cannot Evaluate | Major | Medium |
| D-05 | spatial distributions fail | 2 | Cannot Evaluate | Major | Medium |
| D-06 | times lengthen near TN | 1 | Supported | none | High |
| D-07 | slowed model reproduces most | 2 | Partially Supported | Minor | Medium |
| D-08 | model edge narrows to a third | 2 | Cannot Evaluate | Major | Medium |
| D-09 | contrary to models | 2 | Cannot Evaluate | Major | Medium |
| E-01 | signature of domains | 3 | Partially Supported | Major | Medium |
| E-02 | no response above TN | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | uniform redistribution rescales | 1 | Supported | none | Medium |
| E-04 | coarsening bounds | 2 | Partially Supported | Minor | High |
| F-01 | sharpness restored after 1 ns | 2 | Partially Supported | Major | Medium |
| F-02 | stage independent of interpretation | 2 | Partially Supported | Major | Medium |
| F-03 | hidden from one temperature | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hwangbo et al. 2024 (read as arXiv v2) | full_text | confirmed |
| C-002 | Chen et al. 2024 (read as arXiv v1) | full_text | confirmed |
| C-003 | Li et al. 2025 (read as arXiv v1) | full_text | confirmed |
| C-004 | Zhang et al. 2021 (read as arXiv v1) | full_text | confirmed |
| C-005 | Zhou et al. 2022 (read as arXiv v1) | full_text | confirmed |
| C-006 | JCGM 100:2008 (sec. 7 read) | full_text | corrected |

## Appendix C: Limits of this review

- The supplement (Figs. S1–S15, Notes 1–15, Table S1) was not available; it is not on arXiv and no published version exists.
- No raw data. Values marked digitized come from the vector paths of the PDF figures.
- The heating reconstruction and two-step calculation are this review's, with the assumptions stated in D-03 and A-05.
- Sources were read as arXiv preprints; published versions were not opened.
- No search for prior work is on record, so novelty was not assessed.
