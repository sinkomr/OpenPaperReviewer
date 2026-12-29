# Group B

### B-01: power spectra

**Check.** Re-derived from Eqs. (1), (3), (6), (7): Eqs. (13)-(16) follow, including the in-loop term |1 + K_fb χ|^2 S_δA. No convention (one- or two-sided) is stated for the measured spectra (P-14); it rescales a_A and a_B but cancels in Θn if S_δA and c_A share it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spectra follow from the stated linear model.

### B-02: scaling of T_eff/T

**Check.** Re-derived Eq. (C4): with S_th = 2Γ0 k_B T/I the noise-to-thermal ratio is g^2 Θn ω0^2/(ω_c^2+ω^2). The sign printed before g z_c γ0 f_c in the denominator appears to be + where Eq. (13) gives -; numerically the integral changes by under 1% over the gains used. A numerical integration reproduces Fig. 9 (about 7e-4 at G = 100).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Re-derived and reproduced numerically.

### B-03: equipartition nearly holds

**Check.** Numerical integration gives E_kin within 11% of E_pot at G = 200 (g = 5080) and within 3% at G = 100.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced numerically.

### B-04: Fig. 11 normalisation

**Claim (verbatim).** "In Fig. 11, we show the average potential and kinetic energies as a function of the feedback gain g, using the value of Θn obtained from the experimental data" (App. C 3; ordinate E/(kB T/2))

**Internal evidence.** Calculation: for this model E_pot/(k_B T/2) ≈ 1/(1 + g/(1+z_c^2)) + g Θn with z_c = 0.23. At g = 250 this is 4.2e-3; Fig. 11 shows about 2e-3. At g = 3000 it is 6.7e-4; Fig. 11 shows about 3.5e-4. The plotted values are E/(k_B T), half of what the axis states. Fig. 9, the source of the headline, has the correct normalisation.

**Literature.** None needed.

**Alternatives.** A different Θn would move the minimum, not halve the low-gain branch, where Θn is irrelevant.

**Standard practice.** At g = 0 each term over k_B T/2 must be 1 (P-8).

**Strongest reading.** The shape and the near-equality of the two energies are right; the ordinate is off by a factor of 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11 against Eqs. (13), (14), (22)-(25)
- **Would settle it:** replot Fig. 11 with the stated normalisation.
- **Summary:** Plotted E/(k_B T/2) is half the model value, for example 2e-3 instead of 4e-3 at g = 250.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
