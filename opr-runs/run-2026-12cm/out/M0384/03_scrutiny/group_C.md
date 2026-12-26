# Group C: Lift mechanism

### C-01: A lift competing with weight

**Claim (verbatim).** "which generates a vertical lift that competes with the frequency-independent buoyant weight" (Abstract)

**Internal evidence.** No force is measured or computed. Experiments in this paper report no particle height. Fig. S1, one simulated trajectory, shows z/rpart rising from 2 to about 3.7 as the particle meets the obstacle and leaves. Eq. 5 sets FL equal to the buoyant weight at r = rsc; ρp and χ are never given, so the balance cannot be checked. Estimate (assumed Δρ = 200 kg/m³): Fg = (4π/3)a³Δρg = 1.3e-13 N; at r = 7 µm, f = 20 Hz, ηa⁴f/r² = 1.6e-14 N, so χ ≈ 8 would be needed.

**Literature.** The group's earlier preprint reports vertical motion of rollers in such lattices from image intensity and a pressure lift in simulations [C-002].

**Alternatives.** Contact or electrostatic interaction with the obstacle, and rotation–translation coupling with the obstacle's side face (see C-04), can also raise a particle.

**Standard practice.** Measure z(t) at the obstacle (P-16, demonstrated by the same group in ref. 23).

**Strongest reading.** In the bead simulation the particle rises near the obstacle; that a lift balances weight in the experiment is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Fig. S1; C-002
- **Would settle it:** Measure rsc and particle height for particles of the same size and different density.
- **Summary:** Lift appears in one simulation; no experimental height or force balance.

### C-02: Finite obstacle height causes the lift

**Claim (verbatim).** "finite obstacle height breaks the vertical symmetry of the rotational flow, generating a hydrodynamic lift" (Abstract; Sec. III.A; Sec. IV, p. 8)

**Internal evidence.** Obstacle height is never varied, in experiment or simulation, so its role cannot be isolated. The obstacle (11.5 µm) is 2.3 particle diameters tall, and the particle would need to be near its top for flow to "escape over" it as argued. The continuous wall of the same height gives larger d with a similar exponent (0.52 ± 0.07 from Fig. 4c); it is not a control for height.

**Literature.** Ref. 23 preprint says the sliding speed in a lattice falls at large particle height because of the finite obstacle height [C-002]; it does not compare obstacle heights. Ref. 34's abstract concerns traction on bumpy surfaces and does not mention lift [C-008].

**Alternatives.** Lift from rotation–translation coupling with the side face exists for an arbitrarily tall wall. Leading-order estimate U = (Ωa/8)(a/h)⁴ (recalled far-field result, not verified here) (h: sphere centre to wall) at f = 40 Hz gives about 9 µm/s at h = 4.3 µm (closest approach, if r is measured from the particle centre) and 3 µm/s at 5.5 µm, against a sedimentation speed 2a²Δρg/(9η) = 1–8 µm/s for an assumed Δρ = 100–600 kg/m³. It falls as h⁻⁴, to about 0.4 µm/s at the 40 Hz plateau (9.2 µm): it could matter during approach, much less at the plateau.

**Standard practice.** Vary obstacle height at fixed f: the lift and rsc should fall for tall pillars if the claim is right (P-6, P-10).

**Strongest reading.** Obstacles of this one height deflect the particle, and simulations show it rising.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Fig. 4c; C-002
- **Would settle it:** Pillars of several heights (for example 5, 11.5 and 40 µm) with height tracking.
- **Summary:** No obstacle-height variation supports the finite-height cause.

### C-03: Lift absent in the large-obstacle limit, citing ref. 23

**Claim (verbatim).** "producing a vertical hydrodynamic lift that is absent in the large-obstacle limit" (Sec. I, p. 2)

**Internal evidence.** The paper offers no large-obstacle or tall-obstacle data with height information.

**Literature.** Ref. 23 read as arXiv:2505.21702v1 [C-002] reports that the lift's effect in the lattice diminishes as the particle rises above the finite obstacles; it does not state that the lift is absent for large obstacles. The published version (10.1103/2f4p-2xy7) returned 403 and was not read, so the citation itself is recorded as Could not access.

**Alternatives.** The statement may be right; it has not been shown here.

**Standard practice.** A large-obstacle comparison.

**Strongest reading.** An expectation, not an established result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I; C-002
- **Would settle it:** A wide, tall pillar measured with the same height method.
- **Summary:** No data here show it; the preprint of the cited work does not state it.

### C-04: Coupling lift acts only at short distances

**Claim (verbatim).** "However, such lift occurs only at short distances" (Sec. III.A, p. 5)

**Internal evidence.** Offered as the reason a tall obstacle gives no lift; the next sentence adds a symmetry argument, with no calculation.

**Literature.** Ref. 32 (arXiv:1811.05168v4) treats pairs of rotlets above a floor [C-004]; ref. 33 (arXiv:2607.14053v1) treats rollers confined by side walls with translation resistance [C-005]. Neither, as read, gives a range for the lift on a roller facing a vertical wall.

