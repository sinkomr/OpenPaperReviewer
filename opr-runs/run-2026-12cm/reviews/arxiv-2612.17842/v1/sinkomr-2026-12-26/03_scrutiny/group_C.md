# Group C: Extensional viscosity and filament lifespan

### C-01: Constant EC extension rate

**Claim (verbatim).** "The extensional rate attains a constant value ε̇EC =2/(3λE ) during the EC regime within the pinching neck" (Sec. III, p. 6)

**Internal evidence.** In Fig. 5a the 0 ppm trace rises from about 1.6×10^3 to 2.7×10^3 s^-1 and the 2 ppm trace from 1.0×10^3 to 1.8×10^3 s^-1 within 2 ms (reading ±10%). Higher-cu traces and Fig. 5b are flat.

**Literature.** Standard Oldroyd-B result for an exponential branch.

**Alternatives.** A short or absent EC window at low λE, or terminal thinning setting in early.

**Standard practice.** Fit window and residuals (P-6, P-11). (P-6, P-11)

**Strongest reading.** A constant EC rate is shown for the blends with λE ≳ 1 ms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** State the fit window and give λE sensitivity to it for the low-λE samples.
- **Summary:** The ru = 0 and 2 ppm traces of the 0.5c* series keep rising after tc.

### C-02: Terminal plateau at low cu

**Claim (verbatim).** "Figure 4a shows that for cu ≤ 35 ppm in the series at 0.5c * , the apparent extensional viscosity plateaus at high Hencky strain, yielding a steady, terminal extensional viscosity" (Sec. III, p. 6; Fig. 4a; SF7)

**Internal evidence.** In the enlarged Fig. 4a the 0, 0.5, 1 and 9 ppm traces rise to their ends; 35 ppm (about 7.5 to 8 Pa·s over εH 8-9) and 18 ppm flatten weakly. SF7 gives ηE∞/ηs ≈ 3700 at cu = 0, above the measured maximum ≈ 2400, so ηE∞ is not an observed plateau. The fit that gives ηE∞ is not described.

**Literature.** None opened on this point; the criterion of a resolved approach to constant viscosity is reviewer judgement.

**Alternatives.** Curvature from a fitting or edge-detection limit near the resolution floor (radius of about 6-10 pixels).

**Standard practice.** A linear R(t) branch with fit should be shown (P-14). (P-14)

**Strongest reading.** Some flattening may occur at 18-35 ppm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, SF7
- **Would settle it:** Show R(t) on linear axes with the terminal fit and its window for each ηE∞ value.
- **Summary:** Most low-cu traces are still rising at their last points; only weak flattening at 18 and 35 ppm.

### C-03: Order-of-magnitude rise below 100 ppm

**Claim (verbatim).** "The ratio of the maximum extensional viscosity to the solvent viscosity increases by an order of magnitude upon adding < 100 ppm of 5000 kDa PEO for both ee-cv solution series." (Fig. 4b caption, p. 9)

**Internal evidence.** Table 2: ηEmax 2.2 (0 ppm), 13 (88 ppm), 21 (131 ppm) Pa·s. Table 3: 6.5 (0), 64 (70 ppm), a factor of 10. So the statement holds for c* only; 0.5c* needs more than 100 ppm.

**Literature.** None.

**Alternatives.** None: this is arithmetic on the paper's table.

**Standard practice.** Correct the caption. (P-8)

**Strongest reading.** A tenfold rise below 100 ppm in the c* series; sixfold in 0.5c*.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 4b
- **Would settle it:** Correct the caption.
- **Summary:** In the 0.5c* series 88 ppm gives 13 vs 2.2 Pa·s, a factor of 6.

### C-04: Extensibility-weighted terminal viscosity

**Claim (verbatim).** "we find that, for extensibility-enriched solutions with a matched degree of overlap, Be = 0.5 implies ηE∞ /ηs ≈" (Sec. III, p. 7)

**Internal evidence.** The paper writes ηE∞/ηs ≈ Σ 2 Bei LEi² with Bei = ci[η]i, then sets the prefactor to 1 at Be = 0.5 to get Σ LEi². In a blend ci = ri × (stock concentration), so Bei = ri Be and the sum is 2 Be Σ ri LEi². The unweighted Σ LEi² would be the same for a 0.5% and a 99% blend. Separately, c[η] at the measured c* is 0.18×4.02 = 0.72 and 0.035×21 = 0.74, and Fig. 6c,d plot the series at about 0.37 and 0.75, not 0.5 and 1.

