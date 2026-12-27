# Group E: Theory and interpretation

Passages re-read: pp. 8–9 (equations, symmetry argument), Fig. 5 (page 9); ref. 25 full text (04_references/ref_25.md).

### E-01: Ic(r) formula following ref. 25

**Check.** Ref. 25 writes Ic(r) ∝ ∫dω/2π nF(ω) Im[Fs†(r, r; ω) Ft(ω)] with Fs(r, r; ω) = Σ Fs(R, R′; ω) wR(r) wR′(r) [C-001]. For a homogeneous sample, Fourier transforming gives the paper's Σk Δ*(k) γ(k) |Wk(r)|² with γ(k) containing the tip and sample Green's-function factors; the paper's γ(k) has the expected form. The paper applies a formula derived for Bi-2212 to Bi-2223 without stating this; the symmetry content is material-independent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Invariance of γ(k) and |Wk(r)|² under the symmetry operations

**Check.** For a tetragonal crystal with the Cu-dx²−y² Wannier function, |W_{gk}(g r)|² = |Wk(r)|² and γ(gk) = γ(k) for the C4 and diagonal-mirror operations g, because Ek and |Δ(k)| are invariant. Ref. 25 states that its symmetry results are "independent of the particulars of the s-wave tip and details of the sample's Wannier function" and gives an analytical proof in its supplement (not opened) [C-001]. Ref. 31's abstract (opened) concerns the Cu-dx²−y² Wannier function controlling STM in cuprates [C-020]. The paper's wording ("remain invariant") is shorthand for the joint transformation of k and r; correct in substance. The invariance holds for the ideal tetragonal lattice; orthorhombicity and the supermodulation of real Bi-2223 break it weakly (see E-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Ic vanishes on the diagonal mirror lines, including Cu and hollow sites

**Claim (verbatim).** "Thus, the Josephson critical current vanishes at positions directly above the Cu-plaquette diagonals, including the Cu and hollow sites." (pp. 8–9)

**Internal evidence.** If Ic(σ̂r) = −Ic(r) and σ̂r_d = r_d then Ic(r_d) = 0: the derivation on p. 8 is correct for a pure dx²−y² state on a lattice with the diagonal mirror symmetry. Cu and hollow sites lie on diagonals through Cu sites, so the result covers them.

**Literature.** Ref. 25 obtains the same zeros numerically and states them as signatures of dx²−y² symmetry [C-001].

**Alternatives.** Not applicable to a derivation, but its scope matters: the result is exact only for a symmetric crystal and a point-like, s-wave tip. Ref. 25 shows that an impurity makes Ic non-zero above neighbouring Cu sites [C-001]; an s-wave admixture allowed by orthorhombic symmetry would also give non-zero Ic on the diagonals. The paper calls the zero "symmetry-enforced" without discussing how strongly the real crystal breaks the symmetry (P-39).

**Standard practice.** Not applicable beyond the derivation.

**Strongest reading.** As written, for an ideal tetragonal d-wave superconductor.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8 derivation; C-001

### E-04: Wannier calculation predicts maximum |Ic| above O sites

**Check.** Ref. 25's abstract and results state that Ic "has largest magnitude above O sites" at ≈5 Å above the BiO plane for Bi-2212 [C-001]. The cited prediction is accurately reported. The paper does not note that the calculation was for Bi-2212 and a point tip.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: The pattern agrees with the theoretical prediction

**Claim (verbatim).** "This unique intra-unit-cell spatial pattern agrees with the theoretical prediction for the symmetry-dependent cancellation of Josephson tunneling between an s-wave superconducting tip and a d-wave superconducting sample." (Abstract)

**Internal evidence.** The observed features match the two qualitative predictions of ref. 25: maxima at O positions (C-02) and near-zero signal at Cu and hollow positions and along the marked diagonal (C-03). The comparison is with Fig. 5, which is labelled "Schematic"; no calculation for Bi-2223 at the experimental tip height is shown, and no quantitative comparison (line profile, ratio, width of the zero lines) is made (P-38). Two features of the data are not addressed: the intensity of the O-site spots varies by a factor of two or more between nominally equivalent O sites in Fig. 4b, whereas the model gives equal |Ic|² at all O sites; and some O-site spots are displaced from the nominal O position by up to ~0.1 nm (my reading of the 300 dpi rendering).

**Literature.** Ref. 25 [C-001]; ref. 23 reports the same qualitative pattern on Bi-2212 [C-002].

**Alternatives.** An s-wave sample would give non-zero Ic everywhere, maximal where the tunnelling weight is largest; ref. 25 finds the conventional LDOS largest near Cu, so an s-wave component would put signal at Cu, the opposite of what is seen. A dxy-like or g-wave state would give zeros on the Cu–O bond lines, through O sites, also opposite. So among simple symmetries, the observed pattern singles out dx²−y², as the paper says. Non-symmetry explanations of the pattern (setpoint, registration) are discussed under C-03 and E-06.

**Standard practice.** A quantitative comparison with a calculation for the measured compound and tip height would be usual for "agrees with the theoretical prediction"; qualitative agreement of the pattern is what is claimed and what is shown.

**Strongest reading.** As written, as qualitative agreement of the pattern at the sites and map shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 3–5; C-001

### E-06: Atomic-scale, real-space evidence for d-wave pairing in OPT Bi-2223

**Claim (verbatim).** "Our findings provide atomic-scale, real-space evidence for d-wave pairing symmetry in OPT high-Tc Bi-2223" (Abstract)

**Internal evidence.** The chain is: Josephson origin of the signal (B-04, Supported); a site pattern with maxima at O and near-zero at Cu and hollow sites (C-02 Supported, C-03 Partially Supported); gap and spectral shape do not vary between sites (D-04); the d-wave symmetry argument predicts exactly this pattern (E-03 to E-05). Each link is shown, and the pattern is a clean symmetry signature in that no simple alternative pairing symmetry gives it (E-05). The weaknesses are in the breadth and controls of the observation rather than in the logic: one crystal; one stated tip condition; no setpoint or tip-height variation; the near-zero signal is not quantified against a noise floor, so the size of any non-d-wave component allowed by the data is not stated (P-18, P-22); site registration not documented (C-02); a single ~1.5 nm map for the "lines" (C-03). ED Fig. 2 provides one null: the same kind of tip gives uniform Josephson signal on s-wave Pb.

**Literature.** d-wave pairing in cuprates is well established by phase-sensitive tests [C-016], [C-017], [C-018], so the claim is evidence for an expected symmetry by a new local probe, not a new symmetry. Ref. 25 predicts the pattern [C-001]; ref. 23 (overlapping authors, preprint) reports it on Bi-2212 [C-002]. Atomic-scale pair-density imaging in Bi-2212 has been reported with a d-wave tip [C-022] and is not discussed.

**Alternatives.** (i) Constant-current setpoint inside the sample gap (−7 mV) combined with an LDOS that ref. 25 finds largest near Cu [C-001]: could suppress Josephson signal above Cu sites; untested by setpoint variation; ED Fig. 6 limits it partly. A setpoint effect would not obviously suppress the signal at hollow sites as well, which favours the symmetry interpretation. (ii) Tip artefact: the uniform Pb data (ED Fig. 2) and the full O-sublattice pattern argue against it; no second tip shown. (iii) Registration error: see C-02; unlikely to convert one sublattice into another.

**Standard practice.** For a pairing-symmetry claim from a local probe, one would expect quantified contrast with uncertainty, setpoint and tip variation, larger fields with statistics, and an RN-normalized quantity (Ic RN), as in SJTM pair-density work [C-008] (P-25, P-27, P-37).

**Strongest reading.** The data provide atomic-scale evidence consistent with, and characteristic of, dx²−y² pairing in Bi-2223: the Josephson signal follows the predicted pattern at the sites probed in three small fields on one crystal. Without quantified contrast, setpoint or tip variation and larger maps, the evidence is suggestive rather than a demonstration that excludes non-symmetry explanations, and it does not bound any subdominant s-wave component.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs 3–4; ED Figs 2–6; C-001; C-008
- **Would settle it:** Josephson maps over several nm at two or more setpoints (or an RN-normalized Ic RN map) with a second tip, reporting the Cu-site to O-site ratio with its noise floor.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06 (F-01)
- Registry changes made in this phase: none
