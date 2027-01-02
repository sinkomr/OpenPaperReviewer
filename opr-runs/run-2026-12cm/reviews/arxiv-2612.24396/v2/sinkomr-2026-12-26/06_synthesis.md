# Review of "Coherent multiband dynamics of an ultracold Fermi gas in a one-dimensional optical lattice"

| | |
|---|---|
| Paper | arXiv:2612.24396v2 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper moves a degenerate 6Li Fermi gas into higher bands of a one-dimensional lattice with a switched depth-and-phase sequence, and follows the bands after a lattice phase step. The measurements support the main experimental results: about 45% of the five-band population reaches the p band within 54 µs, and after a phase step the population climbs to higher bands. The comparison with theory has a serious problem. The five model curves in the phase-reset figure are not what the stated model gives at the plotted times; they match it only when the hold time is multiplied by about 1.33, and under the stated parameters the model lags the data badly. In addition, no band is measured to rise and fall more than once, so "oscillate" is not shown.

**In plain language.** The experiment does what it says: it pushes many atoms into an excited state very quickly. The claim that theory and experiment agree in detail for the second experiment does not hold up with the numbers the paper gives. Something in the theory curves or in the stated settings needs to be explained.

## 2. What the paper establishes

- A p-band-enriched Fermi gas within about 54 µs: 45% of the five-band population (B-01, B-04, B-18), with s falling to about 22% (B-10).
- The sharp rise of p after the phase step, and the redistribution between s and d before it (B-12, B-13).
- After a phase step, population moves successively to higher bands, seen as a V-shaped pattern in band-mapped images (C-01), and this requires interband coherence within single-particle physics (C-06, C-07).
- The STA data are described by the mixed-state model to about 4 points rms once the curves are computed on a consistent time base (B-07). The model's 51% maximum reproduces (B-03).
- The geometry, recoil energy, field choice and phase step recompute or agree with measurement (A-02, A-03, A-04).
- No radial heating is seen, and direct release shows the two-lobed profile expected of p-band population (B-15, B-17).

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: The phase-reset theory curves are not the stated model at the plotted times (C-03, C-04)

An independent implementation of Eqs. (2), B1 and C1–C7 with s = 80, φ = 0.57 rad and τoff = 20 µs reproduces the Fig. 3(c) theory curves (for unscaled durations) and the Fig. 4(c) values at τhold = 0. It does not reproduce the Fig. 4(c) curves: all five match the model evaluated at 1.33 × τhold, to about 1 point rms, against 12 points at the stated times (script in 05_methods.md).

![Fig. 4(c) with the recalculated model](figures/fig4c_overlay.png)

*Black: stated model at the plotted τhold. Grey dashed: the same model at 1.33 τhold, which falls on the published coloured curves. From Fig. 4(c) of Zhang et al., arXiv:2612.24396v2; overlay added by this review.*

The measured points follow the published curves, so they disagree with the stated model: the overlap Fpop is about 0.99, 0.95, 0.90, 0.72 and 0.90 at 4–20 µs, not above 94% (C-04), and at 16 µs the model has the d band largest while the data have f. What survives is the order in which the bands fill (C-03). Possible explanations that the paper does not state are a lattice near 115 ER, hold times about 1.4 times longer than labelled, or an error in the plotting or simulation time grid. A uniform factor of 1/0.9 or a delay of 1–3 µs does not close the gap, and no other reading of the stated parameters that was tried (sign or size of the phase, depth convention, off time, initial state, normalization) produces the curves. To resolve: release the simulation code and time grid, and calibrate the lattice depth and hold time.

#### I-2: "Oscillate" is shown only as a single rise and fall (C-02)

The phase-reset data are five hold times from 4 to 20 µs. s falls and stays near zero, g mostly rises, and p, d and f each rise and fall once. The model's beat periods run from about 19 to 94 µs, and its d fraction turns twice in this window, but the measured points do not resolve that, and in the model s returns appreciably only near 50 µs. The data show coherent, non-monotonic transfer up the band ladder. To resolve: holds to about 100 µs showing bands turning repeatedly, or word the result as non-monotonic transfer.

