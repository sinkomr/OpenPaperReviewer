# Phase 3: Group D: Field-dependence fit and parameters

### D-01: Single-band form reproduces κxy(B)

**Check.** Two parameters per temperature reproduce the curves; S2 at 12 K scatters by about 15% around the fit. No parameter errors or residuals are given (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Dashed curves follow the points, with some scatter at the lowest temperature of S2.

### D-02: Wiedemann-Franz does not connect κxy and σxy here

**Check.** Fig. 2c,d: σxyL0T is at most about a quarter of κxy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** σxyL0T is far below κxy.

### D-03: Fitted densities and mobilities

**Check.** Recomputed for S1 at 10 K: n = 2κ/(L0T e μ) at the peak, with κxy/L0T = 9.6×10⁴ S/m and μ = 0.96 m²/Vs, gives 1.25×10²⁴ m⁻³, as plotted. No uncertainties are given. Whether these are "within typical puddles" rests on G-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fit gives 1900–9600 cm²/Vs; reading them as puddle mobilities depends on the model.

### D-04: Fitted density as net hole density

**Claim (verbatim).** "The fit parameter n in Fig. 4(c) can thus be interpreted as the effective density of holes in the total system" (Sec. IV)

**Internal evidence.** The identification follows from Eq. (10) with Reff ≫ 1. App. B net densities (n_h − |n_e| ≈ 0.3×10¹⁸ cm⁻³ at 150 K, S1) are several times below the fit (≈ 0.8×10¹⁸), but the paper argues that charge transport is not a volume average.

**Literature.** Not needed.

**Alternatives.** The same number could be the amplitude of any mechanism with this field shape.

**Standard practice.** Check fit parameters independently (P-13).

**Strongest reading.** If the model holds, n is the volume-averaged net hole density.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; paper: Fig. 10c
- **Would settle it:** Compare with an independent puddle carrier density, for example from optical conductivity of the same crystals.
- **Summary:** Valid only inside the model with large puddles; no independent measurement of it is given.

### D-05: Parameters match those expected for puddles

**Claim (verbatim).** "these parameters are roughly in the range of values expected for charge puddles" (Sec. IV, Refs. [45], [47])

**Internal evidence.** Fit (Fig. 4c,d): n = 0.4–3.1×10¹⁸ cm⁻³ and μ = 0.19–0.96×10⁴ cm²/Vs from 8 to 200 K. The paper says "roughly", "order of magnitude", and calls the Ref. [45] sample "somewhat cleaner".

**Literature.** Ref. [45]: N_p = 4×10¹⁷ cm⁻³ at 5 K in BiSbTeSe2 [C-003], 3–8 times below the low-temperature fit (1.25 and 3.1×10¹⁸). Ref. [40]: in that compound the puddle carriers drop rapidly with temperature and almost vanish around 40 K [C-001], while the fit keeps about 10¹⁸ cm⁻³ up to 100 K. Ref. [47]: μ ≈ 11,500 cm²/Vs, fitted with a resistor-network model to an n-type x = 0.15 crystal with electron puddles, called an order-of-magnitude estimate [C-002].

**Alternatives.** Agreement within an order of magnitude would also occur for carriers that are not in isolated puddles.

**Standard practice.** Compare with measurements on the same crystals (P-13).

**Strongest reading.** At low temperature, density and mobility agree within an order of magnitude with values for related crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; paper: Fig. 4c; C-003; C-002; C-001
- **Would settle it:** Measure puddle density and scattering rate by optical conductivity on S1 or S2 over the fitted temperatures.
- **Summary:** Order-of-magnitude agreement holds at low temperature; the reference values are for other crystals and do not cover the higher temperatures fitted.

### D-06: Percolation implies large puddles

**Claim (verbatim).** "The proximity to the percolation transition is a further strong argument in favor of large puddles, Reff ≫ 1" (Sec. IV)

**Internal evidence.** Eq. (7): Reff = R (α/κxx^ch)^1/2. Near percolation, connected regions can become large, which favours a large R; Reff ≫ 1 also needs α, which is not estimated. The text says Reff depends strongly on temperature.

**Literature.** Ref. [47] proposes a barely percolating path in a different, n-type crystal [C-002]; it gives no electron-phonon coupling or thermal length.

**Alternatives.** The good fit of Eq. (1) does not show Reff ≫ 1. This review solved Eq. (A6) numerically for spheres (small-B slope checked against Eq. (A13)) and fitted the Eq. (1) form to χ⊥ over μB = 0.25–8: for Reff = 1, 2, 3, 5 the rms misfit is 1–1.5% of the peak, while the fitted mobility is 0.21, 0.45, 0.61, 0.77 of the true one.

**Standard practice.** Check the model limit used in the fit (P-14).

**Strongest reading.** Percolation favours large connected conducting regions; that they are large compared with the thermalization length is an assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (7); paper: Eq. (A6); C-002
- **Would settle it:** Estimate α and R, hence Reff, against temperature, or constrain Reff independently of the field shape.
- **Summary:** Percolation favours large connected regions but does not give Reff ≫ 1, and the field shape cannot test it.

### D-07: Contrast with other topological insulators

**Claim (verbatim).** "implying a very small κxy and a linear B dependence up to B ≈ 100 T, consistent with the experimental observation of Ref. [48]" (Sec. IV)

**Internal evidence.** μ = eτ/m* with 1/τ = 1.4×10¹⁴ s⁻¹ and m* = 0.2 m_e gives 63 cm²/Vs, as stated.

**Literature.** Ref. [40] gives τ and about 70 cm²/Vs [C-001]. Ref. [48] measured κxy up to about −6 mW/Km at 14 T, ratio about −10⁻³, and attributed it to phonons [C-004]. Estimate (this review): n e μ² B L0 T with n = 4×10¹⁷ cm⁻³, B = 14 T, T = 10 K gives 0.009 mW/Km; with 10¹⁸ cm⁻³ at 100 K, 0.22 mW/Km.

**Alternatives.** The Ref. [48] signal (opposite sign, field-linear) is a second mechanism in sister materials; its size, about 10⁻³, is a small share of the 2% here.

**Standard practice.** Compare magnitudes, not only field shape (P-10).

**Strongest reading.** Puddles with μ ≈ 63 cm²/Vs would add a negligible, field-linear term, so they are not the source of the Ref. [48] signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-004
- **Would settle it:** Say that the signal of Ref. [48] needs a different mechanism, and show what that mechanism contributes here.
- **Summary:** Linearity is consistent, but near 10 K the puddle estimate is hundreds of times below the κxy observed in Ref. [48].

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05, D-06
- Registry changes made in this phase: none
