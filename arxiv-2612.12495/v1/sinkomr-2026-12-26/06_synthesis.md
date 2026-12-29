# Review of "Light-Driven Janus Rafts Transport Nearby Oil Droplets at an Air–Water Interface"

| | |
|---|---|
| Paper | arXiv:2612.12495v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a light-driven raft of Janus particles, sitting outside an oil lens on water, carries the lens along, can steer it and can make it merge with another. The recorded motion is clear: lenses move while a resolved gap separates them from the raft, and in several events the two speeds rise and fall together. What is not yet shown is that the raft, rather than the laser beam acting on the lens itself, does the transporting: there is no run without a raft, and in the event of Fig. 1 the lens ends almost centred on the fixed beam. Separately, the paper's inference that the lens loses volume assumes a constant contact angle, and the rings in its own Fig. 1 show the angle nearly doubling with the volume about unchanged.

**In plain language.** Tiny particles heated by a laser move around on water, and nearby oil drops move too. The pictures show this happening. They do not yet show whether the particles pull the drop or the laser light moves the drop by itself. A drop that looks as if it is shrinking appears, in one checked case, to be getting thicker instead of losing oil.

## 2. What the paper establishes

- The speed bursts of raft and lens coincide closely in four of five events, as the text says for "most events" (B-02).
- A lens moves while the optically resolved gap to the raft is tens of micrometres (B-03), with the raft ahead of or beside it rather than pushing from behind (B-04).
- The gap alone does not fix the lens speed (B-05), and five events do not isolate a size dependence (B-06).
- The lens diameter falls during transport (C-01); particle-free lenses have quadratic profiles in the authors' earlier work (C-03).
- A weak fluorescence signal and a broader intensity tail are consistent with some oil beyond the visible edge, worded with due caution (C-04).
- Registration on a distant droplet shows the cargo really moves in the dish frame (D-03); nearby droplets show a structured flow pattern (D-04, D-05).
- The cap-heating estimate reproduces (E-03), the resolution figures follow (A-04), and thermal forcing is presented only as plausible (A-02, E-04).

Methods that work well here: interference imaging resolves lens shape finely, a surfactant-free comparison accompanies the fluorescence histograms, and the text states that the optical gap need not be oil-free.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The raft's effect is not separated from the light's effect on the droplet (B-01, E-06)

The raft and the beam are always together near the lens. No lens is illuminated without a raft, and no laser-off baseline is shown. In Fig. 1 the lens travels from about 237 µm to about 13 µm from the beam centre (read from the figure, a few µm), heading for the centre, while the raft ends outside the beam. In Fig. 2(c) the lens keeps moving at 5-11 µm/s after the raft has slowed to 2-3 µm/s and left the light. A particle-free oil lens would be expected to absorb little of the beam, but no run tests it. The lens itself changes shape strongly under these conditions (I-2), so it is not inert to them. Against this, coinciding speed bursts in Fig. 2 and the follow-the-leader motion of Fig. 3 indicate that the raft does act on the lens. The established statement is that a lens near an illuminated raft moves with it; how much of that the raft causes is open. A raft-free illumination run on the same lens would settle it.

#### I-2: The lens does not show the volume loss inferred from its diameter (C-02)

Eq. (1) turns a smaller diameter into a smaller volume by holding the contact angle constant. The rings in Fig. 1 allow this to be checked. Each ring step is 0.22 µm of oil, so ring index against r² gives the curvature directly. At t = 0 the angle is about 1.5° at radius 153 µm; at t = 10 s it is about 2.9° at radius 122 µm. The volume πbR⁴/2 is about 7.4×10⁴ µm³ both times (ratio between 0.94 and 1.02 for the ring choices tried, about ±10% from the radius reading), against 0.51 if the angle were constant. So in this event the lens contracted and thickened. Both explanations the paper offers for the "apparent shrinkage", redistribution into a thin layer and surfactant-mediated removal, presume lost volume. A contact angle that doubles also points to a large change in interfacial tensions, which bears on the mechanism. The other events cannot be checked from the published images.

![Fig. 1 lens at t = 0 and 10 s at the same scale, with dark-ring index against radius squared](figures/fig1_fringes.png)

*What to look at: the rings are much denser after transport, and the slope is about 2.4 times larger. From Fig. 1(a), (b) of Kato et al., arXiv:2612.12495v1; cropped, rescaled to a common scale, with a plot made by the reviewer from radially averaged intensity.*

#### I-3: Steering and induced coalescence rest on single, limited demonstrations (D-01, D-02)

Fig. 3(a) shows a nearly straight path of about 0.3 mm; no turn or chosen target is shown, and Video S3 was not available. As described, the stage is moved to keep the self-propelled raft in the spot, so the text does not show that the direction was chosen rather than followed. Fig. S7 shows one merger between droplets already neighbouring at the first frame. The established statements are that a lens followed a moving spot with a raft in it, and that one merger happened during such a run. A path with commanded turns and repeated targeted mergers, compared with spontaneous ones, would support the wording.

## 4. Minor and cosmetic points

