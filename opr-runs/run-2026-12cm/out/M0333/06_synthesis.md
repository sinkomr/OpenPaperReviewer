# Review of "Persistence dependent Upstream Rheotaxis in Chemically Active droplets"

| | |
|---|---|
| Paper | arXiv:2612.03739, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports experiments on 5CB droplets swimming in surfactant solution under flow in a 500 µm square capillary, and argues that a persistence number Pr decides how they respond. The observations are largely clear: small droplets in 6 wt% surfactant (Pr about 3.5) swim upstream robustly; large ones (Pr about 1) and glycerol-thickened ones (Pr about 0.4) mostly drift downstream; very persistent droplets at 1.5 wt% split between upstream and downstream motion within the observation window. The attribution to persistence is weaker. Pr changes together with droplet size, speed, viscosity and swimming mode, and size alone changes the flow a wall-resting droplet meets. The claimed initial-orientation dependence is a finite-time effect on the paper's own evidence, and the pusher-to-puller argument is not supported by the theory it cites. No finding removes a headline claim entirely; several need narrowing.

**In plain language.** Tiny oil droplets that swim by themselves can sometimes swim against a current. The experiments show that which droplets do this differs a lot between droplet sizes and liquids. They do not yet show that how straight a droplet swims is the reason. Some of the numbers and the explanation of the mechanism need more work.

## 2. What the paper establishes

- Quiescent behaviour: curling to jittery tracks at 6 wt% with growing size, nearly straight tracks at 1.5 wt% and with PEO, jittery tracks with glycerol (A-01, A-02, A-08); Pr falls from about 4.4 to 0.6 with size at 6 wt% (A-05); the persistence trend agrees with earlier work (A-07).
- Robust upstream rheotaxis of 50–65 µm droplets at 6 wt%, with direct observations of turning (C-05).
- Downstream drift of low-Pr classes at modest flow and of all classes at high flow (B-03, B-14, C-02, C-04, C-09).
- At 1.5 wt%: two-peaked velocity-direction distributions, larger droplets keeping upstream motion at higher flow, and slow turning (B-04, B-09, B-10, B-12).
- Oscillation wavelength shortening with flow (D-05); flow vorticity as a known cause of wall departure (D-02); the measured shift of β with surfactant, one droplet each (D-08).
- Done well: size-resolved orientation distributions at five flow rates, long tracking by moving the stage, three ways of changing persistence, direct flow-field imaging, and the paper's own statement that the orientation dependence may come from finite observation time.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Persistence is not isolated as the control parameter (C-01, C-08, E-03)

Pr is never changed by itself. Within 6 wt% it is a proxy for size; between chemistries the speed, wake, viscosity (about 40-fold for glycerol [C-011]) and squirmer parameter change too. Droplets denser than the solution sediment [C-003]. For a droplet on the floor of the 500 µm square duct, the flow at its centre is 0.45 of the mean for a 50 µm droplet and 0.99 for a 125 µm one (series solution of duct flow; the droplet height was not measured). So at equal λ the large low-Pr droplets may meet about twice the flow of the small ones, in the same direction as the effect assigned to Pr. No timescale is computed to test the proposed competition. What stands: the response differs strongly between the classes studied. Resolving it needs matched size and local flow at different Pr.

#### I-2: Initial-orientation dependence (B-05, B-06, B-11)

No initial orientations are recorded. Fig. 4(b) shows two droplets at 1.5 wt% travelling downstream for minutes and then swimming upstream, and the text says most long-tracked droplets reoriented. So "only those initially aligned against the imposed flow" migrate upstream is contradicted by the paper's data, and the abstract's version holds only within a finite window, a caveat that the abstract and conclusion omit. The two-peaked distributions are histograms of velocity direction pooled over time and cannot show dependence on initial angle. Tracking fraction upstream against time, split by initial angle, would settle it.

#### I-3: Mechanism and swimming mode (D-07, D-09, E-01)

