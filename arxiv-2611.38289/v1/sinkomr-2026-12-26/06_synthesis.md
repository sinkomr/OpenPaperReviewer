# Review of "Mixed-Topology Bubbles Mediate Dipole Skyrmion Formation in Fe/Gd Multilayers"

| | |
|---|---|
| Paper | arXiv:2611.38289v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that stripe collapse in an Fe/Gd multilayer makes trivial (Type-II) bubbles, which can turn into dipole skyrmions (Type-I) through a mixed-topology (Type-III) state, and that LTEM shows signatures of that state. In the simulation as run, the sequence is shown: stripes pinch into Type-II bubbles, and conversions to Type-I pass through Type-III. The experimental support is much weaker than the simulation support. The one Type-III example shown is faint, with no noise floor or raw image to set it against, projection alone cannot separate it from a Type-II bubble, and no experimental bubble is shown converting to Type-I. The energetic explanation uses a snapshot taken after the conversions it is meant to explain.

**In plain language.** The computer model shows a believable way for one kind of magnetic bubble to change into another. The microscope pictures offered as evidence of the in-between state are faint and could mean other things. The explanation of why a bubble takes one route or the other has not yet been tested.

## 2. What the paper establishes

- In its micromagnetic run, stripe collapse nucleates Type-II bubbles (E-01), which relax by Bloch-line rotation or through Type-III states (E-02), with no direct Type-II to Type-I step (E-03). Bloch-line extent and partial-line dynamics are resolved layer by layer (E-06), with exchange peaks at their ends (F-04).
- The experiment reaches the stated fields and tilt (B-01, B-02), images clear Type-I rings (C-01) and follows a stripe into a faint two-arc feature (C-05).
- The two hand-sorted groups differ in size and induction magnitude, and the area test recomputes from the histogram (D-02, D-03).
- The paper states that its experimental labels are projected signatures and not measurements of layer-resolved topology.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One faint experimental example, with no noise floor, carries the signature (C-02, C-06)

One experimental example of 11 candidates is shown, in Fig. 2 and again, apparently, in Fig. 3(e). It appears in two frames (-114 and -120 mT) where a stripe had been. In the rendered Fig. 2(b), its central part is brighter than typical background (90th-percentile brightness 142 of 255 against a median of 82-98 for equal discs away from bright rings; 0-5% brighter, 10% for a larger disc) but far weaker than the rings (about 240), and other patches of the map form arcs of similar size. This reads the published rendering, not the data. The simulated Type-III map in Fig. 3(f) has the same arrangement of hues; the match is qualitative.

![Fig. 2(b): the marked bubble is much fainter than the ring bubbles](figures/fig2b_crop.jpg)

*What to look at: the faint pattern in the red box against the bright rings and the background arcs. From Fig. 2(b) of Reddinger et al., arXiv:2611.38289v1; cropped and enlarged, not otherwise changed.*

To resolve: show all 11 candidates with raw Fresnel images, a noise floor from the saturated state, and the dependence on the bandpass filter.

#### I-2: Ordinary readings of the projected patterns are not excluded (C-03, C-04)

The abstract says the patterns are inconsistent with trivial bubbles and "instead" consistent with mixed-topology ones. Sec. II says the projected Type-III structure looks similar to Type-II. Loudon et al. showed that a Type-II bubble viewed at about 10° to its axis gives counter-rotating vortices in projected induction [C-002]; this sample is tilted 4°. The paper cites that work and says projected contrast alone can obscure the distinction (Sec. V), but no Fresnel forward model is made. The population differences do not settle it: they describe the two hand-sorted groups, and a core stream may be easier to see in a larger ring. What survives: some patterns differ from the idealized Type-I and Type-II maps and are not incompatible with Type-III.

To resolve: simulate Fresnel images of Type-II and Type-III bubbles with tilt, stray field, noise and the same processing, then classify blind.

#### I-3: The energy analysis does not show what selects the outcome (F-01, F-02, F-03)

