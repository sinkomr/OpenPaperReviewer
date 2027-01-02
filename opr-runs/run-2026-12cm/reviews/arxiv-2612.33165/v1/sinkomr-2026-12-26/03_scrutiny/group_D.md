# Group D

### D-01: Ratios τH/τS

**Check.** Recomputed: exp(2.1)–exp(5.1) = 8.2–164; exp(4.5)–exp(7.4) = 90–1640. This is arithmetic with ∆H held fixed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the listed ∆S values.

### D-02: ∆S lowers ∆Φ and τ by 1–2 orders

**Claim (verbatim).** "the activation entropy significantly reduces the activation Gibbs free energy ∆Φ and decreases the relaxation time τ by one to two orders of magnitude" (§5, p. 5; abstract; §6)

**Internal evidence.** The ratio is exp(∆S/kB) with ∆H fixed. The measured τ = η/G does not change when it is split into ∆H and ∆S. With ∆S = 0 the model gives exp(36.79)/10¹² s ≈ 9.5×10³ s, against (B/G0) t0 ≈ 60–1100 s; the "reduction" is the gap between these, set by A, f0 and t0. Recomputed, the ratio is about 1–17 for f0 = 10¹³ Hz and 0.1–1.7 for 10¹⁴ Hz.

**Literature.** [35] finds positive ∆S for a different process [C-001], so sizeable activation entropy is plausible in these materials; that does not establish these values.

**Alternatives.** ∆S ≈ 0 with a Debye-scale f0 accounts for much of the same data (−0.1 to 2.8 at 10¹³ Hz).

**Standard practice.** The claim needs ∆H measured independently and an error budget (P-5, P-6). The paper states the reliance on f0 as a limitation, then concludes the effect is major regardless.

**Strongest reading.** If f0 = 10¹² Hz, t0 = 630 s and ∆H = A T are all accepted, the entropy factor is 9–170.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Eqs. 1, 13–15, Table 1
- **Would settle it:** Independent ∆H and prefactor measurements showing exp(∆S/kB) ≫ 1.
- **Summary:** The reduction is conditional on assumed constants and vanishes for other reasonable ones.

### D-03: A method for the relaxation time

**Claim (verbatim).** "We propose a novel method for determining the relaxation time of MGs that accounts for the activation entropy ∆S based on isothermal shear viscosity and shear modulus data." (§6, p. 6; abstract)

**Internal evidence.** No relaxation time is reported or compared with a measurement. τ = η/G is the input; Eq. 15 derives ∆S from it with assumed A, f0 and t0, so ∆S cannot then predict τ independently. §1 also describes the method as one for activation enthalpy.

**Possible reply.** Eq. 8 gives τ = η/G directly from the two measurements. That is the Maxwell relation the paper takes from [20]; it involves no ∆S and is not the new method claimed.

**Literature.** The Maxwell relation τ = η/G is cited to [20], not opened.

**Alternatives.** Reproducing τ from the derived ∆S would be circular.

**Standard practice.** A method needs a test against data not used to set it (P-7).

**Strongest reading.** A procedure for turning B/G0 into ∆S under stated assumptions is proposed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-10
- **Basis:** paper: Eqs. 8–15, §6
- **Would settle it:** Predict τ for a held-out temperature or ageing time and compare.
- **Summary:** No relaxation time is determined or validated.

### D-04: ∆H and ∆S estimated from creep and modulus data

**Claim (verbatim).** "Creep and shear modulus measurements conducted on five MGs across a range of temperatures enabled the estimation of the activation enthalpy ∆H and activation entropy ∆S." (§6, p. 6)

**Internal evidence.** Table 1 lists ∆S only; no ∆H values appear. The EMAT g(t) data do not enter Eq. 15, as §4 says; only room-temperature G0 does.

**Literature.** Not applicable.

**Alternatives.** ∆H = A T is an input, not an estimate from these data.

**Possible reply.** ∆H at each test temperature follows from Eq. 13 (§2), and §4 says openly that the g(t) kinetics do not enter Eq. 15. The sentence still overstates what the measurements gave, but correcting it changes no number or headline result.

**Standard practice.** Outputs claimed should be listed.

**Strongest reading.** Creep on five glasses plus room-temperature G0 gives the tabulated ∆S numbers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4, Table 1
- **Would settle it:** Tabulate ∆H and show how modulus kinetics enter, or withdraw the statement.
- **Summary:** No ∆H is reported and the modulus kinetics are unused.

### D-05: Entropy typically neglected

**Check.** Many analyses fit a prefactor that absorbs exp(∆S/kB) rather than setting ∆S = 0, and §1 itself says Eqs. 1–2 are widely used. "Neglected" holds only for analyses that fix the prefactor at a vibrational frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §1
- **Would settle it:** Say which analyses omit it.
- **Summary:** Often absorbed into the prefactor, not simply neglected.

### D-06: ∆S is major and essential

**Claim (verbatim).** "the activation entropy constitutes a major parameter governing the relaxation behavior and is essential for a rigorous analysis of the kinetics of relaxation phenomena in MGs." (§6, p. 6; abstract)

**Internal evidence.** Rests on D-02.

**Literature.** Entropic effects are discussed in the field [C-001]; that the term belongs in Eq. 1 is standard.

**Alternatives.** The size found here may reflect the chosen constants.

**Standard practice.** Needs the independent test of A-10.

**Strongest reading.** ∆S appears in the transition-state expression and should be considered; its size in these glasses is not determined by this work.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Table 1, Eq. 15
- **Would settle it:** As for D-02.
- **Summary:** The evidence does not show how large ∆S is.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
