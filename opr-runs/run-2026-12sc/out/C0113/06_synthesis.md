# Review of "Thermodynamic signatures of a nearby quantum critical endpoint in UTe2 under intense magnetic field"

| | |
|---|---|
| Paper | arXiv:2611.14185v1 |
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

The paper measures the magnetization and b-axis length of UTe2 through the metamagnetic transition with the field tilted 0–42° from b towards c, and the 1 T susceptibility up to 90°. It reports that the jumps shrink with tilt, extrapolates them to a quantum critical endpoint at 70±10° and 75±10 T, and ties a susceptibility pseudo-gap to the transition. The shrinking jumps are established. The endpoint's location is not. The extrapolation depends strongly on which points and which functional form are used, and 75 T does not sit at 70° on the measured transition line. Two angle dependences that carry the argument are largely geometry: the magnetization jump is measured along the tilted field while the jumping moment is along b, and the low-field susceptibility anomaly follows from the b- and c-axis curves alone.

**In plain language.** A strong magnetic field makes this material jump suddenly into a more magnetized state. Tilting the field makes the jump smaller, and the paper asks where it vanishes. The measurements stop far short of that point, so they are consistent with it existing but do not show where. Part of the apparent change comes from measuring at an angle.

## 2. What the paper establishes

- New pulsed-field magnetization and length data at many angles, showing a first-order step with hysteresis persisting to 41.5–42° and 46–49 T (B-03, C-01, C-03, C-08).
- The strain step falls from 3.35 to 2.6×10⁻⁴ (C-03). This is measured along a fixed crystal axis and is the cleanest evidence that the transition weakens.
- The magnetization step along the field falls from 0.54 to 0.30 µB/U (C-02).
- A detailed angle series of χ(T) at 1 T: a maximum at 33 K along b, none along c (D-01, D-02, D-04, D-05, D-06, D-07).
- Methods done well: both field sweeps are shown, the jump constructions are shown for every angle in the supplement, and the fibre was not detached between angles.
- Imported statements that hold: A-01, A-05, A-10. χ along a tilted field does carry less of the b-axis anomaly (D-03). The statement that the superconductivity question is open is fair (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The endpoint location does not follow from the data (E-01, E-02, E-03)

Straight lines through the Fig. 4 values against θ reach zero at 105±17° (ΔM) and 232±41° (strain step). Only the three highest angles give values near 70° (65±5° and 83±7°). Against Hm the two jumps give 68 T and 99 T. The magnetization jump used here also contains a factor cos θ (see Section 4); removing it moves the all-point linear zero to about 197°. Near a critical endpoint a jump does not close linearly; square-root fits give about 51° to 129° depending on the quantity and range [C-014]. The errors quoted here are fit standard errors. On the paper's own Fig. 1 line, Hm ≈ 34 T/cos θ, so 75 T is at 63° and 70° is near 99 T; the stated error ranges meet that line only at their edge. The source of the earlier PDO value says the endpoint may not exist in this plane [C-002]. What stands: a transition that weakens on tilting, consistent with an endpoint at some higher angle and field. Jump data above 60 T at 45–65° would resolve it.

#### I-2: The susceptibility angle dependence is the b/c tensor mix (E-06)

In linear response χ(θ) = χb cos²θ + χc sin²θ. Using only the 0° and 90° curves, this reproduces Δ(∂χ/∂T) at all angles, including its near-zero at 69°, to within 0.19×10⁻⁴ (about 8 % of the 0° value). The fall with angle and the zero near 70° therefore follow from two crystal-axis curves and contain no separate information about a high-field endpoint. What stands: for H ∥ b a susceptibility maximum and Hm plausibly share one scale [C-011]. Showing χ minus the tensor mix would reveal any remaining angle effect.

![Comparison of the plotted angle dependences with geometric expectations](figures/angle_dependence.png)

*What to look at. (a) The crosses (values read from Fig. 4a) follow the line computed from the 0° and 90° curves of Fig. 3b alone. (b) Dividing the magnetization jump by cos θ brings it close to the length jump. Redrawn by the reviewer from Figs. 3b and 4a of Gen et al., arXiv:2611.14185v1; CC BY 4.0 as shown on the arXiv page; values digitized and recomputed.*

#### I-3: Confirmation and disappearance are stated without data there (E-04, E-05)

The paper says it confirms the endpoint indicated by [18] and [27]. [18] extrapolated it. [27] observed no disappearance: it reports a region with a jump extending to at least 60°, a step seen to 58.5° in a sample slightly off the plane, and calls both a cos θ dependence and, following [18], a disappearance near 60–65° plausible [C-001] (A-03). The paper's own field-dependent data stop at 42°. What stands: the present results are consistent with earlier extrapolations, and attenuation is seen up to 42°.

## 4. Minor and cosmetic points

- **Part of the angle dependence of ΔM is projection onto the field (C-05, C-06).** Only the b-axis moment jumps in this plane [C-001], and the paper's data indicate that it measures M along H (low-field slope 1.32 times larger at 41.5° than at 0°). ΔM then contains cos θ. Δ(ΔL/L)/ΔM rises from 6.2 to 9.0; with ΔM/cos θ it is 6.2, 6.2, 6.0, 6.3, 6.8 (figure, panel b). The proposed tilt towards a is at most needed for the remainder. The paper's inference that Hm tuning dominates survives; the 45 % fall in ΔM is about 28 % for the b-axis jump.
- A-03: [27] gives disappearance near 60–65° only as one plausible reading; say so.
- A-02: the 64°, 77 T of [18] is an extrapolation with a stated alternative.
- A-04: the torque jump of [29] has a local minimum near 25° [C-005].
- A-06: [35] gives T* ≈ 12 K, not 15 K [C-006].
- A-07: [12] gives a critical end point near 11 K; [15] follows the crossover to 28 K. Tχmax is 33 K on p. 2 and 35 K on p. 4 (the second is the literature value).
- A-08: ref. [41] could not be opened. A-09: the [42] abstract reports fluctuations diverging near the critical region.
- B-01: pulsed M is about 0.62 of χH from the paper's own SQUID data; describe the calibration. This affects the absolute ΔM and ∂Hm/∂pb.
- B-02: the reliability comparison of the two strain read-outs is asserted.
- B-04: the Hm offset (about 3 T at 41.5°) may need more than the stated ±5° tilt.
- C-04: Δ(ΔL/L) is printed as −3.35×10⁻³ on p. 3; −6.0 T/GPa follows from 10⁻⁴. No uncertainty.
- C-07: the strain step is not monotonic within scatter below 37°.
- E-07, F-01: the proposed mechanism and the fluctuation collapse are untested suggestions.
- χ(33°) exceeds both principal-axis curves near 30 K, which points to few-per-cent offsets between runs.

## 6. References

[22], [28], [14], [34], [39] support their use. [15], [18], [27], [29], [35], [12], [42] support it in part. [41] could not be read. Most were read as arXiv versions.

## 7. Methods

Magnetostriction step heights are sound. The magnetization's absolute scale and calibration are open. The susceptibility series lacks the tensor-form comparison. Angle calibration is not described across three separate crystals. The endpoint extrapolation has no stated fit. No data statement.

## 8. What would settle the open questions

1. Jump measurements above 60 T at 45–65°, with b-axis magnetization or M/cos θ, and a fit of stated critical form (resolves I-1, I-3). This is the main experiment.
2. A reanalysis of existing data: ΔM/cos θ, and χ(θ) minus χb cos²θ + χc sin²θ (resolves I-2 and the projection point in Section 4).
3. Temperature dependence of the CEP against θ, which the paper itself proposes.
4. Magnetization calibration against SQUID data and orientation checks for each mount.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Jumps decrease with angle | established |
| E-01: Endpoint angle 70±10° | established in part |
| E-02: Endpoint field 75±10 T | established in part |
| E-03: Data support a terminating endpoint | established in part |
| E-04: Endpoint confirmed | established in part |
| E-05: Signatures disappear beyond endpoint | established in part |
| E-06: Pseudo-gap tied to transition | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | First-order metamagnetism at 34 T | 1 | Supported | — | High |
| A-02 | PDO endpoint at 64°, 77 T | 2 | Partially Supported | Minor | High |
| A-03 | [27] sees the jump disappear at 60° | 2 | Partially Supported | Minor | High |
| A-04 | Torque jump grows with angle | 1 | Partially Supported | Minor | Medium |
| A-05 | Fluctuations enhanced at 30–35° | 1 | Supported | — | High |
| A-06 | T* about 15 K | 1 | Partially Supported | Minor | High |
| A-07 | CEP at 7 K, crossover to 35 K | 1 | Partially Supported | Minor | High |
| A-08 | URhGe: tilt destabilizes superconductivity | 1 | Cannot Evaluate | Minor | Low |
| A-09 | URhGe: fluctuations reduced | 1 | Partially Supported | Minor | Medium |
| A-10 | Tχmax ∼ Hm | 1 | Supported | — | Medium |
| B-01 | Absolute magnetization | 2 | Partially Supported | Minor | Medium |
| B-02 | Camera method more reliable | 1 | Unsupported | Minor | Low |
| B-03 | Hm rises to about 50 T | 1 | Supported | — | High |
| B-04 | Hm offset from a tilt | 1 | Partially Supported | Minor | Medium |
| C-01 | Jumps decrease with angle | 2 | Supported | — | High |
| C-02 | ΔM values | 1 | Supported | — | Medium |
| C-03 | Strain step values | 1 | Supported | — | High |
| C-04 | ∂Hm/∂pb = −6.0 T/GPa | 2 | Partially Supported | Minor | Medium |
| C-05 | Jumps vary alike with Hm | 2 | Partially Supported | Minor | Medium |
| C-06 | Faster ΔM fall from a tilt | 2 | Partially Supported | Minor | Medium |
| C-07 | Continuous decrease | 1 | Partially Supported | Minor | High |
| C-08 | 45 % and 20 % reductions | 1 | Supported | — | High |
| D-01 | χ maximum for H ∥ b | 1 | Supported | — | High |
| D-02 | Anomaly weakens with angle | 1 | Supported | — | High |
| D-03 | Lower sensitivity to correlations | 2 | Supported | — | High |
| D-04 | No anomaly along c | 1 | Supported | — | Medium |
| D-05 | Derivative peak at 13–15 K | 1 | Supported | — | High |
| D-06 | Amplitude values | 1 | Supported | — | High |
| D-07 | Amplitude zero near 70° | 2 | Supported | — | High |
| E-01 | Endpoint angle 70±10° | 2 | Partially Supported | Major | Medium |
| E-02 | Endpoint field 75±10 T | 2 | Partially Supported | Major | Medium |
| E-03 | Data support a terminating endpoint | 2 | Partially Supported | Major | High |
| E-04 | Endpoint confirmed | 2 | Partially Supported | Major | High |
| E-05 | Signatures disappear beyond endpoint | 2 | Partially Supported | Major | High |
| E-06 | Pseudo-gap tied to transition | 2 | Partially Supported | Major | High |
| E-07 | Origin of endpoint | 2 | Unsupported | Minor | Medium |
| F-01 | Collapsing fluctuations there | 2 | Partially Supported | Minor | Medium |
| F-02 | Link to superconductivity open | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Czajka et al., Limited coincidence between ultrahigh-field superconductivity and line of metamagnetic endpoints in UTe2, arXiv:2603.03500 (2026) (arXiv:2603.03500) | full_text | confirmed |
| C-002 | Z. Wu et al., A quantum critical line bounds the high field metamagnetic transition surface in UTe2, Phys. Rev. X 15, 021019 (2025) (doi:10.1103/PhysRevX.15.021019) | full_text | confirmed |
| C-003 | T. Thebault et al., Boosted magnetic fluctuations at the onset of superconductivity in UTe2 beyond 40 T, Phys. Rev. B 113, L220503 (2026) (arXiv:2505.09351) | full_text | confirmed |
| C-004 | R. Schönemann et al., Sudden adiabaticity signals reentrant bulk superconductivity in UTe2, PNAS Nexus 3 (2023) (doi:10.1093/pnasnexus/pgad428) | full_text | confirmed |
| C-005 | T. Helm et al., Field-induced compensation of magnetic exchange as the possible origin of reentrant superconductivity in UTe2, Nat. Commun. 15, 37 (2024) (doi:10.1038/s41467-023-44183-1) | full_text | confirmed |
| C-006 | K. Willa et al., Thermodynamic signatures of short-range magnetic correlations in UTe2, Phys. Rev. B 104, 205107 (2021) (doi:10.1103/PhysRevB.104.205107) | full_text | confirmed |
| C-007 | W. Knafo et al., Magnetic-field-induced phenomena in the paramagnetic superconductor UTe2, J. Phys. Soc. Jpn. 88, 063705 (2019) (doi:10.7566/JPSJ.88.063705) | full_text | confirmed |
| C-008 | A. Miyake et al., Metamagnetic transition in heavy fermion superconductor UTe2, J. Phys. Soc. Jpn. 88, 063706 (2019) (doi:10.7566/JPSJ.88.063706) | full_text | confirmed |
| C-009 | A. Miyake et al., Magnetovolume effect on the first-order metamagnetic transition in UTe2, J. Phys. Soc. Jpn. 91, 063703 (2022) (doi:10.7566/JPSJ.91.063703) | full_text | confirmed |
| C-010 | Z. Wang et al., Easy-plane anisotropy of magnetic fluctuations in UTe2, arXiv:2609.26869 (2026) (arXiv:2609.26869) | full_text | confirmed |
| C-011 | W. Knafo, Magnetism in heavy-f-electron metals, arXiv:2107.13458 (2021) (arXiv:2107.13458) | full_text | confirmed |
| C-012 | Y. Tokunaga et al., Reentrant superconductivity driven by quantum tricritical fluctuations in URhGe: Evidence from 59Co NMR in URh0.9Co0.1Ge, Phys. Rev. Lett. 114, 216401 (2015) (doi:10.1103/PhysRevLett.114.216401) | abstract | confirmed |
| C-013 | F. Lévy, I. Sheikin, A. D. Huxley, Acute enhancement of the upper critical field for superconductivity approaching a quantum critical point in URhGe, Nature Phys. 3, 460 (2007) (doi:10.1038/nphys608) | metadata | unverified |
| C-014 | A. J. Millis, A. J. Schofield, G. G. Lonzarich, S. A. Grigera, Metamagnetic quantum criticality in metals, Phys. Rev. Lett. 88, 217204 (2002) (doi:10.1103/PhysRevLett.88.217204) | full_text | confirmed |

## Appendix C: Limits of this review

- [41] was not opened (publisher 503; no open copy found). [42] was read as an abstract only.
- Sources other than [34] and [39] that have journal versions were read as arXiv preprints; the published versions were not opened. I-3 and the projection point rest partly on arXiv:2603.03500v1.
- [33] and [31] were not opened; most background references were not checked.
- Values were read and digitized from raster figures; no raw data are available. Reading uncertainties: about ±0.005 µB/U, ±0.05×10⁻⁴ in strain, ±0.03×10⁻⁴ emu/mol Oe K.
- The tensor comparison assumes M along H, φ near 0 and linear response at 1 T.
