# Review of "Angle dependent hysteretic magnetotransport in MnBi2Te4 nanoflakes"

| | |
|---|---|
| Paper | arXiv:2604.12702v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports multi-step hysteresis in the magnetoresistance of exfoliated MnBi2Te4 flakes, says it peaks at 17-18 nm and at a field tilt near 30°, excludes surface magnetism and bulk metamagnetic transitions, and proposes domain-wall pinning. The loops themselves and the 30° maximum in the 17 nm device stand. The thickness maximum does not: integrating the resistance curves drawn in the paper's Fig. 1c gives about 6, 2400 and 26000 Ω·T at 20, 17 and 13 nm, so the area the paper defines grows on thinning, whereas Fig. 2a shows about 65, 380 and 120 Ω·T. (Divided by each device's own field-induced resistance change, a normalization the paper does not state, the middle device would be highest.) This is the most important finding, because the exclusion of surface magnetism and part of the exclusion of metamagnetic transitions rest on that maximum. The domain-wall mechanism remains an untested candidate.

**In plain language.** The authors measured how the electrical resistance of very thin magnetic crystals depends on whether a magnetic field is being raised or lowered. That dependence is real in the thin samples. However, measured the way the paper says it measured it, the paper's own graphs show it is largest in the thinnest sample, not in the middle one as stated. It would be largest in the middle one only if compared with how much each sample's resistance changes overall, which the paper does not say it did. Several explanations the paper rules out are still possible.

## 2. What the paper establishes

- Two-branch, multi-step magnetoresistance loops in the thinner devices, evolving with temperature (E-01, Figs. 1c, 2b, 3a).
- In D3 the loop area against field angle is largest near 30° and falls at large tilt; reproduced from the Fig. 3a curves (C-02, C-03). The closure field rises with tilt (C-01) and Fig. 3d shows the stated trends of the three fields (C-04).
- Metallic-then-upturn R(T) in D1 and D2 and insulating R(T) in D3 and D4 (A-04, A-05); thickness of the four devices by AFM (A-02).
- A quantized h/2e² Hall plateau with vanishing Rxx in the 13 nm device, as expected for a C = 2 Chern insulator [C-003] (B-04).
- Angle sweeps in both directions at eight fields show history dependence and large departures from cos²θ at 2-6 T that are gone at 8 T (D-03, D-05). This is a useful data set.

## 3. Main problems

### 3.1 Critical

#### I-1: The thickness maximum is not borne out by the paper's own curves (B-05, B-06, B-07, E-02)

The curves in Fig. 1c are vector drawings, so their coordinates can be read directly. The integral of the difference between the two Rxx branches over ±11.9 T is 5.6 Ω·T (D2, 20 nm), 2.36×10³ (D3, 17 nm) and 2.60×10⁴ (D4, 13 nm). The largest branch separations are 4 Ω, 475 Ω and 3.9 kΩ. Dividing by each device's mean resistance leaves the order unchanged (0.0016, 0.40, 1.8 T), as does restricting to |B| < 3 T. Fig. 2a shows about 65, 380 and 120 Ω·T: ratios to Fig. 1c of about 12, 0.16 and 0.005, which no common unit or geometry factor explains. The two D3 curves are corroborated: the 0° traces of Fig. 3a are the same loop in resistivity units. The Hall branches integrate to 2.0×10², 2.8×10³ and 5.8×10³ Ω·T, so in the paper's units the statement that Rxy follows the Rxx trend does not hold either (B-07).

The strongest reply from the same curves: dividing each area by that device's own resistance range gives 1.1, 1.7 and 0.87 T for Rxx and 0.28, 2.5 and 0.23 T for Ryx, both highest in D3. The paper states no such normalization, defines A as an unnormalized integral in Ω·T, and Fig. 2a does not have these ratios. The 17-18 nm maximum as claimed is therefore contradicted (B-05, B-06); a weaker, differently defined maximum among three single flakes is not excluded. The exclusion of surface magnetism built on the claimed maximum is not established (E-02). The second premise of that argument, that a surface effect must grow monotonically, is also not argued; surface-related hysteresis is reported in even-layer flakes of this material [C-008].