**Literature.** The parent expression is attributed to Palangetic et al. [C-006]; only its record was checked. The error does not depend on it: it follows from the paper's own definition of Bei.

**Alternatives.** None.

**Severity.** The text says the ratio is weighted most heavily by the LEu fraction (p. 7). No measured value depends on the sum, and its one numerical use (p. 8) treats neat stocks, where the weight is 1. Correcting it leaves the results standing; the inference to λE is judged in E-05.

**Standard practice.** Write the weights explicitly and test the result against data. (P-7, P-8)

**Strongest reading.** ηE∞/ηs ≈ 2 Be Σ ri LEi², with Be ≈ 0.37 or 0.74.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Table 1, Fig. 6c,d
- **Would settle it:** Correct the expression and compare 2 Be Σ ri LEi² with the measured values across ru.
- **Summary:** Dropping the factor 2Bei = 1 loses the blend weights, and the series actually sit at Be ≈ 0.37 and 0.75.

### C-05: Inference of a higher-extensibility fraction

**Claim (verbatim).** "The measured ηE max ratio, ≈ 20, implies that a higher-extensibility fraction contributes, consistent with a broad molecular weight distribution of the 5000 kDa PEO." (Sec. III, p. 8)

**Internal evidence.** ηEmax is read at the last resolved radius (about 15-25 µm from 1.5 λE Γ/ηEmax with Γ ≈ 0.065 N/m). The paper assumes ηEmax ≤ ηE∞, yet its own estimate 2 Be LE² gives about 3500 (600 kDa) and 2×10^4 (5000 kDa) at c*, against measured ηEmax/ηs of 7300 and 1.35×10^5. The bound is violated, so the comparison of the ratio with 6 cannot diagnose the distribution. No molecular-weight distribution was measured.

**Literature.** None.

**Alternatives.** The LE² values or the FENE-P prefactor may be wrong; ηEmax may reflect the resolution floor.

**Standard practice.** GPC or a resolved terminal regime. (P-12, P-14, P-15)

**Strongest reading.** The two neat stocks differ about 20 times in ηEmax at c*.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7-8, Table 3
- **Would settle it:** GPC of both PEO lots, and a resolved terminal viscosity.
- **Summary:** ηEmax is not a terminal value, and measured ratios exceed the model estimate even for both neat stocks.

### C-06: Lifespan tracks relaxation time

**Check.** tf/λE recomputes to 6-13 across 19 solutions, consistent with the stated 'roughly 10'. Basis: paper: Fig. 4c, Tables 2, 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** tf/λE recomputes to 6-13 across 19 solutions, consistent with the stated 'roughly 10'.

### C-07: Maximum viscosity linear in relaxation time

**Claim (verbatim).** "The maximum value of extensional viscosity, ηE max measured in the EC pinching regime, is linearly correlated with λE ." (Fig. 4d caption, p. 9)

**Internal evidence.** Log-log fits to the tables give exponents 1.15 (0.5c*) and 0.94 (c*); the last three c* points are 110, 130, 120 Pa·s for 21, 25, 30 ms. In the EC regime ηE = 3λEΓ/(2R), so ηEmax ∝ λE whenever the last resolved radius is similar: the correlation is not an independent test.

**Literature.** Stelter et al. [73] not opened.

**Alternatives.** A common minimum radius.

**Standard practice.** State that the relation follows from the definition. (P-7, P-12)

**Strongest reading.** ηEmax rises roughly in proportion to λE.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d, Table 3
- **Would settle it:** Report the radius at which each ηEmax was read.
- **Summary:** Sublinear for c* (exponent about 0.94, saturating at high λE), and partly built in by the definition.

### C-08: Two orders of magnitude

**Claim (verbatim).** "At comparable shear viscosity, the two-order-of-magnitude variation in ηE max highlights how strongly stretched-chain size and dynamics control the terminal-stage pinching" (Sec. III, p. 8)

**Internal evidence.** Tables: 2.1 to 130 Pa·s overall (62 times), across two different viscosity levels; within a series 2.1-23 (11 times) and 5.5-130 (24 times).

**Literature.** None.

**Alternatives.** None: arithmetic.

**Standard practice.** Give the factor. (P-8)

**Strongest reading.** A variation of one to nearly two orders of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables 2, 3
- **Would settle it:** State the factors.
- **Summary:** The span is about 60 times across both series and 11-24 times within one series.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07
- Registry changes made in this phase: none
