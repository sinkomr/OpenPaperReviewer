# Group A: Transport, Kondo analysis and carriers

### A-01: gap and flat bands from Ref. 26

**Check.** Ref. 26 (published version, read in full) states a gap of about 10–15 meV in 2 K tunnelling spectra and attributes it to hybridization [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The published Ref. 26 reports a 10–15 meV STS gap at 2 K and reads it as Kondo-insulating.

### A-02: resistivity upturn and kink at 70 K

**Claim (verbatim).** "the electrical resistivity exhibits a crossover from high-temperature metallic behavior to a low-temperature insulating-like upturn. A broad kink appears around TF ∼ 70 K" (p.2, Fig. 1(c))

**Internal evidence.** The upturn is plain. In the vector data of Fig. 1(c) the resistivity has a minimum of 0.503 mOhm cm at 78 K and stays within 0.5% of it from 75 to 94 K; no change of slope at 70 K can be seen on this scale.

**Literature.** Ref. 26 calls the feature at 72 K inconspicuous and shows it in the derivative [C-001]; this paper shows no derivative.

**Alternatives.** The broad minimum of a Kondo-type upturn plus a linear metallic term accounts for the curve; the paper's own fit is smooth.

**Standard practice.** A feature used to define a temperature scale is normally shown in the derivative (P-15).

**Strongest reading.** Metallic behaviour above about 80 K and an upturn below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); C-001
- **Would settle it:** A plot of d(rho)/dT showing a feature at 70 K.
- **Summary:** Upturn shown; Fig. 1(c) shows a broad minimum near 80 K and no resolvable kink at 70 K.

### A-03: log-T regime and saturation

**Check.** From the vector data, -d(rho)/d ln T is 0.81, 0.86 and 0.83 mOhm cm over 10–15, 12–18 and 15–20 K and drops to 0.39 over 5–8 K. The logarithmic window is narrow (about a factor of two), which the word approximately covers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Summary:** d(rho)/d ln T is nearly constant from 10 to 20 K and falls below 10 K.

### A-04: Hamann fit

**Claim (verbatim).** "the resistivity below 70 K can be well described by ρxx = ρ0 + AT + ρK, yielding the fitting parameters" (p.3, Fig. 1(c))

**Internal evidence.** Evaluating Eq. (1) with the stated parameters gives 2.00 mOhm cm at 2.6 K, 0.98 at 20 K and 0.515 at 70 K, matching the data (rms residual 0.006 mOhm cm). A least-squares refit at fixed S = 0.1 returns TK = 15 K, TW = 2.2 K (rms 0.0014).

**Literature.** The modified Hamann form is applied phenomenologically, as the paper says.

**Alternatives.** Forcing S = 0.2–0.5 lowers TK to 6–10 K with a worse but still small residual (0.010–0.016 mOhm cm), so TK is model-dependent.

**Standard practice.** No uncertainties or parameter correlations are given (P-3, P-9); optional for a descriptive fit.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 1(c)
- **Summary:** The stated parameters reproduce the plotted data; TK = 15 K depends on the fitted S, which carries no uncertainty.

### A-05: T-squared form as Nagaoka behaviour

**Check.** The inset shows the fit on the data. Because Teff = sqrt(T^2 + TW^2), any smooth rho(Teff) is quadratic in T well below TW = 2.3 K, so this agreement says little about which theory applies; the claim of capture itself holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) inset
- **Summary:** The inset shows fit and data linear in T-squared; the form is partly built in by the effective temperature, so it is not an independent test.

### A-06: Hall sign

**Check.** Fig. 1(d) shows negative, nearly linear traces with slight curvature at 2 K. The 2 K slope gives n = 1.4e20 cm^-3, matching Fig. 1(e).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** Negative, nearly linear Hall resistivity, consistent with negative Seebeck coefficient.

### A-07: carrier density falls on cooling

