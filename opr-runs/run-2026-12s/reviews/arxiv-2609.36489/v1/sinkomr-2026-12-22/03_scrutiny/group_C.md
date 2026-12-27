# Group C: gradient simulations

### C-01: oscillation under a gradient

**Check.** Fig. 4(a): flat trace at ∇J = 0, oscillations at 2e19 and 4e19.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4(a).

### C-02: large precession and reversal

**Check.** Fig. 4(b),(c): mz crosses zero and the 4e19 traces end at -1, the 2e19 traces at +1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4(b),(c).

### C-03: no monotonic promotion of switching

**Claim (verbatim).** "For a certain Jc,0 (∇J), an increase in ∇J (Jc,0) does not necessarily promote the switching event." (p. 3, Fig. 4)

**Internal evidence.** Fig. 4(g)-(i) show alternating regions along both axes. The τ = 5 ns column of Fig. 4(d)-(f) and the ∇J = 2e19 column of Fig. 4(g)-(i) agree within image resolution.

**Literature.** No outside source needed.

**Alternatives.** Alternation could come from discretisation in a soft film (see Methods, Topic 1); not tested.

**Standard practice.** Mesh and parameter convergence are not reported (P-14).

**Strongest reading.** Within this model the final state is non-monotonic in Jc,0 and ∇J.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g)-(i)
- **Summary:** Shown by the maps.

### C-04: switching at vanishing average current

**Claim (verbatim).** "the switching windows are also extended to the vanishingly small Jc,0 values, which differs from the uniform-current case where reversal occurs only after the current density exceeds a certain threshold" (p. 3, Fig. 4(d)-(i))

**Internal evidence.** With Jc = Jc,0 + ∇J x for x from -50 to +50 nm (Fig. 1(d)), ∇J = 2e19 A/m3 gives ∇J × 50 nm = 1.0e12 A/m2 and 4e19 gives 2.0e12. Whenever Jc,0 is below that, the current reverses direction inside the disc: at Jc,0 = 4e11 it runs from -6e11 to +14e11 (30% of the width negative) or -16e11 to +24e11 (40%). This is half of the plane in Fig. 4(g)-(i). As Jc,0 goes to 0 the drive is two opposite currents on the two halves. The paper notes the large local magnitude but not the sign.

**Literature.** No outside source needed; a longitudinal thickness, composition or width wedge carrying a net current cannot make the current run backwards in one part.

**Alternatives.** The windows at small Jc,0 are explained by the large antiparallel local currents, not by a weak wedge-like gradient.

**Defence.** The paper states that the local current density is large at small Jc,0 (p. 3), though not that it changes sign. The abstract and conclusion do not use the small-Jc,0 result, so with that caveat every conclusion stands.

**Standard practice.** A gradient model should keep the current positive, which over 100 nm means ∇J/Jc,0 at most 20 per µm (P-8). The maps use 50-100 per µm at Jc,0 = 4e11; the paper’s device has at most 0.5 per µm.

**Strongest reading.** In this model, a current component antisymmetric in x can switch the disc even with zero net current. This says nothing about wedges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(d), pp. 2-4, Fig. 4
- **Would settle it:** Maps restricted to ∇J ≤ Jc,0/50 nm, ideally at relative gradients near the experimental one.
- **Summary:** The simulated profile reverses the current over part of the disc.

### C-05: highest-current region switches first

**Claim (verbatim).** "The region with the very high current densities is switched first and further triggers the domain wall expansion towards the entire device." (p. 3)

**Internal evidence.** Asserted. In Fig. 4(j) at 1 ns the reversed region is at the left side, where Jc = Jc,0 + ∇J x is smallest (negative) if x is horizontal as in Fig. 1(d); in (k) at 1 ns it is near the lower middle. No snapshot before 1 ns is shown, while the oscillation period in Fig. 4(a) is about 1.5 ns.

**Literature.** No outside source needed.

**Alternatives.** The high-current side may have switched and switched back before 1 ns. The image axes of (j),(k) are not labelled.

**Standard practice.** Show snapshots at short times (P-11).

**Strongest reading.** Nucleation and wall motion occur; where they start is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(j),(k)
- **Would settle it:** Snapshots every 50-100 ps in the first nanosecond, with axes.
- **Summary:** The snapshots shown do not show this order.

