# Review of "Evidence for an effective gauge field in flakes of superconducting 4Hb-TaS2"

| | |
|---|---|
| Paper | arXiv:2610.39979v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that exfoliated 4Hb-TaS2 flakes, field-cooled from above T* = 3.6 K, keep a remanent signal in their Meissner screening, about 10% of the response to an equal applied field, and argues that this points to an effective gauge field from a hidden electronic phase. The observation is well supported: a zero-field-cooled control, matching profiles, and hysteresis that survives cycles above Tc and vanishes at 3.6 K. Trapped vortices in the flake do not explain it. The argument against ordinary magnetism from the spatial profile is not established as presented: the model curves are not the measured quantity, the screening limit invoked is not met, and the finite-height curve for the magnetized case (Fig. S7f) leaves out the magnetization's own current. A calculation made for this review suggests the authors' conclusion about shape may still hold for a uniform magnetization if the sensor is close to the flake, but the height is not given. A simpler argument from the same data (no signal above Tc) does exclude a magnetization that is the same above and below Tc, but not one that appears below Tc. The most important reason for caution about "effective gauge field" is that no measurement shown separates it from the remaining alternatives.

**In plain language.** Thin flakes of this superconductor seem to remember a magnetic field they were cooled in, and the measurements showing this look sound. The paper says the memory is not ordinary magnetism because of the shape of the magnetic pattern it makes. The calculations offered do not show that, although a corrected calculation might. The unusual explanation remains possible, but it has not been singled out.

## 2. What the paper establishes