- A-03: bright rings from oil between air and water satisfy h = (2m-1)λ/(4n), not mλ/(2n). Subtracting 111 nm from the fitted heights brings the Fig. S1 diameters (62, 397, 365, 309, 235 µm) to 55, 389, 357, 301, 227 µm, matching Fig. 2 (55, 387, 357, 300, 225), and lowers the mean angle from 1.54° to about 1.50°.
- B-02 (note, verdict Supported): the best lag varies from -2.0 to +0.5 s and in event (e) the lens leads; speed magnitudes only are correlated, with no surrogate test.
- A-05: a 0.5 s second-order Savitzky-Golay window does nothing to data sampled every 0.5 s.
- A-06: six of seven events are shown; selection is not described.
- A-01: escape of the raft rests on Video S1, not available here.
- E-01, E-02: Eq. (3) with |dγ/dT| = 10⁻⁴ N/(m K) gives 10 cm/s per kelvin; 1 cm/s needs the 1/10 prefactor of ref. 23. State prefactor and coefficient. The text writes η in Eq. (3) and then defines η_o.
- E-05: the direction of migration of a floating lens toward the raft is asserted; surface advection from the hot spot acts the other way.
- The measured lens speeds (about 2-180 µm/s) are wider than the quoted 10-100 µm/s.
- The relation of events (c)-(e), all N = 17, to one another is not stated.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Ref. 20 (raft inside a lens) and ref. 11 (lens profile, speed scaling) support the uses made of them; ref. 11 shares the fringe-order convention and the missing prefactor. Ref. 23 supports the heating estimate by scaling, and its speed formula carries a 1/10 that Eq. (3) lacks. Ref. 19 supports, at abstract level, coupled active-passive motion. All 28 reference records were found and match; Crossref lists a correction record on ref. 19.

## 7. Methods

Illumination controls are the main gap (no raft-free run, no baseline). Interferometry is strong but offset by half a ring and under-used during motion. Tracking calibration is stated and consistent; the smoothing statement is not. Event selection and correlation significance are not addressed. The fluorescence comparison includes a control but leaves its normalization undefined. No data or code are deposited.

## 8. What would settle the open questions

1. Same laser protocol on a lens with no raft, then with the raft, on the same lens (decides I-1; no finding here is Critical).
2. h(r, t) and V(t) from the existing fringe movies for all events (I-2).
3. Commanded turns and repeated targeted coalescence, with beam position recorded (I-3).
4. Vector-velocity correlation with a time-shift null, over more events (would strengthen B-02).
5. Refit fringe orders, state the Marangoni prefactor and smoothing window.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: rafts propel nearby droplets | established in part |
| B-02: correlated intermittent motion | established |
| B-03: transport persists across a resolved gap | established |
| D-01: illumination steers the droplet | established in part |
| D-02: induces coalescence | established in part |
| E-06: transport and manipulation by interfacial coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Raft escapes its host lens | 2 | Cannot Evaluate | Minor | Medium |
| A-02 | Propulsion mechanism outside the lens | 1 | Supported | none | Medium |
| A-03 | Mean contact angle | 1 | Partially Supported | Minor | High |
| A-04 | Velocity and length resolution | 1 | Supported | none | High |
| A-05 | Smoothing of trajectories | 1 | Partially Supported | Minor | High |
| A-06 | Transport in all seven events | 2 | Partially Supported | Minor | Medium |
| B-01 | Rafts propel nearby droplets | 2 | Partially Supported | Major | Medium |
| B-02 | Correlated intermittent motion | 2 | Supported | none | Medium |
| B-03 | Motion across a resolved gap | 2 | Supported | none | High |
| B-04 | Raft is ahead, not pushing | 1 | Supported | none | High |
| B-05 | Gap does not fix speed | 1 | Supported | none | High |
| B-06 | No dependence on droplet size | 1 | Supported | none | Medium |
| C-01 | Diameter decreases | 1 | Supported | none | High |
| C-02 | Decrease implies smaller lens volume | 2 | Contradicted | Major | High |
| C-03 | Quadratic lens profile | 1 | Supported | none | High |
| C-04 | Fluorescence outside the lens | 2 | Supported | none | Medium |
| D-01 | Illumination position steers the droplet | 2 | Partially Supported | Major | Medium |
| D-02 | Induced coalescence | 2 | Partially Supported | Major | Medium |
| D-03 | Droplet moves in the dish frame | 1 | Supported | none | Medium |
| D-04 | Pattern of surrounding droplets | 1 | Supported | none | Medium |
| D-05 | Flow differs from passive towing | 1 | Supported | none | Medium |
| E-01 | Marangoni speed scale | 1 | Partially Supported | Minor | High |
| E-02 | Effective temperature difference | 1 | Partially Supported | Minor | High |
| E-03 | Cap temperature rise | 1 | Supported | none | Medium |
| E-04 | Thermal forcing plausible, not unique | 1 | Supported | none | High |
| E-05 | Lens migrates toward the raft | 2 | Unsupported | Minor | Medium |
| E-06 | Transport through interfacial coupling | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kato et al., arXiv:2609.21963 | full_text | confirmed |
| C-002 | Kato et al., Phys. Rev. Research 7, L042023 (read as arXiv) | full_text | confirmed |
| C-003 | Dietrich et al., Phys. Rev. Lett. 125, 098001 (read as arXiv) | full_text | confirmed |
| C-004 | Ishikawa et al., Phys. Rev. E 106, 024604 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Videos S1-S3 were not available; claims resting on them are marked.
- Figure readings (positions, ring radii, speeds) come from the published raster images; the fringe analysis covers one event and two instants.
- The thin-film phase condition is derived by the reviewer from Fresnel coefficients; no outside optics source was opened.
- Refs. 11 and 23 were read as arXiv copies; ref. 19 as an abstract. Refs. 3, 21 and 22 were checked as records only; no statement here rests on them.
- No raw data or code were available. A published journal version was not looked for.
