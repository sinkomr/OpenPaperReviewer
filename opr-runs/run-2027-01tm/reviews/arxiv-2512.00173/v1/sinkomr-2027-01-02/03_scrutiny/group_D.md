# Phase 3: Group D, Fermi-surfing argument

### D-01: Untilted nodes keep their energy

**Check.** In Eq. (1) with gamma = 0 the crossing of the +ε and -ε bands split by equal and opposite Zeeman shifts stays at E = 0. Unequal exchange splittings or particle-hole asymmetry would move it. Would settle it: stating the model class the sentence refers to.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p.12
- **Summary:** True for the symmetric two-band form used here, not a general property of magnetic materials.

### D-02: Critical tilt ties the node energy to a flat band

**Check.** Along the tilt direction, a band that does not disperse fixes the crossing energy. In the model the branch is flat only along k_z, which matters for D-04 but not here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A crossing with a dispersionless branch necessarily sits at that branch's energy.

### D-03: Flat band pins the Weyl points to E_F

**Claim (verbatim).** "we show how the correlated flat band in this material pins the Weyl points to the Fermi energy" (Abstract, p.1)

**Internal evidence.** Fig. 4a (read at 600 dpi, ±0.01 eV): from n = 3.00 to 3.03 E_F rises 0.43 to 0.59 eV while E_Weyl rises 0.53 to 0.61, so their separation changes from 0.10 to 0.02 eV; at n = 2.99 it is 0.33 eV. The slopes are about 5 and 3 eV per electron. Fig. 5 at n = 3.0 shows E_F near a minimum of the density of states (about 0.1 st./eV, peak about 2.2 st./eV near 1.7 eV). In Eq. (1) with gamma = 2t the + branch loses its k_z dependence but keeps -2t(cos kx + cos ky), a width of 8t = 2.4 eV.

**Literature.** Nothing measured or computed for the real material shows the Weyl energy following E_F. Asaba et al. raise pinning of Weyl nodes by correlations only as a possibility [C-001].

**Alternatives.** E_F and E_Weyl both rise with n over 3.00-3.03 for ordinary reasons (band filling and exchange shift); that is co-motion at different rates, not pinning.

**Standard practice.** Pinning would be shown by E_F - E_Weyl staying constant against filling, and a DOS peak at E_F; neither appears (P-23).

**Strongest reading.** In the model, E_F and E_Weyl move in the same direction and come within 0.1 eV of each other for n of about 3.00-3.03. That is not pinning, and no narrower form of the claim about this material is shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 5, Eq. (1)
- **Would settle it:** A spin-polarized calculation for UCo1−xRuxAl showing E_Weyl - E_F against x.
- **Summary:** In the paper's own model E_F is not pinned: it moves faster than the Weyl energy, the density of states at E_F is small, and the band is flat only along k_z.

### D-04: Flat-band DOS pins E_F

**Check.** A large DOS would pin E_F, but the model branch called flat disperses by 2.4 eV in the plane and Fig. 5 shows a DOS near its minimum at E_F for n = 3.0 (see D-03). Would settle it: a DOS peak at E_F in the model or material.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Fig. 4a, Eq. (1)
- **Summary:** The paper's model has no large density of states at E_F and E_F is not pinned there.

### D-05: Tandem motion

**Check.** From Fig. 4a, over n = 3.00-3.03 dE_F/dn is about 5 eV per electron and dE_Weyl/dn about 2.7; over 2.99-3.00 dE_F/dn is about 24. Would settle it: a plot of E_Weyl - E_F against n with a flat section.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a gives dE_F/dn about twice dE_Weyl/dn where Weyl points exist, and far larger below n = 3.

### D-06: Gaussian form for the AHC

**Check.** The preprint of Ref. [6] computes the AHC numerically and gives no Gaussian approximation (full text searched) [C-004]. The exponent -(ε(n)-εp)²/k_BT has units of energy. It can serve as an ansatz. Would settle it: a derivation or a fit showing the Gaussian form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; paper: p.6
- **Summary:** The cited work does not give a Gaussian form, and the written exponent is not dimensionless.

### D-07: Joint peak from the qualitative argument

**Claim (verbatim).** "Inserting this relation into our expressions for σxy and αxy , we see that both quantities will peak around the same doping, n = n0 ." (Sec. II, p.6)

**Internal evidence.** With u = ε(n) - εp = a(n-n0)², sigma is proportional to exp(-u²/w) and alpha to u·exp(-u²/w). At n = n0, u = 0: sigma is maximal and alpha vanishes. alpha is largest where u² = w/2, that is n = n0 ± (w/2)^(1/4)/a^(1/2).

**Literature.** Elementary algebra; no outside source needed.

**Alternatives.** With an offset, u = Δ + a(n-n0)² and Δ ≥ (w/2)^(1/2), both do peak at n0. The paper writes no offset, and needs this condition on it.

**Standard practice.** P-13.

**Strongest reading.** Both peak at n0 only if the Fermi level stays a finite distance Δ ≥ (w/2)^(1/2) from εp at closest approach.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6 expressions
- **Would settle it:** Writing the offset and its condition into the argument and checking it against E_F - E_Weyl in Fig. 4a.
- **Summary:** Substituting the paper's expressions gives alpha_xy = 0 at n0, with two extrema beside it, not a peak there.

### D-08: Shapes are set only by tandem motion

**Claim (verbatim).** "the shapes of the AHC and ANC signals as a function of electronic filling are completely determined by the tandem motion of the Weyl points and Fermi level." (Sec. I, p.3)

**Internal evidence.** In Fig. 4c-e the whole sigma_xy(E) curve changes with n (maximum about 2300, 1700 and 1200 Ω⁻¹cm⁻¹), not only the position of E_F. The paper itself attributes a negative alpha_xy peak to Berry curvature away from the Weyl points (p.8). The Weyl separation grows from zero near n = 3.03.

**Literature.** No outside source.

**Alternatives.** The filling dependence follows from the change of the bands with m(n) plus the position of E_F; both are needed.

**Standard practice.** A decomposition (rigid E_F shift at fixed m against change of m at fixed E_F) would test it (P-6).

**Strongest reading.** In the model the filling dependence arises from E_F moving relative to bands that themselves change with magnetization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a-e, p.8
- **Would settle it:** That decomposition, plotted against n.
- **Summary:** Magnetization, Weyl separation and other Berry-curvature sources also change the signals, and the motion is not in tandem.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