- Field cooling leaves a remanent screening signal; applying and removing the same field below Tc leaves none (B-01, B-02, B-03).
- The signal shows no resolved vortices, has the sign opposite to trapped flux, and follows the shape of the Meissner response (B-04, B-06, B-10, B-11, E-01).
- It survives warming above Tc and recooling in zero field, seen in the zero-training-field points of the loops (B-05).
- The memory is linear plus hysteretic in the training field, the hysteresis vanishing near 3.6 K (C-01, C-02, C-03, C-05).
- A larger flake shows vortex memory again (B-13).
- The flux-to-field calibration is shown and the derived slope agrees with the plotted data (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The paper's profile calculations do not show that magnetization is excluded (D-01, D-02, D-03, D-06, D-07, D-09)

Fig. 3b, e and h plot the field **inside an infinite cylinder**; Fig. 3c, f and i plot the flux **above a thin flake**, with any uniform field removed. In b the field is zero at the centre and largest at the edge; in c the signal is largest at the centre. The stated agreement (D-01) and disagreement (D-03) therefore compare different quantities. The only finite-height calculation, Fig. S7c and f, assumes a height of one penetration depth, not a measured one (D-06).

![Fig. S7c and S7f of the paper](figures/s7_c_f.png)

*S7.2 states that the current summed here is j_SC, the superconducting current alone. Panel f is reproduced by the screening current of the magnetized case without the magnetization's bound current; with it, the curve is near zero at the centre with sharp features of both signs at the edge (05_methods, Topic 4). Panel f resembles panel c minus the applied field because both are fields of screening currents. From Supplementary Fig. S7 of Gur et al., arXiv:2610.39979v1, CC BY 4.0; cropped to panels c and f and resized.*

So the paper has no finite-height calculation of a magnetized sample, and "qualitatively distinct" profiles (D-02) hold only in a narrower form. A disc model made for this review, with both currents, finds edge-weighted magnetization profiles when the sensor is close compared with the radius, and nearly the applied-field shape when the height reaches the radius. For the Fig. 3 flake (R ≈ 12 µm) it gives an edge-weighted profile, unlike the data, for heights up to about 6 µm. The paper does not give the height. The additivity relation, Eq. (1), holds for any static source and cannot discriminate (D-09).

What survives (D-07): Fig. 3f shows at most 0.5 mΦ0 above Tc against about 60 mΦ0 below. A static magnetization unchanged through Tc is excluded by about two orders of magnitude, assuming comparable scan conditions and that Fig. 3f was taken below T* (its temperature is not stated). Magnetization that develops or is amplified below Tc, which is what the cited proposals of Liu et al. [C-002] and Levitan et al. [C-003] discuss, is not excluded by this.

**To resolve:** give the sensor height and compute B_z there (bound plus screening currents) for a thin film of each flake's outline, for an effective field and for a magnetization setting in below Tc, and fit both to the same profiles.

#### I-2: The screening limit used to dismiss thickness effects is not met (D-04, D-05)

S7.3 requires R‖/4π ≫ λp = 2.5 µm. The Fig. 3 flake is about 23 µm wide, so R/4π ≈ 0.9 µm. Eq. (22) then keeps 70–90% of the unscreened signal instead of nearly cancelling it, and the disc model keeps 61–93%. The same model suggests that screening does not by itself give a uniform magnetization the applied-field shape, so the conclusion may survive a correct calculation. **To resolve:** solve the thin-film problem numerically for the real outlines.

#### I-3: An effective gauge field is consistent with the data but not singled out (E-02)

The observables are one: a training-field-selected remanence with Meissner shape. A small real field at the sample would produce it, and magnetization arising below Tc has not been modelled correctly in the paper. The first is argued against by an NbSe2 reference flake in the earlier study of the same material [C-001] (field-cooled at 0.25 Oe), which this paper neither repeats nor mentions; training here reaches about 4 Oe, and the paper does not say whether the set-up is the same. **To resolve:** a reference superconducting flake on the same chip through the same protocol, plus I-1. The narrower statement the data support is that the flakes behave, after training above Tc, as if a small field acted on the condensate.

## 4. Minor and cosmetic points

- The reason given for the absence of vortices (small λ compared with the flake) is not what limits trapping; width does. The thin-strip estimate [C-007] predicts trapping at 1.5–2 G that the data do not show (A-02).
- λ and thickness are asserted (A-05).
- 0.12 ± 0.002 is the scatter of line cuts from one data set, and rounds to 0.003 (B-07). The five-flake average has no data shown (B-08).
- Fig. S3 varies the waiting time with the field on; it does not test stability after training (B-12).
- No loop at 3.49 K, only a branch (C-04). "Temperature hysteresis" is not shown, and hysteresis alone does not demonstrate the interpretation (C-06).
- The sign of the flux excludes only a magnetization parallel to the training field (D-08).
- No thermodynamic measurement is shown (E-03); exclusion of flux trapped outside the flake leans on earlier work (E-04).
- Fig. 1e caption calls the dashed curve the remanent flux; it is the 4 − 5 difference. Signs in Figs. S2 and S4 differ from Fig. 1. S4 gives 13 of 38 vortices (0.34, against 0.11) and 2 vortices remain above T*, without comment. "Supplementary Section S5" and "<link>" are unfinished references. Eq. (15) has no radial step.

## 6. References

[20] supports its uses (read as arXiv v1; it carries an Author Correction whose text was not opened) and contains the apparatus control the paper omits. [26], [27], [30]–[32] propose what they are cited for; [27] notes its own mechanism seems too weak for the observed size. Background references were not read.

## 7. Methods

Sound: ZFC and 2 K field-cycling nulls, common colour scales, a shown linear calibration, loops with zero-training-field points. Gaps: sensor height and flake dimensions unstated; no reference superconductor; model curves not forward-modelled to the measurement (Fig. S7f omits the bound current); no repeat-cycle uncertainties; data on request and no code.

## 8. What would settle the open questions

1. Reference superconductor on the same chip through the same training protocol.
2. Forward model at the measured height for effective field and below-Tc magnetization, on flakes of several sizes. (1 and 2 together resolve the major findings.)
3. A sample table: width, thickness, training field, ratio with repeat spread.
4. Retention test with the field off; full loops at one maximum field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: field-cooled training leaves a remanent response | established |
| B-04: memory persists in the vortex-free Meissner regime | established |
| B-11: it is a proportional modification of the Meissner response | established |
| E-01: trapped vortices ruled out | established |
| D-07: profile inconsistent with weak magnetism | established in part |
| E-02: evidence for an effective gauge field | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Previous experiments showed that magnetic memory can be encoded… | 1 | Supported | none | High |
| A-02 | In these samples, the London penetration depth remains small… | 2 | Partially Supported | Minor | Medium |
| A-03 | achieving fields as small as 5–10 mG near the… | 1 | Supported | none | Medium |
| A-04 | This mapping assigns to each measured ΔΦrem the external… | 1 | Supported | none | Medium |
| A-05 | The penetration depth in our system is λ≈500 nm,… | 1 | Unsupported | Minor | High |
| B-01 | After zero-field cooling (ZFC) from above T* through Tc… | 1 | Supported | none | High |
| B-02 | once the field is removed, no remanent flux signal… | 1 | Supported | none | High |
| B-03 | when the flake is trained by field cooling through… | 2 | Supported | none | High |
| B-04 | magnetic memory persists in the vortex-free Meissner regime of… | 2 | Supported | none | Medium |
| B-05 | A flake trained by an external field exhibits a… | 2 | Supported | none | Medium |
| B-06 | Note that the remanent flux measured on the flake… | 2 | Supported | none | Medium |
| B-07 | Repeating this analysis for multiple line profiles across a… | 2 | Partially Supported | Minor | High |
| B-08 | Across five flakes, each measured under its respective training… | 2 | Unsupported | Minor | High |
| B-09 | These results are consistent with the spontaneous vortex density… | 1 | Supported | none | High |
| B-10 | The two profiles coincide over the entire scan, demonstrating… | 2 | Supported | none | High |
| B-11 | the magnetic memory does not generate a distinct flux… | 2 | Supported | none | High |
| B-12 | We further confirm that the memory is stable in… | 1 | Unsupported | Minor | High |
| B-13 | by increasing the flake size (see Supplementary Fig. S4),… | 1 | Supported | none | Medium |
| C-01 | there is an approximately linear dependence of the remanent… | 2 | Supported | none | High |
| C-02 | Superimposed on this linear response is a hysteretic component… | 2 | Supported | none | High |
| C-03 | The coercive field decreases monotonically with increasing temperature and… | 2 | Supported | none | Medium |
| C-04 | with increasing Tcycle the loop area decreases continuously and… | 1 | Partially Supported | Minor | High |
| C-05 | The disappearance of hysteresis at T* demonstrates that the… | 2 | Supported | none | Medium |
| C-06 | The memory displays pronounced hysteresis under both temperature and… | 2 | Partially Supported | Minor | Medium |
| D-01 | The calculation reproduces the measured zero-field-cooled in-field response, with… | 2 | Unsupported | Major | High |
| D-02 | magnetization-induced fields generally produce spatial profiles that are qualitatively… | 2 | Partially Supported | Major | Medium |
| D-03 | the calculated flux distributions are qualitatively inconsistent with the… | 2 | Unsupported | Major | High |
| D-04 | In our samples, the lateral dimensions are much larger… | 2 | Contradicted | Major | Medium |
| D-05 | finite-thickness corrections do not qualitatively alter the spatial structure… | 2 | Unsupported | Major | Medium |
| D-06 | the discrepancy between the theory of static internal magnetization… | 2 | Unsupported | Major | High |
| D-07 | the spatial profile of the flux generated by trained… | 3 | Partially Supported | Major | Medium |
| D-08 | Another inconsistency between the measurements and the internal magnetization… | 2 | Partially Supported | Minor | Medium |
| D-09 | Taken together, the spatial profile and the additivity relation,… | 3 | Partially Supported | Major | High |
| E-01 | Our results rule out explanations based on trapped vortices.… | 2 | Supported | none | High |
| E-02 | Evidence for an effective gauge field in flakes of… | 3 | Partially Supported | Major | Medium |
| E-03 | while remaining below the sensitivity of conventional magnetic and… | 2 | Partially Supported | Minor | Medium |
| E-04 | this identifies the effect as a property of an… | 2 | Partially Supported | Minor | Medium |
| E-05 | Related proposals for 4Hb-TaS2 invoke fractionalized or topologically nontrivial… | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Persky et al., Nature 2022 | full_text | confirmed |
| C-002 | Liu et al., Phys. Rev. B 2024 | full_text | confirmed |
| C-003 | Levitan et al., npj Quantum Mater. 2025 | full_text | confirmed |
| C-004 | König, Phys. Rev. Research 2024 | full_text | confirmed |
| C-005 | Lin, Phys. Rev. Research 2024 | full_text | confirmed |
| C-006 | Luo and Chen, Quantum Frontiers 2024 | full_text | confirmed |
| C-007 | Kuit et al., Phys. Rev. B 2008 | full_text | confirmed |
| C-008 | Persky et al., Author Correction 2023 | metadata | unverified |

## Appendix C: Limits of this review

All outside sources were read as arXiv preprints, not published versions. The correction to [20] was not opened. Background references, including Pearl 1964, were not read. Raw data and code were not available. Values read from plots carry the reading uncertainty given in 00_extraction. The disc calculation is for circular films with λp = 2.5 µm and no pickup averaging; it compares shapes qualitatively with the data and is not a fit.