Fig. 2a could rest on data or a normalization that Fig. 1c does not show. The paper states no normalization and no window limits, lists 14 thicknesses while describing four devices, and gives no layer numbers.

![Rxx branches of D2, D3 and D4 redrawn from Fig. 1c, with their absolute differences](figures/fig1c_areas.png)

*Left: the two Rxx branches of each device, each on its own vertical scale. Right: their absolute difference on one common scale. From Fig. 1c of Das and Mukhopadhyay, arXiv:2604.12702v1 (CC0 1.0); redrawn from the vector paths, converted from h/e² to Ω, differences and areas added.*

*What would resolve it:* the raw sweeps of all devices, the window and normalization used for Fig. 2a, and the analysis script.

#### I-2: Bulk metamagnetic transitions are not excluded (E-03, C-06, C-07, C-05)

The exclusion rests on thickness dependence and on the angle dependence of the intervals between closure fields. The first fails with I-1, and the statement that such transitions are nearly thickness independent is unsupported, since spin-flop and coercive fields of flakes up to 9 layers depend on layer number and parity [C-008] (C-07). For the second, every plotted quantity is monotonic in angle or flat: ΔBc32 stays at 4.4-4.6 T up to 60° and is lower only at 75° (2.5 T, with about ±0.9 T per interval), so it does not show a trend opposite to ΔBc21 in the sense needed (C-05, C-06). The 0° closure fields, 1.95 and 2.83 T, lie near reported surface spin-flop fields of about 1.85 and 3.1 T in bulk crystals [C-009], and the bulk spin flop is near 3.5 T [C-010]. Those surface transitions showed no up-down hysteresis in that study [C-009], so this resemblance of field values is a lead to test, not an identification.

*What would resolve it:* a layer-resolved (linear-chain) calculation of the transition fields against angle for the measured layer number, or magnetometry on the same flakes.

### 3.2 Major

#### I-3: The angular analysis does not support its conclusions (D-01, D-04, D-06)

Fitting a + b cos²θ to each ρxx sweep of Fig. 4a gives RMS residuals of 0.04-0.77 mΩ·cm, about 4 to 30 times the values of Fig. 5 and with a flat top from 2 to 5 T instead of a peak at 3-4 T (D-04). The Hall CW-CCW values of Fig. 4b (peak 1.57 mΩ·cm at 3 T) also do not match Fig. 5 (peak 0.33 at 4 T). The fit function is not stated, so a different definition might account for part of this. The cos²θ law is not the prediction for coherent rotation below saturation, where the moments do not follow the field (D-01), and coherent rotation with anisotropy can be hysteretic [C-011], so the CW-CCW separation does not exclude it (D-06).

*What would resolve it:* the fit code, and a macrospin or linear-chain simulation of both sweep directions.

#### I-4: Domain-wall pinning is one untested candidate (E-06, E-07, E-08)

No measurement isolates domain walls. The imaging sources show walls in bulk crystals and epitaxial films [C-005] [C-006] [C-007]; one reports weak pinning [C-006]. The thickness-optimum argument names no length scale and targets a maximum that I-1 removes; the angle narrative has no calculation. The abstract's "possibly" is fair; the conclusion's "most consistently explained" is stronger than the evidence.

*What would resolve it:* field-dependent imaging of one of these flakes, or minor-loop and relaxation measurements compared with a layer-resolved model.

#### I-5: Artefacts and other variables are not excluded (E-05, E-10)

