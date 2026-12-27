# Group A: Framework and novelty

### A-01: Scope of the Abanov-Ivanov theorem

**Check.** The source [C-001] states generalized binomial statistics for non-interacting fermions through a two-lead contact at any temperature and for any scattering matrix. It adds a condition the paper omits: no entanglement between leads or charge sectors in the initial state, which does not matter here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited theorem says this, for two-lead non-interacting fermions.

### A-02: Sign rule for generalized binomial statistics

**Check.** Eq. 5 follows from expanding ln(1-p+zp) about z = 1; with p in [0,1] each term has sign (-1)^(m-1). [C-002] states the same for unidirectional transport, a condition the paper states in Sec. II.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct derivation, confirmed by the cited source.

### A-03: Finite-support distributions and complex p_j

**Check.** A generating polynomial normalized to M(1)=1 factorizes over its roots, so p_j = 1/(1-z_j) reproduces it, with Nmax equal to the degree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from polynomial factorization.

### A-04: Is electron-electron interaction necessary for a violation?

**Claim (verbatim).** "for such a violation the presence of electron-electron interaction is necessary (though not sufficient)" (Sec. II, p. 2)

**Internal evidence.** The paper argues from the Abanov-Ivanov theorem: non-interacting fermions give generalized binomial statistics, so a violation needs interaction.

**Literature.** [C-001] covers non-interacting fermions in one well-defined (possibly time-dependent) scattering problem. It does not cover a scatterer whose parameters fluctuate at random from interval to interval, or coupling to other baths.

**Alternatives.** A classical mixture violates the rule without any electron-electron interaction. Poisson counting with a random rate λ has C_F,2 = t^2 Var(λ) > 0, so (-1)C_F,2 < 0. A slowly switching environment, laser drift or spectral wandering does this; [C-007] reports super-Poissonian counting attributed to slow switching between configurations (inside an interacting dot, so it shows the statistics, not an absence of interaction). Electron-phonon coupling is also an interaction outside the theorem.

**Standard practice.** A statement of the theorem's premises (static or deterministic scatterer, no other baths) is needed (P-4).

**Strongest reading.** Within a single coherent or stationary non-interacting fermion model, a violation implies that some interaction or randomness beyond that model is present; it does not by itself single out electron-electron interaction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001; C-007
- **Would settle it:** State the premises and show that fluctuating parameters are excluded for the data used.
- **Summary:** Classical parameter fluctuations also violate the rule, so the violation alone does not require electron-electron interaction.

### A-05: No earlier experimental violation

**Claim (verbatim).** "but no experimental realization has been demonstrated so far" (Sec. II, p. 2)

**Internal evidence.** Asserted; the next sentence adds that this is the first measurement achieving it "in a tuneable manner".

**Literature.** Eqs. E1 give C_F,2 = κ2 - κ1, so for unidirectional counting a Fano factor κ2/κ1 > 1 is exactly (-1)C_F,2 < 0. [C-007] reports Fano factor above 1 in real-time single-electron counting through a quantum dot at finite bias in 2007: electrons enter from the source and leave to the drain at large bias. [C-008] reports super-Poissonian counting noise where bias-driven and equilibrium tunnelling mix, so it does not count as unidirectional. [C-011] measured strongly super-Poissonian statistics of Andreev events. [C-006] computed factorial cumulants of measured hole-counting data and saw no violation, and [C-004] likewise plots cumulants of one sign.

**Alternatives.** The earlier authors did not phrase their result as a sign-rule violation. [C-007] and [C-011] concern different mechanisms (configuration switching, avalanches); the sentence is about violation, not mechanism. The sentence can be read as referring only to the proposed systems; the next one claims a first only "in a tuneable manner". [C-011] counts Cooper pairs, which the paper treats as bosonic. [C-007] is therefore the main basis.

**Standard practice.** A novelty claim needs a comparison with super-Poissonian counting experiments (P-6).

**Strongest reading.** This appears to be among the first deliberate tests, with factorial cumulants to fourth order and a field-dependent model, that finds violations in an optically read dot.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E, Eq. E1b; C-007
- **Would settle it:** An explicit account of why earlier super-Poissonian unidirectional counting data do not count.
- **Summary:** Earlier super-Poissonian single-electron counting is already a second-order sign-rule violation.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-04
- Registry changes made in this phase: none
