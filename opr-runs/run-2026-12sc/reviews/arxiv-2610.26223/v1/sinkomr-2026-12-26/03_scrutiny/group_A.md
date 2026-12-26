# Group A: motivation and physics

### A-01: gap in standard protocols

**Check.** Sec. I cites semiconductor sidewall metrology [16]-[20] and says full vertical profile characterization in qubit devices has received little attention. Tilted 3D-AFM sidewall roughness is established [C-007], but not as a protocol for qubit devices; the claim is about qubit sidewalls. No systematic search for standards was made here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No qubit-specific sidewall protocol is evident; the semiconductor precedents are cited by the paper.

### A-02: sidewall angle and coherence

**Claim (verbatim).** "Recent studies have highlighted sidewall profiles and angles as structural parameters that may influence the coherence times of superconducting qubit devices" (Sec. I)

**Internal evidence.** Citations only.

**Literature.** Kim et al. report sidewall near-field scattering that correlates with coherence in Nb qubits [C-003]. Murthy et al. report that the sidewall footer angle trends with quality factor [C-004]. Quintana et al. compare a near-vertical etched edge with a 25° lift-off edge and find the edge profile had a negligible effect on loss at their coherence level [C-002]; that is the opposite of what [11] is cited for.

**Alternatives.** Not applicable to a citation claim.

**Standard practice.** The cited set should report what it is cited for (P-7).

**Strongest reading.** Some recent studies (Nb devices) report a sidewall-angle correlation; [11] reports a null result for Al resonators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; C-004
- **Would settle it:** Cite [11] as a null result or drop it from this sentence.
- **Summary:** [12] and [13] support the sentence; [11] reports a negligible edge-profile effect.

### A-03: Eq. (1)

**Claim (verbatim).** "The interfaces of a transmon qubit components (metal-air, metal-substrate, oxide-metal, etc.) each contribute to the dielectric loss relaxation time as" (Sec. II.B)

**Internal evidence.** Eq. (1) is printed as T1dielectric = ω Σ p_i tan δ_i. Units: ω is s⁻¹ and p_i tan δ_i is dimensionless, so the right side is a rate, not a time.

**Literature.** The standard relation is 1/T1 = ω Σ p_i tan δ_i; Martinis gives the total loss tangent as Σ p_i tan δ_i [C-001].

**Alternatives.** None: a transcription error.

**Standard practice.** Dimensional check (P-9).

**Strongest reading.** The rate 1/T1 is as the right side states.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); C-001
- **Would settle it:** Write the left side as 1/T1.
- **Summary:** Dimensionally inverted: the expression is a decay rate, not a time.

### A-04: field versus curvature

**Claim (verbatim).** "Gauss’ law establishes that the surface charge density (which is directly proportional to the electric field) is inversely proportional to the radius of curvature for a surface protrusion" (Sec. II.B)

**Internal evidence.** Asserted; Eq. (3) gives |E| ∝ 1/ρ.

**Literature.** Martinis treats the field divergence at thin-film metal edges with a cut-off at half the film thickness [C-001]; no general 1/ρ law is involved.

**Alternatives.** Gauss's law relates charge to flux and does not by itself fix the dependence on ρ. An isolated sphere at fixed potential V has E = V/ρ. A two-dimensional conducting edge is different: for a wedge with exterior angle β the field goes as r^(π/β − 1), which for a right-angle corner (β = 3π/2) is r^(−1/3); rounding at radius ρ then gives a peak field roughly ∝ ρ^(−1/3). This is a textbook derivation, not checked against an opened source here.

**Standard practice.** A scaling law should state its geometry (P-7).

**Strongest reading.** Sharper protrusions concentrate the field; the exponent depends on geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); C-001
- **Would settle it:** An electrostatic simulation of measured sidewall profiles.
- **Summary:** Field rises at sharp features, but 1/ρ holds only for special geometries, not by Gauss's law.

### A-05: penetration depth value

**Check.** [42] reports λ = 54 ± 1 nm for 207 nm Al films [C-005], consistent with 'around 60 nm' for 200 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited measurement gives 54 nm at 207 nm.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
