# Group E: Mechanism and model

### E-01: Single Fermi contour explains the shift

**Claim (verbatim).** "We observe a giant anomalous 𝜑0 -shift of the current-phase relation, which we attribute to the fact that HgTe surface states feature a single Fermi contour." (Abstract)

**Internal evidence.** The weak link is a wire whose surface states wrap all faces (p. 4, Fig. 2a). A Dirac surface locks spin in the local tangent plane, relative to the outward normal n (C-002, C-009): the coupling is ∝ σ·(n × k). For k along the current x, the top face (n = z) and bottom face (n = −z) have opposite spin, ±y. A field B_y therefore shifts their contours by +q and −q: for equal faces the anomalous phases cancel, and the side faces (n = ±y) get no linear shift. A wire has two opposite contours, the compensation the paper says is absent. The paper's model unfolds the wire over 0 ≤ y ≤ 2(ww + h) and applies the same −gµB By σy/2 everywhere (S.8), which in that local frame is a field that reverses in the laboratory between top and bottom. It is therefore a single flat sheet, not a wire. Equivalently, for a wire and leads symmetric under a half-turn about the current axis, that rotation reverses B_y and keeps the current, so φ0(B_y) must vanish. The supplement also reports bulk holes outnumbering surface electrons (p. 15).

**Literature.** C-005 finds, for Bi2Se3, that the observed shift came from bulk Rashba states and not Dirac states.

**Alternatives.** A net shift can survive if the faces differ (density, velocity, proximity by the top Nb contacts). The paper does not argue or show this. Orbital phase (C-03) is the other candidate. The model's size is 45 times too small (E-05).

The strongest reply for the authors is that the faces do differ: the Nb contacts sit on a partly etched top surface (S III), so the top face may carry most of the supercurrent and act as a single uncompensated cone. The (013) zincblende film also does not make top and bottom equivalent. This is plausible, but the paper does not make the argument, its model includes the whole circumference on equal terms, and it reports states wrapping the wire. The size of any net shift is not estimated by the paper or by this review.

**Standard practice.** P-5, P-12, P-13.

**Strongest reading.** One isolated Dirac surface has no partner contour. That this explains the shift measured in a wire is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 4, S.8, Fig. 2a, Fig. S4; C-002; C-009
- **Would settle it:** a three-dimensional or correctly rotated-frame wire calculation with stated top-bottom asymmetry, plus a measurement that tunes the asymmetry (top and back gates).
- **Summary:** On a wire, opposite faces have opposite spin textures and compensate; the model avoids this by misapplying the transverse field.

### E-02: Larger g and topology

**Check.** Neither g nor its size relative to InAs is measured here. The paper's own model (g = 50, L = 250 nm, Δ* = 0.3 meV) gives about 0.0025 mT⁻¹, so linear scaling in g needs g ≈ 2 300-3 200 for the measured 0.116-0.158 mT⁻¹. A longer junction or a smaller gap (150 µeV is measured) would lower this by an amount this review has not computed; the device length is not given. The topology part fails as in E-01. Orbital effects are the untested alternative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 1, S I; C-001
- **Would settle it:** an independent g measurement and the junction length.
- **Summary:** g is not measured, the paper's model would need a g far above the cited range, and the topology argument fails on a wire.

### E-03: Slope depends on the dispersion

**Check.** Fig. 3e: at 103 mT the Dirac sheet gives 0.26 periods and the parabolic case about 0.009, a factor of about 30, as S I states. This is a statement about the two flat-sheet models with α = 10 meV nm. It does not carry over to a closed wire (E-01). No convergence or parameter sweep is shown, and the Rashba-added TI run is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, S I
- **Would settle it:** the same comparison over α and μ, and in wire geometry.
- **Summary:** True of the two flat-sheet models computed, not shown for the wire.

### E-04: g = 50 explains the underestimate

**Claim (verbatim).** "This underestimate could be due to the fact that we used 𝑔 = 50, while the 𝑔-factor of HgTe nanowires has been reported to vary significantly under modest gating, e.g., from zero to values above 600 [53]." (p. 5)

**Internal evidence.** The model gives about 0.0025 mT⁻¹ at g = 50 and the data 0.116-0.158, so linear scaling needs g ≈ 2 300-3 200. Even g = 600 gives about 0.030 mT⁻¹, 4 to 5 times short.

**Literature.** Reuther et al. (C-004) calculate g-factors from zero to above 600 for gate-defined wires in HgTe quantum wells, dominated by orbital coupling to a field normal to the well. It is a calculation, for another system and field direction, not a report on HgTe nanowires, and its text puts the peak magnitudes at about 600, so "above 600" does not imply thousands.

**Alternatives.** Orbital flux, set to zero in the model.

**Standard practice.** P-15.

The authors could reply that the sentence says "could", and that the model's L and Δ* are not the device's, so g need not close the gap alone. The paper, however, offers g as the reason for the underestimate, and within its own model the cited range falls short.

**Strongest reading.** g is uncertain; the cited range alone cannot close the gap.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a,b,e; C-004
- **Would settle it:** a calculation with a measured in-plane g and orbital terms.
- **Summary:** The cited source is a theory for another system, and even its maximum g leaves a factor 4 to 5.

### E-05: Theory reproduces the large shifts

**Claim (verbatim).** "Our theoretical analysis reproduces the large 𝜑0 -shifts of systems with topological Dirac-like dispersion compared to parabolic Rashba dispersion." (p. 5)

**Internal evidence.** p. 5 and p. 11: the computed slope is "45 times smaller than the measured one". The analysis reproduces a larger slope for a Dirac sheet than for a parabolic one (E-03), not the size observed, and not for a wire (E-01).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-8.

The sentence is comparative ("compared to parabolic Rashba dispersion"), and the paper states the factor-45 shortfall itself (p. 5, S I). As a comparison it holds for the two flat-sheet models; it does not show that theory reaches the measured shifts or applies to a wire.

**Strongest reading.** A flat single Dirac sheet gives a shift about 30 times that of the parabolic model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, S I, Fig. 3a,e
- **Would settle it:** a model that reaches the measured slope with independently fixed parameters.
- **Summary:** Only a relative enhancement between flat-sheet models is shown; the computed slope is 45 times below the measured one.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
