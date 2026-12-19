# Group B: Anisotropic pinning and the update formula

Calculations by the reviewer (scripts kept in the work folder, not in the repository) are marked "calculation". C-001 is Prigozhin et al., opened in full; C-002 is the thesis [15], not opened.

### B-01: Ellipsoidal pinning region

**Claim (verbatim).** "This work extends the energy-based vector play model to anisotropic materials by replacing the spherical pinning region of each particle with an ellipsoid, whose semi-axes represent direction-dependent pinning forces." (Abstract; Sec. III-A)

**Internal evidence.** Eq. (6) replaces κ by diag(κx, κy, κz); Eq. (7) gives the ellipsoidal admissibility condition; Fig. 1 sketches it. The paper does what the sentence says.

**Literature.** The ellipsoidal set K = {u : |k⁻¹u| ≤ 1} with a symmetric positive definite k is already used for the energy-based variational model in [C-001] (Sec. II, anisotropic case, with an example k = diag(71, 35.5) A/m), and the paper credits [14] for the geometry. The paper does not claim the ellipsoid as new in this sentence; the sentence says what the work does.

**Alternatives.** None needed for a statement of construction.

**Standard practice.** Not applicable.

**Strongest reading.** The paper defines a play model whose pinning region is an ellipsoid with three semi-axes. That is the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (6)–(7), Fig. 1; C-001
- **Summary:** The ellipsoidal pinning region is defined as stated.

### B-02: (13) is the geometrically consistent generalization

**Claim (verbatim).** "For anisotropic materials, only (13) satisfies both the boundary condition and the direction requirement (see Figure 2), which makes it the geometrically consistent generalization of (3)." (Sec. III-A, p. 2)

**Internal evidence.** The derivation (9)–(13) and Appendix A is correct as algebra: I re-derived (13) from conditions (i) ‖κ⁻¹(h − h_rev,new)‖ = 1 and (ii) h_rev,new = h_rev,old + s·h_irr, and checked that it satisfies both (calculation; Appendix A, Eqs. 19–28 agree). The direct rule (8) places h_rev,new on the ellipsoid but not on the line of (ii); with κ = diag(1000, 100) kA/m and an excitation ramp tilted 1° from the hard axis, (8) leaves h_rev at −10.3° from the hard axis (the excitation is at +1°) while (13) keeps +1.000° (calculation). So (13) is the unique rule meeting (i) and (ii).

**Literature.** "Geometrically consistent" rests on (ii) being the right requirement for an ellipsoidal region. The source I opened [C-001] shows this is a choice: for the anisotropic energy-based model its flow rule is that "k ṁ has the direction of k⁻¹h_i", so the evolution is not along h_irr, and its conclusions say the play-model rule "is not a possible version of the dry friction law ... but a replacement by an alternative assumption ... determining a different direction of the system's evolution in the vectorial case". The same source's numerical scheme uses, as first iterate, the direction of k⁻¹(ȟ_r − h); with h_r = h + k·(that unit vector) this is exactly (13) (derived by the reviewer from its Sec. II). The paper gives no comparison of (13) with the variational update and does not mention this.

