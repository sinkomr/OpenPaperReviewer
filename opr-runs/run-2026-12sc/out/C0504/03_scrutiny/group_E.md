# Group E: DFT, mechanism and critical stress

### E-01: Agreement with band structure

**Claim (verbatim).** "We compare the dHvA results with quantum oscillations in the magnetostriction and band structure calculations, and find good agreement." (Abstract)

**Internal evidence.** DFT: alpha -62, -70; beta 124, 22; gamma -59, -76, -74 T/GPa. dHvA: -40; 132, 86; -84. beta1 and gamma agree to about 30%. The body itself says absolute slopes differ and the agreement is qualitative; the abstract says good.

**Literature.** DFT of Ref. [16] uses the same approach [C-001].

**Alternatives.** LDA correlation errors, known to shift Van Hove strains.

**Standard practice.** Wording matched to numbers.

**Reply for the authors.** The paper itself says the agreement with DFT is qualitative (Introduction, p. 2; p. 5, "While the absolute slopes differ"; Sec. IV, p. 7, "good qualitative agreement"). That answers the objection except for the abstract's wording: the paper's conclusion stands as written there.

**Strongest reading.** Qualitative agreement: all signs and the growth of beta warping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 5
- **Would settle it:** Say qualitative, or give a calculation that matches the slopes.
- **Summary:** Agreement is qualitative, as the body says; alpha slopes differ 1.6-1.8 times and beta2 4 times, so the abstract should say so.

### E-02: Charge transfer mechanism

**Claim (verbatim).** "in contrast to in-plane uniaxial stress, charge transfer is the mechanism for approaching the electron-to-hole Lifshitz transition" (Abstract)

**Internal evidence.** Area changes at fixed symmetry give gamma +0.020, alpha -0.007, beta -0.014 electrons at -1.83 GPa. About 0.005 of the gamma change comes from the shrinking zone under in-plane expansion; the rest is area growth.

**Literature.** Ref. [11] reports in-plane stress counts independent of strain within errors [C-002]; Ref. [16] describes the c-axis transfer as expected [C-001].

**Alternatives.** In-plane biaxial expansion (deformation of the zone) also contributes; it does not replace the transfer.

**Standard practice.** Met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; C-002
- **Summary:** gamma gains about 0.02 electrons here, while ARPES under in-plane stress finds Luttinger counts unchanged.

### E-03: Beta warping

**Claim (verbatim).** "The increase in the frequency splitting β1 − β2 with compressive stress indicates an enhancement of the β-sheet warping, in agreement with measurements of the out-of-plane resistivity [16]" (Sec. III, pp. 5-6)

**Internal evidence.** Fig. 2 gives 314 T at 0, about 364 T at -1.04 GPa (+16%) and 414 T at -1.83 GPa.

**Literature.** Ref. [16] infers 8-10% warping growth at -1 GPa from resistivity [C-001]: same sign, smaller size.

**Alternatives.** beta1 is weak at high stress (B-01); the trend is already clear below -1.3 GPa.

**Standard practice.** Met.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 5a; C-001
- **Summary:** Splitting grows from about 314 to 414 T; resistivity in Ref. 16 implies growth of the same sign.

### E-04: Critical stress

**Claim (verbatim).** "The agreement between DFT and experiment allows us to estimate the critical stress of the Lifshitz transition as σcrit,c ∼ −3.7 GPa" (Sec. IV, p. 7; Sec. III, p. 6; Fig. 9)

**Internal evidence.** Refitting Fig. 9b: quadratic -3.6 GPa (statistical 95% about -3.4 to -3.9), linear through origin -4.65, linear with offset -4.4. The extrapolation is twice the measured range. The fitted curvature is several times what the DFT endpoint (2.7% at -5.5 GPa, against about 0.4%/GPa at low stress) implies. The criterion assumes DFT gets the critical area change right. No uncertainty is quoted.

**Literature.** Ref. [16] (arXiv v2) estimates that the transition is about twice 3.2 GPa away, from Hc2/Tc^2 and resistivity [C-001]. The paper calls 3.2 GPa "already close" and does not mention this.

**Alternatives.** Any value from about -3.5 to -6 GPa fits the information given.

**Standard practice.** Model-form and stress-scale uncertainty (P-13).

**Reply for the authors.** The value is marked approximate, and p. 7 notes that DFT overestimates the in-plane critical strain by roughly 40%, which would put -5.5 GPa near -3.9 GPa. The paper says this only "may also apply" to c-axis stress, where it describes a different mechanism, so it supports the order of magnitude and not the value or its precision.

**Strongest reading.** The transition is several GPa away, possibly below the DFT -5.5 GPa; -3.7 GPa is one choice of extrapolation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9; C-001
- **Would settle it:** Frequencies to about -3 GPa, or an uncertainty that includes fit form, with discussion of Ref. [16].
- **Summary:** The value depends on the fit form (linear gives about -4.5 GPa) and Ref. 16 put -3.2 GPa at about half way.

### E-05: Screening and Tc

**Claim (verbatim).** "While this charge transfer also enhances the density of states, it may additionally modify the Coulomb screening, which could contribute to the suppression of Tc under c-axis uniaxial stress." (Sec. III, p. 6)

**Internal evidence.** No calculation or measurement of screening. The next sentence says there may be other explanations.

**Literature.** Ref. [16] finds no single weak-coupling order parameter explains both pressure directions [C-001].

**Alternatives.** Gap structure along kz, as Ref. [16] explores.

**Standard practice.** An estimate of the screening change.

**Strongest reading.** A possibility to be examined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** A calculation of the pairing change including the transfer.
- **Summary:** A hedged suggestion with no estimate; the paper itself calls the problem open.

### E-06: Functional citation

**Claim (verbatim).** "in the local density approximation (LDA) with the Perdew-Wang parametrization [37] for the exchange-correlation potential." (Appendix, DFT, p. 9)

**Internal evidence.** The reference list gives J. P. Perdew, K. Burke, M. Ernzerhof, PRL 77, 3865 (1996).

**Literature.** That paper is "Generalized Gradient Approximation Made Simple" [C-006]. The Perdew-Wang LDA correlation parametrization is Phys. Rev. B 45, 13244 (1992) [C-007].

**Alternatives.** Either the citation is wrong (likely, since the text says LDA twice) or GGA was used.

**Standard practice.** Cite the functional used.

**Strongest reading.** The calculation is LDA as stated, with the wrong reference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: reference list [37]; C-006
- **Would settle it:** Confirm the FPLO functional setting and fix [37].
- **Summary:** Ref. 37 is the 1996 Perdew-Burke-Ernzerhof GGA paper, not the Perdew-Wang LDA parametrization.

### E-07: Films comparison

**Claim (verbatim).** "A similar weak enhancement of the effective masses was observed for epitaxially strained films of Sr2RuO4 [25]." (Sec. II A, p. 2)

**Internal evidence.** No data here.

**Literature.** Ref. [25] emphasises a rapid, monotonic increase of the enhancement with bond distance, up to nearly a factor of 2 from Sr2RuO4 to Ba2RuO4 films, not peaked at the Lifshitz point [C-003]. Its films are biaxially strained and measured by ARPES.

**Alternatives.** None.

**Standard practice.** Say which films and how large.

**Strongest reading.** Films show enhancement that changes with strain; the comparison is loose.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Quote the Sr2RuO4-film values used.
- **Summary:** The source reports mass renormalization that rises strongly across Ru-O bond length, mostly between compounds; the weak Sr2RuO4-film part is not stated as such.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
