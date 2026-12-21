# Group E: Landau interpretation, conclusions and significance

### E-01: A smaller free-energy curvature amplifies the strain response

**Claim (verbatim).** "The corresponding curvature of the free-energy landscape is smaller, so that ... amplifies the effect of strain on the sublattice moments" (p. 6)

**Internal evidence.** Eq. (5) does say that the response is the inverse Hessian acting on the strain derivative of the coefficients, so a soft mode gives a large response. That the Al-rich configuration has a smaller curvature is not computed: no Landau coefficient is evaluated, and the paper states that the coefficients "are not fitted to the DFT data" and that the construction is "a minimal interpretive framework rather than a quantitative fit". The DFT result it interprets is a jump between solutions (D-06), which a smooth small-curvature picture does not reproduce, as the paper also notes ("relatively sharp Co-moment sign reversal").

**Literature.** None.

**Alternatives.** A first-order switch between two distinct minima, which is what Table I resembles.

**Standard practice.** Fixed-spin-moment or constrained calculations to obtain the curvature.

**Strongest reading.** A two-sublattice Landau form can express a large strain response if a soft mode exists; that one exists here is a hypothesis. The paper states this limitation itself, so it is Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 (coefficients not fitted); p. 6
- **Would settle it:** energy against constrained Co moment at several strains, giving the curvature directly.
- **Summary:** The smaller curvature is assumed, not computed; the paper itself says the Landau coefficients are not fitted and the model is only interpretive.

### E-02: Eq. (5) and the stiffness matrix

**Check.** Differentiating Eq. (3) with respect to ε gives a′Co mCo + (aCo + 3bCo mCo²) dmCo/dε + J′ mFe + J dmFe/dε = 0, and likewise for Eq. (4); together these are Eq. (5) with the Hessian of Eq. (6). Dropping the cubic term in Eq. (3) gives Eq. (7). The algebra is correct, and the sentence states what Eq. (5) contains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Differentiating the equilibrium conditions (3) and (4) reproduces Eq. (5) with the Hessian of Eq. (6); Eq. (7) follows.

### E-03: Compositional tuning alters magnetoelastic behaviour; sublattice compensation as a route

**Claim (verbatim).** "Our results demonstrate that local compositional tuning can fundamentally alter magnetoelastic behavior, establishing strain-controlled sublattice compensation as a route toward programmable magnetic functionality in flexible spintronic systems." (abstract)

**Internal evidence.** "Compositional tuning": one film composition was made; nothing was tuned experimentally and no control composition was measured (C-03). The only comparison of two compositions is in DFT, between two ordered model cells (Fig. 5a against 5b), and the Al-rich result there has internal inconsistencies (D-06). "Alter magnetoelastic behavior": the anisotropy response is ordinary, with positive λ (B-05, B-07); the Ms differences are not shown to be a strain response (C-01). "Strain-controlled sublattice compensation": sublattice moments were not measured (D-11), and the measured Ms corresponds to an uncompensated state (D-07). "Programmable": no reversibility or repeatability of Ms is shown (E-04).

**Literature.** None.

**Alternatives.** As for C-01 and D-10.

**Standard practice.** A composition series, and a reversible, repeatable measurement on one device (P-6, P-13).

**Strongest reading.** In DFT+U, an ordered Al2CoFe cell responds to ≥1% strain by switching magnetic solution, while Co2FeAl does not; and the films' easy axis is set by strain. The first is a calculated difference between two compositions, which is the narrower form that stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01, C-03, D-10, D-11
- **Basis:** paper: p. 2 (one composition); Fig. 5; Table I; SM Table S1
- **Would settle it:** a composition series of films measured on one bending stage, with element-resolved magnetometry.
- **Summary:** One composition was made and no sublattice moment was measured; the composition dependence exists only as a DFT comparison of two ordered cells.

### E-04: Reversible tuning of anisotropy, coercivity and Ms by bending

**Claim (verbatim).** "Mechanical bending enables reversible tuning of magnetic anisotropy, coercivity, and saturation magnetization." (p. 6)

**Internal evidence.** Anisotropy and coercivity: tuned by bending one film (Method 1; Figs. 2, 3, S6); reversibility is not shown (B-06). Saturation magnetization: the Ms data are not from bending. Table S1 assigns SQUID magnetometry to Method 2, in which films are deposited on molds and flattened, so each Ms value belongs to a different as-made film and no film had its Ms changed, let alone changed back.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** The same sample cycled (P-13, P-22).

**Strongest reading.** Bending tunes the anisotropy axis and the coercivity of a film. For Ms, neither tuning by bending nor reversibility is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: SM Table S1; SM S7; Figs. 2, 3
- **Would settle it:** Ms of one film measured flat, bent and flat again.
- **Summary:** Anisotropy and coercivity are tuned by bending; Ms was compared between separately prepared flattened films, so neither tuning by bending nor reversibility is shown.

### E-05: A promising platform

**Claim (verbatim).** "These results establish Al-rich Fe–Co–Al as a promising platform for ... flexible spintronic and magnetic sensing applications" (p. 6)

**Internal evidence.** "Promising platform" names no property or figure of merit that could be tested. The results that bear on it are the strain-set easy axis (established) and the Ms trend (open). No device, sensitivity, cycling or stability measurement is reported.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable to an outlook sentence.

**Strongest reading.** The films show strain-set anisotropy, as other magnetostrictive films on polyimide do. The statement is plausible as an outlook; by the rubric, a statement too vague to test is Unsupported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** a stated figure of merit (for example anisotropy field per unit strain over bending cycles) compared with existing flexible magnetostrictive films.
- **Summary:** An outlook statement with no testable figure of merit; no device, cycling or sensitivity data are reported.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