**Alternatives.** (a) (13) is a good approximation of the energy-based update, so the geometric argument is only a convenient proxy; (b) (13) departs from it for strongly anisotropic pinning. A calculation with an illustrative anhysteresis (not the paper's) and the fitted ratio 0.91 gives a deviation of h_rev from the excitation line of 0.1° (1° tilt) to 2.1° (20° tilt) between the exact variational update and (13); at ratio 0.1 and a 20° tilt it is 11.4°, with |h_rev| about 3% apart (calculation; sensitive to the anhysteresis chosen; the Phase 7 recomputation gave 0.12°, 2.15° and 11.41°, where the first version of this block gave 0.2°, 2.1° and 11.4°). For a full rotating field, (13) differs from the Euclidean-projection (normal-cone) play rule by about 2.5% in |h_rev| at ratio 0.91 and about 29% at ratio 0.1 (calculation). Nothing in the paper decides between these.

**Standard practice.** A new explicit update for an energy-based model is normally checked against the variational solution or a fine-step reference (AH-1, AH-2). The paper checks (13) only against (8) and only for unidirectional excitation.

**Strongest reading.** (13) is the only radial-from-h_rev,old update that lands on the ellipsoid, and it is correct for it to be called the geometric generalization of the isotropic play update. It is not shown that this is the energy-based (thermodynamically consistent) update for the ellipsoidal region, and the work cited for the numerical scheme treats the radial rule as an approximation with a different evolution direction.

**Phase 7 re-rating (defence pass).** First rated Partially Supported / Major. The claim as the paper wrote it is a statement about the vector play model: Sec. II (p. 1–2) says "The vector play model (VPM) is an approximation of the energy-based model", requirement (ii) is introduced "as required by the VPM" (Sec. III-A, p. 2), and Eq. (3), the isotropic VPM update, itself satisfies (ii) (h_rev,new = h_rev,old + (1 − κ/‖h_irr‖) h_irr). The claim is "only (13) satisfies both the boundary condition and the direction requirement ... the geometrically consistent generalization of (3)"; "geometrically" is relative to (ii) and (i), and uniqueness was re-derived here (the second root of the quadratic for s puts h_rev,new beyond h). The abstract and Conclusion say "geometrically consistent adaptation of the update formula for the vector play model" and "extension of the VPM", not that (13) is the update of the exact energy-based model. As written, the claim is established. The finding that (13) is not shown to approximate the variational update for an ellipsoid concerns what a reader might infer, not what is claimed; it is kept as a caveat on B-04 and B-05 (Minor) and in the synthesis.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Eqs. (3), (9)–(13), Appendix A, Fig. 2, Sec. II; C-001
- **Would settle it:** (the caveat) Compare (13), (8) and the variational update of [16] on the same ellipsoid for tilted unidirectional and for rotating excitation, at the fitted ratio 0.91 and at 0.1.
- **Summary:** (13) is the unique update meeting (i) and (ii); "geometrically consistent" is relative to the VPM requirement (ii).

### B-03: Direct replacement "as done in [16]"

**Claim (verbatim).** "By just replacing κ by κ in (3), as done in [16], results in" (Sec. III-A, p. 2)

**Internal evidence.** Eq. (8) is that replacement and is correctly said to violate (ii) for anisotropic κ.

**Literature.** [C-001] applies its explicit approximation to an anisotropic example (Fig. 3, bottom: k = diag(71, 35.5) A/m) and says the approximation "is less accurate ... or the material is anisotropic"; it writes the explicit rule only with a scalar k. That its anisotropic example used (8) is an inference, not stated in the text I read. Its scheme's first iterate coincides with the paper's (13) (see B-02), which the paper does not say.

**Alternatives.** The paper may have implemented the matrix form of [16]'s rule or a different one; the text does not say.

**Strongest reading.** [16] reports that the explicit radial rule is less accurate for an anisotropic material; the specific form (8) is a reasonable reading of it but not printed there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (8), p. 2; C-001
- **Would settle it:** The authors stating which formula [16] used in its anisotropic example, and acknowledging that (13) is the first iterate of [16]'s scheme.
- **Summary:** [16] reports the explicit rule is less accurate for anisotropy but does not print (8); its first iterate equals (13).

### B-04: Requirement (ii) "as required by the VPM"

**Claim (verbatim).** "(ii) hrev,new lies on the line defined by h − hrev,old , as required by the VPM [15]." (Sec. III-A, p. 2)

**Internal evidence.** (ii) is part of the definition of the vector play model, as the paper says. The paper does not show that it follows from the energy balance for an ellipsoid.

**Literature.** [15] (a thesis written for isotropic pinning) could not be opened [C-002]. In the opened source [C-001], the radial rule is shown, for the vector case, to be a different assumption from the dry-friction law, and its anisotropic flow rule has k ṁ along k⁻¹h_i, which is not along h_i for an ellipsoid. In the isotropic case the normal to the sphere is along h_irr, so (ii) holds; for an ellipsoid the normal is along k⁻²h_irr.

**Alternatives.** (ii) could be retained as an approximation (A) or replaced by the normal-cone rule (B). The paper picks A without comparing.

**Strongest reading.** (ii) is a defining property of the isotropic VPM and is kept here by choice; it is not shown to be required of an anisotropic energy-based model.

**Phase 7 re-rating (defence pass).** First rated Major. The authors' reply: the claim says "as required by the VPM", Eq. (3) shows that the isotropic VPM satisfies (ii), and Sec. II (p. 1–2) states that "The vector play model (VPM) is an approximation of the energy-based model", so the paper never says that (ii) follows from the energy balance for an ellipsoid. That is right, and with it no headline claim or substantial conclusion has to change: B-02 and E-01 are stated for the VPM, and (8) fails (ii) and is far from the variational result in the review's calculation (B-07). What remains is a caveat the paper should add (the radial rule is, in [C-001], an alternative assumption, and (13) is not compared with the variational update): Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-A, p. 2, Eq. (3), Sec. II; C-001
- **Would settle it:** A derivation of the update from the energy balance for ellipsoidal K, or a numerical comparison (see B-02).
- **Summary:** (ii) defines the isotropic VPM and holds for (13); for an ellipsoid it is a choice, not shown to follow from the energy balance.

### B-05: The VPM is exact for unidirectional excitation

**Claim (verbatim).** "In this case, the VPM is exact, not an approximation of the energy-based model [15]." (Sec. III-A, p. 2)

**Internal evidence.** No evidence for the anisotropic case. The case in question is excitation along one fixed direction tilted from a principal axis of the ellipsoid.

**Literature.** [15] could not be opened [C-002]; the paper cites it three times in this section for isotropic-model facts. [C-001] shows the radial rule is exact only in its one-dimensional example and gives anisotropic examples with rotating fields where it is less accurate.

**Alternatives.** Calculation (illustrative anhysteresis, not the paper's): for ratio 0.1 the exact variational h_rev stays close to the hard axis (angle between h_rev and the excitation 0.95° for a 1° tilt and 11.4° for a 20° tilt), because the ellipsoid breaks the symmetry about the excitation line; (13) stays on the line by construction. At the fitted ratio 0.91 the angles are 0.12° and 2.1° (Phase 7 recomputation by root-finding on the stationarity condition; the first version of this block gave 1.0° and 0.2° from a grid search). So for a tilted unidirectional excitation the energy-based solution is in general not unidirectional, and "exact" does not carry over.

**Strongest reading.** For isotropic pinning, and for excitation along a principal axis, the VPM is exact for unidirectional excitation. For tilted excitation and anisotropic pinning, exactness is not shown and my calculation suggests it does not hold.

**Phase 7 re-rating (defence pass).** First rated Major. The authors' reply: the sentence is a citation of [15] for the isotropic VPM and is used only to say that, for unidirectional excitation, the benchmark is a unidirectional locus; the conclusions drawn from Figs. 3–5 are that (8) violates (ii), depends on Nt and gives a result far from the excitation direction, and these do not need exactness (Sec. III-A, p. 3: "Only the proposed formula yields a unidirectional locus"). The review's own calculation shows (8) is far from the variational result as well (B-07 stays Minor), so a false "exact" leaves B-02, B-07, B-08 and E-01 standing as written. The sentence has to be narrowed (exact for isotropic pinning, and for excitation along a principal axis), which is a correction after which every conclusion stands: Minor. The verdict stays Unsupported: nothing shown establishes exactness for a tilted excitation of an ellipsoid, and [15] was not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-A, p. 2; C-001
- **Would settle it:** The same numerical comparison as B-02, specifically for tilted unidirectional excitation.
- **Summary:** The exactness is taken from an isotropic source and is not shown, and probably does not hold, for tilted excitation of an ellipsoid.

### B-06: The error of (8) accumulates

**Check.** Figs. 3–5 show the locus of (8) drifting away from the excitation direction (jx ≈ −0.6 T for a +1° tilt, Fig. 5). In my ramp of 200 steps with κ = diag(1000, 100) kA/m, (8) ends 11.3° away from the excitation direction (−10.3° against +1°) while (13) ends on it (calculation). The wording "accumulates with every evaluation" is consistent with the Nt dependence in Fig. 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** (8) drifts off the excitation line in Figs. 3–5 and in my reproduction.

### B-07: Only (13) gives a unidirectional locus; (8) is "not physical"

**Claim (verbatim).** "Only the proposed formula yields a unidirectional locus. The locus from (8) is not unidirectional, and the resulting J–H curve (Figure 4) is therefore not physical." (p. 3)

**Internal evidence.** Fig. 3 shows (13) giving a vertical locus (jx ≈ +0.02 T) and (8) a locus reaching jx ≈ −1.25 T for both Nt, with different paths for Nt = 200 and 2000. Fig. 4 shows the corresponding J–H curves. For (13) the locus is unidirectional by construction, since h_rev is built along h_irr. The parameters of Figs. 3–4 are not stated, and Fig. 4 reaches 1.2 T at about 1 MA/m at 89° to the easy axis whereas Table I gives about 0.3 T at 1 MA/m on the hard axis, so a different anhysteresis was used.

**Literature.** None.

**Alternatives.** "Unidirectional" is the criterion of B-04/B-05. By my calculation (illustrative), the exact energy-based locus for the 1° tilt, ratio 0.1, has jx near zero (h_rev within 1° of the hard axis); the paper's own figures give about +0.02 T for (13) (Figs. 3 and 5) and about −0.6 T for (8) (Fig. 5), and in my 200-step ramp (8) ends 11.3° from the excitation direction, so (13) is far closer to the exact locus than (8). Whether (8) is "not physical" is therefore well founded; whether the unidirectional locus is the exact standard is not.

**Standard practice.** Parameters for a demonstration figure should be stated (P-2).

**Strongest reading.** (8) gives a non-unidirectional, time-step-dependent result of a size (jx ≈ −0.6 T) that cannot be right; (13) gives a locus along the excitation, consistent with (ii).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–5
- **Would settle it:** State the parameters of Figs. 3–4 and add the variational update as a third curve.
- **Summary:** (8) is clearly wrong in the test; "unidirectional" as the standard rests on B-04 and B-05.

### B-08: (8) depends on the time discretization

**Check.** In Fig. 3 the loci of (8) differ between Nt = 200 and 2000, and in Fig. 4 the J–H curves differ (the inset shows steps of different shape). "Not rate independent" is loosely worded: dependence on the number of steps for a given path is a discretization effect, while rate independence refers to the time scaling of the input; the example shows the former.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 3 and 4 show step-count dependence of (8).

### B-09: (13) is independent of Nt

**Claim (verbatim).** "In contrast, the results of the proposed update formula are independent of Nt ." (p. 3)

**Internal evidence.** In Figs. 3 and 4 the curves of (13) for Nt = 200 and 2000 coincide. This is for unidirectional excitation, where the rule reduces to a scalar play operator with effective pinning 1/‖κ⁻¹d‖ along the direction d.

**Alternatives.** For non-proportional excitation, calculation: a radial ramp to 3000 kA/m followed by one full rotation at that amplitude, in the plane, at the fitted (κx, κy) = (989.7, 903.3) kA/m, gives |h_rev| of 2703, 2821, 2845, 2850 kA/m for Nt = 20, 100, 500, 2500 (converging; the coarsest step is 5% below the finest); at ratio 0.1 the difference between Nt = 20 and 2500 is about 0.6%. So (13) converges as Nt grows, but is not independent of Nt in general.

**Strongest reading.** For unidirectional excitation (13) is independent of Nt; for non-proportional paths it converges with refinement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–4; calculation
- **Would settle it:** Results of (13) for a rotating excitation at several Nt.
- **Summary:** Shown for unidirectional excitation only; for rotation it converges but changes at coarse steps.

### B-10: (13) stays consistent for all ratios

**Claim (verbatim).** "The proposed update (13) thus remains consistent for all ratios κhard /κeasy , whereas (8) does not." (p. 3)

**Internal evidence.** Fig. 5: (13) gives jx ≈ +0.02 T for all ratios from 0 to 1; (8) gives ≈ −0.57 T until the ratio nears 1. The constancy is the expected value Js·sin 1° = 1.3 × 0.0175 = 0.023 T for a saturated j along the excitation, so it checks direction, not the size of the update; the fixed h is not stated.

**Strongest reading.** (13) keeps j along the excitation for every ratio, which (8) does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** The value of h in Fig. 5, and a comparison at an h where j is not saturated.
- **Summary:** Fig. 5 shows direction consistency of (13), which at saturation is a weak test.

### B-11: Reduction to the isotropic rule

**Check.** With κ = κI, (13) gives h − h_irr/(‖h_irr‖/κ) = h − κ h_irr/‖h_irr‖, which is (3); (8) is (3) directly (algebra, checked).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both rules reduce to Eq. (3) for κ = κI.

## Group B summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (after the Phase 7 re-rating of B-02 and the severity changes of B-04 and B-05)
- Claims that other groups depend on: B-02 (E-01, D-05); B-04 (B-02, B-05, B-07)
- Registry changes made in this phase: none
