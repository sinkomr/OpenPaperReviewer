# Group D: Interdot parameters

### D-01: t from the high-field avoided crossings, assuming W = tSO = 0

**Check.** The claim is explicitly conditional ("Setting W = tSO = 0"). S5 gives Δ01−10 = 166 ± 1 µeV from a quadruple-Lorentzian fit (Fig. 3f, ε cut), so t = 83 ± 1 µeV via Δ = W + 2t, and t = 89 ± 1 µeV from Δ12−21; the arithmetic is right. The energy axis depends on lever arms (P-23), whose uncertainty is not carried into these ±1 µeV values; that is taken up in D-02. Whether the condition holds is D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Adopted t = 80 ± 10 µeV

**Claim (verbatim).** "The three separate estimates of t are in reasonable agreement, and we adopt t = 80 ± 10 µeV in the following." (p. 6)

**Internal evidence.** The estimates are 83 ± 1, 89 ± 1 and 63 ± 2 µeV (S5). The two high-field values differ by 6 µeV (≈ 4σ); the zero-field value differs from both by 20-26 µeV (≈ 10σ by the fit errors). S5 widens the zero-field error to ±30 µeV because of "discrete shifts of data points", which makes it compatible, but the adopted 80 ± 10 µeV does not contain 63 or 89 µeV within 1σ. Recomputed with the paper's formula at W = tSO = 0: t = 80 µeV and |U| = 35 µeV give Δ02−20 = −17.5 + sqrt(17.5² + 4·80²) ≈ 144 µeV, against the measured 109 µeV (S5). The zero-field and high-field data therefore do not agree on t under the model's own assumptions. Energies are converted with lever arms that differ by ~20-25% between the two S5 methods (α12 9.6 vs 7.5; α22 15 vs 12 ×10⁻⁴ eV/V), a systematic not included.

**Literature.** Not applicable.

**Alternatives.** A nonzero W (unconstrained, D-04), field-dependent tunnelling, or lever-arm error could each explain the discrepancy; none is examined.

**Standard practice.** When estimates disagree beyond their errors, the spread or a systematic term is reported (P-20, P-22, P-31).

**Strongest reading.** t lies roughly between 60 and 90 µeV under the stated assumptions; the ±10 µeV uncertainty understates the disagreement among estimates and omits lever-arm systematics.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S5 (t estimates, lever arms); S6 Δ02−20 formula
- **Would settle it:** A joint fit of the B = 0 and B > BP diagrams with W free and lever-arm uncertainties propagated.

### D-03: W > 0 ruled out

**Claim (verbatim).** "we rule out the W > 0 scenario and conclude that W + 2 2tSO ≤ 0 (Supplementary Section S7)." [W + 2√2 tSO ≤ 0] (p. 6)

**Internal evidence.** The argument is that no splitting is resolved along εS at the (0,2)-(1,1) point and the peak width there "is comparable to the widths of the individual conductance peaks". S7 (Table I) gives HWHM γ = 167 and 68 µeV for the two peaks away from the point, 115 (εS) and 98 µeV (δ) at it, and a predicted zero-splitting overlap width of 144 µeV, already larger than measured. S7 concludes "no meaningful upper bound on the splitting ∆02−11 can be extracted" and "a small anticrossing gap cannot be excluded". A small positive W + 2√2 tSO is therefore allowed by the paper's own analysis; the resolution scale is of order the linewidth (~100 µeV), about three times |U|.

**Literature.** Not applicable.

**Alternatives.** Any W + 2√2 tSO up to roughly the linewidth would also give no resolved splitting.

**Standard practice.** An unresolved splitting is reported as an upper bound derived from the resolution (P-18, P-32).

**Strongest reading.** No splitting larger than roughly the linewidth (~100 µeV) is present along εS; the sign and size of W + 2√2 tSO below that are not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3f; S7, Table I
- **Would settle it:** Narrower lines (lower Γ or charge-noise reduction) or a fitted lineshape model at the degeneracy point that yields a quantitative bound on W + 2√2 tSO.

### D-04: W and tSO negligible

