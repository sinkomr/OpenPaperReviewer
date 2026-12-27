# Group E: Significance and methods

### E-01: Title: "Direct view of exciton and carrier dynamics"

**Claim (verbatim).** "Direct view of exciton and carrier dynamics in twisted bilayer graphene" (Title)

**Internal evidence.** The carrier part is direct: T_e(t) of each layer is measured at its own Dirac cone (D-01, D-03, D-04). The exciton part is not: X_A is a pump-induced intensity assigned to the exciton by agreement with a prediction (C-02), and the text states that the binding energy estimate is "approximate" and that the lifetime comparison is not equivalent. "Direct" applies to the observation of a feature at the m point, not to its identification; the paper's own abstract and conclusion say "consistent with". The mismatch between the title and the hedged body is a matter of framing, but a reader takes the title as the claim.

**Alternatives.** As C-02.

**Strongest reading.** Direct, layer-resolved electron-temperature dynamics; and a direct observation of a pump-induced in-gap feature whose identification as an exciton is inferred.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: title; p. 3–4; C-02
- **Would settle it:** the tests listed under C-02.
- **Summary:** The carrier dynamics are measured directly; the exciton is inferred, not directly viewed.

### E-02: Twist and electrostatic asymmetry can "expose and potentially control" interlayer dynamics

**Check.** The "expose" half rests on D-03 (the asymmetry is exposed); "potentially control" is not tested: one island, one fluence, no doping or field variation. If D-06 holds only in the narrower form (layer-dependent effective excitation), the sentence loses its mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: p. 4
- **Would settle it:** a doping- or field-dependent series.
- **Summary:** Control is speculative: nothing was varied.

### E-03: Pump fluence 0.75 mJ/cm²

**Check.** I recomputed Eq. 1–2: F0 = 8·92 nJ/(π · 0.17 mm · 0.18 mm) = 7.66 J/m² = 0.766 mJ/cm²; × cos 10° = 0.754 mJ/cm². Matches. It is an incident peak fluence (the absorbed fraction per layer is ≈ 2.3%, about 17 µJ/cm²); the spot size is read from a scintillator image (an uncertainty is not given), so a ±20% on the diameters would change F by ±40%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Appendix p. 5–6 (Eq. 1–2)
- **Summary:** Recomputed 0.754 mJ/cm², matching the stated value.

### E-04: β values and units

**Claim (verbatim).** "β = 4.4 × 10−7 (2.2 × 10−7 ) J m−2 K−1" (Appendix p. 9)

**Check.** The text says β "has the dimensions of an areal heat capacity" and "only the ratio F_P/β enters the source term". With F_P = 0.75 mJ/cm² = 7.5 J/m² the unabsorbed temperature scale F_P/β is 7.5/4.4 × 10^-7 = 1.7 × 10^7 K (3.4 × 10^7 K for the bottom layer) as printed, against measured peaks of 1.6–2.5 × 10^3 K. Taking the unit as J cm^-2 K^-1 (a factor 10^4 larger numerically in SI), F_P/β = 1700 K and 3400 K: the right order. The printed unit, or the definition of F_P, is thus probably in error by 10^4. The physical electronic heat capacity is about 1.6 × 10^-6 J m^-2 K^-1 at 1000 K (my estimate from the paper's DOS), so β as printed is of the same order as C_e, whereas an energy input of the absorbed fluence would need a much larger effective β. Only the ratio between layers (2.0) is used in the argument, and it is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix p. 9 (Eq. 12, 19; "Only the ratio FP/β enters")
- **Would settle it:** the corrected units and the definition of F_P in Eq. 19.
- **Summary:** The ratio of 2 stands; β as printed is inconsistent with the stated fluence by about 10^4.

### E-05: Fits reproduce the dynamics reasonably well

**Check.** In Fig. 4 the solid curves follow both data sets, with the bottom-layer data above the fit by ≈ 100 K between 0.7 and 1 ps and near 0.5 ps. Six free parameters per curve (λ1, λ2, R, β, w, t0), described as strongly correlated, can absorb much; the fit's reproduction of the data therefore says little by itself, but the statement is as written (and "reasonably").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The curves follow the data to within ≈ 100 K.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
