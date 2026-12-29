# Group A

### A-01: Sign of the entropy term

**Check.** Follows from Eq. 1 for ∆S > 0, the case the paper treats. For ∆S < 0 the sign reverses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Textbook transition-state relation for positive activation entropy.

### A-02: Isothermal tests

**Check.** At one temperature an Arrhenius form cannot separate ∆H from the prefactor, which supports the claim in that sense. Isothermal tests run at several temperatures do yield activation parameters from an Arrhenius plot, so "cannot be used for isothermal tests" is too broad.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §1, Eq. 1
- **Would settle it:** Restate as applying to a single-temperature measurement.
- **Summary:** True for a single isothermal run, not for isothermal tests in general.

### A-03: f0* is not given by the AES model

**Check.** In Eq. 3 f0* enters as an input, so the model does not fix it, and 10¹³ s⁻¹ is a common choice. Ref. [16] was not opened [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** f0* is an input of the isothermal AES expression.

### A-04: Linear growth of viscosity

**Check.** Cited to [15, 18, 19], not opened here [C-007]; Fig. 1 shows close to linear growth at long times (see B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the paper's own creep data at long times.

### A-05: Logarithmic growth of G

**Check.** Fig. 2 shows g close to linear in ln t above about 1000 s for one glass at two temperatures. Below that the 0.80 Tg data lie under the fitted curve. Ref. [21] was not opened [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for long times in the one glass plotted.

### A-06: Enthalpy expression (Eq. 10)

**Check.** Rederived: with τ = η/G ≈ (Bt + η0)/G0, t ≫ η0/B, τ0 = 1/f0 and τ = f0⁻¹ exp(∆H/kBT − ∆S/kB), one gets ∆H = kBT ln[B f0 t exp(∆S/kB)/G0]; the argument is dimensionless. Fig. 2 gives g ≤ 0.02, so neglecting C ln(t/θ) is safe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra is correct given the Maxwell identification τ = η/G.

### A-07: New independent estimate of ∆H

**Claim (verbatim).** "Eqs. (10) and (11) provide a new independent explicit estimate of the activation enthalpy ∆H and apparent attempt frequency f0app." (§2, p. 2)

**Internal evidence.** Eq. 10 contains ∆S, which the data do not supply. ∆S is then obtained in Eq. 15 by setting ∆H = A T (Eq. 13), so at t = t0 the enthalpy equals A T by construction. No ∆H value is reported.

**Literature.** Eq. 10 has the form of the paper's Eq. 3, as the paper says.

**Alternatives.** The "estimate" is the input AES relation under another name; nothing in the paper excludes this.

**Standard practice.** An independent estimate would need ∆H from a source that does not use A, for example isothermal data at several temperatures (P-7).

**Strongest reading.** Eq. 11 gives f0app from B, G0, f0 and ∆S; it does not give ∆H without an assumed ∆S.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 10–15
- **Would settle it:** Report ∆H obtained without Eq. 13.
- **Summary:** Neither ∆H nor ∆S is fixed by Eqs. 10–11 alone, and ∆H is later set equal to A T.

### A-08: The linear-heating constant A

**Claim (verbatim).** "∆H0 = A × T, where A ≈ 3.17 × 10−3 eV/K with a weak dependence on the heating rate and the choice of the attempt frequency." (§2, p. 3, Eq. 13)

**Internal evidence.** Only cited. The paper gives neither the heating rate nor the attempt frequency behind 3.17×10⁻³ eV/K.

**Literature.** [24] was not opened beyond its record [C-004]; no open copy was found. The value cannot be checked.

**Alternatives.** Derivation by this review: A/kB = 36.8. In an AES picture A/kB ≈ ln(f τ) for the frequency f and effective time τ used, so a factor of ten in f moves A/kB by 2.3, about 6% of A but as large as most tabulated ∆S/kB.

**Standard practice.** A constant that sets the zero of ∆S needs its inputs and uncertainty stated (P-11, P-14). "Weak" dependence is relative to A, not to ∆S.

**Strongest reading.** A is of order 3×10⁻³ eV/K, as a logarithm of frequency times time.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 13, Eq. 15; C-004
- **Would settle it:** The derivation of A with its f and heating rate, and the spread of A over their plausible ranges.
- **Summary:** Source not accessible; a small relative error in A shifts ∆S/kB by order one or more.

### A-09: Matching the two enthalpies at t0

**Claim (verbatim).** "At the very beginning of the measurement, the characteristic enthalpy given by Eq. (13) should coincide with the activation enthalpy (12) with t = t0" (§2, p. 3, Eq. 14)

**Internal evidence.** Asserted. Eq. 13 is stated for linear heating; the sample considered is heated instantaneously and held, the case for which the paper's own Eq. 3 gives ∆H0 = kBT ln(f0* t). Under linear heating the effective time behind A T depends on the heating rate; nothing sets it equal to t0. The text also says Eq. 5 is meant for t ≫ t0, but uses it at t = t0.

**Literature.** [24] not opened [C-004]; no source for the equality is offered.

**Possible reply.** §5 mentions a 30–40 s transition from linear heating to the isothermal stage, so A T could describe the state at the end of the ramp. That enthalpy would then belong to an effective time set by the heating rate, which is not given, not to the 630 s used as t0; and Eq. 14 is introduced for instantaneous heating.

**Alternatives.** The two expressions describe different thermal histories and need not agree. Equating them makes ln(f t0) terms chosen by the authors differ from A/kB by whatever is then called ∆S/kB (P-6).

**Standard practice.** A check would compare isothermal and linear-heating results on the same glass, or extract ∆S from isothermal data at several temperatures.

**Strongest reading.** Eq. 14 is an assumption that defines a quantity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 3, 13, 14
- **Would settle it:** A derivation showing that an isothermal hold of t0 after instantaneous heating has characteristic enthalpy A T.
- **Summary:** A linear-heating relation is equated to an isothermal state without justification.

### A-10: Eq. 15 gives the activation entropy

**Claim (verbatim).** "Provided that the true attempt frequency f0 and effective preannealing time t0 are known, this relationship can be used to calculate ∆S" (§2, p. 3, Eq. 15)

**Internal evidence.** Eq. 15 reads ∆S/kB = A/kB − ln f0 − ln t0 − ln(B/G0). With the paper's inputs (36.79, 27.63, 6.45) the first three terms give 2.71; the only measured term, −ln(B/G0), runs from −0.54 to 2.43. ∆S here is the remainder left after A, f0 and t0 are chosen. Because Eq. 14 is unjustified (A-09), the remainder is not shown to be an entropy.

**Literature.** [35] extracts ∆S from internal-friction data at several frequencies, after correcting ∆H for the temperature dependence of the shear modulus, which shifts ∆S/kB by about 2.2–3.3 [C-001]. The present paper applies no such correction to ∆H.

**Alternatives.** The remainder can equally come from an A that corresponds to another frequency or effective time, from T-dependence of ∆H, or from η/G not being the relaxation time of the process assigned f0. None is excluded.

**Standard practice.** An entropy is normally obtained from the temperature dependence of a rate, with ∆H determined independently of the prefactor. There is no control system of known ∆S, no uncertainty, and no sensitivity to A (P-5, P-11, P-14, P-15).

**Strongest reading.** Given A, f0 and t0, Eq. 15 converts a viscosity growth rate into a number; differences of that number between states equal −∆ln(B/G0).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-09
- **Basis:** paper: Eqs. 13–15, Table 1; C-001
- **Would settle it:** ∆H and prefactor determined separately on the same glasses, for example from isothermal rates at several temperatures with the modulus correction, compared with Eq. 15.
- **Summary:** The zero of the extracted ∆S is set by assumed constants and an unjustified matching condition.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-09, A-10
- Registry changes made in this phase: A-09 severity set as non-headline
