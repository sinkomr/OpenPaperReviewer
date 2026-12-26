# Group D: Dephasing and spin-orbit analysis

Figs. 3d and 4b re-read at 300 dpi. Reference files: `ref_64.md`, `ref_62.md`, `ref_10.md`, `ref_extra_lin2003.md`.

Recomputed for this group:
- Exponent from end points: ln(123/43)/ln(10/2.5) = 1.05/1.386 = 0.76 (200 C, using the plotted 43 nm at 10 K); ln(134/48)/ln 4 = 0.74 (100 C, 10 K value about 48 nm). The fitted p of 0.70-0.72 is consistent with the plot; the two-point values are higher because the curves are not pure power laws.
- Strong-SOC ratios: L_phi/L_so at 2.5 K = 120/14 = 8.6 and at 10 K = 40/11 = 3.6 (Fig. 4b). B_SO = hbar/(4 e L_so^2) = 0.84 T (14 nm) and 1.36 T (11 nm); L_so/L_e = 14/8.5 = 1.6 (2.5 K) and 11/8.5 = 1.3 (10 K), 16.54/8.5 = 1.9 for the single quoted value.
- beta_c: the classical conductance correction is DeltaG = -G mu^2 B^2, so beta_c = -G mu^2. For the 200 C film G = 102 e2/h, mu = 1.65e-3 m2/Vs = 1.65e-3 T^-1: beta_c = -102 x 2.7e-6 = -2.8e-4 e2/h per T^2, against beta_q of +0.014 e2/h per T^2 from Eq. (2) (L_so = 14 nm); the classical term is about 2 % of beta_q.

### D-01: L_phi proportional to T^-p with p = 0.70-0.72