Temperature and angle dependence make a magnetic origin likely in D3. No sweep rate or repeated loop is shown, and the D4 branches are offset by about 0.3 T at 5-8 T, which looks like a lag (E-05). That thinner flakes show more absolute hysteresis is visible (not so relative to each device's resistance range, where D4 is lowest), but with one device per thickness and unknown layer parity, geometry and disorder, thickness is not isolated as the driver (E-10).

*What would resolve it:* loops at two sweep rates; several flakes per layer number with normalized areas.

## 4. Minor and cosmetic points

- A-01: D1 is "postpatterned" in the Fig. 1 caption, against the methods.
- A-03: symmetrization of two-branch data is not described and no raw data are shown.
- A-04 (note): D1's 2 K resistance differs by a factor of about 27 between Fig. 1b and Fig. 1c, and D4's by about 1.7.
- A-06: Néel temperatures given to 0.1 K with no criterion.
- B-01: only one sweep per channel is drawn for D1, so its reversibility is not shown.
- B-02: the surface origin of D1's linear MR is not shown; the co-cited sources give a thicker-flake result [C-001] and a different mechanism [C-002].
- B-03 (cosmetic): the D4 plateau is h/2e² (C = 2), not "half-quantized".
- B-08: at 25 K only one curve is drawn.
- D-02: ρxx at 7 and 8 T has one sweep direction; at 7 T it is not cos²θ-like.
- D-07: Fig. 4 resolves no common maximum at one field.
- E-04: repeated sweeps are asserted, not shown.
- E-09: the imaging studies show domains, not this pinning scenario.
- E-11: sensitivity to magnetic history is shown, not to inhomogeneity specifically.
- C-02 (note): Fig. 3c exceeds the areas implied by Fig. 3a by 1.3-1.7 times at 45-75° relative to 0°; the 30° maximum is unaffected.

## 6. References

All 36 records match their DOIs. Of those read for content: [32] supports the Chern-insulator reading; [33] reports C = 1 and C = 0, not two edge states; [30] and [31] support linear MR but not its surface origin in D1 ([31] read as abstract); [34]-[36] show domains in other kinds of sample and do not show the proposed pinning scenario. Work a reader would expect: odd-even layer effects [C-008], surface spin flop [C-009], bulk spin flop [C-010].

## 7. Methods

Sound: AFM thickness for the four devices; a temperature series; angle sweeps in both directions; a wide angle series on one device. Gaps: area normalization and window; undescribed devices and no layer numbers; disagreement between Figs. 1b and 1c; no fit definition for Fig. 5; no sweep rate, repeats or raw data; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Raw up and down sweeps for all 14 devices, with geometry, window, normalization and code for Fig. 2a.
2. A layer-resolved model of transition fields and loops against thickness and angle, compared with Figs. 3a and 3d.
3. Layer number and parity of each flake, with several flakes per value.
4. Sweep-rate and repeat tests, and both directions in the D1 and 25 K nulls.
5. The Fig. 5 fit definition and a coherent-rotation simulation.
6. Field-dependent domain imaging on a measured flake.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: multi-step hysteresis is observed | established |
| B-05: maximum at 17-18 nm, non-monotonic in thickness | contradicted (for the area the paper defines) |
| C-02: angular anisotropy with maximum near 30° | established |
| E-02: surface-dominated magnetism ruled out | not established |
| E-03: bulk metamagnetic transitions ruled out | not established |
| E-06: domain-wall pinning most consistently explains it | established in part |
| E-10: reduced dimensionality is a key driver | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Electrode fabrication | 1 | Partially Supported | Minor | High |
| A-02 | AFM thickness | 1 | Supported | none | High |
| A-03 | Symmetrization | 1 | Cannot Evaluate | Minor | High |
| A-04 | Temperature dependence of D1 and D2 | 1 | Supported | none | High |
| A-05 | D3 and D4 insulating | 1 | Supported | none | High |
| A-06 | Neel temperatures from Fig. 1b | 1 | Partially Supported | Minor | Medium |
| B-01 | D1 reversible | 1 | Unsupported | Minor | High |
| B-02 | Linear MR of D1 and its origin | 2 | Partially Supported | Minor | Medium |
| B-03 | D4 Hall plateau | 1 | Partially Supported | Cosmetic | High |
| B-04 | C = 2 Chern insulator | 2 | Supported | none | High |
| B-05 | Non-monotonic thickness dependence | 2 | Contradicted | Critical | Medium |
| B-06 | Hysteresis areas of Fig. 2a | 1 | Contradicted | Major | High |
| B-07 | Rxy follows the same trend | 1 | Contradicted | Major | Medium |
| B-08 | Temperature dependence | 1 | Partially Supported | Minor | High |
| C-01 | Loops broaden on tilting | 1 | Supported | none | Medium |
| C-02 | Maximum hysteresis near 30 degrees | 2 | Supported | none | High |
| C-03 | Suppression at large angle | 1 | Supported | none | High |
| C-04 | Angle dependence of the critical fields | 2 | Supported | none | Medium |
| C-05 | Opposite trend of the two intervals | 2 | Partially Supported | Major | High |
| C-06 | Intervals exclude coherent rotation and metamagnetism | 2 | Unsupported | Major | High |
| C-07 | Metamagnetic transitions would be thickness independent | 2 | Unsupported | Major | Medium |
| D-01 | cos2 θ as the coherent-rotation reference | 2 | Unsupported | Major | High |
| D-02 | Reversibility and cos2 form at high field | 1 | Partially Supported | Minor | High |
| D-03 | Deviations at intermediate field | 1 | Supported | none | High |
| D-04 | The Fig. 5 deviation values | 1 | Contradicted | Major | Medium |
| D-05 | CW-CCW separation | 1 | Supported | none | High |
| D-06 | Angular hysteresis excludes coherent rotation | 2 | Unsupported | Major | Medium |
| D-07 | Common maximum of the two angular measures | 2 | Partially Supported | Minor | Medium |
| E-01 | Multi-step hysteresis observed | 2 | Supported | none | High |
| E-02 | Surface magnetism ruled out | 2 | Unsupported | Critical | Medium |
| E-03 | Bulk metamagnetic transitions ruled out | 2 | Unsupported | Critical | Medium |
| E-04 | Reproducible across devices and sweeps | 1 | Unsupported | Minor | High |
| E-05 | Hysteresis is intrinsic | 2 | Partially Supported | Major | Medium |
| E-06 | Domain-wall nucleation and pinning | 2 | Partially Supported | Major | High |
| E-07 | Thickness optimum of pinning | 2 | Unsupported | Major | Medium |
| E-08 | Angle dependence from wall motion | 2 | Unsupported | Major | High |
| E-09 | Consistency with imaging studies | 1 | Partially Supported | Minor | High |
| E-10 | Reduced dimensionality drives irreversibility | 2 | Partially Supported | Major | Medium |
| E-11 | Transport as a probe of inhomogeneity | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Lei et al., doi:10.1103/PhysRevB.102.235431 | full_text | confirmed |
| C-002 | P.-F. Zhu et al., doi:10.1103/PhysRevB.101.075425 | abstract | confirmed |
| C-003 | J. Ge et al., doi:10.1103/PhysRevB.105.L201404 | full_text | confirmed |
| C-004 | C. Liu et al., doi:10.1038/s41563-019-0573-3 | full_text | confirmed |
| C-005 | M. G. Kim et al., doi:10.3390/ma18235337 | full_text | confirmed |
| C-006 | P. M. Sass et al., doi:10.1021/acs.nanolett.0c00114 | full_text | confirmed |
| C-007 | Y. Shi et al., doi:10.1103/PhysRevMaterials.8.124202 | full_text | confirmed |
| C-008 | S. Yang et al., doi:10.1103/PhysRevX.11.011003 | full_text | corrected |
| C-009 | P. M. Sass et al., doi:10.1103/PhysRevLett.125.037201 | full_text | corrected |
| C-010 | J.-Q. Yan et al., doi:10.1103/PhysRevMaterials.3.064202 | full_text | confirmed |
| C-011 | E. C. Stoner and E. P. Wohlfarth et al., doi:10.1098/rsta.1948.0007 | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data or supplementary material exist for this version. Areas and RMS values computed here come from the coordinates of the drawn vector curves and assume the drawn lines are the measured points and that axis labels and scale bars are correct.
- The thickness finding depends on using the paper's stated, unnormalized area; see I-1 for the one normalization found that reorders the devices.
- Fig. 5 was read from the image; its fit definition is unknown.
- [C-002] and [C-011] were read as abstracts only; open copies were not found. The other sources were read as arXiv preprints, not the published versions, and only the passages relevant to the points made.
- References [1]-[29] were checked as records only.
- Human check: none.