No chemical field or droplet orientation is measured under flow, and wall contact is not separated from the flow's effect, so the "weather-vane" realignment of the chemical field is a hypothesis; earlier droplet studies point to the wall [C-003] and to wall hydrodynamics with flow vorticity [C-002]. The argument that centreline swinging means a puller uses the single-wall, no-flow picture. The paper is right that the centreline is unstable for pushers, but the cited Poiseuille theory goes on to find the reverse of the paper's pattern: pushers swing stably about the centreline and pullers settle on it or tumble near a wall [C-001]; Dey et al. model their swinging droplet as a pusher [C-002], and the paper's 6 wt% droplets, measured as pushers in the quiescent cell, swing about the centre. The β = 0.11 puller value comes from one droplet in an imposed flow that was not subtracted, without uncertainty.

## 4. Minor and cosmetic points

- A-03: Table I and Fig. S1(a) disagree on sizes and several speeds.
- A-04: text says size and surfactant lower propulsion; the data show the opposite.
- A-06: "nearly two orders" in Pr rests on persistence times longer than the records.
- B-01, B-02: at 10 µL/h the largest droplets are split, and they do not turn upstream more at 20 µL/h.
- C-06, C-07: the diagram's λ is vf/v0, not a shear rate at the droplet, so call it a persistence–flow-speed map; how Pr and outcome classes were assigned to its points is not stated, and no points lie between Pr 4 and about 130.
- C-10: the high-Pr efficiency of 0.5 holds only if ⟨cos φ⟩ is averaged over upstream samples, as the text's ⟨cos φ⟩up suggests; with the stated all-orientation average it would be at most about 0.1. The plotted points mix the two. State one average and replot the Pr ≈ 2 points. "η ≈ 1" holds only in the lowest λ bin (0.91; 0.66 and 0.50 in the others). The ranking survives.
- B-07, B-08: "70%" and "most" have no counts.
- B-13: PEO behaviour shown at one flow rate.
- C-03: "unperturbed under weak flow" conflicts with the small and low-Pr classes.
- C-11, E-02, E-04, E-05, E-06, E-07: alignment comparison, reorientation-time attribution, "ideal model", novelty, design outlook and the contamination ranking need narrower wording or support.
- D-01, D-03, D-04, D-06: wall-following, chemical vorticity, the Type A/B classification and the comparison with Dey et al. are under-documented.
- E-08: ref. [38] concerns cross-stream drift, not an onset of upstream swimming.
- E-09 (cosmetic): ref. [25] does not support gravitaxis.
- Also: Fig. 10 caption swaps (a) and (b); Fig. S3 sizes (300–340 µm) differ from the text (250–350 µm); Fig. 1 caption uses ψ for φ; refs [13]/[34] and [23]/[27] are duplicates.

![Orientation distributions beside the plotted alignment](figures/fig5b_fig8b.png)

*C-10. Left: nearly equal peaks near 0° and 180° (cancelling on average over all angles). Right: the high-Pr red symbols near 0.9, reachable only with an upstream-only average. From Figs. 5(b) and 8(b) of Ashraf et al., arXiv:2612.03739v1, CC BY 4.0; cropped and placed side by side.*

## 6. References

[24] supports what is attributed to it. [31] supports wall departure by vorticity but not the pusher/puller reading. [29], [15], [38] and [25] support in part. [34] and [42] support. [11] could not be judged: the published version was refused and its preprint lacks the statement.

## 7. Methods

Persistence fitting is sound at 6 wt% and not at 1.5 wt%. Flow strength should be evaluated at the droplet's height. Orientation statistics are informative but need one averaging rule and counts. A no-wall or passive control is missing. The in-flow squirmer fit needs flow subtraction and replicates. Data are on request; no code is offered.

## 8. What would settle the open questions

1. Measure droplet height and the local flow, and compare different Pr at matched size and local flow. (I-1)
2. Track many 1.5 wt% droplets for 15 min or more; plot fraction upstream against time by initial angle, and record long quiescent tracks for τr. (I-2)
3. Tabulate every Fig. 7 point with its inputs and classification rule; recompute Fig. 8 with one stated average. (C-07, C-10)
4. Image the wake and fit flow-subtracted β on several droplets; add a density-matched control. (I-3)

