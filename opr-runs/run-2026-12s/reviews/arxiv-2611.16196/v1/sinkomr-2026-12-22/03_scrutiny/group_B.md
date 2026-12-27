# Group B: Low-temperature power laws

### B-01: similar power laws in λ and Rs

**Claim (verbatim).** "We find similar power-law temperature dependencies at low-temperature for both the penetration depth and surface resistance" (Abstract)

**Internal evidence.** Fig. 2a and 2b show per-mode α and αR; most lie near 2. Table I gives close per-sample means for B39 (1.70, 1.73), B40 (1.72, 1.79), 28b (2.00, 2.05) and 28c (2.16, 1.98). 23B (2.34, 3.39) and 28a (1.36, 1.88) differ, the latter in conflict with Fig. 2a (B-04). No λ(T) or Rs(T) power-law fit is shown with its data, and Eq. 2's fit range is not stated.

**Literature.** The same similarity was reported for CVT samples in Ref. [31] [C-001].

**Alternatives.** Both quantities come from the same resonance with the same G, so they are not independent checks of each other's calibration; the exponent is insensitive to G in Rs but depends on X0 through σ2 in λ.

**Standard practice.** Representative fits with residuals and sensitivity of α to the fit window (P-6, P-7).

**Strongest reading.** Across most modes the two fitted exponents are of similar size.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Table I; C-001
- **Summary:** Per-mode exponents for both channels cluster together, with 23B as a noisy exception.

### B-02: quadratic in aggregate

**Claim (verbatim).** "which in aggregate across modes, are quadratic" (Abstract)

**Internal evidence.** Fig. 2 points scatter around 2, mostly between about 1.5 and 2.5 (some at 3-4, 23B αR near 4-5). Table I means range from 1.36 to 2.34 for α and 1.73 to 3.39 for αR. The two CVT samples give 1.70 ± 0.06 and 1.72 ± 0.06, where the ± is the spread among modes, so their means are below 2; Ref. [31] described them as sub-T² [C-001]. No aggregate value over all 130 modes is quoted, and no fit with α fixed at 2 is shown.

**Literature.** Axis-resolved α of 1.60-2.16 for CVT and MSF crystals [C-004]; 2.11 for one composite mode [C-005]. Both are consistent with α near 2.

**Alternatives.** Fit window (T < Tc/3 includes curvature), extrapolated λ0 correlated with α, impurity crossover.

**Standard practice.** State the aggregate mean, spread and fit-window sensitivity (P-2, P-6).

**Strongest reading.** As written, with "quadratic" read as approximately 2 over all modes together. Sec. III says the values are "close to this prediction in aggregate" with departures; Fig. 2 clusters on the α = 2 plane. CVT means (1.7) sit below 2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 2; C-001
- **Summary:** Over all modes the plotted exponents cluster near 2, as claimed; no aggregate number is quoted and CVT means are nearer 1.7.

### B-03: no dependence on current direction

**Claim (verbatim).** "we find no systematic dependence of α or αR on the crystallographic contributions as shown in Fig. 2" (Sec. II A)

**Internal evidence.** Fig. 2 shows no trend of α or αR across the weight triangle comparable with the 2-versus-4 contrast marked by the planes. The a-rich CVT points sit near 1.6-1.7, slightly below the rest, which follows sample rather than direction. No statistical test is made (P-14).

**Literature.** Ishihara et al. find exponents near 2 (1.60-2.16) for all three axes in three crystals, one MSF [C-004].

**Alternatives.** Averaging over mixed currents would hide anisotropy in composite data; errors in w_i (A-04) would blur it. Axis-resolved work [C-004] reduces this concern.

**Standard practice.** A regression of α on w_i with uncertainties.

**Strongest reading.** No large directional anisotropy of the exponents is seen.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-004
- **Summary:** No large directional trend is visible, in line with independent axis-resolved data.

### B-04: the 28 aggregate and 28a exponents in Table I

**Claim (verbatim).** "1.44 ± 0.50" (Table I, row 28 aggregate; the 28a row reads "1.36 ± 0.47")

**Internal evidence.** In Fig. 2a the sample-28 a-aligned points (red) lie mostly near 2. Pixels of the red markers in the frequency inset, measured here, give median α ≈ 2.0 and mean ≈ 2.1, with about 13% below 1.6 (reading uncertainty about ±0.2; some red markers are hidden behind others). A mean of 1.36 with spread 0.47 would put most points below 1.8. The aggregate of subsets with means 1.36, 2.00 and 2.16 can be 1.44 only if about 90% of modes are 28a, while blue and green markers are numerous. The aggregate η (0.47 ± 0.12) also repeats the 28a entry exactly.

**Literature.** Not applicable.

**Alternatives.** A transcription or averaging error (for example a weighted mean not described), or a different data set plotted in Fig. 2a.

**Standard practice.** Table and figure drawn from the same values, with mode counts (P-11).

**Strongest reading.** The per-mode values shown in Fig. 2a are near 2; the tabulated 28a and aggregate means do not match them. Correcting the table leaves the paper's conclusions (Fig. 2a; Sec. III, "close to this prediction in aggregate") standing. If the table were right and the figure wrong, this would be more serious.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 2a
- **Would settle it:** the list of 28a α values and the averaging rule.
- **Summary:** Table I gives 1.36 and 1.44 where the plotted points centre near 2.

### B-05: α and αR practically equivalent

**Check.** Using the spread among modes as the uncertainty, 28a (1.36 ± 0.47 against 1.88 ± 0.11) barely overlaps and only 23B is named as an exception. The spread is not the uncertainty of a mean; with tens of modes the standard errors would be several times smaller. See B-04 for 28a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** paired per-mode differences α − αR.
- **Summary:** Holds for most samples; 28a and 23B differ and the uncertainty used is a spread.

### B-06: common phenomenon

**Check.** The statement is hedged ("suggests") and follows from B-01; both channels sample the same excitations and the same resonance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** A reasonable hedged inference from similar exponents.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