## 4. Minor and cosmetic points

- Fig. 3(c) theory is computed for the unscaled 60 µs sequence (kinks at 22, 37, 42 µs) while the data are from the ×0.9 sequence; Fig. 6 uses the scaled one (B-08). Replot it; the agreement remains similar (B-07). The plotted overlap values come from the unscaled curves.

![Fig. 3(c) with the recalculated model](figures/fig3c_overlay.png)

*Black dashed: unscaled sequence, which follows the published curves. Grey dashed: ×0.9 sequence, the one that was run. Both start from (s, p, d) = (0.825, 0.128, 0.047). From Fig. 3(c) of Zhang et al., arXiv:2612.24396v2; overlay added by this review.*

- Δ = 120.8 µm is quoted, but Fig. 2 draws zones about 73 µm wide, implying Δ ≈ 145 µm (A-06).
- The initial state in Eq. B3 (p = 0.175) is not the one Fig. 3(c) starts from (p ≈ 0.13, d ≈ 0.05) (A-08).
- The quoted durations are not optimal under the stated model unless unstated bounds make them so: up to 58% against 51% (B-02). The authors' theory preprint predicts up to about 90% from a pure s-band start, a gap the paper does not discuss.
- The 0.8 and 1.0 scaling results have no data shown (B-05); the "timing mismatch" explanation is untested and a global factor does not fit all three values (B-06).
- Fpop is a weak measure of agreement (B-09).
- Residual-detuning check, ramp-back duration, inhomogeneity and reduced AOM effects are asserted without data (A-05, B-11, B-14, C-05).
- Axial energies sit 1–5 ER above theory, and "12 ER" is the model's start, not a measurement (B-16).
- Rapid higher-band loading of degenerate fermions has a precedent with a quench of typically 100 µs (D-02).
- Cosmetic: [18] does not make the quasimomentum-spread point it is co-cited for (D-03); the introduction says "approximately 60 µs" where the results say 54 µs; reference [41] is garbled.
- The preparation is described as s = 8 over 230 ms in the text and as 0.2 V0 with other ramp times in Fig. 1(b).

## 6. References

Four references were read as preprints. [24] supports the approach and the loading challenge but predicts much higher efficiencies with a different initial state (C-001). [18] shows rapid band loading of degenerate fermions; it does not discuss the control difficulty it is co-cited for (C-002). [40] rescales a theory time axis, not a control sequence (C-003). [36] supports the band-mapping approach and shows that magnetic curvature affects the expansion (C-004).

## 7. Methods

The model is clearly written and its STA part reproduces. The gaps are: no lattice-depth or pulse-shape calibration; fit-only error bars; an unexplained momentum-scale value; no run without the phase step; a weak agreement metric; unstated optimization bounds; data on request and no code. See 05_methods.md.

## 8. What would settle the open questions

The first two would resolve the Major findings.

