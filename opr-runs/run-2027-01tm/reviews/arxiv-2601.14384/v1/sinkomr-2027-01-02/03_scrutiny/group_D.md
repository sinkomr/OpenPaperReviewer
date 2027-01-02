# Group D: Mechanism and theory

### D-01: MBS hybridization

**Claim (verbatim).** "the constant vortex separation inherent to the CJJ geometry prevents any potential MBS from hybridizing [30, 31]; therefore, the MBSs expected in our CJJ would be locked at zero energy and not contribute to the supercurrent." (p. 4)

**Internal evidence.** Rotational symmetry makes any splitting independent of φ in an ideal circle, so it carries no current. Constant separation does not by itself make the splitting zero: that needs the separation to exceed the Majorana localization length, which is not estimated (at nv = 8 the spacing is of order 0.4 µm for the ~3 µm circumference). The measured current at nv ≠ 0 exists only because the symmetry is broken (B-01), and then splitting may depend on φ.

**Literature.** Park and Recher [C-015] (abstract) propose rotating two zero-energy Majorana states in a Corbino junction, an idealized setting.

**Strongest reading.** In an ideal symmetric junction with well-separated vortices, these states do not contribute.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Eq. (2); C-015
- **Would settle it:** Estimate the localization length against vortex spacing.
- **Summary:** Holds for an ideal symmetric junction with well-separated vortices; neither is quantified.

### D-02: Parity and dynamics excluded

**Check.** Each field point is a new field cool, so a frozen fermion parity would differ at random between points, yet points within a plateau agree. Parity could persist between the two bias sweeps of one cool-down, but that would not give a reproducible alternation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods, Fig. 2e
- **Summary:** Reproducibility across field cools argues against these mechanisms.

### D-03: Boundary condition switch

**Check.** A π phase for an outer Majorana mode encircling an odd number of flux quanta, relative to the inner mode, agrees with the parity dependence in Grosfeld and Stern [C-013], where the field boundary conditions depend on (−1)^Nv. Note that the preprint of ref. [28] [C-002] states the absolute assignment differently (inner mode periodic; outer periodic for even nv, antiperiodic for odd). The relative parity is the same. The paper should say which was used in Fig. 3c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-013; C-002
- **Summary:** The relative parity-dependent sign change is standard.

### D-04: Model against data

**Claim (verbatim).** "The numerical results stunningly reproduce our experimental findings, revealing a robust even-odd polarity switching" (p. 5, Fig. 3c)

**Internal evidence.** Fig. 3c alternates for nv = 2–9 (nv = 1 is about +0.001). Its sign is positive for odd and negative for even nv. The circular device (Fig. 2e, C-04) is the reverse: negative for odd, positive for even nv > 0. Model |η| is 0.001–0.035; measured |η| is 0.05–0.2, and the model's odd-nv values grow from 0.001 to 0.008 while the data show no such trend.

**Literature.** Lesser et al. [C-002] (preprint) state that a symmetry-broken Majorana model gives even-odd polarity switches, and state a boundary-condition assignment that differs from this paper's (D-03). The published version was not opened.

**Best reply.** SI V says directly matching model and experiment is challenging and that parameters were chosen for the edge physics. That covers magnitude, but p. 5 ("stunningly reproduce") and D-07 ("strong agreement") go on without the limitation, and it does not mention polarity.

**Alternatives.** The overall sign may depend on current and field conventions and on the sign of Δ′ − Δ at the impurity, none stated. If so, the model predicts alternation but not which parity is positive.

**Standard practice.** State conventions and the impurity, and compare sign and size (P-27).

**Strongest reading.** The model produces parity alternation, as the data do; it does not reproduce polarity or magnitude as shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. 3c
- **Would settle it:** State sign conventions and Δ′ and replot model and data in one convention.
- **Summary:** Alternation is reproduced; plotted polarity is opposite and magnitude several times smaller.

### D-05: Parameter robustness

**Check.** SI V says t1/t0, Δ/t0, Δ′/Δ and the impurity width were varied by about a factor of two, but shows no data, gives no Δ′ value, and does not vary temperature, size or multiple impurities. The four-ring model there is also not visibly the continuum model as the main text writes it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. V
- **Would settle it:** Show η(nv) across the parameter range.
- **Summary:** Robustness is asserted without data.

### D-06: Trivial model

**Claim (verbatim).** "While a similar model for a non-topological junction can also yield a JDE, the diode polarity computed in this model changes apparently randomly with nv and fails to reproduce the characteristic periodic sign reversal" (p. 5, Fig. 3d)

**Internal evidence.** The non-topological model is not defined anywhere in the paper or SI: no Hamiltonian, parameters or impurity. Fig. 3d shows one run; values for nv = 5–9 are indistinguishable from zero on its scale, so their sign says little. The further statement that the sign is highly sensitive to fine-tuning has no data.

**Literature.** Huang and Wang [C-001] (preprint, v2) construct non-topological Corbino junctions, analytically and numerically, whose diode polarity alternates with vortex parity when the inhomogeneity has suitable Fourier phases.

**Alternatives.** Other inhomogeneity profiles in a trivial junction; not explored.

**Best reply.** The sentence speaks of "this model", and Fig. 3d (p. 5) does show that it does not alternate. That narrower statement stands; the apparent randomness, the fine-tuning and any reading about trivial junctions in general do not.

**Strongest reading.** In the one trivial calculation shown, η does not alternate with parity. This does not show that trivial junctions cannot give alternation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, SI Sec. V; C-001
- **Would settle it:** Define the trivial model and scan inhomogeneity profiles in both models.
- **Summary:** Only the one shown run lacks alternation; the model is undefined, and later work finds trivial junctions that alternate.

### D-07: Model comparison as discriminator

**Claim (verbatim).** "The strong agreement between our experiment and the topological model, combined with the pronounced disagreement with the non-topological case, supports the interpretation that the vortex-parity-controlled JDE originates from the underlying topological superconductivity." (p. 5)

**Internal evidence.** The agreement is in alternation only (D-04), and the disagreement rests on one undefined trivial model (D-06).

**Literature.** A trivial route to the same parity dependence exists in theory [C-001].

**Best reply.** The preprint of ref. [28] states that the parity switching "is unique to junctions whose low-energy physics is described by Majorana modes" [C-002]. Its main text, as read, shows no trivial diode calculation, and [C-001] gives non-topological counterexamples.

**Alternatives.** Structured non-topological inhomogeneity; not excluded.

**Strongest reading.** The data are consistent with the topological edge-mode model. They do not discriminate it from all trivial ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 3; C-001; C-002
- **Would settle it:** Compute what both mechanisms predict when a gate-defined perturbation is tuned or reversed (a test [C-001] proposes for its own mechanism), then measure it where they differ.
- **Summary:** Consistent with the topological model but not discriminating.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-07
- Registry changes made in this phase: none
