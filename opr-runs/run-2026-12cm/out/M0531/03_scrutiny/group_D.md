# Group D: Thermal conductivity

### D-01: Range of conductivity behaviour

**Check.** Fig. 6 shows a maximum near 45 K for tetracene (≈0.95 W m⁻¹ K⁻¹) and flat plateaus for pentacene, pyrene and corannulene. The labels describe shapes of pellet data, as the paper says; all values are below ≈1 W m⁻¹ K⁻¹.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Curves with maxima and curves with plateaus are both seen.

### D-02: Pronounced maxima

**Check.** Evaluating Eq. (3) with Supplementary Table 5 gives maximum/minimum ratios of 1.41 (tetracene), 1.23 (perylene) and 1.13 (coronene: 0.340 at 50 K, 0.302 at 145 K), matching Fig. 6a (P-3).

**Strongest reading.** All three have a resolved maximum; it is modest, and least for coronene.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a; Supplementary Table 5
- **Would settle it:** Say 'resolved' rather than 'pronounced', or quote the ratios.
- **Summary:** Coronene's maximum is only about 13% above the following minimum.

### D-03: Model describes all data

**Check.** Evaluating Eq. (3) with the tabulated parameters reproduces the plotted levels and extrema (P-3). Six parameters and a form chosen for this shape make the agreement descriptive; no residuals or parameter errors are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6; Supplementary Table 5
- **Summary:** Recomputed curves reproduce Fig. 6.

### D-04: Activated fractions

**Check.** From Supplementary Table 5 at 300 K: pentacene 12%, tetracene 18%, perylene 36%, coronene 41%, pyrene 46% (P-3). These are fractions within the assumed model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplementary Table 5
- **Summary:** Recomputed: 12, 18, 36, 41, 46%.

### D-05: Activated contribution resolved

**Claim (verbatim).** "An activated contribution is resolved in the five planar compounds but is not required to describe the corannulene data within the sensitivity of the present measurements." (Abstract)

**Internal evidence.** κ rises above 150–200 K in perylene, coronene, pyrene and, slightly, tetracene and pentacene, over a term A/T + κpl that can only fall or stay flat. The rises are well above the 2% repeat scatter; pentacene's and tetracene's are about 10% or less. Corannulene, measured in the same setup, is flat, though Fig. 6b shows no points between about 130 and 290 K. The paper states that radiation shields suppress heat loss (p.12) and that the microscopic assignment is tentative (p.7).

**Literature.** Coronene single crystals transform γ→β near 150 K (C-001), where its κ minimum lies; pyrene I transforms to pyrene II on cooling below about 110 K (C-003, citing earlier work), within its plateau. Whether pressed pellets transform is not known.

**Alternatives.** (1) Radiative heat exchange. Uncancelled ceiling estimate (assumed emissivity 0.9, 5 mm × 15 mm): 4εσT³ ≈ 5.5 W m⁻² K⁻¹ at 300 K times 2.4×10⁻⁴ m² is 1.3×10⁻³ W/K, against κA/L ≈ 4×10⁻⁴ W/K. Shields cancel most of it, and the flat corannulene run argues that a leak common to all runs cannot produce the large rises; no blank quantifies what remains, which matters most for the small ones. (2) Structural transitions, above. (3) A phonon term that is not monotonic.

**Standard practice.** A radiation-loss estimate or standard-sample run in the same range (P-5, P-12), and parameter uncertainties (P-9).

**Strongest reading.** Perylene, coronene and pyrene show a large rise of κ above the chosen phonon form that a leak common to all runs would not explain; tetracene and pentacene show a much smaller one, less securely separated from artefacts. Reading the rise as a separate activated contribution depends on the chosen form. The paper says the microscopic assignment is tentative.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; p.11–12, Thermal conductivity; C-001; C-003
- **Would settle it:** Measure a low-κ reference of the same geometry to 320 K, and report parameter uncertainties.
- **Summary:** A high-temperature rise is seen; small rises and the activated-term reading are not secured.

### D-06: Bound on corannulene kappa0

**Check.** The data limit κC = κ0 exp(−E/T). For E = 2000 K, κ0 = 1 W m⁻¹ K⁻¹ gives κC(300 K) = 0.0013 W m⁻¹ K⁻¹, invisible, so κ0 is unbounded as E grows. A bound on κC(300 K) is what the data can give; the stated "conditional" caveat does not say which E was assumed. Fig. 6b has no points between about 130 and 290 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Would settle it:** Quote a bound on κC at 300 K, or state the assumed E range.
- **Summary:** Without a fixed E the data do not bound κ0, only κC(T).

### D-07: Compensation crossing

**Check.** At 144 K the five κC are 0.0078–0.0115 W m⁻¹ K⁻¹. A least-squares line of ln κ0 on E gives T_MN = 135 K and 0.007, the same to within the spread (P-3). The paper already notes parameter covariance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplementary Table 5
- **Summary:** At 144 K the five curves span 0.008–0.011.

### D-08: No single descriptor

**Check.** D2h compounds fall in both classes, and Z = 2 and Z = 4 each contain both (Table 2), so the statement holds for these six.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2; Fig. 6
- **Summary:** The listed counterexamples hold.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
