# Group D: combined analysis

### D-01: pairing of thermal and acoustic films

**Claim (verbatim).** "In this paper, we measure both CP and Q−1 on the same materials and obtain the effective transverse coupling constant γ" (p. 11)

**Internal evidence.** Tables SM1 and SM2: the eight calorimetry films (samples 1-8) have no Q0^-1, and the eleven loss films (9-19) have no calorimetry. They differ in thickness, and in places in growth rate (0.05 against 0.5 A/s) and temperature (200 against 225 C, 400 against 425 C). v_t, needed in Eq. 6, is missing for samples 1-4 and 6. The paper does not say which films or interpolations were used. Solving Eq. 6 at T = 2 K with the Table SM2 n0 and the loss film nearest in temperature and thickness gives gamma_t 8-25% below the tabulated values (7-17% with sample 16 for calorimetry sample 7, the pairing that matches Fig. 4c), so the table is reproduced only approximately. Separately, p. 11 calls the result the transverse gamma, but Figs. 4b and 6 plot the polarization average, 1.22 gamma_t (Table SM2).

**Literature.** Ref. [49] [C-001] states that its specific-heat and internal-friction films were grown separately and compares them against atomic density.

**Alternatives.** A difference between the paired films (density known to +-0.1e22, over which Q0^-1 and n0 change) enters gamma directly.

**Standard practice.** List the pairs or the interpolation, and propagate its uncertainty (P-6, P-14).

**Strongest reading.** Both kinds of measurement are made on evaporated a-Si of overlapping density, not on the same films. The gamma trend survives: Q0^-1 varies less than twofold among the low-density loss films (Table SM1), while gamma spans about eightfold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables SM1, SM2, p. 11
- **Would settle it:** A table of (calorimetry film, loss film, v_t, rho) used for each gamma, or both measurements on co-deposited films.
- **Summary:** Calorimetry and loss are measured on different films; the pairing used for gamma is not stated.

### D-02: range of gamma

**Check.** 26-211 meV is the polarization average of Table SM2; the transverse values that the text describes are 21-173 meV. The point at 4.9e22 (182 +- 362 meV) does not constrain gamma. The order-of-magnitude gap to about 1 eV holds; Fefferman et al. [C-004] call their value a rough estimate (P-2, P-11).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table SM2, p. 11-12; C-004
- **Would settle it:** Label the averaging and give the pairing uncertainty.
- **Summary:** Range is the polarization average, not the transverse value the text describes.

### D-03: P values in Fig. 4c

**Claim (verbatim).** "we then extract the TLS density P̄ , shown in Fig. 4(c), which decreases exponentially by three orders of magnitude with increasing atomic density." (p. 12)

**Internal evidence.** Recomputation shows Fig. 4c equals Eq. 4 evaluated with the polarization-averaged gamma and the transverse v_t: e.g. sample 2, 2 rho v_t^2 Q0^-1/(pi gamma^2) with 26 meV, 4.0 km/s, Q0^-1 = 3.3e-4 gives 3.7e47, as plotted; samples 1, 3, 4, 8 agree likewise. Eq. 6 determined gamma_t, and gamma_t = 21 meV gives 5.6e47, while Eq. 2 gives 2 n0/ln(4t/tau_min) = 6.6e47. The plotted P values are therefore low by a factor of 1.5 from the gamma mix; against Eq. 2 with the pairing assumed here the gap is about 1.7-1.9 (P-11).

**Literature.** Ref. [25] [C-005] obtains P from n0 through Eq. 2 with n0/P about 9.

**Alternatives.** Not applicable.

**Standard practice.** Use one coupling constant and velocity consistently.

**Strongest reading.** P falls by about three decades from the low- to high-density films; the absolute values need a factor of about 1.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Table SM2, Eqs. 2, 4
- **Would settle it:** Recompute Fig. 4c with gamma_t, or with Eq. 2.
- **Summary:** Trend holds; plotted P mixes averaged gamma with transverse velocity and is low by a factor of about 1.5.

### D-04: self-consistency

**Check.** Self-consistency means Eqs. 2, 4 and 6 hold together. The plotted P of Fig. 4c does not equal 2 n0/ln(4t/tau_min) from the same n0 (ratio about 0.67 from the gamma mix, about 0.56 with the pairing assumed here, for sample 2), because a different gamma was inserted into Eq. 4 than Eq. 6 solves for (P-11, P-14).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Table SM2, Eqs. 2, 4, 6
- **Would settle it:** Recompute Fig. 4c.
- **Summary:** Plotted P and n0 do not satisfy Eq. 2; different gamma used.

### D-05: proportionality at high density

**Claim (verbatim).** "n0 and Q0 −1 at higher densities are proportional to each other over a decade" (p. 10)

**Internal evidence.** The text places proportionality in the region above 4.7e22. Fig. 4a has one n0 point there (4.9e22) and three loss points (4.7-4.95). Taking all films above 4.5e22, there are three calorimetry films (samples 5, 7 and 8 at the densities plotted in Fig. 4), each paired with a different loss film; n0/Q0^-1 from the tables is about 3.3e50, 1.0e51 and 6e50 (pairings assumed as in D-01), a factor of three scatter.

**Literature.** Ref. [49] [C-001] reports n0 proportional to P over three decades using a fixed gamma.

**Alternatives.** Chance agreement in slope between two separate film series.

**Standard practice.** A proportionality needs at least several paired points over the stated range (P-13).

**Strongest reading.** Both n0 and Q0^-1 fall steeply at high density.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Table SM1
- **Would settle it:** Calorimetry and loss on the same films above 4.5e22.
- **Summary:** Only one n0 point lies above 4.7e22, so proportionality there cannot be tested.

### D-06: anti-correlation not an artifact

**Check.** Algebraically gamma^2 = rho v^2 Q0^-1 ln(4t/tau_min)/(pi n0) and P is about 2 n0/ln, so gamma and P share n0 and are anti-correlated whenever Q0^-1 changes less than n0. The measured content is that Q0^-1/n0 rises with density. With that reading the statement holds inside a single-gamma STM, but it depends on the film pairing (D-01), and plotting gamma against P overstates the independence of the two (P-7, P-14).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 2, 4, 6
- **Would settle it:** Plot Q0^-1 against n0 for matched films.
- **Summary:** Follows from Q0/n0 changing; the gamma-P axes are not independent.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
