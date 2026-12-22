# Review of "Effects of Longitudinal Spin Current Density Gradient on Spin-Orbit Torque Switching of Perpendicular Magnetization"

| | |
|---|---|
| Paper | arXiv:2609.36489v1 |
| Notices on the paper | none found on the arXiv landing page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper asks whether a spin-current gradient along the current can replace the in-plane field Hx that spin-orbit torque switching of a perpendicular magnet needs. It answers no, from micromagnetic simulations and one Kerr-microscopy experiment. That central answer holds. The main reason is a mirror symmetry (E-01, C-08; reviewer's argument): a longitudinal gradient leaves the xz mirror intact, so a pulse that takes up to down also takes down to up. The supporting statements are weaker. The switching windows are not "picosecond-scale" or "tens of picoseconds": the paper's own maps show hundreds of picoseconds to several nanoseconds (B-06, B-08). Much of the simulated gradient range reverses the current inside the magnet (C-04). The experiment does not show that perpendicular spins cause the field-free switching (D-03, D-05), and a single pulse pair does not show it is deterministic (D-04).

**In plain language.** Writing a magnetic bit with an electric current usually also needs a small magnet-like field. The paper tests whether making the current uneven along its path can replace that field, and finds it cannot; this is correct. Its statements about how finely the pulses must be timed are overstated, and its proposed replacement has been tried only once on one device without identifying why it works.

## 2. What the paper establishes

- In the model, deterministic switching needs Hx; a transverse field does not help (B-01, B-02), and the final state depends strongly on pulse width (B-03), with a threshold near 0.85-0.95e12 A/m2 (B-04).
- Under gradients the magnetisation oscillates and reverses in irregular, non-monotonic windows (C-01, C-02, C-03). The maps at the overlapping condition in Fig. 4 agree with each other.
- A longitudinal gradient, with or without the transverse field, does not give polarity-selected switching (C-08, C-09, E-01), so it does not offer direct writing (E-02) and does not by itself explain earlier field-free results (E-03).
- A longitudinal gradient cannot generate z-polarised spins, by symmetry (D-06). Wafer-scale wedges give very small gradients (D-07).
- In one device, no magnetic change was seen with ±4.5 mA along the width gradient (D-01).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The switching windows are far wider than stated (B-06, B-08)

The text says "picosecond-scale" (abstract, conclusion) and "tens of picoseconds" (p. 2). In Fig. 3(c), read from the image to about 50 ps, stripes are about 0.24-0.4 ns wide, and at 1.14-1.21e12 A/m2 the outcome is reversal for every width from about 0.4 to 5 ns. Fig. 4 stripes are about 0.3-1 ns. Quoting measured window widths would resolve this.

#### I-2: The replacement by perpendicular spins is not demonstrated (D-03, D-05)

Fig. 5 shows a contrast change for current along the vertical arm and none along the channel. No perpendicular spin current is measured on this device. The local current density at the switching region is not the same in the two directions (the cross sits at the 5-7 µm end of the taper, fed by a roughly 2 µm arm; factor between 1 and about 3.5, estimated). The 2 µm leads themselves do not switch, which argues against current density alone but identifies no mechanism. An out-of-plane Oersted field from current spreading, or local heating, are untested alternatives. The cited work [33] (C-005) supports the z-spin mechanism in other devices. Harmonic Hall or ST-FMR data and a current-flow model would settle it.

#### I-3: Determinism of the transverse-current switching rests on one pulse pair (D-04)

One +4.5 mA and one -4.5 mA image are shown, and a small bright streak remains after the second. Pulse trains with repeated and alternating polarity would settle it.

## 4. Minor and cosmetic points

- With Jc = Jc,0 + ∇J x over ±50 nm, the simulated current reverses direction inside the disc on half of the (∇J, Jc,0) plane of Fig. 4(g)-(i) (at Jc,0 = 4e11 A/m2 and ∇J = 2e19 A/m3 it runs from -6e11 to +14e11). No wedge does that. The paper notes the large local magnitude but not the sign, so the switching "extended to the vanishingly small Jc,0 values" reflects two opposed currents. Conclusions stand; maps restricted to ∇J ≤ Jc,0/50 nm would show what a wedge does (C-04).
- "Very precisely" constrained pulse width does not hold everywhere: one band reverses for all widths from about 0.4 to 5 ns, though it is narrow in current and vanishes at Hy = 10 mT (B-07).
- [14] is described in its abstract as a Pt thickness wedge, not a width gradient (A-02; C-001).
- The relative current gradient of the device is 0.14-0.5 per µm, not 1 per µm (D-02).
- "Not experimentally verifiable" does not apply to a width gradient (A-04).
- Adding Hy changes the outcome at many points, more than "slight shifts", and Fig. 3(b) and (d) disagree at Jc = 9e11, 3 ns (B-05, C-06).
- The snapshots do not show the high-current region switching first (C-05).
- That outcomes "cannot be predicted based on any simple models ... or any symmetry analyses" is untested; symmetry does constrain outcomes (C-07).
- The transverse field is fixed, not tied to the current (A-06).
- The novelty statement could not be checked (A-03).
- Labels: the body swaps the descriptions of Fig. 4(d)-(f) and (g)-(i); "Figs. 5(a) and 5(b)" should be Fig. 4(j),(k); the Fig. 4 caption unit for Jc,0 is wrong (Methods, Topic 6).

## 6. References

[14] does not support the width-gradient attribution. [15] and [16] support the gradients cited and call the switching deterministic; [16] also reports that it disappears without the gradient or with transverse current, which the paper does not discuss. These three were judged from abstracts. [33] (read as its arXiv preprint) supports the z-spin mechanism in other devices only. [7] could not be judged from its abstract.

## 7. Methods

- **Model:** numerics, temperature and software are not given. The film is soft (effective anisotropy field about 73 mT, DMI near the critical value) and only one parameter set is used.
- **Profiles:** the simulated current reverses inside the disc (C-04).
- **Determinism:** only one initial state under gradients; symmetry covers it.
- **Experiment:** no current density, pulse width, field, film data, reference switching or repeats.
- **Spin polarisation:** not measured.
- **Consistency:** overlapping Fig. 4 slices agree; several labels are wrong.
- **Availability:** data on request only; no code.

## 8. What would settle the open questions

No Critical findings. In order of weight:

1. Harmonic Hall or ST-FMR on the Fig. 5 geometry, with a current-flow model for both directions.
2. Pulse trains and an amplitude series with and without Hx, along both directions.
3. Window widths quoted from the map data.
4. Maps with sign-preserving current profiles and field scaled with current.
5. Mesh, anisotropy and DMI variation; deposited input files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: a longitudinal gradient cannot replace Hx | established |
| C-08: gradient only reshapes indeterministic windows | established (the width wording "picosecond-scale" is judged under B-06) |
| C-09: holds with the transverse field | established |
| E-02: indeterminism prevents applications | established |
| E-03: earlier switching had another cause | established |
| B-06: windows are isolated and picosecond-scale narrow | established in part |
| D-01: no switching along the width gradient | established |
| D-03: perpendicular spins are much more effective | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | transverse spins and determinism | 1 | Supported | none | High |
| A-02 | what the cited gradient experiments are | 1 | Contradicted | Minor | Medium |
| A-03 | no earlier modelling | 2 | Cannot Evaluate | Minor | Low |
| A-04 | can the charge-current gradient be isolated | 1 | Partially Supported | Minor | High |
| A-05 | damping-like efficiency 0.2 | 1 | Supported | none | Medium |
| A-06 | how the transverse field is modelled | 2 | Partially Supported | Minor | High |
| B-01 | Hx needed for determinism | 1 | Supported | none | High |
| B-02 | irregular events without Hx | 1 | Supported | none | Medium |
| B-03 | sensitivity to pulse width | 1 | Supported | none | High |
| B-04 | threshold current density | 1 | Supported | none | High |
| B-05 | effect of Hy on the uniform-current windows | 1 | Partially Supported | Minor | Medium |
| B-06 | only narrow indeterministic windows | 2 | Partially Supported | Major | High |
| B-07 | how tightly pulses must be constrained | 2 | Partially Supported | Minor | Medium |
| B-08 | windows of tens of picoseconds | 2 | Contradicted | Major | High |
| C-01 | oscillation under a gradient | 1 | Supported | none | High |
| C-02 | large precession and reversal | 1 | Supported | none | High |
| C-03 | no monotonic promotion of switching | 2 | Supported | none | Medium |
| C-04 | switching at vanishing average current | 2 | Partially Supported | Minor | High |
| C-05 | highest-current region switches first | 1 | Unsupported | Minor | Medium |
| C-06 | effect of the transverse field on the maps | 2 | Partially Supported | Minor | High |
| C-07 | outcomes cannot be predicted by any simple model or symmetry | 2 | Unsupported | Minor | Medium |
| C-08 | a gradient only reshapes indeterministic windows | 2 | Supported | none | Medium |
| C-09 | conclusion holds with the transverse field | 2 | Supported | none | Medium |
| D-01 | no switching along the width gradient | 2 | Supported | none | Medium |
| D-02 | size of the experimental relative gradient | 1 | Contradicted | Minor | High |
| D-03 | perpendicular spins shown to be much more effective | 2 | Partially Supported | Major | Medium |
| D-04 | deterministic switching by transverse current | 2 | Partially Supported | Major | Medium |
| D-05 | asymmetries generate the perpendicular spins | 2 | Unsupported | Major | Medium |
| D-06 | no z spins from a longitudinal gradient | 1 | Supported | none | High |
| D-07 | wafer wedges give negligible gradients | 2 | Supported | none | Medium |
| E-01 | a longitudinal gradient cannot replace Hx | 2 | Supported | none | Medium |
| E-02 | indeterminism prevents applications | 2 | Supported | none | Medium |
| E-03 | earlier switching had another cause | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yang et al., JMMM 489, 165474 (2019) [14] | abstract | confirmed |
| C-002 | Chen et al., ACS AMI 11, 30446 (2019) [15] | abstract | confirmed |
| C-003 | Shu et al., Phys. Rev. Appl. 17, 024031 (2022) [16] | abstract | confirmed |
| C-004 | Han et al., Adv. Funct. Mater. 36, e23908 [7] | abstract | confirmed |
| C-005 | Liu et al., Adv. Mater. 36, 2406552 (2024) [33], arXiv:2408.05504 | full text | confirmed |

## Appendix C: Limits of this review

- [14]-[16] and [7] were read as abstracts only; other references were checked as records, not for content. [3], [24], [37], [38] were not opened.
- Figures are embedded at 96 dpi; readings from maps are limited to about ±0.05 ns and ±0.03e12 A/m2.
- No simulation was rerun. The symmetry argument is the reviewer's derivation.
- Layer thicknesses and pulse duration of the experiment are not in the paper, so no current density was computed.