Fig. 7 is evaluated 4 ns after nucleation; Fig. 6(e,f) show every II→III→I conversion finished by 3 ns. The profiles compare end states. No tilt or damping value is varied, α = 1 strongly damps the motion that competes with cap growth, and the three plotted terms at mid-plane are higher for the Type-I route (about 1.55 against 0.62 in units of 10⁻¹⁹ J, read to ±0.1; wall totals with an unstated reference and no anisotropy term, so indicative only). That capped states have lower surface demagnetizing energy is sound and expected.

To resolve: energies per unit wall length along each trajectory, or minimum-energy paths, and branching ratios against α and tilt.

#### I-4: Mediation in the real film rests on one simulation protocol (G-01, G-04)

The experiment shows stripe to candidate Type-III, still so labelled at the last field shown; no conversion to Type-I is seen. The model uses unstated parameters from a related work on ×80 films [C-001], an 80 nm slab for a 90 nm stack, one damping, one mesh and one analyzed run, and collapses at about twice the measured field. Prior reports of Type-III intermediates in Fe3Sn2 [C-006] and monopole-mediated conversion in Fe/Gd [C-008, abstract only] make the mechanism plausible; they do not make this run general.

To resolve: a field series following one object from candidate Type-III to Type-I, and robustness runs.

## 4. Minor and cosmetic points

- E-04 (Contradicted): the text gives 48 tracked bubbles and 96 events; Fig. 5 shows about 58 bubbles at 240 mT, 55 nucleations and about 164 events. The figure is self-consistent, so the text or an unstated filter is at issue. 96 equals the total without nucleations and the 13 III→II events.
- E-05: the 273 K runs are in supplementary material that was not supplied.
- G-05: experimental |B| reaches about 0.7 T, above μ0·Ms = 0.50 T for the Ms of [C-001] (0.63 T at the top of its range). Check the induction calibration or measure Ms.
- G-05: 80 nm slab against 120 × 0.75 nm = 90 nm is not mentioned.
- A-03, A-05: Je et al. [C-009] (field history selects bubbles or skyrmions in Fe/Gd) and Han et al. [C-008] should be discussed.
- A-04: [12] shows different (H,T) paths, not variation between similar events.
- D-04: "closer to linearly decreasing" overstates a modest difference; no Type-I profile is plotted.
- D-01: the compared quantities were not inputs to the sorting rule, but whether a stream is visible may depend on size.
- D-05, B-03, B-04: eccentricity is not significant; classification is unblinded; weak contrast is also what noise gives.
- G-02, G-03: the control routes and the neighbour explanation are not specified or tested.
- Fig. 6(e) plots angular separation, while the caption calls it orientation. The Fig. 5 caption says "perpendicular applied field sweep" although the field is tilted 4°.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[25], [17], [18], [19] and [22] support their use. [5] supports in part (parameters from ×80 films). [12] supports in part (A-04). [17] was read as an abstract only; [5], [12], [18], [19], [22] as preprints. Two relevant works are not cited: Han et al. 2024 (abstract only) and Je et al. 2020.

## 7. Methods

Sound: a published single-image reconstruction suited to a field sweep; a stated eligibility rule; suitable nonparametric tests with medians; a large periodic simulation with depth-resolved tracking. Gaps: processing parameters and noise floor; unblinded classification; selection effects in the statistics; unstated material parameters and no robustness runs; energy snapshot after the outcome; no data deposit.

## 8. What would settle the open questions

No finding is Critical. The first two items address most of the Major ones.

