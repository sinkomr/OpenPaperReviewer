# Phase 3: Group B, Roughness metrics

### B-01: height metrics are slope-blind

**Claim (verbatim).** "the invariance of average roughness to the slope angle renders average roughness an ineffective metric for properly accounting for the effect of surface roughness on field limitations." (Sec. III.B, p. 3)

Eqs. 1–7 are correct for a triangle wave (uniform height distribution: Ra = δ/4, Rq = δ/√12, Rz = δ, Rsk = 0, Rku = 9/5). My recomputation of η and β confirms they vary with θ at fixed δ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.B, p. 3
- **Summary:** Ra = δ/4 for a triangle wave at any slope, while η and β depend on slope.

### B-02: slope-containing metrics

**Claim (verbatim).** "Even metrics that contain some slope information, such as RMS slope, surface area, or power spectral density, do not contain the necessary structure required to connect surface morphology to magnetic field enhancement, Bean–Livingston barrier suppression, and impurity redistribution." (Sec. III.B, p. 3)

**Internal evidence.** Asserted without a calculation. For the triangle wave used throughout, RMS slope is tan θ and the area ratio is sec θ. Together with Ra = δ/4 they give both δ and θ, which determine the whole profile and hence η, β and the diffusion solution.

**Alternatives.** On a real surface a global scalar metric cannot locate the worst local feature, and a power spectrum discards phase, which carries crest and trough sharpness. That narrower statement is sound.

**Strongest reading.** Global scalar metrics do not identify the most severe local defect on an irregular surface; a height metric paired with a slope metric does describe an ideal corrugation.

**Severity.** Minor: the conclusions name Ra and ask for slope angle and geometry to be considered explicitly (Sec. V, p. 11), which stands without this sentence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B, p. 3
- **Would settle it:** Test whether Ra plus RMS slope predicts the median and tail of the η and β maps on several surfaces.
- **Summary:** For the paper's own geometry, Ra with RMS slope fixes the surface completely.

### B-03: equal Ra, different fields

**Claim (verbatim).** "two corrugated surfaces with identical Ra can have substantially different local slopes and, consequently, substantially different magnetic field enhancement and vortex-entry thresholds." (Sec. IV, p. 10)

At fixed δ, Ra is fixed while θ is free; the maps of Figs. 3 and 7 and my recomputation show β and η changing with θ (β strongly; periodic η more weakly, and non-monotonically).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 10
- **Summary:** Follows from the geometry and the model.

### B-04: BCP/EP trends do not transfer

**Claim (verbatim).** "roughness trends derived from buffered chemical polished and electropolished Nb cavities do not capture the impact of nanoscale surface morphology on SRF Nb thin film performance" (Abstract)

**Internal evidence.** Eqs. 1–7 show height-only metrics cannot distinguish slopes. No cavity, RF or magnetometry data on this or any film are presented, so the effect on 'performance' is model inference. The film has one scan (P-10).

**Literature.** The bulk-Nb study the paper builds on already argues from local slope and step height, not Ra [C-002].

**Alternatives.** Nb/Cu shortfalls may come from film microstructure, impurity phases, interface thermal resistance or trapped flux. For example, the near-field work cited by the paper attributes vortex nucleation in HiPIMS Nb/Cu films to a low-Tc surface phase [C-005]. Nothing here separates these from topography (P-5).

**Strongest reading.** Height-only roughness averages cannot by themselves predict field enhancement or barrier suppression from nanoscale corrugation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. III.B, IV; C-002; C-005
- **Would settle it:** Films of matched Ra but different corrugation slope, with vortex-penetration or cavity measurements.
- **Summary:** Shown for height-only metrics within a model; no performance comparison is made.

### B-05: film versus sloped step

**Claim (verbatim).** "Despite having the lower average surface roughness the film's defect structure is substantially different, hosting a larger internal angle which degrades the surface barrier much more than the sloped-step geometry." (Sec. IV, p. 11)

**Internal evidence.** No sloped-step value at matched (δ, θ) is shown. I computed it with the same image-vortex model (sloped step f = [w/(w−1)]^(θ/π), ξ = 40 nm):

| δ (nm), θ | step η | periodic η | isolated η |
|---|---|---|---|
| 16, 30° | 0.878 | 0.876 | 0.770 |
| 30, 22° | 0.838 | 0.792 | 0.705 |
| 30, 30° | 0.824 | 0.798 | 0.681 |
| 30, 45° | 0.811 | 0.828 | 0.658 |

These use a vertical nucleation direction, as the paper does; minimizing over direction, as the bulk study does [C-002], lowers the step values by under 0.01. The 'much more' appears only if the film is treated as an isolated groove.

**Authors' reply.** An isolated groove with the trough's internal angle is much worse than a step (0.68 against 0.82 at 30 nm, 30°). The claim is about the film, whose neighbouring crests remove most of that difference in the paper's own periodic model.

**Alternatives.** The periodic model is the paper's own description of the film.

**Strongest reading.** A corrugation trough suppresses the barrier about as much as, or slightly more than, a step of equal height and slope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 11
- **Would settle it:** A table of η for step and periodic groove at matched δ and θ.
- **Summary:** At equal height and slope, step η minus periodic-groove η is only −0.02 to +0.06 in the cases computed.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
