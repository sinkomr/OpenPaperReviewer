# Group A: Transmission model

### A-01: exact transfer matrix

**Check.** Eqs. (4)-(6) are the standard 2x2 transfer matrix (refs 27, 29, 30) for plane waves, isotropic homogeneous layers, one pass through the thick substrate. The reviewer's implementation of Eq. (5) is consistent with the thin-film inversion. "Exact" holds under the stated assumptions, which include a substrate identical in sample and reference (see B-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard normal-incidence transfer matrix, correctly set up.

### A-02: two-layer limits

**Check.** With P(n,0) the identity, D D^-1 cancels and the cap drops out. The quoted 3e-15 agreement is what double precision gives.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (5) with a zero-thickness layer.

### A-03: cascaded product is not exact

**Claim (verbatim).** "the intuitive construction in which each thin layer contributes an independent Fabry–Pérot factor fails for two adjacent thin films" (Abstract; Sec. II D)

**Internal evidence.** As delta -> 0 the first factor of Eq. (9) reduces to the film-air coefficient, but the second still uses r_(n,eta) where r_(n,air) is required, so the error stays finite. In the thin-film limit casc/exact = (1+N+Z0 Gs)/(eta+N+Z0 Gs), a relative error (eta-1)/(eta+N+Z0 Gs) with no delta in it.

**Literature.** The transfer-matrix treatment the paper cites (ref. 27) is the standard one; no source is needed for the algebra.

**Alternatives.** None: this is a statement about two formulae.

**Standard practice.** P-10: recomputed with a Drude-only film (the phonon strengths are not given): 34 % at 1 THz and 39.5 % maximum for eta = 5, identical for delta = 5, 10, 20 nm.

**Strongest reading.** As written, for any cap with an index different from 1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced analytically and numerically.

### A-04: size of the synthetic error

**Check.** With the Drude parameters given and eta = 5, the reviewer obtains 34 % at 1 THz and 39.5 % maximum. Phonon strengths and the cap permittivity are not stated, so exact reproduction is not possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced to about 2 percentage points with a simplified model.

### A-05: the construction is commonly used

**Claim (verbatim).** "a commonly used construction fails for this geometry" (Sec. I)

**Internal evidence.** No example or citation is given. The abstract calls it the intuitive construction.

**Literature.** No source located or cited in this review shows its use for two adjacent thin films.

**Alternatives.** It may be common informally.

**Standard practice.** P-8: a claim about practice needs a citation.

**Strongest reading.** The construction is an intuitive one that is wrong for two adjacent thin films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I
- **Would settle it:** Citations to analyses that use Eq. (9) for two adjacent thin films.
- **Summary:** No work using the construction is cited.

### A-06: thin-film inversion accuracy

**Check.** Reviewer's Drude-only check at 90 nm: complex error 0.13 % (0.25 THz), 0.48 % (1 THz), 0.65 % (1.5 THz); Re error at most 0.8 %. Phonons were omitted because their strengths are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced for a Drude-only film.

### A-07: cap-neglect criterion

**Check.** From Eq. (12), Gs(two-layer) - Gs = sigma_c delta, so the relative bias is |sigma_c delta|/|sigma_f d| (thin-film limit). Note that it is a complex modulus; see C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct consequence of parallel sheet admittances.

### A-08: criterion against exact model

**Claim (verbatim).** "agrees with that obtained from the exact model (solid) to within 30 % of its value for all three cap thicknesses" (Sec. II E, Fig. 2(b))

**Internal evidence.** Fig. 2(b) shows solid and dashed curves close together, but the cap's Drude and mode parameters are not stated, so they cannot be recomputed.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** P-6: model parameters should be listed.

**Strongest reading.** The curves shown are close.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II D, parameters described as representative and not listed
- **Would settle it:** A table of all synthetic-model parameters.
- **Summary:** Cap model parameters are not given.

### A-09: when three layers matter

**Claim (verbatim).** "A three-layer treatment is therefore most needed when the cap has a resonance inside the measurement band" (Sec. II E)

**Internal evidence.** Eq. (13) is linear in |sigma_c| delta and inverse in |sigma_f| d. The paper's own estimate of 48 % at 25 nm involves no resonance. The text continues "not merely when the cap is thick".

**Literature.** Not applicable.

**Alternatives.** A thick cap or weakly conducting film gives a large bias without a resonance.

**Standard practice.** P-8.

**Strongest reading.** A cap resonance is one case that needs the three-layer treatment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (13), Eq. (15)
- **Would settle it:** Restate as a condition on |sigma_c delta|/|sigma_f d|.
- **Summary:** Eq. (13) depends on cap thickness and film conductance as much as on a resonance.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