**Check.** Fig. 3d gives exponents of 0.697 +- 0.027, 0.711 +- 0.023 and 0.723 +- 0.033 over 2.5-10 K (11 points), consistent with the plotted values (recomputed above). The uncertainties are the formal errors of a fit of 11 L_phi values that were themselves fitted with correlated alpha, beta (C-02), and they do not include the effect of the fit choices (L_phi of the 200 C film at 2.5 K is 126 nm with beta free and 163 nm with beta forced to zero in the Phase 7 re-fit, which would change p only if the change depends on T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The exponents follow from the plotted L_phi(T), with formal uncertainties of 0.02-0.03.

### D-02: p is consistent with Nyquist dephasing in a diffusive 2D system

**Claim (verbatim).** See the registry (p. 10).

**Check.** The 2D Nyquist (electron-electron) exponent of L_phi is 0.5 (rate exponent 1; C-018). A fit of 0.7 differs from it by 0.2, seven times the quoted uncertainty, so "consistent with" holds only as a statement about the form T^-p. The film is 50 nm thick (nominal) and L_phi falls from 123-134 nm at 2.5 K to 40-48 nm at 10 K, i.e. through the film thickness: at the high end of the fit range the film is not two-dimensional for phase coherence, and the paper does not discuss the crossover. The abstract of [62] (C-017) says small-energy-transfer collisions set the temperature dependence in 1D and 2D and are weaker in 3D, which supports this caveat; [62] and [63] were not read in full.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 3; C-017; C-018
- **Summary:** p = 0.7 is not the 2D Nyquist value of 0.5, and L_phi drops below the 50 nm film thickness at 10 K.

### D-03: p = 0.7 means both e-e and e-ph dephasing, with e-e dominant (headline)

**Claim (verbatim).** "Our intermediate value of p = 0.7 suggests that both mechanisms contribute to the dephasing, with electron-electron scattering playing the major role." (p. 10)

**Internal evidence.** p = 0.7 lies between 0.5 and 1; no measurement separates the two mechanisms. The paper states the reference exponents as 0.5 (e-e) and 1 (e-ph), from [22,64].

**Literature.** [64] (C-015) was read only at abstract level (no exponents in the abstract). The exponents come from [C-018] (Lin, Li, Zhong): rate exponent 1 for 2D Nyquist e-e and 2-4 for 3D e-ph, i.e. L_phi exponents 0.5 for 2D e-e and 1-2 for e-ph; the paper's "p = 1 corresponds to electron-phonon" is the lower end of that range. Nothing in the opened sources states that an intermediate p means a mixture. [22] (abstract only, C-010) reports a crossover from T^-1 to T^-0.5 on cooling, read as e-ph giving way to e-e, i.e. a temperature-dependent exponent in a wider range, not a fixed p of 0.7. [18] (C-008) uses the same two reference values (0.5 for e-e, 1 for e-ph), finds p of 0.51 in one film and 1.4 in another, and says that the latter does not match the value deduced from theory.

**Alternatives.** (i) A crossover from 2D to 3D dephasing as L_phi falls through the 50 nm thickness (D-02); I recall a 3D electron-electron exponent of 3/4 for L_phi, a value close to 0.7, but this is not from an opened source and is marked as unverified; it is not used as a basis. (ii) Residual correlation between alpha, beta and L_phi in the fits (C-02). (iii) Electron-phonon dephasing is not expected to matter at 2.5-10 K in a disordered film, and no data above 10 K constrain it.

**Standard practice.** A mixture of mechanisms is shown by fitting tau_phi^-1 = A_ee T^p1 + A_ep T^p2 over a wide temperature range (including above 10 K), with the saturation term and the dimensionality addressed (P-28).

**Strongest reading.** L_phi falls as T^-0.7 between 2.5 and 10 K, between the 2D e-e value of 0.5 and the e-ph range of 1-2; the mechanism is not identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 10; C-018
- **Would settle it:** L_phi(T) up to 20-30 K with an explicit e-e plus e-ph fit, and a thickness series.
- **Summary:** p = 0.7 is intermediate, but the mixture assignment is not tested, and L_phi crosses the film thickness in the fit range.

### D-04: L_so = 16.54 nm

**Check.** The text gives a single "Lso = 16.54 nm", but Fig. 4b shows L_so of about 14 nm at 2.5 K falling to about 11 nm at 10 K (reading +-1 nm); 16.54 nm is outside the plotted range. L_so is obtained from beta - beta_c with beta free (D-06), which correlates with alpha and L_phi (C-02). The Phase 7 refit of the 2.5 K curve (calculation 1 of group C) gave beta = 0.027 e2/h/T^2; inverting Eq. (2) with L_e = 8.5 nm and L_phi = 126 nm (beta_c is 1 % of it) gives L_so = 16.4 nm, which reproduces the text's 16.54 nm (beta_q = 0.0285 e2/h/T^2 for 16.54 nm). At 10 K the fitted beta of 0.009 gives L_so = 12.6 nm, against about 11-12 nm in Fig. 4b. So the text value agrees with the plotted curve at 2.5 K, and it is Fig. 4b (about 14-14.5 nm at 2.5 K) that differs from both; the inversion takes the paper's L_e and Eq. (2) as printed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4b
- **Summary:** L_so is of order 11-14 nm in Fig. 4b; the quoted 16.54 nm is not in the plot, but it agrees with the 2.5 K value implied by the plotted curve.

### D-05: L_phi >> L_so, consistent with the strong spin-orbit regime

**Check.** L_phi/L_so = 8.6 at 2.5 K and 3.6 at 10 K (recomputed above); the printed statement "L_phi >> L_so" holds at low T and is marginal at 10 K. HLN theory also needs the diffusive condition l_e << L_so, and here L_so/L_e = 1.3-1.9: the HLN form with the strong-SOC prefactor is applied at the edge of its range, which the paper does not state (the theory source [10] was read only at abstract level, C-014; the validity condition is as I recall it, marked unverified).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4b
- **Summary:** L_phi >> L_so holds at 2.5 K (8.6) and weakly at 10 K (3.6), with L_so about 1.3-1.9 L_e.

### D-06: beta_c = mu^2 B^2 and beta_q = beta - beta_c

**Check.** As printed, beta_c = mu^2 B^2 is dimensionless; the correction to a conductance is DeltaG = -G mu^2 B^2, so beta_c = -G mu^2 (negative sign, units of conductance per T^2). Recomputed for the 200 C film: beta_c = -2.8e-4 e2/h/T^2, about 2 % of beta_q = 0.014 e2/h/T^2, so the subtraction hardly matters and beta is dominated by the quantum term or by whatever else the fit absorbs. A notation error with no effect on L_so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 9-10, Eqs. 1-2
- **Summary:** beta_c as printed lacks the conductance factor and sign; recomputed it is about 2 % of beta_q.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (F-02 weakly)
- Registry changes made in this phase: none