1. Forward-modelled Fresnel images of Type-II and Type-III bubbles with experimental noise, compared with all 11 candidates and classified blind.
2. Simulations varying α, tilt, seed, cell size, thickness and temperature, with energies recorded along each trajectory.
3. Raw images and a saturated-state noise map.
4. One object followed from candidate Type-III to Type-I, or a tilt series giving depth information.
5. Magnetometry of this film, a parameter table and corrected event counts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: patterns inconsistent with skyrmions or trivial bubbles | established in part |
| C-04: consistent with mixed-topology bubbles | established in part |
| E-01: collapse nucleates trivial bubbles (simulation) | established |
| E-02: two relaxation routes (simulation) | established |
| E-03: no direct II-I transitions (simulation) | established |
| F-01: demagnetizing fields favor cap expansion | established in part |
| F-02: Zeeman coupling stabilizes or reverses | established in part |
| G-01: mixed-topology bubbles mediate skyrmion formation in Fe/Gd | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Type-I and Type-II bubbles | 1 | Supported | none | High |
| A-02 | Fixed charge of hybrid textures | 1 | Supported | none | Medium |
| A-03 | Selection is not yet deterministic | 1 | Partially Supported | Minor | Medium |
| A-04 | Different outcomes from similar events | 1 | Partially Supported | Minor | Medium |
| A-05 | Gap in prior work | 2 | Partially Supported | Minor | Medium |
| B-01 | Collapse field | 1 | Supported | none | Medium |
| B-02 | In-plane field | 1 | Supported | none | High |
| B-03 | Single classification criterion | 1 | Partially Supported | Minor | Medium |
| B-04 | Weak contrast explanation | 2 | Partially Supported | Minor | Medium |
| C-01 | Most bubbles are Type-I or Type-II | 1 | Supported | none | Medium |
| C-02 | Subset with a core stream | 2 | Partially Supported | Major | Medium |
| C-03 | Inconsistent with skyrmions or trivial bubbles | 2 | Partially Supported | Major | Medium |
| C-04 | Consistent with mixed-topology bubbles | 2 | Partially Supported | Major | Medium |
| C-05 | Stripe to candidate Type-III | 1 | Supported | none | Medium |
| C-06 | Simulation reproduces the signature | 2 | Partially Supported | Major | Medium |
| D-01 | Independent post-classification checks | 2 | Partially Supported | Minor | Medium |
| D-02 | Size differs | 2 | Supported | none | Medium |
| D-03 | Joint distributions differ | 1 | Supported | none | Medium |
| D-04 | Helicity profiles | 1 | Partially Supported | Minor | Medium |
| D-05 | Trends agree with simulation | 2 | Partially Supported | Minor | Medium |
| E-01 | Collapse nucleates Type-II | 2 | Supported | none | Medium |
| E-02 | Two relaxation routes | 2 | Supported | none | Medium |
| E-03 | No direct II-I transitions | 2 | Supported | none | Medium |
| E-04 | Ensemble counts | 1 | Contradicted | Minor | Medium |
| E-05 | Temperature check | 1 | Cannot Evaluate | Minor | High |
| E-06 | Single-layer collapse and regrowth | 1 | Supported | none | High |
| F-01 | Demagnetizing energy favours caps | 2 | Partially Supported | Major | Medium |
| F-02 | Zeeman coupling stabilizes or reverses | 2 | Partially Supported | Major | Medium |
| F-03 | Order of events sets topology | 2 | Unsupported | Major | Medium |
| F-04 | Exchange peaks at partial Bloch lines | 1 | Supported | none | Medium |
| G-01 | Mixed-topology bubbles mediate skyrmion formation | 2 | Partially Supported | Major | Medium |
| G-02 | Routes for control | 2 | Unsupported | Minor | Medium |
| G-03 | Explains apparent stochasticity | 2 | Unsupported | Minor | Medium |
| G-04 | Not a protocol artefact | 2 | Partially Supported | Major | Medium |
| G-05 | Origin of offsets | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Montoya et al. 2017 | full_text | confirmed |
| C-002 | Loudon et al. 2019 | full_text | confirmed |
| C-003 | Titze et al. 2025 | full_text | confirmed |
| C-004 | Parker et al. 2025 | abstract | confirmed |
| C-005 | Wang et al. 2022 | full_text | confirmed |
| C-006 | Kong et al. 2023 | full_text | confirmed |
| C-007 | Chess et al. 2017 | full_text | confirmed |
| C-008 | Han et al. 2024 | abstract | confirmed |
| C-009 | Je et al. 2020 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (273 K runs) was not available.
- No raw images, simulation files or code were obtained; the Domain Tracker repository was not opened.
- Brightness and histogram values were read from the published figures.
- [5], [12], [18], [19], [22] and Je et al. were read as preprints, several only in searched passages; [17] and Han et al. as abstracts; [25] in part.
- The benchmark papers named on the core checklist cards were not reopened; no finding rests on them.
- The other references were checked only as records, and some not at all.
