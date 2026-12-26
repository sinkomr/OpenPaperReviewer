# Phase 3: Group B: Averaged-potential model

### B-01: averaging gives J0 renormalisation

**Check.** Jacobi-Anger expansion (App. B) is correct and standard under the stated non-resonance conditions; prior work uses the same result [C-001, C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), App. B; C-001; C-006
- **Summary:** Standard averaging result.

### B-02: spectrum captured by averaged model plus cos 2φ

**Claim (verbatim).** "Remarkably, this spectrum is almost entirely captured by the averaged model, if not for small deviations around the collapse point arising from a higher-order cos 2φ̂ correction" (Implementation, p. 3)

**Internal evidence.** Fig. 13 compares Floquet and static spectra. The reviewer computed the Floquet spectrum at θac = 2.405, Ng = 0: the charge-state pair splits by 8.1 MHz, equal to Eq. (C12) evaluated with the paper's values.

**Literature.** Consistent with static effective-Hamiltonian theory [C-007].

**Alternatives.** None of consequence for a computed statement.

**Standard practice.** P-31 met.

**Strongest reading.** The averaged model plus the cos 2φ term reproduces the dressed spectrum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13, Eq. (C12); C-007
- **Summary:** Independent Floquet calculation agrees.

### B-03: E_J2/h = 17 MHz at collapse

**Claim (verbatim).** "In our system, we estimate at the collapse EJ2 /h = 17 MHz which is much less than the charging energy" (App. C 4, Eq. C12)

**Internal evidence.** Eq. (C12): E_J2 = E_C E_J^2 / (h f_d)^2 × Σ (J_2n/n)^2. With E_C/h = 103 MHz, E_J/h = 5.22 GHz, f_d = 8.054 GHz: prefactor 103 × 0.420 = 43.3 MHz. At θac = 2.405, J2 = 0.432 and J4 = 0.065, so the sum is 0.1875 and E_J2/h = 8.1 MHz, not 17 MHz. A direct Floquet calculation by the reviewer gives 8.13 MHz splitting (repeated in Phase 7: 8.11 MHz).

**Literature.** Chowdhury et al. give the same expression (their Eq. 21, written with the energy per junction) and quote 0.5 GHz for their parameters, which the formula as used here reproduces (0.499 GHz) with no extra factor of 2 [C-001].

**Alternatives.** A different E_J or a different convention for E_J2 (a factor of 2) would be needed; neither is stated.

**Standard practice.** Quoted numbers should follow from the quoted equation (P-18).

**Strongest reading.** E_J2 is much smaller than E_C, about 8 MHz. The conclusion drawn from it holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (C12), Fig. 13 parameters; C-001
- **Would settle it:** Correction of the number, or the parameters and convention that give 17 MHz.
- **Summary:** The paper's equation and parameters give about 8 MHz.

### B-04: collapse is a general feature

**Claim (verbatim).** "the collapse and inversion of the Josephson potential is a far more general feature of Josephson circuits under strong drives" (Implementation, p. 3)

**Internal evidence.** App. B derives it for symmetric and asymmetric SQUIDs and charge-driven transmons, with validity conditions.

**Literature.** Drive renormalisation of a Josephson energy is established for other drive types [C-006].

**Alternatives.** In other circuits, activated resonances may hide it, as the paper says.

**Standard practice.** A derivation suffices for a claim about the model (P-13).

**Strongest reading.** Averaged theory predicts it wherever the non-resonance conditions hold.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. B; C-006
- **Summary:** Follows from the averaging under stated conditions.

### B-05: distinct from the Kapitza regime

**Check.** The first-order J0 renormalisation differs from the second-order cos 2φ Kapitza term, as Eq. (1) and Eq. (C12) show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Distinction follows from the two expansions.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
