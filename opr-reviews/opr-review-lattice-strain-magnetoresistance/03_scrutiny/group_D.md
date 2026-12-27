# Group D: Phenomenological extended vector-order theory

Re-read: p.4 Eqs. (4)–(9) in the PDF and in the arXiv TeX source; Appendix B Eqs. (12)–(15), Fig. 5.

### D-01: Eq. (6), with the strain term "D0 mz + D3"

**Claim (verbatim).** "ρxx = E · x̂/J = (ρ0 + A0 m²x + A4 n²1x + A5 n²2x) + (2A1 mx n1x + 2A2 mx n2x) + 2A7 n1x n2x + D0 mz + D3." (p.4, Eq. 6)

**Internal evidence.** Eq. (5) includes D0(m · ε)J; for ε along z its projection is D0 ε mz, which Eq. (6) writes as "D0 mz". The paper calls D0 a "material-dependent coefficient", independent of m. A term linear in mz gives, for M rotating in the yz plane (mz = cos β), a cos β (onefold) dependence, not the cos2β of Eqs. (8)–(9); and Fig. 2(d) shows a pure twofold oscillation with no onefold part. A term in ρxx odd in m also violates the reciprocity requirement ρxx(m) = ρxx(−m). The step from Eq. (6) to Eqs. (8)–(9) is in Supplemental Note S6 (not supplied). The checked TeX source has the same "D_0 m_z" (no lost superscript).

**Literature.** The two-vector paper the authors cite [25] [C-002] states that, under reciprocity, the coefficient of the analogous (m · n)J term "must be odd" in mz, so that it contributes Δρ2 mz². With D0 ∝ mz, Eq. (6) would give an mz² term and Eqs. (8)–(9) would follow. The paper does not state this.

**Alternatives.** A typographical omission (D0 meant to be odd in mz) is the most likely explanation; it still leaves Eq. (6) as printed inconsistent with Eqs. (8)–(9) and the data.

**Standard practice.** P-46: the expansion should state the parity of each coefficient in m.

**Strongest reading.** A term ∝ (m · ε̂)² would produce the observed symmetry; Eq. (6) as written does not.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (6) against Eqs. (8)–(9) and Fig. 2(d); C-002
- **Would settle it:** Supplemental Note S6 with the m-dependence of D0 stated, or Eq. (6) corrected to a term even in m.

### D-02: The m–ε coupling gives ρ9 cos2β and ρ9 cos2γ, θ-independent, only out of plane

**Claim (verbatim).** "The extended vector-order theory reveals that the coupling between m and ε introduces an additional twofold term, ρ9 cos 2β or ρ9 cos 2γ, exclusively in the out-of-plane MR. Importantly, this contribution has the same coefficient ρ9 for both out-of-plane geometries and is independent of the crystallographic orientation θ" (p.4)

**Internal evidence.** The result itself is correct for any term ρ9 mz² (or ∝ (m · ε̂)²): mz = cos β in the yz plane and cos γ in the zx plane, mz = 0 in-plane, and no dependence on θ. But it does not follow from Eq. (6) as printed (D-01), and the derivation is in S6.

**Literature.** The same mz² term arises from any z-directed vector, e.g. the interfacial field of [25] [C-002], and from tetragonal distortion [C-001].

**Strongest reading.** A uniaxial term quadratic in the out-of-plane magnetization component has exactly this angular signature; the paper's printed derivation does not produce it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (6)–(9); C-002
- **Would settle it:** the derivation in Supplemental Note S6.

### D-03: Agreement with Fig. 2(d)–(g) identifies the response as LMR

**Claim (verbatim).** "These symmetry characteristics are in excellent agreement with the additional MR components observed experimentally in Figs. 2(d)–2(g), providing a theoretical basis for identifying the observed response as LMR." (p.4)

**Internal evidence.** The agreement is real: one parameter, ρ9 = ρε, describes four out-of-plane curves at two current directions (B-04). This is a genuine test of the symmetry. But in the theory ε enters only as a unit vector along z (ε = ε ẑ, Eq. 6); no property of strain other than its direction is used, and the amplitude ρ9 is a free coefficient. The symmetry test therefore confirms "a uniaxial term along the film normal", not "strain".

**Literature.** [25] [C-002] obtains the identical form from "an interfacial field perpendicular to the heterostructure interface"; [24] [C-003] (abstract) applies it to single-layer magnetic metals. [C-001] obtains it from tetragonal distortion with parameters linear in εzz.

**Alternatives.** Interfacial field; shape or other uniaxial anisotropy of the film; all give the same symmetry. Only the thickness correlation (C-05) speaks for strain.

**Standard practice.** P-41, P-48: a component attributed to a specific vector should be distinguished from others that give the same symmetry.

**Strongest reading.** The additional MR has exactly the symmetry of a uniaxial mz² term, as the extended theory says; the symmetry does not identify strain as its source.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (6), Fig. 2(d)–(g); C-002
- **Would settle it:** a strain-specific prediction of the theory (e.g. sign or magnitude of ρ9 against ε at fixed thickness) tested by experiment.

### D-04: The framework reproduces the transverse resistivity

**Claim (verbatim).** "The same framework applied to the transverse resistivity (Appendix B) likewise reproduces the experimentally observed angular dependence, further supporting the strain-based description of LMR." (p.4)

**Internal evidence.** Only the in-plane planar Hall effect is shown (Fig. 5, 5 and 25 nm); the out-of-plane transverse resistivity, Eqs. (14)–(15), "cannot be cleanly disentangled experimentally" and is not compared with data. The in-plane fit needed a normalization by 1.15 for electrode size (P-14, P-27), and Eq. (13) carries a ρ6 coefficient not in Eq. (7); the fitted values are not given. The in-plane PHE has the cubic form, which is consistent with the theory, but the strain term predicts nothing new there.

**Strongest reading.** The in-plane planar Hall effect of two films has the cubic form after a 1.15 normalization, consistent with (but not specific to) the extended theory.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix B, Fig. 5, Eqs. (13)–(15)
- **Would settle it:** a comparison of Eqs. (14)–(15) with out-of-plane transverse data, and the fitted coefficients of Eq. (13) for both films.

### D-05: "An independent validation of the extended vector-order theory"

**Claim (verbatim).** "This agreement provides an independent validation of the extended vector-order theory for generic galvanomagnetic effects in strained cubic systems." (Appendix B, p.8)

**Internal evidence.** The test is that the out-of-plane strain does not modify the in-plane PHE. The unextended cubic theory [22] predicts the same, and so does any uniaxial z-term. A test that the alternative passes equally does not validate the extension; it checks consistency. The data also needed a 1.15 normalization whose basis is not shown for these devices.

**Alternatives.** Cubic theory alone; any uniaxial-z model.

**Strongest reading.** The in-plane PHE is consistent with the extended theory and with the cubic theory alike.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix B, Fig. 5
- **Would settle it:** a transverse measurement where the extended and cubic theories differ, i.e. out-of-plane rotations, Eqs. (14)–(15).

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (F-01)
- Registry changes made in this phase: none
