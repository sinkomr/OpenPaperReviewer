# Phase 3: Group C, Superheating-field suppression

### C-01: model applied to clean Nb

**Claim (verbatim).** "The effect of corrugated surface roughness on superheating field suppression for superconductors representing clean limit Nb, alloyed Nb and next generation materials with ξ = 40, 13.3 and 3 nm is shown in Fig. 3 (a)." (Sec. III.C, p. 4)

**Internal evidence.** The text states an extreme type-II limit (∇×J ≈ 0) yet uses ξ = 40 nm with λ = 30 nm (p. 2, p. 9) and places the vortex one ξ from a groove of depth 15–30 nm.

**Literature.** The source of the method states its parameter range as λ ≫ ξ and ξ ≪ δ ≪ λ [C-001]. The paper's source for the length scales gives κ = 0.70 for clean Nb [C-003]. A 2026 microscopic study treats clean Nb as a near type-I/II case needing nonlocal, nonlinear theory [C-009].

**Alternatives.** The ξ = 3 nm panel meets κ ≫ 1 if λ is correspondingly long, but still needs ξ ≪ δ.

**Strongest reading.** The maps are estimates for large-κ materials with ξ ≪ δ ≪ λ; for clean Nb they are an extrapolation of unknown error. I verified that my implementation reproduces Figs. 3 and 4, so the issue is applicability, not arithmetic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. III.A, III.C; C-001; C-003
- **Would settle it:** A Ginzburg–Landau or Eilenberger stability calculation at κ ≈ 0.7 on the same groove.
- **Summary:** The model assumes ξ ≪ δ ≪ λ; clean Nb has ξ > λ and δ comparable to ξ.

### C-02: agreement with Kubo

**Claim (verbatim).** "The expression for η in Ref. [23] is an excellent approximation in the prescribed limits, as shown in Fig. 4, but deviates from the numerical solution as the slope angle grows and δ/ξ is small." (Sec. III.C, p. 4)

Recomputing the isolated-groove integral gives η = 0.363 at θ = 70°, δ = 150 nm (Fig. 4 ≈ 0.365) and 0.78 at θ = 5° (≈ 0.79). Kubo's 'prescribed limits' also include ξ ≪ δ ≪ λ [C-001], which parts of the plotted range do not meet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001
- **Summary:** Fig. 4 shows it and the curves reproduce.

### C-03: conservative London estimate

**Claim (verbatim).** "the calculations made in this work provides a conservative estimate of roughness-induced field enhancement and superheating field suppression." (Sec. I, p. 1; III.C, p. 4)

**Internal evidence.** The text argues that neglecting order-parameter suppression makes the London result a lower bound on severity (p. 4). It also calls the isolated groove 'more conservative' in the opposite sense, an upper bound on severity for a periodic surface.

**Literature.** The method requires λ ≫ ξ, δ [C-001]; for ξ > λ, neither the sign nor size of the error follows from that model. Nonlocal electrodynamics at κ ≈ 0.7 [C-003] could weaken or strengthen the estimate.

**Strongest reading.** Neglect of pair breaking tends to understate suppression in large-κ London theory; no one-sided bound is established here, and the reported η combines two opposite biases.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. I, III.C; C-001; C-003
- **Would settle it:** One microscopic or GL calculation for a representative groove, compared with the London value.
- **Summary:** No bound is shown; the model is outside its range and one choice used overstates suppression.

### C-04: isolated groove as metric

**Claim (verbatim).** "the isolated groove geometry represents a more conservative estimate for superheating field suppression and should be used as the conservative metric for the effect of surface roughness on Bsh." (Sec. III.C, p. 4)

Fig. 3 and my recomputation agree that the isolated groove gives lower η than the periodic array (e.g. 0.705 against 0.792 at 30 nm, 22°). Using it as an upper bound on severity is a legitimate design choice; using it as the film's value is not, since the film is a dense array.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Report periodic and isolated maps side by side.
- **Summary:** It is a worst case, not an estimate for a periodic surface.

### C-05: η ≈ 0.65 on the film

**Claim (verbatim).** "reveals a pronounced suppression (η ≈0.65) for a surface whose roughness parameters are only Ra = 6.7 nm and Rq = 8.3 nm." (Sec. III.C, p. 4)

**Internal evidence.** 0.65 is the bottom of the Fig. 5 colour scale. Converting its pixel colours back to η: median ≈ 0.89, 5th percentile ≈ 0.80, 1st ≈ 0.75, and about 0.9 % of pixels below 0.75; the darkest values sit in one elongated feature. The map uses the isolated-groove model on a periodic surface. For the stated typical geometry (δ = 30 nm, θ = 22°, from 150 nm period) I get η = 0.79 periodic and 0.71 isolated; for the Fig. 1(b) depth (16 nm, 13°), 0.87 and 0.81.

**Literature.** The model's range is not met for ξ = 40 nm [C-001].