### C-06: effect of the transverse field on the maps

**Claim (verbatim).** "Comparing the cases with zero, uniform, and gradient transverse field, the switching phase windows are essentially similar, with only slight shifts." (p. 3, Fig. 4(d)-(i))

**Internal evidence.** Pixel comparison of the embedded maps: zero versus uniform Hy agree on 43% of pixels (d, e) and 55% (g, h), about what unrelated maps with the same colour fractions would give (50-51%). Uniform versus gradient field agree better (59% e, f; 77% h, i). The maps share a banded appearance, but at a given operating point the outcome is often reversed by adding Hy.

**Literature.** No outside source needed.

**Alternatives.** Shifts of half a band width give this result, so the bands may be displaced rather than redrawn; a half-period shift is not slight for the outcome.

**Standard practice.** Quantify the similarity claimed (P-11).

**Strongest reading.** All three field conditions give banded, window-like maps; point-by-point outcomes differ widely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)-(i)
- **Would settle it:** Difference maps between the field conditions.
- **Summary:** Similar in kind, but outcomes change at many points.

### C-07: outcomes cannot be predicted by any simple model or symmetry

**Claim (verbatim).** "The switching results cannot be predicted based on any simple models such as coherent macrospin rotation, deterministic domain wall depinning, or any symmetry analyses." (p. 3)

**Internal evidence.** No macrospin or domain-wall model is compared with the simulations.

**Literature.** No outside source needed.

**Alternatives.** Symmetry does predict something definite: the mirror in C-08 maps the initial-up outcome to the initial-down outcome.

**Standard practice.** A negative statement about "any" model needs a test of at least one (P-6).

**Strongest reading.** The individual outcomes look irregular and no predictive rule is offered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** A macrospin calculation compared with the maps.
- **Summary:** Not tested, and symmetry does constrain the outcomes.

### C-08: a gradient only reshapes indeterministic windows

**Claim (verbatim).** "the longitudinal spin current density can only modify the nucleation and pulse-timing-sensitive oscillations of magnetic domains and thus the picosecond-scale strip-like indeterministic switching windows." (Abstract)

**Internal evidence.** All maps start from mz = +1 with Jc,0 ≥ 0, so the simulations alone cannot show absence of polarity-selected switching. A short argument closes this: the reflection y → -y (plane xz) leaves the current along x, any x-dependence of current or material, Hy(x) and a disc unchanged, but reverses mz. So if a pulse takes up to down, the same pulse takes down to up. Any pulse can then at most toggle the state, never set it. (Reviewer’s derivation.)

The words “picosecond-scale” in this sentence are a width statement, judged separately under B-06 and B-08; this verdict covers the mechanism only.

**Literature.** The abstract of [16] (C-003) states that the symmetry of a bilayer forbids deterministic switching but reports that a longitudinal composition gradient breaks it; a pure x-gradient keeps the xz mirror, so that experiment needs something else.

**Alternatives.** A tilted easy axis in the yz plane or a gradient along y would break the mirror; neither is part of a longitudinal gradient.

**Standard practice.** Run both initial states and both polarities (P-15).

**Strongest reading.** For a mirror-symmetric device, a longitudinal gradient cannot give polarity-selected switching; it changes where toggle windows lie.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; reviewer symmetry argument
- **Summary:** Holds by mirror symmetry; the simulations are consistent with it.

### C-09: conclusion holds with the transverse field

**Claim (verbatim).** "The same conclusions hold robustly when the transverse effective field associated with the spin-current pulse (the sum of the Oersted field and field-like torque) is taken into account." (Abstract)

**Internal evidence.** Fig. 4(b),(c),(e),(f),(h),(i) use one uniform and one graded field, not tied to the current (A-06). The mirror of C-08 holds for any Hy(x), so the conclusion does not depend on the values chosen.

**Literature.** No outside source needed.

**Alternatives.** A z-component of the current’s own field in a tapered conductor is odd in y and keeps the same mirror.

**Standard practice.** A field sweep would be needed if the simulations were the only support (P-14).

**Strongest reading.** Including Hy(x) does not produce polarity-selected switching.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; reviewer symmetry argument
- **Summary:** Mirror symmetry holds for any transverse-field profile.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-08, C-09
- Registry changes made in this phase: none