**Alternatives.** Wall-induced translation decays steeply (as h⁻⁴ in the recalled far-field result), which favours the paper at the plateau, but near closest approach it need not be negligible against sedimentation (estimate in C-02).

**Standard practice.** Compute the vertical velocity of the sphere near a tall wall at the measured gaps.

**Strongest reading.** Wall coupling weakens quickly with distance; whether it is negligible here is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A; C-004; C-005
- **Would settle it:** A wall-corrected calculation of vertical velocity against sedimentation speed at r = 3–10 µm.
- **Summary:** Cited preprints do not show it, and no estimate is given.

### C-05: Vertical displacement weakens coupling and sets rsc

**Claim (verbatim).** "The resulting vertical displacement weakens the hydrodynamic coupling with the substrate, leading to a scattering distance that increases" (Abstract)

**Internal evidence.** Height is not measured in this paper's experiments; δ(z/a) is not specified; the sentence "the obstacle-induced pressure force is less strongly affected" is not quantified. Fig. S4c,d (solid wall, RPY) shows z rising with d and v∥ scattered around small values.

**Literature.** Ref. 23 preprint: free-roller coupling depends on height and the lift lets rise in the lattice [C-002]. Ref. 31 was not accessible [C-007].

**Alternatives.** A larger rsc with f could also come from lateral repulsion against a force that does not scale with f (friction or adhesion to the substrate), without any height change.

**Standard practice.** Correlate z with r at several f (P-16).

**Strongest reading.** Raising a roller weakens its substrate coupling; that this sets the measured rsc is plausible and not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Fig. S1; C-002
- **Would settle it:** Simultaneous z and r at the plateau for each f, compared with the free-roller ξ(z).
- **Summary:** The causal chain is not measured in experiment.

### C-06: Square root follows from the assumed scalings

**Claim (verbatim).** "The square-root scaling follows directly from the lift scaling linearly with f and decaying as r−2" (Sec. III.A, p. 5)

**Internal evidence.** Algebra: χηa⁴f/r² = (4π/3)a³Δρg gives r = [3χηaf/(4πΔρg)]^1/2; units are correct. The premises are assumed: FL ∝ r⁻² rests on Eq. 3, where p ∼ ηu/a and area a². Taking the gap r as the pressure length (p ∼ ηu/r) gives r⁻³ and rsc ∝ f^1/3. The paper itself calls Eq. 3 effective at separations comparable to the particle size.

**Literature.** No source derives the r⁻² lift.

**Alternatives.** Other decay laws give other exponents that the data also allow (B-05).

**Standard practice.** A computed F_z(r) from the bead model, which the authors have (P-20).

**Strongest reading.** If the lift fell as r⁻² the exponent would be 1/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 3–5
- **Would settle it:** Plot simulated vertical force against r at fixed height.
- **Summary:** The implication is correct; the r⁻² premise is an unvalidated choice.

### C-07: Simulation shows rise and retreat

**Check.** Fig. S1 shows the distance falling and recovering while height rises. It is one run at an unstated frequency with obstacles taller than in experiment (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Summary:** Fig. S1 shows what is described.

### C-08: Asymmetry suppressed for large obstacles

**Claim (verbatim).** "For much larger obstacles, this asymmetry is suppressed, consistent with the stable hydrodynamic trapping reported previously" (Sec. III.A, p. 5)

**Internal evidence.** No large-obstacle simulation or experiment is shown.

**Literature.** Ref. 21 [C-001] finds trapping behind cylinders larger than its rollers and for a wall; it does not analyse vertical asymmetry or lift.

**Alternatives.** Trapping there involves Brownian entry into a wake attractor, a different process that does not test this mechanism.

**Standard practice.** A large-obstacle height measurement.

**Strongest reading.** Trapping has been reported for large obstacles; the link to suppressed lift is conjecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A; C-001
- **Would settle it:** Height measurement near a large pillar.
- **Summary:** Asserted; ref. 21 does not address vertical asymmetry.

### C-09: Ref. 21: trapping at an orbit radius

**Claim (verbatim).** "the particle becomes hydrodynamically trapped at a well-defined orbit radius, escaping only through thermal fluctuations" (Sec. I, p. 1)

**Internal evidence.** Citation statement in the introduction.

**Literature.** Ref. 21, published text read [C-001]: "the trapped microrollers do not orbit the cylindrical obstacle but rather converge to a single point" behind it, and Brownian motion is needed to enter as well as to leave.

**Alternatives.** None.

**Standard practice.** Quote the source's picture: a wake attractor.

**Strongest reading.** Large obstacles can trap rollers, and escape is by thermal noise.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Reword the sentence to match ref. 21.
- **Summary:** Ref. 21 says trapped rollers do not orbit; they sit at a point in the wake.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
