# Phase 3: Group C, Susceptibility analysis and moments

### C-01: Modified Curie-Weiss behaviour

**Claim (verbatim).** "Above TC , the magnetic susceptibility follows a modified Curie-Weiss law with positive Curie-Weiss temperatures" (Abstract, sentence 4; Conclusions)

**Internal evidence.** Fig. 2(c,f) fits track 1/chi to 300 K; recomputing Eq. 2 at 300 K gives 1/chi of about 605 and 1310 mol/emu, as plotted.

**Literature.** None needed.

**Alternatives.** Other forms fit too (conventional form, Fig. S1).

**Standard practice.** Fit ranges not stated (P-4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,f); Fig. S1
- **Summary:** The fits follow the data over the fitted range with either form.

### C-02: Moments consistent with Sm3+

**Claim (verbatim).** "reduced effective magnetic moments consistent with Sm3+" (Abstract, sentence 4; Conclusions)

**Internal evidence.** Conventional fits: 0.77(4) and 0.56(5) muB; multiplet fits: 0.805 and 0.607 muB. Free-ion 6H5/2: g sqrt(J(J+1)) = (2/7)(2.958) = 0.845 muB. SmRh2 is within 2 standard uncertainties; SmIr2 is about 30 % low, more than 5 of its quoted uncertainties.

**Literature.** Cubic crystal fields with J mixing can reduce the Sm moment [C-002]; that work treats the magnetically ordered moment and the paper does no such calculation.

**Alternatives.** The authors' best reply is that crystal fields reduce Sm moments (p. 5); that is possible, but it is not calculated for these compounds. Sm2O3 does not explain it (it adds little). Conduction-electron polarization, crystal-field splitting, the fixed Delta and the fit range, or an off-stoichiometric specimen could; none is tested.

**Standard practice.** Crystal-field analysis and stated fit range (P-9).

**Strongest reading.** Both moments are of the order expected for trivalent Sm; only SmRh2 agrees with the free-ion value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4-5; Fig. S1; C-002
- **Would settle it:** A crystal-field fit, or XAS to fix the valence, with fit-range tests.
- **Summary:** SmRh2 matches the free-ion value; SmIr2 (0.56(5) or 0.61 muB against 0.84) is well below it, and no mechanism is fitted.

### C-03: Conventional fit moments

**Claim (verbatim).** "The effective moments √ calculated using the Curie constant (C) as µeff = 8C (for C in cgs units of emu K mol−1 ), are = 0.77(4)µB /f.u. for SmRh2 and 0.56(5) µB /f.u. for SmIr2" (Sec. III.b)

**Internal evidence.** p. 5: C = 0.074(9) for SmRh2; sqrt(8 x 0.074) = 0.769. Fig. S1: C = 0.079(4) with mu = 0.77(4), but sqrt(8 x 0.079) = 0.795. SmIr2: C = 0.040(2) gives 0.566 with uncertainty 4 x 0.002/0.566 = 0.014, not 0.05. Units of chi0 and C are printed with an extra Oe^-1 that conflicts with the cgs formula.

**Literature.** None.

**Alternatives.** Different fit ranges between versions.

**Standard practice.** One value per quantity (P-6).

**Strongest reading.** mu_eff is about 0.77-0.80 and 0.57 muB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Fig. S1
- **Would settle it:** Reconcile C and its uncertainty.
- **Summary:** Main text and Fig. S1 give different Curie constants for SmRh2, and the SmIr2 uncertainty does not follow from C.

### C-04: Excited multiplet against free ion

**Claim (verbatim).** "the moments associated with the excited (6 H7/2 ) multiplet, 5.02 µB for SmRh2 and 4.52 µB for SmIr2 , are substantially larger than the corresponding free-ion value of 2.58 µB" (Sec. III.b)

**Internal evidence.** Lande: g(L=5, S=5/2, J=7/2) = 1 + [J(J+1)+S(S+1)-L(L+1)]/[2J(J+1)] = 1 + (15.75+8.75-30)/31.5 = 52/63 = 0.825; mu = g sqrt(J(J+1)) = 0.825 x 3.969 = 3.28 muB, not 2.58. In Eq. 2 the excited term has no degeneracy or partition factor, so for a free ion C7/2 is (8/6) times the Curie constant: mu from sqrt(8 C7/2) = 3.28 x 1.155 = 3.78 muB. The term is also weakly constrained: at 300 K it is 3.15/300 x e^-4.98 = 7.2e-5 of 1.65e-3 emu/mol (4 %; SmIr2 8 %).

**Literature.** Arithmetic from Hund's rules; no source needed.

**Alternatives.** Limited temperature range, which the paper notes; correlation with alpha_J.

**Standard practice.** Compare like with like (P-9).

**Strongest reading.** The fitted excited-state coefficients exceed the free-ion expectation by about 20-30 % and are poorly determined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1-2, p. 4
- **Would settle it:** Fit with the degeneracy factor and fix C7/2 at the free-ion value as a test.
- **Summary:** The free-ion 6H7/2 moment is 3.28 muB, and the coefficient in Eq. 2 should be compared with 3.78 muB; the excess is much smaller than stated.

### C-05: Saturation suppression mechanism

**Claim (verbatim).** "the suppressed saturation magnetization reflects the combined influence of magnetic interactions, crystal-field effects, and spin-orbit coupling" (Abstract, sentence 4)

**Internal evidence.** M(5 T) = 0.33 muB/f.u. against gJ J = (2/7)(5/2) = 0.71 muB. p. 5 adds J mixing and says sublattice contributions cannot be separated.

**Literature.** Crystal fields with J mixing can account for reduced Sm moments, with conduction-electron polarization less important [C-002].

**Alternatives.** Unsaturated polycrystal (especially SmIr2), conduction-electron polarization.

**Standard practice.** Crystal-field calculation or high-field data (P-9).

**Strongest reading.** Spin-orbit compensation gives a small free-ion moment; crystal fields plausibly reduce it further.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-002
- **Would settle it:** High-field magnetization and a crystal-field fit.
- **Summary:** Spin-orbit compensation and crystal fields are established reasons; the data do not separate them or test magnetic interactions or incomplete saturation.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
