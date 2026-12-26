# Group B: Nb benchmark

### B-01: Nb Tc

**Check.** Onset about 9.1 K and zero about 8.0 K (Fig. 2a). The value quoted is the onset; which criterion enters the gap ratio matters (B-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a shows onset near 9.1 K and zero resistance near 8 K.

### B-02: Nb peak position

**Claim (verbatim).** "a pair of pronounced coherence peaks appears at approximately ±1.3 meV" (Results, Nb, p. 5)

**Internal evidence.** Read from a 300 dpi or finer crop of Fig. 2b: maxima at V = -1.0 and +1.0 mV (± 0.1 mV). 1.3 meV is the fitted Δ quoted for the 2 GPa data.

**Literature.** Not a literature matter.

**Alternatives.** With broadening, BTK peaks can lie away from Δ, so the fitted Δ may be 1.3 meV; no fit value is given for this spectrum.

**Standard practice.** P-5.

**Strongest reading.** Two coherence peaks appear at about ±1.0 mV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** The plotted data file, or the sentence reworded to give the fitted gap rather than the peak position.
- **Summary:** The plotted peaks sit at about ±1.0 mV, not ±1.3 meV.

### B-03: shape unchanged

**Claim (verbatim).** "the overall spectral shape remains unchanged, confirming the reliability of the PCARS measurement under pressure." (Results, Nb, p. 5)

**Internal evidence.** Fig. 2b: dips to about 0.99 near ±3.8 mV. Fig. 2c, 1.7 K: dips to about 0.91 near ±4.5-5 mV against a peak of 1.27. The text itself says the dips "become more pronounced".

**Literature.** Large dips mark a contact outside the ballistic limit [C-012], [C-011].

**Alternatives.** The change can be a different junction (the ambient one was measured outside the cell) or a changed contact area.

**Standard practice.** P-24, P-25.

**Strongest reading.** A gap-like double peak is still seen at 2 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** The same junction measured before loading, at pressure and after release, with its resistance.
- **Summary:** The double peak persists, but the side dips grow from about 1% to about 9% of the background.

### B-04: Nb reproducibility

**Claim (verbatim).** "Benchmark measurements on the elemental superconductor Nb demonstrate high reproducibility" (Abstract)

**Internal evidence.** Two Nb junctions or conditions appear: one at 0 GPa outside the cell, one temperature series at 2 GPa. No statistics, repeats or spread are given. Their peak positions differ (about ±1.0 and ±0.85 mV) and their dip depths differ by nearly an order of magnitude.

**Literature.** No citation is offered.

**Alternatives.** Agreement in qualitative shape between two chosen spectra can coexist with large junction-to-junction scatter.

**Standard practice.** P-17 and P-19 are not met.

**Strongest reading.** A similar double-peak spectrum was obtained once outside and once inside the cell.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** Spectra and fitted gaps from several independent junctions and at least two loadings, with their spread.
- **Summary:** One ambient junction and one 2 GPa junction agree qualitatively; no repeat junctions or runs are shown.

### B-05: Nb fits

**Claim (verbatim).** "Fitting the spectra with an isotropic s-wave model yields the temperature evolution of the superconducting gap Δ(T)" (Results, Nb, p. 5)

**Internal evidence.** In Fig. 2c the curves stay at the background where the data dip by up to about 0.09; at 9 K the model is visibly wider than the data. Z, Γ, fit window and uncertainties are absent. Fig. 2d has no error bars.

**Literature.** Ignoring dips in a BTK fit overestimates Δ when the dips are large [C-012], [C-011].

**Alternatives.** Δ(T) following BCS can partly reflect the temperature dependence of the critical current.

**Standard practice.** P-25, P-26.

**Strongest reading.** A model Δ(T) that closes near 9 K, of uncertain magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Refit with a model including the critical-current term, or with low-resistance-ratio contacts free of dips, and report Δ, Γ, Z and their uncertainties.
- **Summary:** The fits follow the central peaks only, ignore large dips, miss the 9 K data, and report no Z or Γ.

### B-06: Nb gap and ratio

**Claim (verbatim).** "yield a zero-temperature superconducting gap Δ(0) ≈ 1.3 meV with a ratio 2Δ(0)/kBTc ≈ 3.3" (Abstract (PDF))

**Internal evidence.** Recomputed: 2 x 1.3 meV / (0.08617 meV/K x 9.1 K) = 3.32. With the zero-resistance Tc of 8.0 K: 3.77. The fitted Δ(T) closes near 9.1 K, so the onset choice is self-consistent with Fig. 2d but not independently fixed.

**Literature.** Tunnelling on Nb gave 2Δ = 3.05 ± 0.05 meV [C-001], Δ = 1.53 meV, above this value.

**Alternatives.** A surface layer with reduced gap, dips ignored in the fit (which would raise Δ) and series resistance (which would raise the apparent Δ by up to about 10%) all move the number; their net effect is not evaluated.

**Standard practice.** P-21, P-22 not met.

**Strongest reading.** One Nb junction gives a fitted gap of about 1.3 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,d; C-001
- **Would settle it:** Δ(0) with an uncertainty from several dip-free junctions, corrected for series resistance, with the Tc of the contact region.
- **Summary:** The number comes from one junction with no uncertainty, and the ratio spans about 3.3 to 3.8 with the choice of Tc alone.

### B-07: Nb agreement

**Claim (verbatim).** "are in excellent agreement with the established values [24, 25], demonstrating that the CAC-based PCARS platform faithfully reproduces known superconducting gap parameters." (Results, Nb, p. 5)

**Internal evidence.** (1.525 - 1.3)/1.525 = 15%. No uncertainty is given that could cover it.

**Literature.** Townsend and Sutton: 2Δ(Nb) = (3.05 ± 0.05) meV [C-001, abstract], so Δ = 1.53 meV and 2Δ/kBTc = 3.05/(0.08617 x 9.2) = 3.85. Struzhkin et al. report susceptibility Tc(P), not a gap [C-015].

**Alternatives.** Lower gaps in point contacts are commonly ascribed to a degraded surface; that would explain the value but not the statement of excellent agreement.

**Standard practice.** P-13.

**Strongest reading.** The platform recovers the Nb gap scale to within about 15%. Not marked headline: the abstract states the values (B-06), not the agreement.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-015
- **Would settle it:** State the reference gap and uncertainty, and either explain the 15% deficit or show a junction that reaches the bulk value.
- **Summary:** The cited tunnelling gap of Nb is 1.53 meV; 1.3 meV is about 15% lower, and ref. [24] measures Tc, not the gap.

### B-08: dip origin

**Check.** Matches [C-012] and [C-011]. The same sources say such contacts can overestimate fitted gaps and enhance zero-bias conductance, which the paper does not carry to its fits or to the zero-bias peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established: Sheet et al. and the Daghero-Gonnelli review say so.

### B-09: gap reduction

**Claim (verbatim).** "the superconducting gap obtained at 2 GPa shows a slight reduction" (Results, Nb, p. 5)

**Internal evidence.** Peak separation is smaller at 2 GPa (about ±0.85 against ±1.0 mV), but no ambient Δ is reported and the ambient junction was outside the cell.

**Literature.** None cited.

**Alternatives.** Junction-to-junction variation or a different contact resistance ratio gives the same difference.

**Standard practice.** P-21.

**Strongest reading.** The peak separation of the 2 GPa junction is smaller than that of the ambient junction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b-d; p. 5
- **Would settle it:** Fitted Δ with uncertainty for the same junction at 0 and 2 GPa.
- **Summary:** Two different junctions; Fig. 2b shows a fit curve but no ambient Δ value is given, so the reduction is not quantified.

### B-10: vanishes at 10 K

**Check.** Fig. 2c, 10 K: flat within the point scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 10 K trace is flat.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07
- Registry changes made in this phase: none
