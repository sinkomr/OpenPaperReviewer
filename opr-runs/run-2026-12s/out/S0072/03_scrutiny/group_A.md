# Group A: Sample and equilibrium characterisation

### A-01: Twist angle

**Check.** Fig. 6 shows a constant-energy map with the two hexagonal BZs drawn; the target angle of 10° (Appendix p. 5) and the K_b–K_t distance in Fig. 1b (≈ 0.27 Å^-1 corresponds to 9°, my recomputation: 2·1.703·sin 4.5° = 0.267 Å^-1) agree with 9° within the stated ±1°. Routine, and the paper states its uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 6, Appendix p. 5
- **Summary:** 9 ± 1° is consistent with the K-point separation and the 10° target.

### A-02: Dirac points 63 ± 9 and 93 ± 7 meV above E_F

**Check.** The values come from linear-band fits that are not shown, so I could not check them against a plot. They are plausible: the top-layer contour is smaller than the bottom-layer one in Fig. 1b and Fig. 6, as lower hole doping requires, and the valence-band vHs energies at m (about −0.55 and −0.95 eV read from Fig. 1d) agree with a crossing at the mean Dirac energy minus ħv_F·0.134 Å^-1 ≈ −0.75 eV (my estimate, using v_F = 10^6 m/s) plus and minus Δ = 0.18 eV. Extrapolating linear bands to a Dirac point has a systematic uncertainty from band renormalisation, which is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1b–d
- **Summary:** Hole doping and the ordering top < bottom follow from the data shown; the fits themselves are not shown.

### A-03: Dirac-point offset of 30 meV

**Claim (verbatim).** "Both graphene layers are hole doped, with a Dirac-point offset of 30 meV." (Abstract; p. 2)

**Internal evidence.** The offset is the difference of the two values in A-02. Propagating their uncertainties in quadrature gives 30 ± 11 meV (√(9²+7²) = 11.4 meV): non-zero at about 2.6 σ, but the abstract and the Appendix (Eq. 3, "ΔV ≈ 30 mV") state it without an uncertainty. The same Appendix uses k_F = 0.013 and 0.02 Å^-1 (A-07), which would imply an offset of about 46 meV for v_F = 10^6 m/s. I.e. the offset has an uncertainty of order 40%, wider than any figure of the paper conveys.

**Literature.** Not needed.

**Alternatives.** None for the sign; the size depends on the extrapolation method.

**Standard practice.** An uncertainty on a quoted derived value (P-2, P-3).

**Strongest reading.** The Dirac points of the two layers differ by 30 ± 11 meV, the top layer being nearer neutrality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2 (63 ± 9, 93 ± 7 meV), p. 6 (Eq. 3), p. 9 (k_F)
- **Would settle it:** the Dirac-point fits, shown with their uncertainty.
- **Summary:** The offset is 30 ± 11 meV by error propagation; the abstract gives none.

### A-04: Carrier density difference

**Check.** I recomputed from the Dirac energies, with v_F = 10^6 m/s (ħv_F = 6.58 eV Å) and fourfold degeneracy: n = (E_D − E_F)²/(πħ²v_F²) gives 2.9 × 10^11 (top) and 6.4 × 10^11 cm^-2 (bottom), a difference of 3.4 × 10^11 cm^-2. The paper's (3 ± 1) × 10^11 cm^-2 is consistent. Propagating ±9 and ±7 meV gives about ±1.2 × 10^11 cm^-2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 3.4 × 10^11 cm^-2, within the stated range.

### A-05: Origin of the doping difference

**Claim (verbatim).** "This difference is attributed to the bottom-layer doping being fixed by the substrate, while the top layer is partly screened from the substrate by the bottom layer and is therefore closer to charge neutrality." (p. 2)

**Internal evidence.** Asserted; no data (no other islands, no doping dependence, no reference to the doping of the bare QFMLG, which is available from Fig. 3c and Fig. 13).

**Alternatives.** Transfer-process residues, intercalation inhomogeneity and an unequal work-function offset between exfoliated and QFMLG layers all give a similar sign.

**Standard practice.** A plausible and standard picture; direct evidence would be the doping of the bare QFMLG against the bottom layer.

**Strongest reading.** The explanation is plausible and not tested. It affects only the origin of the doping difference, which the paper does not otherwise need.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (no evidence given)
- **Would settle it:** the Dirac-point energy of the bare QFMLG measured at the same session, compared with the bottom layer.
- **Summary:** Plausible attribution offered without data; no conclusion depends on it.

### A-06: Hybridization gap of 360 meV, Δ = 180 meV

**Check.** Fig. 1d shows the two valence bands at m about 0.40 eV apart (−0.55 and −0.95 eV, ±0.05 eV), consistent with 2Δ = 360 meV within the reading uncertainty. The EDC fit itself is not shown. The conduction-side splitting (0.64 and 1.03 eV, Fig. 2a, 0.39 eV apart) is a model result, since the paper says the conduction-band splitting is not resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The valence-band splitting in Fig. 1d matches 2Δ = 360 meV; the unoccupied side is modelled.

### A-07: k_F values used in the model

**Claim (verbatim).** "The present fits used kF = 0.02 Å−1 and l ≈ 1/(0.06 Å−1 ) = 16.7 Å for the bottom layer and kF = 0.013 Å−1" (Appendix p. 9)

**Internal evidence.** For v_F = 10^6 m/s, which the paper uses for the heat capacity (p. 9), the paper's own Dirac energies give k_F = (E_D − E_F)/ħv_F = 0.063/6.58 = 0.0096 Å^-1 (top) and 0.093/6.58 = 0.0141 Å^-1 (bottom). The values used (0.013, 0.02 Å^-1) are 1.36 and 1.42 times larger, which is about √2. They would follow if twofold, not fourfold, degeneracy were used in k_F = √(2πn), or from a lower measured v_F (0.063 eV/0.013 Å^-1 corresponds to ≈ 0.74 × 10^6 m/s). The k_F values would put the density difference at 7.4 × 10^11 cm^-2, twice the 3 × 10^11 of A-04. The text says only "fixed from the high-resolution ARPES data".

**Alternatives.** Different definitions (Fermi contour read off a constant-energy map with broadening) may give larger values.

**Standard practice.** One set of parameters consistent between sections (P-14).

**Strongest reading.** The k_F used in the supercollision term differ by a factor ≈ 1.4 from those implied by the paper's own Dirac energies; the effect on the fits is not tested. The supercollision term J_sc scales as 1/k_F, so some effect on the cooling parameters is possible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 vs p. 9
- **Would settle it:** the measured Fermi contours and a statement of v_F and degeneracy used.
- **Summary:** k_F in the model is ≈ 1.4 times that implied by the quoted Dirac energies.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03 (D-07), A-06 (B-03, B-05)
- Registry changes made in this phase: none