**Check.** Fig. 1(e) is monotonic. It is an apparent single-band density, as the paper says; the factor-of-90 change is itself a sign that more than one band may contribute (P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(e)
- **Summary:** Single-band n falls monotonically from 1.2e22 to 1.3e20 per cubic cm.

### A-08: lower carrier density than CsV6Sb6

**Check.** Fig. 1(e) gives 1.3e20 cm^-3 at 2 K, and the Hall slope in Fig. 1(d) agrees. CsV6Sb6 has about 6e21 cm^-3 [C-009] or 2.1e21 cm^-3 [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d,e); C-009; C-010
- **Summary:** The single-band density, 1.3e20 per cubic cm at 2 K, is well below the values reported for CsV6Sb6.

### A-09: effective mass from specific heat

**Claim (verbatim).** "Using the carrier density n = 1.3×1020 cm−3 measured at 2 K, we obtain γ0 ≈ 1.5 mJ mol−1 K−2 and m∗ ≈ 60m0, in good agreement with the previous report [26]." (p.5)

**Internal evidence.** kF = (3 pi^2 n)^(1/3) = 1.57e9 m^-1 and V N_A = 1.85e-4 m^3/mol give gamma0 = 1.50 mJ/mol K^2; 90/1.5 = 60.

**Literature.** Ref. 26 reports gamma = 75 mJ/mol K^2 and a carrier density of 1e19 cm^-3, 13 times lower [C-001]; Ref. 28 also reports about 1e19 cm^-3 [C-002]. Since gamma0 scales as n^(1/3), the present formula with Ref. 26's inputs gives gamma0 = 0.64 and m* about 120.

**Alternatives.** Sample-to-sample variation in carrier density.

**Standard practice.** No uncertainty on m*; the free-electron conversion assumes one parabolic band (P-3, P-12, P-18).

**Strongest reading.** m* of about 60 m0 from this paper's gamma and Hall density in a single-band picture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5; C-001
- **Would settle it:** State gamma and n of Ref. 26 beside the present values and explain the difference.
- **Summary:** The arithmetic is right, but Ref. 26 reaches 60 from gamma = 75 and about 1e19 carriers per cubic cm, so the agreement is between unlike inputs.

### A-10: mobility values

**Claim (verbatim).** "a relatively higher mobility reaching ∼ 50 cm2 V−1 s−1 at low temperature." (p.3, Fig. 1(f))

**Internal evidence.** Single-band mobility is mu = 1/(n e rho) [C-009]. At 2 K: n = 1.3e26 m^-3, rho = 1.97e-5 Ohm m, n e rho = 1.33e26 x 1.602e-19 x 1.97e-5 = 420, so mu = 24 cm^2/Vs; Fig. 1(f) shows 56. The Fig. 1(d) slope gives the same (0.0385 mOhm cm / 9 T / 1.97 mOhm cm = 22 cm^2/Vs). Plotted/computed: 2.3 (2 K), 2.9 (20 K), 3.3 (50 K), 3.6 (100 K), 4.1-4.2 (200 K); no single geometric factor removes it.

**Literature.** CsV6Sb6 has 6 cm^2/Vs at 2 K [C-009], so "higher mobility" survives with 24.

**Alternatives.** Another specimen or resistivity data set behind Fig. 1(f) would explain it, but the paper states none; which of the two is in error cannot be told. Two-band transport would change what R_H means, not this identity.

**Standard practice.** P-13, P-14, P-17: departs.

**Strongest reading.** A mobility higher than in CsV6Sb6, about 24 cm^2/Vs at 2 K if Fig. 1(c) and 1(e) are right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), 1(d), 1(e), 1(f); C-009
- **Would settle it:** Publish R_H(T) and rho_xx(T) of the specimen used and recompute mu = R_H/rho_xx.
- **Summary:** The paper's own rho and n give 24, not 56, cm2/Vs at 2 K, and 2.3–4.4 times less than Fig. 1(f) at every temperature.

## Group A summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-09, A-10
- Registry changes made in this phase: none (A-08 split into A-08 and A-10 in Phase 7)