1. Release the Fig. 4 simulation code, parameters and time grid, with a measured lattice depth.
2. Extend the hold to about 100 µs.
3. Show pulse and phase-step traces, and replot Fig. 3(c) for the sequence run.
4. Show profiles and fits for scaling factors 0.8 and 1.0, and a run with no phase step.
5. State the optimization bounds, the initial fractions used, and the TOF momentum calibration.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: STA transfer from s to p | established |
| B-04: 45.1% p at 54 µs | established |
| B-07: loading dynamics described by the model | established |
| B-18: rapid preparation below 100 µs | established |
| C-01: V-shaped pattern | established |
| C-02: five band fractions oscillate | established in part |
| C-03: oscillations consistent with the model | established in part |
| C-07: dynamics from interband coherences | established |
| D-01: phase-controlled approach | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample preparation | 1 | Supported | none | Medium |
| A-02 | lattice spacing and recoil | 1 | Supported | none | High |
| A-03 | interaction suppressed at 528 G | 1 | Supported | none | High |
| A-04 | phase step 0.57 rad | 1 | Supported | none | High |
| A-05 | detuning verified | 1 | Unsupported | Minor | High |
| A-06 | Δ calibration | 1 | Contradicted | Minor | High |
| A-07 | initial s fraction | 1 | Supported | none | Medium |
| A-08 | initial density operator | 1 | Contradicted | Minor | High |
| B-01 | STA transfer | 2 | Supported | none | High |
| B-02 | sequence maximizes p | 2 | Partially Supported | Minor | Medium |
| B-03 | model maximum 51% | 1 | Supported | none | High |
| B-04 | 45.1% at 54 µs | 2 | Supported | none | Medium |
| B-05 | three scaling factors | 1 | Unsupported | Minor | High |
| B-06 | timing-mismatch correction | 2 | Unsupported | Minor | Medium |
| B-07 | loading dynamics described | 2 | Supported | none | Medium |
| B-08 | Fig. 3(c) curves | 1 | Partially Supported | Minor | High |
| B-09 | overlap above 96% | 1 | Partially Supported | Minor | High |
| B-10 | s fraction 21.6% | 1 | Supported | none | Medium |
| B-11 | ramp preserves populations | 1 | Unsupported | Minor | Medium |
| B-12 | s–d redistribution | 1 | Supported | none | High |
| B-13 | p jump after phase step | 1 | Supported | none | High |
| B-14 | inhomogeneity may contribute | 1 | Unsupported | Minor | Medium |
| B-15 | no radial heating | 1 | Supported | none | High |
| B-16 | axial energy 12 to 32 ER | 1 | Partially Supported | Minor | High |
| B-17 | bimodal profile | 1 | Supported | none | Medium |
| B-18 | rapid preparation | 2 | Supported | none | High |
| C-01 | V-shaped pattern | 1 | Supported | none | High |
| C-02 | fractions oscillate | 2 | Partially Supported | Major | Medium |
| C-03 | consistent with model | 2 | Partially Supported | Major | High |
| C-04 | overlap above 94% | 2 | Contradicted | Major | High |
| C-05 | smaller switching effect | 1 | Unsupported | Minor | Medium |
| C-06 | model mechanism | 1 | Supported | none | High |
| C-07 | interband coherences | 2 | Supported | none | Medium |
| D-01 | approach established | 2 | Supported | none | Medium |
| D-02 | remains a challenge | 2 | Partially Supported | Minor | Medium |
| D-03 | STA challenge citation | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yu et al., theory of STA loading (paper's [24]) | full_text (preprint) | confirmed |
| C-002 | Hachmann et al., PRL 127, 033201 ([18]) | full_text (preprint) | confirmed |
| C-003 | Pertot et al., PRL 113, 170403 ([40]) | full_text (preprint) | confirmed |
| C-004 | Gong et al., PRA 107, 053321 ([36]) | full_text (preprint) | confirmed |
| C-005 | Pegahan et al., zero-crossing measurement | full_text (preprint) | confirmed |
| C-006 | Köhl et al., PRL 94, 080403 ([39]) | full_text (preprint) | confirmed |
| C-007 | Hecker Denschlag et al., J. Phys. B 35, 3095 | full_text (preprint) | confirmed |
| C-008 | Zhou et al., NJP 20, 055005 ([14]) | full_text (preprint) | confirmed |
| C-009 | Liu et al., preparation description ([35]) | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- The record of [35] (C-009) as a journal article is taken from the paper's reference list.
- All outside sources were read as arXiv preprints, not in their published form; several were searched for specific passages rather than read end to end.
- No raw data or code is available. Plot values were digitized from the figures (about ±0.5 point).
- The recalculation is the reviewer's own implementation; the initial state used in it was inferred from Fig. 3(c). It assumes the plotted time axes mean what their labels and the text say.
- The paper's other references were not checked beyond record lookups for a few.
- Phase 7 was done by a separate agent of the same model.