**Claim (verbatim).** "we also rule out the W < 0 scenario and conclude that both W and tSO are negligible." (p. 6; Conclusion: "negligible interdot Coulomb coupling and negligible spin-orbit coupling")

**Internal evidence.** For W < 0 the argument is the absence of splitting or extra broadening along δ. The same S7 caveat applies: the measured widths do not allow a bound, which the main text itself states in the next sentence ("the data do not permit a quantitative upper bound to be placed on either parameter"). "Negligible" needs a scale; the only scale available is the linewidth, ~100 µeV, larger than |U| ≈ 35 µeV and comparable to t. W of order |U| matters for the physics: the (1,1) energy relative to the pairs at δ = 0 shifts by W, so W ≈ −|U| would remove the pair preference that E-02 and E-03 describe. The zero-field/high-field t mismatch (D-02) is a further sign that W = 0 may not describe the data.

**Literature.** Not applicable.

**Alternatives.** Small W of either sign, or W and tSO combining to near-cancellation along δ, are not excluded.

**Standard practice.** As D-03 (P-18, P-32).

**Strongest reading.** W and tSO produce no resolvable splitting at the present linewidth (~100 µeV); they are not shown to be small compared with |U| or t.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: p. 6 last sentence of the W/tSO paragraph; S7, Table I
- **Would settle it:** A quantitative upper bound on |W| and tSO from a lineshape analysis or from finite-bias spectroscopy at the (0,2)-(1,1) degeneracy.

### D-05: W = 0 compared with W/U = 0.2-0.8 in semiconductors

**Claim (verbatim).** "Conventional semiconductor DQDs typically exhibit W /U = 0.2 − 0.8 (Supplementary Section S8)39,40,42,44,45,47 , while our measurements are consistent with W = 0 despite t ≈ 80 µeV." (pp. 6-7)

**Internal evidence.** With |U| = 35 µeV, W/|U| = 0.2-0.8 means |W| ≈ 7-28 µeV, well below the ~100 µeV linewidth (D-03). The data are thus consistent with W = 0 and equally with the conventional W/U range, so the contrast drawn does not follow. Table II lists W/U for the comparison devices from Refs. 39-45; those records were not opened in this run (Ref. 40's abstract was read [C-007] but gives no W/U).

**Alternatives.** As D-04.

**Strongest reading.** The measurement is consistent with W = 0; it does not distinguish W = 0 from W/U in the 0.2-0.8 range.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Table I, Table II
- **Would settle it:** An upper bound on |W| below ~7 µeV.

### D-06: lSO ≳ 20 nm

**Check.** Recomputed: ħ²/mₑ = 7.62 eV Å²; divided by 1.3 gives 5.86 eV Å²; divided by αR = 0.030 eV Å gives 195 Å ≈ 20 nm. The arithmetic and the inequality direction are right. The αR bound is taken from Ref. 51 (record matches; content not opened).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Extraction of intradot and interdot interactions, t and tSO

**Claim (verbatim).** "and we extract the relevant DQD parameters, including intradot and interdot interactions, interdot tunnel coupling, and spin-orbit-assisted tunnel coupling." (Abstract)

**Internal evidence.** |U| is extracted (C-05, with understated uncertainty and a single value applied to both dots despite Fig. S5). t is extracted conditionally on W = tSO = 0 (D-01, D-02). W and tSO are not extracted: they are set to zero after an argument that the paper itself says gives no upper bound (D-03, D-04). Table II nevertheless lists W = 0 and W/U = 0.

**Literature.** Not applicable.

**Alternatives.** Not applicable; this is a statement of what was done.

**Standard practice.** Parameters that are not resolved are reported as bounds or as undetermined (P-12, P-18).

**Strongest reading.** The paper extracts an average |U| of order tens of µeV and t ≈ 60-90 µeV under the assumption W = tSO = 0; W and tSO are not resolved and no bound is obtained.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05, D-04
- **Basis:** paper: pp. 5-6; S5; S7; Table II
- **Would settle it:** Quantitative values or bounds for W and tSO, and per-dot |U| with realistic uncertainties.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
