# Group E: Mechanism and Landau model

### E-01: Origin of the unconventional response

**Claim (verbatim).** "this unconventional response originates from a strain-induced competition between exchange splitting and crystal-field effects in an inverse-Heusler-like local environment created by Al enrichment" (Abstract; pp. 1, 6)

**Internal evidence.** The explanation has four parts, and each lacks support.

1. The environment: no local-structure measurement (A-04), and the modelled cell is not inverse Heusler (D-01).
2. The competition: no exchange or crystal-field splitting is extracted, and the DOS moves opposite to the text in tension (D-09).
3. The link to the data: only the sign matches; the magnetization is 2.6 times too small and all strains are at least 1% (D-07).
4. The effect to be explained: not shown to come from strain (C-01).

The paper's caveat about amorphous structure (p. 4) is absent from the abstract, which says the calculations "reveal" the origin.

**Literature.** No cited work reports this mechanism in Al-rich Co-Fe-Al.

**Alternatives.** Film-to-film differences in thickness, area or composition; growth-geometry effects; a strain effect in Al-poor magnetic regions. No measurement excludes these. In the model itself, a minority peak crossing EF is enough.

**Standard practice.** Element-resolved evidence (XMCD) on one film under strain, and local structure.

**Strongest reading.** An ordered Al2CoFe crystal has, in DFT+U, a high-moment state in compression and a low-moment state in tension, at 1% and more. This does not carry over to the origin of anything measured in the film, so no narrower form of the claim about the film stands.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-04, C-01, D-07, D-09, D-11
- **Basis:** paper: p. 4; paper: Figs. 4(a), 5(b), S9; C-007
- **Would settle it:** XMCD at the Co and Fe L edges on one film at ±0.25%: the mechanism predicts antiparallel Co in the unstrained film.
- **Summary:** Nothing connects the model to the film: no measured local order, wrong magnetization, no result within ±0.25%, and a different cell type from the one named.

### E-02: Reconfiguration of Co and Fe moments

**Claim (verbatim).** "This leads to a highly sensitive, sublattice-dependent magnetic state, consistent with a strain-induced reconfiguration of Co and Fe moments." (Abstract)

**Internal evidence.** Table I shows a strain-dependent Co moment in the model. In the film only the total moment is measured. The model's unstrained state has Co opposed to Fe and a low net moment. The film has Ms close to that of fully parallel Co2FeAl (A-03), which is hard to reconcile with antiparallel Co.

**Literature.** None cited for the film.

**Alternatives.** A uniform change of apparent Ms from volume errors would be equally "consistent".

**Standard practice.** XMCD.

**Strongest reading.** In the model crystal, Co and Fe moments reconfigure between −1% and +1%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Table I, p. 4; paper: Fig. 4(a)
- **Would settle it:** XMCD on the film, unstrained and strained.
- **Summary:** True of the calculated crystal at strains of 1% or more; no element-resolved measurement tests it in the film, whose large moment argues against it.

### E-03: One order parameter is not enough

**Check.** For the calculated moments, Co changes sign and Fe does not. A single scalar cannot represent that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; paper: Table I
- **Summary:** A single amplitude cannot describe one sublattice reversing while the other keeps its sign.

### E-04: Linear response of the two sublattices

**Check.** From Eq. (3): a'mCo + J'mFe + (aCo + 3bCo mCo²) dmCo/dε + J dmFe/dε = 0, and likewise for Fe. This is Eq. (5) with the matrix of Eq. (6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (3)–(6)
- **Summary:** Differentiating Eqs. (3) and (4) reproduces Eqs. (5) and (6).

### E-05: How tension lowers the net moment

**Claim (verbatim).** "Tensile strain can therefore reduce the net moment either by increasing the effective Co stiffness aCo (ε)" (p. 6, Eq. (7))

**Internal evidence.** Eq. (7) gives M = mFe (1 − J/aCo). Then ∂M/∂aCo = J mFe/aCo². For J > 0 (antiparallel, the state in tension) this is positive: raising aCo shrinks the negative Co moment and increases M. The first route lowers M only for J < 0, and it can never reverse the Co moment. ∂M/∂J = −mFe/aCo is negative, so the second route works.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Check each route in the regime it is applied to.

**Strongest reading.** Tension can reduce the net moment by increasing J.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (7), p. 6; paper: Table I
- **Would settle it:** A corrected sentence, or coefficients fitted to Table I.
- **Summary:** In the antiparallel state the paper describes, a stiffer Co sublattice raises the net moment; only the J route works there.

### E-06: Al2CoFe is near a soft instability

**Claim (verbatim).** "Al2 CoFe lies close to a soft sublattice-compensation instability" (p. 6)

**Internal evidence.** The coefficients are "not fitted to the DFT data" (p. 5) and the supplement repeats that the model is interpretive. No energy against moment is given. The totals are flat in compression and beyond +2%, with a jump between, which suggests two separate solutions rather than one soft mode; a soft mode would give a response that grows smoothly.

**Literature.** None cited.

**Alternatives.** Two metastable magnetic solutions whose energies cross.

**Standard practice.** Fixed-spin-moment calculations at −1, 0 and +1%.

**Strongest reading.** The magnetic state of the model changes between −1% and +1%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 5, 6; paper: supplement S9
- **Would settle it:** Fixed-spin-moment energy curves near zero strain.
- **Summary:** No curvature or energy is calculated; the stepwise change could equally be a first-order switch between two stable states.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