There are no Critical findings. Items 1, 2 and 4 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: moderate persistence, robust upstream rheotaxis | established |
| C-04: low persistence, advected downstream even under weak flow | established |
| B-05: higher persistence, orientation-dependent outcome | established in part |
| C-01: persistence-dependent transition | established in part |
| C-08: behaviour captured by Pr–λ space | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Curling to jittery motion at 6 wt% | 1 | Supported | none | High |
| A-02 | Ballistic motion at 1.5 wt% | 1 | Supported | none | High |
| A-03 | Table I summarizes the measurements | 1 | Contradicted | Minor | High |
| A-04 | Fuel and size said to lower propulsion | 1 | Contradicted | Minor | High |
| A-05 | Pr falls with size at 6 wt% | 2 | Supported | none | High |
| A-06 | Surfactant changes Pr a hundredfold | 2 | Partially Supported | Minor | Medium |
| A-07 | Agreement with earlier persistence data | 1 | Supported | none | High |
| A-08 | PEO persistent, glycerol jittery | 1 | Supported | none | High |
| B-01 | Low flow at 6 wt%: small up, large down | 2 | Partially Supported | Minor | High |
| B-02 | Larger droplets turn upstream at 20 uL/h | 2 | Partially Supported | Minor | High |
| B-03 | High flow: all droplets downstream | 1 | Supported | none | High |
| B-04 | 1.5 wt%: large first, then small | 2 | Supported | none | Medium |
| B-05 | Higher persistence: orientation-dependent | 2 | Partially Supported | Major | High |
| B-06 | Only upstream-aligned droplets migrate upstream | 2 | Contradicted | Major | High |
| B-07 | 70% of experiments succeed | 2 | Unsupported | Minor | Medium |
| B-08 | Most long-tracked droplets reorient | 2 | Partially Supported | Minor | Medium |
| B-09 | Reorientation slower at 1.5 wt% | 2 | Supported | none | Medium |
| B-10 | Bimodal distributions at 1.5 wt% | 1 | Supported | none | High |
| B-11 | Bimodality confirms orientation dependence | 2 | Unsupported | Major | High |
| B-12 | Larger droplets sustain upstream swimming at 1.5 wt% | 2 | Supported | none | Medium |
| B-13 | PEO droplets behave like 1.5 wt% | 2 | Partially Supported | Minor | High |
| B-14 | Glycerol droplets always drift downstream | 2 | Supported | none | Medium |
| C-01 | Persistence dependent transition | 2 | Partially Supported | Major | Medium |
| C-02 | No upstream swimming below a critical Pr | 2 | Supported | none | Medium |
| C-03 | All droplets unperturbed at weak flow | 2 | Partially Supported | Minor | High |
| C-04 | Low persistence: downstream even when weak | 2 | Supported | none | Medium |
| C-05 | Moderate persistence: robust upstream | 2 | Supported | none | High |
| C-06 | Persistence-shear-rate phase diagram | 2 | Partially Supported | Minor | High |
| C-07 | Phase diagram of Pr against lambda | 2 | Partially Supported | Minor | Medium |
| C-08 | Behaviour captured by Pr-lambda space | 2 | Partially Supported | Major | Medium |
| C-09 | Low Pr efficiency near zero | 1 | Supported | none | Medium |
| C-10 | Efficiencies of 1 and 0.5 | 2 | Partially Supported | Minor | High |
| C-11 | High-Pr droplets align better when upstream | 2 | Partially Supported | Minor | Medium |
| D-01 | Straight wall-following without flow | 1 | Partially Supported | Minor | Medium |
| D-02 | Flow vorticity lifts droplets off walls | 1 | Supported | none | High |
| D-03 | Chemical vorticity assists | 2 | Unsupported | Minor | Medium |
| D-04 | Two oscillation types | 2 | Unsupported | Minor | Medium |
| D-05 | Wavelength falls with flow | 1 | Supported | none | Medium |
| D-06 | Not wall hydrodynamics alone | 2 | Unsupported | Minor | Medium |
| D-07 | Swinging implies puller, wall tumbling pusher | 2 | Contradicted | Major | High |
| D-08 | Beta changes with surfactant | 2 | Supported | none | Medium |
| D-09 | Weak puller in flow | 2 | Unsupported | Major | Medium |
| E-01 | Weather-vane realignment of the chemical field | 2 | Unsupported | Major | Medium |
| E-02 | Persistence lengthens reorientation | 2 | Partially Supported | Minor | Medium |
| E-03 | Competition of two timescales | 2 | Unsupported | Major | Medium |
| E-04 | Ideal model for tuning persistence | 2 | Partially Supported | Minor | Medium |
| E-05 | Universal diagram not reported before | 2 | Partially Supported | Minor | Low |
| E-06 | Design strategies may follow | 2 | Unsupported | Minor | Medium |
| E-07 | Upstream rheotaxis a leading cause of contamination | 1 | Unsupported | Minor | Medium |
| E-08 | Bacterial critical shear rate for upstream onset | 1 | Partially Supported | Minor | High |
| E-09 | Flagella or gravitaxis in bacteria and sperm | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zöttl, A., Stark, H., Nonlinear dynamics of a microswimmer in Poiseuille flow, Phys. Rev. Lett. 108, 218104 (2012) | full_text | confirmed |
| C-002 | Dey, R., Buness, C. M., Hokmabad, B. V., Jin, C., Maass, C. C., Oscillatory rheotaxis of artificial swimmers in microchannels, Nat. Commun. 13 (2022) | full_text | confirmed |
| C-003 | Dwivedi, P., Shrivastava, A., Pillai, D., Mangal, R., Rheotaxis of active droplets, Phys. Fluids 33, 082108 (2021) | full_text | confirmed |
| C-004 | Izzet, A., Moerman, P. G., Gross, P., Groenewold, J., Hollingsworth, A. D., Bibette, J., Brujic, J., Tunable persistent random walk in swimming droplets, Phys. Rev. X 10, 021035 (2020) | full_text | confirmed |
| C-005 | Uspal, W. E., Popescu, M. N., Dietrich, S., Tasinkevych, M., Rheotaxis of spherical active particles near a planar wall, Soft Matter 11, 6613 (2015) | full_text | confirmed |
| C-006 | Jing, G., Zöttl, A., Clément, É., Lindner, A., Chirality-induced bacterial rheotaxis in bulk shear flows, Sci. Adv. 6, eabb2012 (2020) | full_text | confirmed |
| C-007 | Marcos, Fu, H. C., Powers, T. R., Stocker, R., Bacterial rheotaxis, Proc. Natl. Acad. Sci. U.S.A. 109, 4780 (2012) | full_text | confirmed |
| C-008 | Dwivedi, P., Shrivastava, A., Pillai, D., Mangal, R., Deforming active droplets in viscoelastic solutions, Soft Matter 19, 4099 (2023) | full_text | confirmed |
| C-009 | Dwivedi, P., Ashraf, S., Kumar, P., Pillai, D., Mangal, R., Chemical interactions in active droplets (preprint of the work cited as J. Chem. Phys. 163, 014901 (2025)) | full_text | confirmed |
| C-010 | Peng, Z., Brady, J. F., Phys. Rev. Fluids 5, 073102 (2020) | metadata | unverified |
| C-011 | Kumar, P., Dwivedi, P., Ashraf, S., Pillai, D., Mangal, R., Motility and pair-wise interactions of chemically active droplets in 1-D confinement, arXiv:2401.11154 (2024) | full_text | corrected |

## Appendix C: Limits of this review

- Sources other than [25] were read as arXiv preprints; several by targeted passages only. The published version of [11] returned HTTP 403.
- Most of the reference list was not opened; records without an identifier lookup are marked not checked in Phase 1. Citation verification is partial because C-010 was not opened (the one open copy tried in Phase 7 was refused); no finding rests on it.
- Peng and Brady (2020) on active particles in Poiseuille flow was not read (host not reachable); the novelty judgement (E-05) is Low confidence.
- Values from Figs. 5, 7 and 8 were read or digitized by the review (about ±0.05 in fractions; Pr above the axis break is inferred from the minor-tick spacing, since only 500 is labelled there). Trajectory data were not available.
- Droplet height, densities of the solutions and the pump start-up time are not in the paper; the local-flow estimate assumes a droplet resting at mid-width on a wall.
- The listing abstract was not compared word for word.
