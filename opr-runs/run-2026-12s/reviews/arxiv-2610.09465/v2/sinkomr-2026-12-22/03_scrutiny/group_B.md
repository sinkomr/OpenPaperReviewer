# Group B: Optimization and its robustness

### B-01: Ranking stable beyond 100 iterations

**Claim (verbatim).** "Candidates were therefore compared once the error had reached this plateau, and the ranking among parameter sets remained consistent with further iterations (Fig. S3)." (Sec. 3.1, p. 9; Fig. S3)

**Internal evidence.** In Fig. S3d-f (cropped at 350 dpi) the optimum is lowest at every iteration from 100 to 200. Among the perturbed sets the order changes: in (d) t=225 and t=285 A cross near 140 iterations; in (f) the N=22 set goes from nearest the optimum at 100 to highest at 200. The caption also states that the order is preserved.

**Literature.** Not needed.

**Alternatives.** The crossings may come from regularization and normalization drift, which the paper names.

**Standard practice.** The check is good practice; its stated outcome is slightly stronger than the plot (P-9).

**Strongest reading.** The optimized set remains the lowest-error one of those tested from 100 to 200 iterations, at the 2 kV region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3d, S3f
- **Would settle it:** Restate as: the optimum remains lowest; or repeat BO at 200 iterations.
- **Summary:** The optimum stays lowest to 200 iterations, but perturbed sets cross each other in Fig. S3d and f.

### B-02: Iteration budget

**Check.** Fig. S4a reads 270, 249, 244.4 and 244.6 A. Only the 2 kV region was tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4a
- **Summary:** 244.4 and 244.6 A at 75 and 100 iterations.

### B-03: Single joint minimum at 2 kV

**Claim (verbatim).** "Importantly, no competing minimum of comparable error was observed within the explored parameter space, indicating that the retrieved thickness belongs to a uniquely favored joint solution" (Sec. 3.1, p. 9; Fig. 2c-d)

**Internal evidence.** Fig. 2c shows one funnel in each parameter and Fig. 2d one basin at N=20; five restarts (Fig. S5) find it again. Note that the minimum is very shallow in absolute terms: epsilon is about 0.568 and a 20 A change moves it by about 1.5e-4 (Fig. S3d), a relative 3e-4.

**Literature.** Not needed.

**Alternatives.** A unique minimum of a mismatched model can still be offset from the true thickness; that is the subject of C-03, not of this claim.

**Standard practice.** Restarts and a grid map are a sound test (P-7).

**Strongest reading.** As written, within the search bounds and for the 2 kV data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2d, S5
- **Summary:** Scatter plots and the t-defocus map show one minimum inside the bounds.

### B-04: Reproducibility across restarts

**Check.** Calculation: (246.7-245)/245 = 0.7%. This is optimizer repeatability on one dataset, not measurement uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Summary:** Range 244.6-246.7 A is within 0.7% of 245 A.

### B-05: Thickness-defocus coupling

**Check.** The dashed line in Fig. 2d runs from about (-250 A, 220 A) to (-150 A, 300 A), a slope of order 0.8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** The ridge in Fig. 2d is clearly tilted.

### B-06: Coupling to slice number

**Check.** Read from Fig. 2e: t about 218 to 278 A (+/-3 A), monotonic; minimum excess error at N=20.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** t rises from about 218 to 278 A over N=14-28.

### B-07: Depth resolution and slice number

**Check.** Fig. S6b gives 93, 86, 79, 76, 73, 72, 70, 70 A for N=14-28: 6 A (8%) of further gain remains above N=20. The floor itself, about 7 nm, matters for D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6b
- **Summary:** Widths 76 A at N=20 against a 70 A floor; 'near' is fair.

### B-08: Stability against regularization

**Check.** Calculation: (251-245)/245 = 2.4%. Tested at the 2 kV region only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Summary:** Plotted t spans about 243.5-251 A, at most 2.4% from 245 A.

### B-09: Well-defined optimum for other regions

**Claim (verbatim).** "applying the same joint optimization to the 5, 8, and 30 kV regions of the silicon lamella produced a single, well-defined optimum within the explored parameter space for each dataset (Fig. S8)." (Sec. 3.1, p. 11; Fig. S8)

**Internal evidence.** Fig. S8c-d show sharp funnels. In Fig. S8e (30 kV) the lowest plotted points lie at N=29 (excess about 8e-6) while the reported optimum is N=31, and the funnel in t and defocus is broad at the 1e-4 level. Reported values lie inside the bounds (Table S3).

**Literature.** Not needed.

**Alternatives.** The thicker specimen (68 nm) gives a flatter landscape; the paper notes this regime is demanding.

**Standard practice.** Restarts were run for 2 kV only (P-10).

**Strongest reading.** One basin in t and defocus for each region; N is weakly fixed at 30 kV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8e
- **Would settle it:** Repeated BO runs for the 30 kV dataset with the spread in t, defocus and N.
- **Summary:** 5 and 8 kV are sharp; at 30 kV, N=29 to 31 are nearly degenerate and no restarts are shown.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: none
