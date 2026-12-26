# Group E: Background, citations, availability

### E-01: Highly transparent junctions give only even steps

**Claim (verbatim).** "In the limit of a highly transparent junction, the CPR approaches I = Ic sin(φ/2) such that microwave irradiations give rise to Shapiro steps solely at even integer numbers of V0" (p. 3)

**Internal evidence.** Asserted, citing [9].

**Literature.** The short-junction result for transmission τ is I ∝ τ sin φ / sqrt(1 - τ sin²(φ/2)) (Agraït, Yeyati and van Ruitenbeek, Eq. 70; C-002). Calculation: at τ = 1 this is I ∝ 2 sin(φ/2) cos(φ/2)/|cos(φ/2)| = 2 sin(φ/2) sgn(cos(φ/2)). It is 2π-periodic with a jump at φ = π, a sawtooth with all integer harmonics, not sin(φ/2) for all φ. A 4π-periodic sin(φ/2) needs conserved state occupation (no relaxation at φ = π), which the sentence does not state. The same review writes, as shorthand, that "the sin(ϕ/2) behavior of Kulik-Omelyanchuk is recovered" at perfect transmission, which matches the paper's formula for |φ| < π; the contradiction is with "solely at even integer numbers" and rests on the reviewer's derivation from Eq. 70. Ref. [9] was not opened (C-008).

**Alternatives.** Not applicable.

**Strongest reading.** sin(φ/2) describes the branch |φ| < π; missing odd steps need an additional non-equilibrium condition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** rewording with the sgn factor, or stating the parity-conserving condition.
- **Summary:** The equilibrium transparent-limit relation is 2π-periodic and does not remove odd steps.

### E-02: Harmonic m gives steps at nhf/2me

**Check.** Standard: a sin(mφ) term with dφ/dt = 2eV/ħ locks at 2meV = nhf. The cited experiments were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the Josephson relation.

### E-03: Topological scenario has 4e as lowest order

**Check.** [17] states that the second-harmonic term represents coherent tunneling of two Cooper pairs and survives when the single-pair term vanishes at 45° (C-003). A sin 2φ term gives hf/4e steps, not hf/3e.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the cited theory.

### E-04: Fabrication follows "our previous works" [26]

**Check.** Ref. 26 in the list is Early, Steiner, Clark and Char, Phys. Rev. B 50, 9409 (1994), on grain-boundary junctions (C-007), not a work of this paper's authors.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: reference list, entry 26
- **Would settle it:** the intended reference number.
- **Summary:** Wrong reference number for the fabrication procedure.

### E-05: Source data deposited

**Check.** The DOI is an empty placeholder, so the deposit cannot be checked (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 17
- **Would settle it:** a working repository identifier.
- **Summary:** No identifier given.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
