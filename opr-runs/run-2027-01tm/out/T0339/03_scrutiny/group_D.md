# Group D: theory and gap structure

### D-01: impure line nodes or clean point nodes

**Claim (verbatim).** "Our data are therefore consistent with either an impure line-nodal superconductor, or a clean point-nodal superconductor." (p.3)

**Internal evidence.** Rests on T² (B-02).

**Literature.** For point nodes the exponent depends on the current direction relative to the nodal axis: T² with the vector potential along it, T⁴ across it [C-002]. For the paper's candidate (nodes on k_z, the c axis) the currents in the a- and b-axis devices are across it, so T⁴ is expected.

**Alternatives.** Gapped multi-gap and s± readings also fit (B-02), which the paper notes for s±.

**Standard practice.** P-22.

**Strongest reading.** Consistent with dirty line nodes; with clean point nodes only for nodes oriented along the current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3, Table I; C-002
- **Would settle it:** state the node directions and compute λ(T) for current along a and b.
- **Summary:** Point nodes give T² only for current along the nodal axis.

### D-02: impurity states give no |I| term

**Claim (verbatim).** "Hence, impurity states do not contribute a ∼ |I| dependence to δλ 2 (see Methods)." (p.4)

**Internal evidence.** A qualitative argument: localized states do not Doppler shift, and impurity bands lack linear dispersion. No calculation is shown.

**Literature.** The cited [23] treats s-wave metals in the dirty limit [C-007]; it was not found to calculate impurity bands of sign-changing or nodal states.

**Alternatives.** Not applicable.

**Strongest reading.** The argument is plausible for intrinsic equilibrium response.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.7; C-007
- **Would settle it:** a calculation for s± with interband scattering.
- **Summary:** Plausible argument whose cited calculation does not cover the case.

### D-03: |I| scaling excludes full gaps

**Check.** For an intrinsic clean or impure gapped superconductor the low-current response is analytic, I² [C-001, C-010]. The statement is about theory; whether the measured I term is intrinsic is C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct for intrinsic equilibrium response.

### D-04: point nodes give T² and |I|

**Claim (verbatim).** "A superconductor with point nodes would naturally produce both δλT2 ∼ T 2 and the cross over from δλI2 ∼ I to ∼ I 2 with increasing temperature." (p.5)

**Internal evidence.** No derivation. The paper's own Methods derivation uses N(E) = N0 E/Δ, the line-node density of states.

**Literature.** The nonanalytic term arises for line nodes in 3D, or point nodes in 2D [C-001].

**Alternatives.** Reviewer derivation. For linear 3D point nodes N(E) ∝ E², so the number of Doppler-shifted quasiparticles at T = 0 scales as (v_F p_s)³, the current correction as p_s³ and δλ as I², not |I|. For the planar d ∝ (k_x, k_y) with current in the ab plane, the gap Δ0 sin θ and the shift v_F p_s sin θ cos φ vanish together, so for v_F p_s < Δ0 there are no T = 0 excitations at all. Temperature: T⁴ for current across the nodal axis [C-002].

**Strongest reading.** Linear point nodes give non-activated behaviour, but neither |I| nor, in this geometry, T². Higher-order point nodes could differ; the paper's A2 form is linear in k.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.5, Methods p.7; C-001; C-002
- **Would settle it:** an explicit calculation for the proposed gap and current direction.
- **Summary:** 3D point nodes give I², and T⁴ for in-plane current.

### D-05: symmetry argument for A2 point nodes

**Claim (verbatim).** "A superconducting gap with point nodes requires an unconventional triplet state, which is odd under mirror symmetry ∆(k) ∼ (kx sx + ky sy ) isy — i.e. the A2 representation — which possesses point nodes at k = 0." (p.5)

**Internal evidence.** C2v character table, as the paper uses it: k_z and the polar c axis are A1; s_z transforms as the rotation about c, A2. So k_z s_z is also A2, as are k_x s_x and k_y s_y. The general A2 triplet a k_x s_x + b k_y s_y + c k_z s_z, with independent constants, is nodeless on a closed Fermi surface unless c = 0, which symmetry does not require. Nodes are directions on the Fermi surface, not "k = 0".

**Alternatives.** The authors could assume quasi-2D pairing with c = 0; not stated.

**Standard practice.** P-22.

**Strongest reading.** A particular A2 state with c = 0 has point nodes along k_z.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** the full A2 basis and why k_z s_z is absent.
- **Summary:** k_z s_z belongs to A2 and removes the point nodes.

### D-06: disorder makes the line-node case unlikely

**Claim (verbatim).** "Yet the nonlinear Meissner effect is suppressed in the presence of disorder [20, 45], and so we consider the former scenario unlikely." (p.5)

**Internal evidence.** No mean free path or impurity scale is estimated.

**Literature.** [C-001] finds that the anomalous current survives thermal excitations and impurity scattering at low enough temperature and weak scattering.

**Alternatives.** Not applicable.

**Strongest reading.** Strong disorder suppresses the effect; weak disorder that still gives T² at low T need not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-001
- **Would settle it:** an impurity scale from transport compared with the Doppler energy.
- **Summary:** Suppression is real but depends on a disorder strength not estimated.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