**Alternatives.** Peak-plane radius (160 nm) and the 5 % fraction set δ(r); no variation is shown (P-6).

**Strongest reading.** Within an image-vortex London model treated as isolated grooves, rare spots reach η ≈ 0.65; typical corrugations give about 0.8–0.9.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 5; C-001
- **Would settle it:** The η distribution (not only the minimum) from the periodic model and from a method valid at κ ≈ 0.7.
- **Summary:** 0.65 is the extreme tail of an isolated-groove map; typical values are about 0.8–0.9.

### C-06: primary degradation

**Claim (verbatim).** "This substantial reduction of the superheating field can account for the primary degradation in achievable field in Nb films." (Sec. III.C, pp. 4–5)

**Internal evidence.** No RF or penetration-field data. With Bsh ≈ 210 mT, the value used in the paper's bulk-Nb predecessor [C-002], η = 0.8 gives about 170 mT and even η = 0.65 about 137 mT, both above the 120 mT quoted for the best Nb/Cu cavity [C-004]. The paper itself takes 210 mT as a limiting field (Sec. III.F). The paper's own β does not simply multiply with η (orthogonal field orientations, p. 10).

**Alternatives.** Impurity phases, grain-boundary weak links, film–substrate thermal resistance, trapped flux (P-5); [C-005] points to a low-Tc phase in HiPIMS films.

**Strongest reading.** Corrugation can lower the local entry field and may be one contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. III.C, IV; C-002; C-004; C-005
- **Would settle it:** Penetration field against groove severity on films otherwise alike.
- **Summary:** No field measurement, and even 0.65 leaves a barrier above the cited 120 mT.

### C-07: closely spaced troughs

**Claim (verbatim).** "This close spacing makes it easy for vortices to nucleate, heat up the surrounding area, and reduce the nearby superheating field, nucleating more vortices and so on." (Sec. III.C, p. 5)

No thermal, vortex-dynamic or experimental support is given. The paper's periodic model in fact shows that close spacing weakens, not strengthens, the static suppression per trough.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C, p. 5
- **Would settle it:** A thermal-feedback estimate with vortex dissipation per trough.
- **Summary:** Asserted; no thermal or dynamic calculation.

### C-08: worse than bulk EP

**Claim (verbatim).** "the characteristic corrugations of the Nb film can produce substantial suppression of the surface barrier than even the most severe defects identified in the previous bulk Nb measurements." (Sec. IV, p. 11)

**Internal evidence.** The comparison sets the film's minimum, 0.65 from an isolated-groove map, against ≈0.77–0.80 for EP grain-boundary steps. The EP study reports η ≈ 0.8 for clean Nb [C-002]. With the periodic model, typical film corrugations give 0.79–0.87, overlapping or milder.

**Authors' reply.** The paper states that it takes the isolated groove as the conservative limit (Sec. III.C), and 'can produce' is hedged. But the bulk steps really are isolated defects and the film's grooves are not; the periodic model reaches 0.65 only for much deeper grooves (about 80 nm at 30°).

**Alternatives.** Differences in scan size, pixel size and the depth estimator (peak plane versus fitted step) can each move an extreme value.

**Strongest reading.** Some local film features may be as severe as, or somewhat more severe than, EP steps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5; C-002
- **Would settle it:** Both surfaces through one pipeline, comparing percentiles of η.
- **Summary:** Compares the film's extreme pixel; with its periodic geometry the values overlap bulk EP.

### C-09: prevalence

**Claim (verbatim).** "whereas the low-η regions in bulk Nb are directly caused by grain-boundary steps, the corrugations in the Nb/Cu film can be ubiquitous across the scan area." (Sec. IV, p. 11)

Fig. 1(a) shows corrugation across most of the scan. In Fig. 5 only about 4 % of pixels have η < 0.8 and under 1 % η < 0.75, even with the isolated-groove model. The sentence that follows (p. 11) extends this to a higher 'prevalence of regions susceptible to low-field vortex penetration' than EP Nb without an area fraction for either surface.

**Severity.** Minor: Fig. 1(a) does show corrugation across the scan, and if typical troughs (η ≈ 0.8–0.9) rival bulk steps they may well be more prevalent; the abstract and conclusion do not rest on the comparison. An area fraction is the missing piece.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 5
- **Would settle it:** Area fraction below a threshold η for both surfaces.
- **Summary:** Corrugations cover the scan; strongly suppressing regions do not.

### C-10: link to microscopy

**Claim (verbatim).** "This may be related to the ubiquitous low-field vortex nucleation observed in recent near-field microwave microscopy measurements [47]." (Sec. IV, p. 11)

The source studies DCMS and HiPIMS films (not ECR) and attributes the third-harmonic signal in five of six HiPIMS films to a surface defect with Tc 6.3–6.8 K [C-005]. It does not test corrugation. The sentence is hedged.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Third-harmonic mapping on this film, correlated with AFM.
- **Summary:** The cited work attributes the signal to a low-Tc surface phase, in differently made films.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
