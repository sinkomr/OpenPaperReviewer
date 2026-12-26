# Phase 3: Group F, calibration and extraction methods

### F-01: photon-number scale behind the absolute Kerr values

**Claim (verbatim).** "We convert the probe power at the resonator, Pa … into n̄ using [1]: n̄ =" (Supp. Sec. D, Eq. S2)

**Internal evidence.** As printed, Eq. S2 has units of s⁻¹: it divides by 2πħωr where the cited source [C-011] has 2πh f_R² (= ħω²). That is a typesetting slip. It also carries Z0/Zr = 50/290 = 0.17, as the source does. The pump photon number, Eq. S6, has no such factor.

**Literature and derivation.** Input–output theory gives n = κe P/[ħω(Δ² + (κ/2)²)] [C-002], at resonance n = 4Ql²P/(Qc ħω²). The source's appendix derives exactly this from the measured S11 and then multiplies by Z0/ZR "to account for reflections due to impedance mismatch" [C-011]; a measured Qc already contains the impedances, and the factor itself is not derived.

**Against the concern.** The single-junction curves of Fig. 2d use only parameters fitted to the linear shift (τ, λ, Δ; Table S1), so the absolute size of K is predicted with no further adjustment. This review recomputed Eq. 3 (ground-state sign) at φ1 = π: about +11, +30 and −15 kHz for I–III, against data of about +10, +38 and −20 kHz. Data 5.8 times smaller would disagree with the model by factors of about 4 to 6. The pump-based |g3|, which has no such factor, agrees with the same model to within about 1.3 at its maxima. The paper's K scale is therefore corroborated, although the formula is not justified (a compensating error in the probe attenuation cannot be excluded).

**Strongest reading.** Eq. S2 needs a corrected frequency power and a justification of Z0/Zr; the K values, signs and zero crossings stand, within the stated power uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. S2, S6, Fig. 2d, Table S1; C-002; C-011
- **Would settle it:** A derivation of Z0/Zr for this circuit, or an in-situ photon-number calibration (AC Stark shift).
- **Summary:** Eq. S2 is misprinted and its impedance ratio unexplained; model agreement supports the resulting Kerr scale.

### F-02: Kerr convention in the fit

**Claim (verbatim).** "For sufficient low n̄, δωkerr (n̄) shows a quadratic behavior [see Fig. S4a)] that can be described by the following expression [5]: δωkerr = 2K n̄ + K ′ n̄2" (Supp. Sec. D, Eq. S3, Fig. S4a)

**Recomputation.** With the caption's K/2π = 230 kHz and K′/2π = 2 kHz, Eq. S3 gives 4.8 MHz at n̄ = 10 and 19.8 MHz at n̄ = 37. The plotted curve reads about 2.1 and 5.8 MHz and bends downward. It matches δω = K n̄ − K′ n̄² (2.1 and 5.77 MHz).

**Consistency.** δω = K n̄ is also what the main text states (p.3) and what Eq. 3 means in the convention H = (K/2)a†²a² of Sivak et al. [C-001]. So the factor 2 and the sign of K′ in Eq. S3 and the caption appear to be errors of notation or of convention (a 2Kn̄ form belongs to H = K a†²a², which is not the convention of Eq. 3).

**Consequence.** If Eq. S3 had been used as printed for other fits, those K values would differ by 2; nothing shown says it was.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4a, Eq. S3, p.3; C-001
- **Would settle it:** The fit function actually used.
- **Summary:** The quoted parameters in Eq. S3 do not give the plotted curve; K n̄ with negative K′ does.

### F-03: gain formula used to extract g3

**Claim (verbatim).** "The cubic nonlinearity g3 is then extracted from G0 by solving [6]" (Supp. Sec. D, Eqs. S4–S6)

**Literature.** Sivak et al. [C-001] give G = 1 + 4κ²|g|²/(κ²/4 + Δ² − 4|g|²)² with g = 2g3√np and Δ the detuning of the resonator from half the pump frequency (degenerate case). Eq. S5 puts δp² = (ωp − 2ωr)² = 4Δ² in that place. It matters only off δp = 0.

**Derivation.** Eq. S5 also assumes a lossless one-port (|S11| = 1 with pump off), but is fed an on-off ratio. With κe/κ = e, S_on = −1 + 2e/(1 − u), S_off = 2e − 1, u = 16|g|²/κ². At 10 dB on-off, the true g is smaller than S5 gives by factors 1.03, 1.10 and 1.78 for e = 0.9, 0.77 and 0.55. The paper says resonances near π approach critical coupling.

**Also.** S4 and S5 define G0 differently (amplitude above 1 versus total gain); S6 mixes κ in Hz with angular detunings as written.

**Strongest reading.** |g3| has the right order of magnitude; values at strongly lossy bias points are upper estimates, on top of the power uncertainty (√ of a few dB).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. S4–S6, p.3; C-001
- **Would settle it:** g3 refitted with the measured κe, κ at each flux point.
- **Summary:** Formula assumes no internal loss and mislabels the detuning term.

### F-04: stated power uncertainty

**Check.** Correct and important: it means about a factor of 2 in K and √2 in g3 per 3 dB. The uncertainty is not drawn on the figures or carried into quoted values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated limitation.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
