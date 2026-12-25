# Group D: Parity interpretation

### D-01: Maruyama susceptibility prediction

**Check.** Checked against ref. 2 [C-001]: in the bilayer model the susceptibility is unchanged for the odd-parity case and reduced for the even-parity case, nearly independent of mixing. The even-parity reduction can be small for strong spin-orbit coupling relative to interlayer hopping, which the sentence does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. 2 finds the c-axis susceptibility set by the interlayer phase of the order parameter and nearly independent of parity mixing.

### D-02: Pauli estimate in SC1

**Check.** Recomputed: molar susceptibility (N_A mu_B/A_hf) x 0.078% = 2.8e-4 emu/mol; with molar volume 54.4 cm3 the SI volume susceptibility is 6.5e-5 and 31 mT/sqrt(6.5e-5) = 3.85 T. The paper omits the volume conversion in its formula. Range from ±0.027% is 3.3-4.8 T. Hc is taken from early-stage samples (ref. 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Summary:** Recomputed 3.85 T; the Delta K error alone allows about 3.3-4.8 T, which is not stated.

### D-03: SC1 is even-parity singlet-like

**Claim (verbatim).** "This consistency indicates that the SC1 state behaves as an even-parity, spin-singlet-like state which is limited by Pauli-limiting effect." (p. 9)

**Internal evidence.** Reduction of K below TSC (C-02) and HP near H* (D-02), within a wide uncertainty.

**Literature.** Refs. 4 [C-008] and 17 [C-002] reach the same identification with independent thermodynamic data and earlier NMR.

**Alternatives.** Part of the drop could come from AFM order at TN close to TSC (C-10); the hedge "behaves as" and the outside evidence cover this.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-002; C-008
- **Summary:** A susceptibility drop with a compatible Pauli field, as in refs. 4 and 17, supports a singlet-like SC1; a magnetic-order contribution is not separated.

### D-04: SC2 not conventional singlet

**Check.** Recomputed HP = 4.0 T for 0.072%. Even allowing the error bar (up to about 5 T) it is far below 13 T. "Conventional" keeps the claim appropriately narrow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9
- **Summary:** HP of about 4 T against Hc2 of about 13 T excludes a uniform Pauli-limited singlet.

### D-05: Parity of the two states

**Claim (verbatim).** "We identify a qualitative change in the spin susceptibility that distinguishes the low-field and high-field superconducting states, establishing their even- and odd-parity characters, respectively." (Abstract)

**Internal evidence.** Delta K is -0.078% at 1.2 T (SC1) and -0.072% at 4.5 T (SC2), no anomaly at H* (C-05). It is absent at 8 T (C-03) and consistent with zero at 10 T (C-04).

**Literature.** Ref. 2 [C-001] predicts no change of susceptibility in the odd-parity state, which would apply from H* up. Ref. 17 [C-002] concluded from data to 5 T that both SC phases are spin-singlet.

**Alternatives.** For 4-7 T: coexisting components (D-07), pseudospin texture (D-11), magnetic contribution (C-10). For the 6-8 T change: end of AFM, setup and alignment change at 7 T.

**Standard practice.** A parity assignment by Knight shift should show the change at the transition or explain its absence by an independently tested mechanism (P-6).

**Strongest reading.** The spin susceptibility reduction present at 1.2-4.5 T is absent at 8 T, consistent with an odd-parity state at the highest fields. SC2 near H* is not shown to be odd-parity by these data; that identification rests on thermodynamics and theory.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3B; paper: p. 9; C-001; C-002
- **Would settle it:** Measure Delta K(H) at 5-9 T in one setup, with the normal slope stated, to locate the change relative to H* and H0.
- **Summary:** The susceptibility does not change across H* (4.5 T equals 1.2 T); the change lies between 6 and 8 T, so it does not distinguish SC1 from SC2 as a whole.

### D-06: 8 T consistent with odd parity

**Check.** Stated as consistency only, this follows from C-03. Consistency does not exclude other states with unchanged susceptibility (equal-spin triplet, strong spin-orbit limit).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 3B
- **Summary:** A vanishing or very small change is consistent with the odd-parity prediction of ref. 2.

### D-07: Coexisting even and odd components

**Claim (verbatim).** "The field-evolution of the spin susceptibility further reveals a region in which even- and odd-parity components coexist" (Abstract; p. 10)

**Internal evidence.** The only input is Delta K. At 4.5 T it is -0.072±0.024% against -0.078±0.027% in SC1, so the implied odd fraction is consistent with zero. At 6 T it is -0.045±0.031%, 1.5 sigma from zero.

**Literature.** Refs. 33 [C-006] and 34 [C-007] propose coexistence theoretically; a proposal does not show it here. Ref. 17 [C-002] saw the reduction continue into SC2 and interpreted it as singlet with spatially modulated susceptibility.

**Alternatives.** Spatially modulated susceptibility (ref. 17), pseudo-d-vector texture (the paper itself leaves this open), magnetic contribution (C-10), finite susceptibility of the odd state away from the ideal model.

**Standard practice.** Mixed parity needs a probe sensitive to each component, or a quantitative decomposition (P-6).

**Strongest reading.** Between 4 and 6 T a reduction persists that coexistence could explain.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3B; C-002
- **Would settle it:** Show an independent odd-parity signature at 4-7 T, or a Delta K that splits quantitatively into two components that evolve with field.
- **Summary:** At 4.5 T the reduction is as large as in SC1, so the data show no measurable odd component there; coexistence is one possible reading of the partial value.

### D-08: Coexistence tied to AFM

**Claim (verbatim).** "likely associated with antiferromagnetic order that breaks inversion symmetry." (Abstract; p. 10)

**Internal evidence.** AFM and nonzero Delta K both occur up to 6 T and are both absent at 8 T. p. 4 says AFM in early-stage samples disappeared above 4.0 T, and p. 9 says the 4.5 T reduction agrees with those earlier results.

**Literature.** Ref. 17 [C-002]: no magnetic order in SC2 of the early crystal, yet a reduction there. A Q = 0 A-type order does break inversion (refs. 18, 19 [C-003]); ref. 19 is a model for the structure with an added incommensurate part.

**Alternatives.** Both may follow sample quality or field independently; the early crystal could hold weak undetected order.

**Standard practice.** An association needs covariation beyond one shared field window (P-6).

**Strongest reading.** The reduction above H* and the AFM order share a field range in this crystal; symmetry would permit parity mixing there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; paper: p. 9; C-002; C-003
- **Would settle it:** Compare Delta K at 4.5-6 T between crystals with and without AFM, measured the same way.
- **Summary:** The field ranges overlap in this crystal, but the earlier crystal showed the 4.5 T reduction without AFM, which counts against the association.

### D-09: Trends match earlier results

**Check.** Ref. 17 [C-002] (arXiv v1; published version not opened) reports the trends meant here: a Pauli field near H* in SC1, a reduction persisting in SC2 with HP far below Hc2, and no anomaly at H*. Its magnitudes differ (about -0.2% and -0.1%, HP 3.4 and 4.8 T, against -0.08/-0.07% and 3.9/4.0 T here). Its Delta K was K(0.06 K) - K(0.6 K) without a normal-state subtraction, which explains much of the difference at 4.5 T. It read both phases as spin-singlet. A note, not a finding: the paper would be clearer if it stated these differences.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; paper: p. 9
- **Summary:** The trends agree with ref. 17 (arXiv); magnitudes differ, partly because ref. 17 subtracted no normal-state trend, which the paper does not say.

### D-10: Not anticipated by theory

**Check.** True of the ideal odd-parity state in ref. 2 [C-001]. The paper then cites refs. 33 and 34 [C-006, C-007] as proposing coexistence, so "existing theory" is too broad.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-006; C-007
- **Would settle it:** Restrict the sentence to ref. 2.
- **Summary:** Ref. 2 does not predict it, but the paper itself (p. 10) cites later theories with coexistence that could.

### D-11: d-vector rotation needs unusual texture

**Check.** Ref. 2 [C-001] has the d-vector in plane. Ref. 31 [C-005] finds the staggered state not Pauli limited for a c-axis field because d is perpendicular to the effective field; its z-type spin-orbit term, which would tilt d, is parametrically smaller than the Rashba-like terms. Its appendix notes that d would lie along c in an Ising limit, which is not the case it applies to CeRh2As2. Ref. 32 [C-010] finds the c component forbidden by mirror symmetry in its two-dimensional model. The claim is hedged by the paper's next sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-005; C-010
- **Summary:** The three cited theories give an in-plane pseudo-d-vector, to leading order in ref. 31, so no c-axis Knight-shift change is expected for that state.

### D-12: Coexistence proposed by theory

**Check.** Ref. 33 [C-006] proposes a state with coexisting components and spontaneously broken inversion (vortex meron state); ref. 34 [C-007] discusses coexistence phases with magnetism. Read in arXiv versions, in part.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Summary:** Both cited works discuss states in which the two parity components coexist.

### D-13: Definitive evidence

**Claim (verbatim).** "These results provide definitive experimental evidence for a magnetic-field-driven superconducting parity transition in a locally noncentrosymmetric superconductor." (Abstract; p. 8, 10)

**Internal evidence.** The case rests on near-zero Delta K at 8 and 10 T: one K(T) series (8 T) and one point (10 T). These come from setup 2 with 7.3 deg misalignment, all nonzero values from setup 1 with 1.6 deg.

**Literature.** Parity transition was inferred from thermodynamics (ref. 4 [C-008]) and theory; NMR to 5 T (ref. 17 [C-002]) had found singlet-like behaviour in both phases.

**Alternatives.** Setup-dependent effect; magnetic contribution at lower fields.

**Standard practice.** Independent lines and a same-setup control (P-3, P-6).

**Strongest reading.** New NMR evidence consistent with a field-induced change to a state with little or no spin-susceptibility reduction at 8-10 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3B; paper: Fig. S2; C-002
- **Would settle it:** Same-setup Delta K(H) and K(T) across 4-10 T, with stated slopes, shown spectra and heating tests.
- **Summary:** The NMR supports an altered spin state at high field, but the change is not at H*, coincides with a setup change and rests on one temperature series, so it is not definitive.

## Group D summary

- Verdicts: 8 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
