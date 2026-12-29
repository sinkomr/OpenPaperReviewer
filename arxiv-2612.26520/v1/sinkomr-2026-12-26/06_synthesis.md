# Review of "Electron-beam-controlled gas-liquid interface dynamics of water in confinement"

| | |
|---|---|
| Paper | arXiv:2612.26520, v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports liquid-phase TEM of gas pockets in water-filled, carbon-based nanotubes and says that changing the electron flux moves the water meniscus, after a delay, in a way that can be reversed or stopped, with the meniscus acting as a pressure-balance gauge. The traces do show that menisci move under the beam and that the motion changes after the flux is changed. Control is shown much more weakly than stated: reversal rests on one uncontrolled run, menisci also drift by comparable distances at constant flux, and Figs. 3 and 4 show the two-way response the text attributes to them only weakly. The single most important limit is the absence of repeated, controlled modulation. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The authors shine an electron beam on tiny water-filled tubes and watch gas pockets grow and shrink. The beam clearly has an effect. It is not yet shown that it works as a dependable control knob. The explanation of what holds the gas pocket at very high pressure is also incomplete.

## 2. What the paper establishes

- Hollow, thin-walled tubes remain after heating silver nanowires in the microscope (A-01, in part), with inner diameters in the stated range (A-02).
- Gas pockets with rounded menisci are imaged inside the tubes, and their motion changes after flux changes in three bubbles (C-01).
- In Fig. 2, up to about 63 s, the meniscus retreats as the flux is lowered and advances after it is raised, with a lag of order 10 s (C-02, C-04, in part).
- A meniscus advances faster as it passes from a constriction into a wider section (D-04, in part).
- Plotting flux and position together from the same images, with frame-level tracking, is a useful way to study beam-driven interfaces. The pressure arithmetic from the Young–Laplace relation is correct (D-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The beam's control over the meniscus is shown only partly (C-02, C-03, C-04, E-02)

Each bubble was run once under a different flux programme, with no constant-flux comparison and no count of attempts. In Fig. 4C the meniscus travels about 73 nm at constant flux, similar to the 68 nm swing of Fig. 2A. In zone IV of Fig. 2A the position peaks before the flux does and then retreats about 40 nm while the flux is at its highest. The delay is given no value or method; digitising Fig. 2A gives about 8 s between the two minima and about 16 s for the best correlation over 0–63 s (a broad maximum), longer than "a few seconds". Position at a given flux depends on history, but no experiment shows how the delay depends on level or history. A clear reversal is seen once (Fig. 2A); stopping rests on Fig. 4A.

![Electron flux (black) and relative meniscus position (blue) against time](figures/fig2a.jpg)

*Compare zone IV (grey): the blue trace falls while the black trace is near its maximum. From Fig. 2A of Hedrich et al., arXiv:2612.26520v1; cropped, otherwise unchanged.*

**Resolve with:** repeated square-wave modulation on several bubbles, with constant-flux segments, and a fitted delay.

#### I-2: Figs. 3 and 4 show the two-way response only weakly (C-05)

Page 6 says positive and negative motion on flux increase and decrease, as in Fig. 2, is also seen in Figs. 3 and 4. Fig. 3A shows faster advance after an increase and has no decrease. In Fig. 4A, after the flux is cut, growth stops and the bubble later shrinks by about 6 nm, no more than meniscus retreats seen at constant flux in Fig. 3A. Figs. 4B and 4C have constant flux. **Resolve with:** restate as faster advance after an increase (Fig. 3) and arrest after a decrease (Fig. 4A), or show repeated reversal in a second tube.

#### I-3: Bubble creation by the beam is not shown (B-01)

Every trace and image series starts with a bubble present, and no filled tube is shown beforehand. Gas trapped during loading, which the introduction names as a filling problem, is not excluded. Beam-induced bubbles are established in liquid cells [C-001], so the claim is plausible. **Resolve with:** a low-dose image of a filled tube followed by recorded nucleation.

#### I-4: The pressure balance has no demonstrated gas source and is untested as a gauge (B-04, D-01)

With a contact angle below 10° the menisci need 48–126 bar. The paper's S2 and Fig. S8 give "a few bar" from bulk radiolysis, which their own map reaches only near 86–89°. The text answers that confinement allows higher pressures, but walls described as water-permeable and open tube ends do not by themselves raise the dissolved-gas level. By this review's order-of-magnitude estimate (constants recalled, not sourced), an unsupplied bubble of 30 nm radius would dissolve within microseconds to tens of milliseconds, while Fig. 4A holds its size for about 10 s after the flux drops twentyfold. Gas content n(t) is never extracted or checked. This does not show the Laplace balance is wrong; it shows that something in the source, the angle or the interface is not yet accounted for. **Resolve with:** a reaction–diffusion calculation for the tube geometry, cap-shape fits, and n(t) from bubbles with both ends tracked.

#### I-5: The Haines-jump identification is not demonstrated (D-04)

The geometry fits the definition [C-003]: an advance of 53 nm in 1.2 s (about 44 nm/s, against about 14 nm/s before) as the diameter grows from 39 to 59 nm. A capillary instability at fixed gas content would relax far faster than this, so the gradual frames of Fig. 3C may instead be supply-paced growth or release from pinning. **Resolve with:** a throat crossing at low, constant flux imaged faster.

## 4. Minor and cosmetic points

- E-01: Electron irradiation was already reported to drive interface dynamics in closed carbon nanotubes [C-004], including fully reversible ones [C-005] (abstracts read). The paper cites both as closed-tube work (p. 8) but should say what is new: externally filled templated tubes and a flux trace recorded beside the motion.
- A-06: the dose-rate range should read about 1.9 × 10⁷ to 4.4 × 10⁸ Gy/s for 3–69 e⁻/Å²s; the printed upper value is ten times low.
- A-05: Fig. 4A goes to about 1.6 e⁻/Å²s, below the stated 3.
- A-07: the data DOI did not resolve on 2026-12-26 [C-009].
- A-01, A-03, A-04: tube composition, wall permeability and complete filling are not measured.
- B-02: no flux threshold or targeting statistics.
- B-03: radiolysis as main source is reasonable but not estimated for this geometry; heating can matter in some liquid-cell conditions [C-006].
- C-06: viscous drag is negligible (capillary number about 10⁻¹⁰), but contact-line pinning is not excluded.
- D-02, D-03: pressures are model values; the 10° bound is not measured.
- D-05: the priority claim cannot be checked. E-03: transferability is an assumption. E-04: the X-ray limit applies to imaging.
- Wording: "gas–solid interfaces" in the conclusions should presumably read gas–liquid; "Movie SI1" (p. 4); "are appear" (p. 8); Fig. 4 caption "four different bubbles (A-C)"; the supplement has Fig. S8 without S1–S7.
- Fig. 4B positions repeat identically over runs of 1–3 s, and its error bars are undefined.

## 6. References

Ref. 30 supports the definition used. Ref. 23 contains the dose-rate relation. Ref. 19 (abstract) supports beam-induced radiolytic bubbles, not the delay dependence in these tubes. Refs. 39 and 42 (abstracts) support the description of earlier tubes as closed, and also report beam-induced interface motion. Ref. 28 (abstract) concerns dose distribution and radiolysis, not the delay in these tubes. The few-bar figure attributed to Schneider et al. could not be checked. DOIs that resolved matched their references.

## 7. Methods

Recording flux with position, and analysing individual frames, are sound. Gaps: no characterisation of tube composition; no flux calibration, beam size, pixel size or position uncertainty; no controls, repeats or selection rule; contact angle unmeasured; data not retrievable on the review date.

## 8. What would settle the open questions

1. Cyclic flux modulation with constant-flux segments on several bubbles, reporting all attempts (I-1, I-2).
2. Recorded nucleation in a tube shown filled (I-3).
3. Reaction–diffusion estimate for the tube, cap fits, and n(t) (I-4).
4. Faster imaging of a throat crossing at low flux (I-5).
5. Deposit data and movies; correct the dose rate and flux range.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: bubbles induced by the beam | established in part |
| C-01: flux changes cause meniscus motion | established |
| C-02: flux profile transferred with a few-second delay | established in part |
| C-03: delay depends on level and history | established in part |
| C-04: initiate, reverse, stop | established in part |
| D-01: meniscus as manometer | established in part |
| D-04: Haines jump | established in part |
| E-02: active manipulation established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Carbon-based tubes form | 1 | Partially Supported | Minor | High |
| A-02 | Diameters 20–80 nm | 1 | Supported | none | High |
| A-03 | Walls water-permeable | 2 | Unsupported | Minor | High |
| A-04 | Entirely water-filled | 1 | Partially Supported | Minor | Medium |
| A-05 | Flux 3–69 | 1 | Contradicted | Minor | High |
| A-06 | Dose-rate range | 1 | Contradicted | Minor | High |
| A-07 | Data at DOI | 1 | Contradicted | Minor | Medium |
| B-01 | Beam induces bubbles | 2 | Partially Supported | Major | Medium |
| B-02 | Targeted, above thresholds | 2 | Unsupported | Minor | High |
| B-03 | Radiolysis main cause | 2 | Partially Supported | Minor | Medium |
| B-04 | Confinement holds higher pressure | 2 | Unsupported | Major | Medium |
| C-01 | Flux changes move meniscus | 2 | Supported | none | Medium |
| C-02 | Profile transferred with delay | 2 | Partially Supported | Major | High |
| C-03 | Delay depends on history | 2 | Partially Supported | Major | High |
| C-04 | Initiate, reverse, stop | 2 | Partially Supported | Major | High |
| C-05 | Same response in Figs. 3, 4 | 2 | Partially Supported | Major | Medium |
| C-06 | No wall friction | 2 | Partially Supported | Minor | Medium |
| D-01 | Manometer | 2 | Partially Supported | Major | Medium |
| D-02 | 68–126 bar | 2 | Partially Supported | Minor | High |
| D-03 | Contact angle below 10° | 2 | Partially Supported | Minor | Medium |
| D-04 | Haines jump | 2 | Partially Supported | Major | Medium |
| D-05 | First nanoscale Haines jump | 2 | Cannot Evaluate | Minor | Low |
| E-01 | New versus nanotube work | 2 | Partially Supported | Minor | Medium |
| E-02 | Active manipulation | 2 | Partially Supported | Major | High |
| E-03 | Easily transferred | 1 | Unsupported | Minor | High |
| E-04 | X-ray limit | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Grogan et al. 2014 | abstract | confirmed |
| C-002 | Schneider et al. 2014 | abstract | unverified (pressure figure) |
| C-003 | Berg et al. 2013 | full_text | confirmed |
| C-004 | Gogotsi et al. 2001 | abstract | confirmed |
| C-005 | Megaridis et al. 2002 | abstract | confirmed |
| C-006 | Fritsch et al. 2021 | full_text | confirmed |
| C-007 | Yuan et al. 2023 | abstract | confirmed |
| C-008 | Levenstein et al. 2025 | abstract | confirmed |
| C-009 | DOI handle record | full_text | confirmed |
| C-010 | Vargaftik et al. 1983 | abstract | confirmed |
| C-011 | Pu et al. 2020 | abstract | unverified (not relied on) |
| C-012 | Lee et al. 2021 | abstract | confirmed |

## Appendix C: Limits of this review

- Movies S1–S7 were not available; no raw data could be obtained.
- Several sources were read as abstracts only; repository and publisher hosts were not reachable. Schneider et al.'s pressure figure is unchecked, which is why citation verification is partial.
- Values from plots were read from the PDF's embedded figures and carry reading uncertainty.
- The bubble-dissolution estimate uses recalled constants and is a flag for an expert, not a measurement.
