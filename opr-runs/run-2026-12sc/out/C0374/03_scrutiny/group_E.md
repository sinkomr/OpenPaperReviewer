# Phase 3: Group E

### E-01: Adiabatic threshold falls with T

**Internal evidence.** Asserted; Appendix A assumes Had falls as (1 − T/Tc)^p or linearly and matches it to the pure data.

**Literature.** The adiabatic instability field scales as √(C T*), with C the specific heat and T* = −(d ln jc/dT)⁻¹ [C-002, C-003]. C of a superconductor rises steeply with T while T* ∝ (Tc − T) falls; with a T³ lattice term alone C T* would rise from 5 to 6.5 K, and with an added linear electronic term it is nearly constant or rising. So the sign of dHad/dT is not fixed to negative. A bulk single crystal of another superconductor shows a first-jump field rising with temperature, though it also depends on sweep rate [C-004]. The earlier preprint's adiabatic estimate, Eq. (12), which predicts a falling threshold, writes C in the formula and then drops it from the temperature dependence [C-001].

**Alternatives.** The measured decrease of the pure series may come from something other than the slab adiabatic criterion (edge nucleation in a thin disk).

**Standard practice.** Put C(T) into Had (P-26). The fit to the pure data needs p ≈ 2 (this review's fit), outside the scanned 0.5–1.5.

**Authors' reply.** The pure-nonadecane series has h/hc ≈ 0.01, so it is in effect a measurement of Had for this disk, and it falls (Sec. III); App. A anchors its baselines to that curve. The disk, and so C(T), is the same in every series. This answers most of the objection.

**Strongest reading.** For this disk the near-uncooled threshold falls with temperature, as measured. The general statement that dHad/dT < 0 is not derived, because C(T) is left out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B, App. A; C-002; C-003; C-004
- **Would settle it:** Compute Had(T) with measured C(T) and jc(T) of this disk.
- **Summary:** Holds empirically via the pure series; the theoretical sign omits C(T).

### E-02: Eq. (3) predicts no structure at h/hc ≈ 0.1

**Check.** Re-evaluating Eq. (3) over p, both jc forms, both ρff forms, m = 0–3 gives no interior maximum for h/hc ≤ 0.5; with a linear or p ≈ 2 baseline there is no interior extremum up to h/hc = 1. A shallow minimum near 6.8 K occurs for one p = 0.5 case at 0.1. The result holds for decreasing baselines only (see E-01), and h/hc = 0.1 is assumed (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. A, Fig. 3
- **Summary:** Reproduced for the stated parameter family.

### E-03: Linear-stability branches give at most one extremum

**Internal evidence.** Appendix B says both branches are monotonic in T "through the smooth temperature dependences of jc, C, and κ", with no calculation, and Sec. IV.B concludes the lower of the two shares the restriction and cannot give the observed minimum then maximum.

**Literature.** Eq. (B1) is the uniform-branch expression of Ref. [7] [C-002]; the slab fingering field scales as √(κT*jc/E) [C-003].

**Recomputation.** In Eq. (B1) Had falls (as assumed) while the bracket 2T*h0/(n d jc E) rises with T, so Huni has an interior minimum. With Had ∝ (1 − T/Tc), jc ∝ (1 − T/Tc)^1.5, constant h0, n, E, and bracket 0.8 at 5.8 K, Huni has a minimum at 5.8 K. Taking min(Huni, Hfing), with Hfing ∝ √(κT*jc/E), κ ∝ T and Hfing = 2.5–3 × Had(5.8 K), gives a minimum at 5.8 K followed by a maximum at 6.2–6.5 K with rises of 1.5–9%. The parameters are illustrative, not fitted, and need strong uniform-branch stabilization (bracket near 0.8); the point is only that monotonicity does not follow from the equations.

**Authors' reply.** The claim is about NbTi's dependences in the measured window, not about arbitrary parameters. Eq. (B1) reduces to Eq. (3) at first order, and App. A finds Eq. (3) monotonic at h/hc ≈ 0.1. The counterexample also assumes a falling Had, whereas a C(T) that makes Had rise (E-01) could make (B1) monotonic. So the statement may be true for this disk; it has not been shown, and smoothness of jc, C and κ does not imply it.

**Standard practice.** Evaluate the expressions numerically, as done for Eq. (3) (P-26).

**Strongest reading.** For some parameter choices the branches are monotonic; Eqs. (B1), (B2) alone do not exclude the observed sequence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (B1), (B2); C-002; C-003
- **Would settle it:** Scan Eqs. (B1), (B2) with measured C, κ, jc and n.
- **Summary:** Monotonicity is asserted, not shown; Eq. (B1) can be non-monotonic for plausible forms.

### E-04: Nucleation in the cooling-sensitive uniform branch

**Internal evidence.** App. C finds Ebg = (1–2.5) × 10⁻⁴ V/m, below Ec, and so assigns nucleation to the uniform branch.

**Recomputation.** In Eq. (B1) the uniform instability exists only if h0 < n d jc E/(2T*). With the paper's n = 50–80, d = 0.1 mm, jc = 1.2 × 10⁹ A/m², E = Ebg and T* = (Tc − T)/1.5 = 2.4 K, the limit is about 125–500 W/(m²K). Pure nonadecane (≈10³) already exceeds it, and composites at 10⁴ far exceed it: by these numbers composites should show no uniform jump at all, yet avalanches occur. The hc of Eq. (2), about 10⁵, uses the flux-flow field ρff jc (of order 1 V/m), not Ebg.

**Literature.** Ref. [7] gives Eq. (B1) for films [C-002]; the paper says slab forms apply here, but gives no slab uniform expression with numbers.

**Authors' reply.** App. B says slab forms, not the film Eq. (B1), apply to this disk, and the finding that nucleation is not fingering rests only on Ebg ≪ Ec (App. C), which survives even a tenfold error in C. That part holds. But no slab uniform expression is evaluated, and the comparison of uniform heating with surface cooling is an energy balance that does not depend much on geometry. Factor-of-two conventions could raise the limit to about 1000 W/(m²K), at the pure layer's value but still far below 10⁴.

**Alternatives.** A locally much larger E at weak edge spots, a different h, or a different criterion could restore consistency; none is examined.

**Strongest reading.** The ramp field is far below the fingering threshold, so nucleation is not of the fingering type; which uniform criterion sets the threshold, and how h enters it, is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (B1), App. C; C-002
- **Would settle it:** Evaluate the applicable criterion at Ebg with measured parameters; vary sweep rate.
- **Summary:** Fingering at nucleation is excluded; the uniform criterion and the role of h are not established.

### E-05: Control excludes intrinsic origins; mechanism is in the interface

**Internal evidence.** One pure mounting against three silver mountings (four runs); all silver runs lie above the pure one at high T by about 1.6, a large and consistent difference.

**Literature.** The earlier study of this disk with pure nonadecane reports first-avalanche thresholds falling from about 55 mT at 5.3 K to 31–35 mT at 6.6 K, a fitted slope of roughly −11 mT/K (Fig. 8 of v1, read by eye, ±2 mT/K) [C-001], about half the present −24 mT/K (the slow-ramp and negative-ramp fits there give the same). The plotted 0% points are not those of that figure. The present paper says the procedure is identical and does not say whether its 0% series is new; some points exceed the 60 mT single-ramp range used then. The published version of [15] was not opened.

**Alternatives.** Between-mounting differences (layer thickness, strain from differential contraction, thermometry, indicator placement) are not tested; the paper itself says absolute calibration may differ between series.

**Standard practice.** A repeated control mounting (P-6, P-20).

**Authors' reply.** The earlier pure series is also monotonic, so two pure data sets on this disk show no reversal, and at 6.2–6.5 K the silver-filled series lie above both (by about 1.3 against the earlier one). This supports the first half of the claim. It also shows that pure-layer slopes differ between data sets by about 13 mT/K, comparable to the slope changes attributed to silver, so the step to "the mechanism must reside in the interface" through heat removal still lacks a repeated control.

**Strongest reading.** The difference lies with something that changed between mountings, most plausibly the interface layer; that intrinsic properties of the disk are not its cause is reasonable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Sec. II; C-001
- **Would settle it:** Remount the pure layer, and state the provenance of the 0% data.
- **Summary:** Single control whose slope differs from the earlier series on the same disk.

### E-06: Electromagnetic braking is ineffective

**Check.** At 0.8–7 vol.% isolated particles do not form a sheet able to carry large image currents, which is the basis of braking; this is an accepted argument, not tested here. Layer continuity at the surfaces was checked only by optical microscopy for gradients. Ref. [40] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A, IV.B
- **Summary:** Reasonable at these volume fractions.

### E-07: T* set by NbTi, independent of silver

**Internal evidence.** Maxima or flat-branch ends at about 6.1 (10%), 6.35 (25%) and 6.3 K (50%), with 0.1 K-scale scatter; the 25 wt.% maximum is broad. Three loadings with unknown h cannot show independence of h.

**Alternatives.** The position could follow h, L or n. The paper's own App. A says that in Eq. (3) the position is set by the parameterization, and it offers no other model that fixes T* by jc, C and κ.

**Strongest reading.** No dependence of the turnover temperature on silver content is resolved within about ±0.15 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; App. A
- **Would settle it:** Vary h controllably and measure h and T*.
- **Summary:** Independence is unresolved rather than shown, and attribution to NbTi properties is not derived.

### E-08: Direct signature of the transitional regime

**Internal evidence.** The regime is defined by h approaching hc. h is not measured (D-03); the estimate the paper gives places h a factor 10 below hc by assumption, and its effective-medium value is 100 times below. The step from "the static formula predicts no structure" to "the structure reflects dynamic heat removal" rests on excluding static explanations that are not excluded (E-03, E-04) and on a positive slope that is firm in one series (B-02). The paper states that the predicted sweep-rate dependence has not been measured and that a dynamical theory is deferred.

**Literature.** The stability criterion depends directly on h [C-002], which is why its value matters here.

**Alternatives.** Mounting-dependent effects; an unchanged h with a different nucleation condition.

**Standard practice.** Measured h, repeated mountings, sweep-rate test (P-8, P-12, P-25).

**Authors' reply.** The pure control isolates the interface, Eq. (3) gives no structure at the estimated coupling, braking is ineffective, and Sec. IV.A says the inference does not depend on how h is raised. The reply assumes that h is raised: the estimate is an assumption (D-03) and the homogeneous-medium value says it is not. No narrower form of "direct signature" is established; the data motivate a hypothesis.

**Strongest reading.** Adding silver to the interface changes the shape of Hth(T). Whether this reflects a transitional regime is a hypothesis; it would be falsified if measured h were unchanged, or if Hth showed no sweep-rate dependence over decades.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV, V; C-002
- **Would settle it:** Measure h for each layer and Hth against sweep rate over three decades.
- **Summary:** h is unmeasured and ordinary explanations are not excluded.

### E-09: h_eff is the control parameter

**Internal evidence.** The only variable set was silver content, in three single mountings plus one control. h was not measured, and the paper's homogeneous-medium estimate says it should not change.

**Alternatives.** Any other property of the filled layer (thickness, adhesion, strain, roughness).

**Strongest reading.** Changing the filler of the interface layer changes Hth(T) markedly above 6 K. That the boundary conductance is the controlling variable is a plausible interpretation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1, Sec. IV.A
- **Would settle it:** Vary h by an independent means at fixed layer chemistry, and measure it.
- **Summary:** An effect of the filled layer is shown; control by h is not.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-08, E-09
- Registry changes made in this phase: none
