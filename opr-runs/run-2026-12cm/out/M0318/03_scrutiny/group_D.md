# Phase 3: Group D: Exciton-exciton interaction strengths

### D-01: Pumping acts through the 1s state

**Check.** The 1s-2s separation is over 140 meV in these materials, so the 1s coupling dominates; at the largest 1s detunings the 2s detuning is only about twice as large, a correction the two-term model does not include.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 2s detuning exceeds 140 meV against 10-130 meV for 1s.

### D-02: Two-term detuning fit

**Claim (verbatim).** "From the fit of Eq. (1) to the data, we obtain the fit parameters a1s1s , b1s1s and a2s1s , b2s1s for the 1s and 2s detuning dependencies, respectively." (p. 4)

**Internal evidence and literature.** Eq. (1) follows the data in Figs. 2(c),(d) and 4(d),(e). The fitted a and b values are not listed; rough values read from the fit lines reproduce the quoted U (D-03, D-08). In Fig. 3 the MoS2 D1 points at low density (n/I of 13-40) lie above the line, a structured residual.

**Standard practice.** Checklist items P-12, P-15; answers are in 05_methods.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two-term form follows the WS2 and MoS2 data over about a decade in detuning.

### D-03: WS2 interaction strength

**Claim (verbatim).** "In WS2 we measure a 1s-1s interaction strength of (0.39±0.08) µeV µm2" (p. 4)

**Internal evidence and literature.** From Fig. 2(c): a of about 645 meV^2/(GW/cm2) and b of about 3.2e4 meV^3/(GW/cm2), so b/a is about 50 meV. U = (8 pi r_B^2/7)(b/a) with r_B = 1.47 nm gives 0.39 ueV um^2. The 20 % error matches twice the 10 % assumed on r_B, a margin chosen in [36] [C-001]; fit and model errors are not visibly added. U scales as r_B^2.

**Alternatives.** A delta^-2 contribution from another source would be counted as XX; the linear fit in Fig. 3 and weak incoherent signals in WS2 limit this.

**Standard practice.** Checklist items P-2, P-3, P-11, P-15; answers are in 05_methods.md.

**Strongest reading.** 0.39 ueV um^2 within the two-term model and the stated Bohr radius.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed as 0.39 from the fit lines and the Bohr radius used.

### D-04: Agreement with other WS2 and WSe2 values

**Claim (verbatim).** "consistent with the value measured in Ref. [52] and close to the value in WSe2 [36]." (p. 4)

**Internal evidence and literature.** [52] reports 0.5 ± 0.2 ueV um^2 from a room-temperature polariton blueshift [C-010], a coarse test; [36] gives 0.43 ± 0.09 for WSe2 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 0.39 ± 0.08 overlaps 0.5 ± 0.2 and 0.43 ± 0.09.

### D-05: WS2 and WSe2 expected to be similar

