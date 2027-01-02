# Phase 3: Group F, Transport decomposition

### F-01: NLH, NLL and NLD contributions

**Claim (verbatim).** "The current results from a combination of three contributions, including the NLHE, the Nonlinear Longitudinal (NLL) and Nonlinear Diagonal (NLD) currents." (Abstract)

**Internal evidence.** Eq. (23) is complete for six coefficients (F-03). The paper shows no values of C_NLH, C_NLL or C_NLD; Fig. 9 is a sketch. This review computed them from the refitted Fig. 6 data (nA/W; J^a taken on the same scale as J^c):

| UG (V) | NLL c, a | NLH c, a | NLD 1, 2 |
|---|---|---|---|
| −11 | 132, −96 | −34, −49 | 28, 14 |
| 10 | −75, 122 | 146, −52 | 11, 11 |
| 16 | −109, 124 | 190, −49 | −23, −27 |

Fit errors are a few nA/W. The values depend on the relative normalisation of J^a and on its angle reference (C-06); a nonzero transverse part survives a 90° change of reference.

**Literature.** Hall/Ohmic separation is a standard decomposition [C-011].

**Alternatives.** Contact or thermal currents would be decomposed the same way; the split says nothing about mechanism.

**Standard practice.** Report the coefficients (P-12).

**Strongest reading.** The second-order response has transverse, longitudinal and trigonal parts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The split is a complete rewriting of the tensor; applying Eqs. (24)–(26) to the plotted Fig. 6 data gives all three nonzero, though the paper never reports the coefficients.

### F-02: Transport and photogalvanic equivalence

**Claim (verbatim).** "We established the equivalence between NLH, NLL, and NLD transport currents and Linear photogalvanic effect (LPGE) contributions induced by the absorption of linearly polarized and unpolarized THz radiation." (Abstract)

**Internal evidence.** Both describe one rank-three tensor at frequency ω, and the map is invertible (checked, F-03). It is an equivalence of notation at the same frequency. It does not show that the THz values equal low-frequency transport values: no transport measurement is made, and ωτ is not much below 1 for holes. The map applies to current densities; the measured a- and c-currents are not converted (C-05).

**Literature.** The link between photogalvanic and nonlinear Hall responses is already used in Ref. [23] [C-001].

**Alternatives.** Not applicable.

**Standard practice.** A low-frequency measurement on the same device would test physical equivalence; it is not needed for the algebraic claim.

**Strongest reading.** The two descriptions are mathematically equivalent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eqs. (23)–(26) give an exact one-to-one map between the two parametrisations at a given frequency.

### F-03: Eqs. (24)–(26)

**Check.** Expanding Eq. (23) with E = |E|(cos α, sin α) and solving the six linear equations reproduces Eqs. (24)–(26) with their signs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Re-derived; the formulas are correct.

### F-04: NLD as a new effect

**Claim (verbatim).** "The coefficients CNLD in Eq. (23) describe the new effect in the nonlinear transport – the Nonlinear Diagonal current." (Sec. VI, p. 10)

**Internal evidence.** C1 S + C2 [S×z], with S = |E|²(sin2α, cos2α), is the part of the tensor that rotates as three times the angle. For C2 = 0 in suitable axes it is exactly j_x = χ(|Ex|² − |Ey|²), j_y = −χ(ExEy* + EyEx*), given for D3h graphene layers in Eq. (15) of Glazov and Ganichev [C-010], co-authored by an author of this paper. Transport theory counts it in the totally symmetric (Ohmic) part of the quadratic conductivity [C-011].

**Literature.** [C-010], [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Novelty claims need comparison with prior decompositions (P-12).

**Strongest reading.** The decomposition with this label is a convenient bookkeeping of a known tensor part.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010; C-011
- **Would settle it:** Cite the trigonal photocurrent and Hall/Ohmic literature.
- **Summary:** The term is the known trigonal linear photogalvanic current, written for D3h systems in earlier literature; the name is new, not the effect.

### F-05: Size of the NLD current

**Check.** S and S×z are orthogonal with length |E|², so |C1 S + C2 S×z| = |E|² sqrt(C1² + C2²), independent of α.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows directly from Eq. (23).

## Group F summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