**Check.** Table S2 lists rms radii of 1.8 and 1.7 nm from [25] [C-014], and the estimate of [10] scales with E_B r^2 [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Radii are 1.8 and 1.7 nm (rms) in the cited work.

### D-06: MoS2 upper bound

**Claim (verbatim).** "Accordingly, we report a conservative upper bound of 0.1 µeV µm2 as given in Table I." (p. 4)

**Internal evidence and literature.** D1 gives 0.071 ± 0.015 and D2 0.043 ± 0.009. The bound is two quoted sigma above D1. The XX term is fixed at small detunings where incoherent signals also scale roughly as delta^-2, and the effect of another background model is not tested, so the bound is as good as that decomposition.

**Alternatives.** Leakage between coherent and incoherent terms could move b in either direction.

**Standard practice.** Checklist items P-3, P-7; answers are in 05_methods.md.

**Strongest reading.** U1s1s of MoS2 is below 0.1 ueV um^2 within the analysis model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both devices give values below 0.1 under the fit model used.

### D-07: Two device values

**Claim (verbatim).** "We extract 1s-1s interaction strengths of (0.071 ± 0.015) µeV µm2 and (0.043 ± 0.009) µeV µm2 for the two MoS2 devices, respectively." (p. 4)

**Internal evidence and literature.** Reading a and b from Figs. 4(d) and S9(a) and using r_B = 0.98 nm gives 0.071 (D1) and 0.045 (D2). The authors state that the difference shows the uncertainty of the determination.

**Standard practice.** Checklist items P-11; answers are in 05_methods.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fit lines reproduce about 0.071 and 0.045.

### D-08: Averaged MoS2 value

**Claim (verbatim).** "U1s1s (µeV µm2 ) 0.071 ± 0.015 0.043 ± 0.009 0.051 ± 0.008" (SM Table S3)

**Internal evidence and literature.** The inverse-variance mean of the two entries is 0.050 ± 0.008, so the table averaged them as independent. Each error is about 21 % of its value, the size expected from the 10 % Bohr-radius margin, which is common to both devices and does not average down. A shared 20 % alone gives at least ± 0.010, and the two values differ by 0.028. The main text rightly quotes no nominal value.

**Alternatives.** Not applicable.

**Standard practice.** Checklist items P-3; answers are in 05_methods.md.

**Strongest reading.** The two devices give 0.04-0.07; a mean of 0.05 has an uncertainty of at least 0.01-0.015.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3; Table S2
- **Would settle it:** Average only the device-dependent error parts and add the common Bohr-radius error afterwards.
- **Summary:** The averaged error treats a shared Bohr-radius error as independent.

### D-09: Ratio about 1.2 in all four

**Claim (verbatim).** "We find a value of around 1.2 for all four materials (Table I)" (p. 5)

**Internal evidence and literature.** Table I gives 1.19(9), 1.19(8), 1.08(12) and 1.39(12). Their weighted mean is 1.20 with chi-square about 3.5 for 3 degrees of freedom. The MoS2 entry is a two-device mean and depends on the background model (E-02).

**Standard practice.** Checklist items P-11; answers are in 05_methods.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The four values are statistically compatible with a common 1.2.

### D-10: Ratio agrees with calculations

**Claim (verbatim).** "in agreement with our calculations [36]." (p. 5)

**Internal evidence and literature.** [36] computes 1.33 ± 0.11 for WSe2 and 1.40 ± 0.18 for MoSe2, against measured 1.19 ± 0.09 and 1.08 ± 0.12; it reports no calculation for WS2 or MoS2 [C-001]. Agreement is about 1 and 1.5 sigma, and both calculated values lie above 1.2.

**Alternatives.** Not applicable.

**Standard practice.** Checklist items P-10; answers are in 05_methods.md.

**Strongest reading.** For WSe2 and MoSe2 the measured ratios are within about 1.5 sigma of calculated 1.3-1.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Calculate the ratio for WS2 and MoS2 and list the values beside Table I.
- **Summary:** The cited work calculates 1.33 and 1.40 for two materials only.

### D-11: Ratio independent of Bohr radius

**Check.** Experimentally the ratio is b2s1s/b1s1s, free of r_B and intensity. The theoretical half assumes both radii scale together, which screening only approximately obeys [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio is b2s/b1s, so r_B and intensity cancel experimentally.

### D-12: Theory estimate

**Check.** [10] gives V = 2.07 E_1s lambda_1s^2/A with the prefactor fitted to its ground-state numerics [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source gives 2.07 E λ²/A for the ground state.

### D-13: Theory overestimates all four

**Claim (verbatim).** "we find that theory overestimates them in all four materials, by a factor of 1.5–2 in the W-based and of 3 or more in the Mo-based monolayers." (p. 5)

**Internal evidence and literature.** 2 E_B r_B^2 gives 0.65 (WSe2), 0.78 (WS2), 0.37 (MoSe2) and 0.43 (MoS2) ueV um^2, so the factors are 1.5, 2.0, 2.95 and above 4.2. They do not depend on r_B, since theory and data both scale as r_B^2. They do depend on the theory chosen: the calculation in [36] gives 1.19 and 0.66 for WSe2 and MoSe2, factors of 2.8 and 5.2 [C-001].

**Standard practice.** Checklist items P-11; answers are in 05_methods.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed factors are 1.5, 2.0, 2.95 and over 4.

### D-14: W/Mo contrast larger than expected

**Claim (verbatim).** "The measured difference between W- and Mo-based monolayers is therefore considerably larger than expected." (p. 5)

**Internal evidence and literature.** The estimate predicts WS2/MoS2 of about 1.8 and WSe2/MoSe2 of about 1.7; the data give at least 3.9 and 3.4. The calculation of [36] gives 1.8 for the selenides [C-001].

**Standard practice.** Checklist items P-11; answers are in 05_methods.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured contrast is about twice the estimated one.

### D-15: W-based interact more strongly

**Claim (verbatim).** "Tungsten-based monolayers exhibit significantly stronger 1s-1s interactions than their molybdenum-based counterparts, in line with their larger Bohr radii" (p. 5, Conclusion)

**Internal evidence and literature.** Table I gives 0.43 and 0.39 against 0.127 and below 0.1. Part of the contrast enters through the input r_B^2 (ratio about 2.3-2.4), but the measured b/a, which does not use r_B, also differs by about 2.4 between WS2 and MoS2 D1.

**Alternatives.** Defect-related reduction in MoS2, which the paper raises.

**Standard practice.** Checklist items P-3, P-8; answers are in 05_methods.md.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 0.39-0.43 against 0.13 and below 0.1.

## Group D summary

- Verdicts: 13 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
