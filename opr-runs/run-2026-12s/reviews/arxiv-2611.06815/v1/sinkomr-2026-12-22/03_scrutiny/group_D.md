# Group D

### D-01: Percolation fit with t = 1.31

**Claim (verbatim).** "Excellent agreement is obtained across approximately one decade in (ns − nc ), with an extracted exponent t = 1.31 and coefficient of determination R2 = 0.993."

**Internal evidence.** I extracted the 26 points of Fig. 4(b) from the PDF's vector paths. With nc = 5.57 x 10^12 the fit gives t = 1.306, R^2 = 0.993 (0.992 for ns - nc < 10^13), reproducing the paper. Residuals in log σ are systematically curved and the local slope runs from 0.7 to 1.5 to 1.15. The data reach ns about 2.9 nc (2.6 n at 1.4 V). No uncertainty on t.

**Literature.** [15] fits low-density data (up to about 2-3 nc) with nc free and quotes δ = 1.4 ± 0.1 and 1.5 ± 0.1 [C-001]. The range in nc units is similar here; the difference is the free threshold.

**Alternatives.** Any smooth, roughly linear σ(n) gives high R^2 on a log-log plot after subtracting a suitable offset: with nc from 3.1 to 5.9 x 10^12, R^2 stays above 0.96 while t goes from 2.5 to 1.06.

**Standard practice.** Exponent quoted with uncertainty and tested against window and threshold (P-8, P-17).

**Strongest reading.** A power law with offset 5.57 x 10^12 and t = 1.31 approximates the 6 K data; it is one of a family of fits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), S5; C-001
- **Would settle it:** The fit with t and nc free and unbounded, their covariance, and its stability as the window narrows toward threshold.
- **Summary:** The numbers reproduce, but the fit does not determine t: it follows the chosen nc.

### D-02: Agreement with 4/3

**Claim (verbatim).** "The extracted exponent is in close agreement with the theoretical twodimensional percolation value of 4/3"

**Internal evidence.** t depends on nc: on the Fig. 4(b) data, nc = 0.80, 0.85, 0.90, 0.93 x n(1.4 V) give t = 1.62, 1.47, 1.31, 1.19. At the best-R^2 value in the stated window (nc about 4.8 x 10^12), t is about 1.7.

**Literature.** 4/3 is the 2D correlation-length exponent ν; high-precision simulation gives the 2D conductivity exponent t = 1.310 ± 0.001 [C-002]. [15] also quotes 4/3 [C-001]; [33] was not opened [C-009].

**Alternatives.** The reported 1.31 matches the correct value 1.310 even better than 4/3 ([16] quotes the same figure [C-003]). That does not rescue the claim: the agreement follows from where the scan floor places nc.

**Standard practice.** Exponent compared only when the fit constrains it (P-17, P-18).

**Strongest reading.** One choice of nc yields an exponent near the percolation value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), S5; C-002; C-003
- **Would settle it:** A threshold determined independently of the scaling fit, then a near-threshold fit for t.
- **Summary:** The matching exponent is set by the choice of nc, which the data do not fix.

### D-03: Scaling as independent validation of VMIT

**Claim (verbatim).** "The conductivity scaling therefore provides an independent validation of the transition voltage identified through the Ea → 0 condition."

**Internal evidence.** S5 scans nc over 0.90 ns,min to 0.99 ns,max with fitting on the metallic side. ns,min is the density at VMIT, 6.19 x 10^12, so the floor is 5.57 x 10^12, the reported value. I reproduce the 6 K curve of Fig. S6 by setting nc = 0.90 n(VMIT) at each assumed VMIT: t = 1.31, 1.21, 1.11, 1.02, 0.94, 0.87 at 1.40-1.65 V (Fig. S6: 1.31, 1.20, 1.11, 1.02, 0.94, 0.88). So t = 4/3 near 1.4 V reflects the factor 0.90.

**Literature.** Not needed.

**Alternatives.** With another floor (0.85 or 0.93) the 'best' VMIT would move. The test therefore cannot select VMIT.

**Standard practice.** A validation must not take its answer from the quantity validated, and a parameter at a scan limit must be reported (P-8, P-17).

**Strongest reading.** The scaling fit is not evidence for or against VMIT = 1.4 V.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S5, Figs. 4(b), S6
- **Would settle it:** Repeat Fig. S6 with nc optimized without a floor tied to VMIT.
- **Summary:** The fitted nc sits on a scan floor of 0.90 n(VMIT), so the fit inherits VMIT and cannot validate it.

### D-04: Fitted critical density

**Claim (verbatim).** "The scaling fits yield critical densities near nc ≈ 5.57 × 1012 cm−2"

**Internal evidence.** 5.57 x 10^12 = 0.90 x 6.19 x 10^12, the lower end of the S5 scan, and is identical at 6, 10, 15 and 20 K. R^2 rises below this floor: 0.992 at 5.57, 0.998 at 4.95 (window ns - nc < 10^13). S5 mentions dependence on the allowed range but not that the value is at its limit.

**Literature.** Not needed.

**Alternatives.** The value is the constraint, not an optimum of the data.

**Standard practice.** A fitted parameter at a bound is not a measurement (P-17).

**Strongest reading.** No critical density is determined by the scaling fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S5, Figs. 4(b), S5
- **Would settle it:** Fit with the floor removed, reporting nc, t and uncertainties.
- **Summary:** The reported nc is the lower limit of the scan, not a fitted value.

### D-05: Discrepancy of the two densities is expected

**Claim (verbatim).** "this discrepancy is expected given the sensitivity of conductivity-scaling parameters to fitting window and model assumptions"

**Internal evidence.** The fitted 5.57 and Hall-extrapolated 6.18 x 10^12 differ by exactly the 0.90 floor (D-04). S5 does say the parameters depend on the window and on the allowed range of candidate densities, and that the fit is not a standalone determination of nc.

**Literature.** Not needed.

**Alternatives.** The allowed range is a fitting assumption, so the sentence is true in a narrow sense; the difference is imposed by it.

**Standard practice.** Explain a discrepancy from the actual cause (P-7).

**Strongest reading.** The difference comes from a fitting assumption, specifically the scan floor. It is not a small residual uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S5, p. 5
- **Would settle it:** State the floor and refit without it.
- **Summary:** The difference does come from a fitting assumption, but specifically from the scan floor, which the paper should state.

### D-06: Exponent moves away from 4/3 as VMIT changes

**Check.** The sentence concerns the 6 K fit. In Fig. S6 (1.15-1.65 V) every other 6 K point is farther from 4/3 than the 1.4 V one, although below 1.25 V the curve turns back (1.43 at 1.2 V). It does not hold at all temperatures (15 and 20 K, see D-07). Its evidential use is judged in D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True of the 6 K curve in Fig. S6; not of the 15 and 20 K curves.

### D-07: Robustness across low temperatures

**Claim (verbatim).** "The persistence of good scaling behavior across the lowest measured temperatures demonstrates that the conclusions drawn from the 6 K scaling analysis presented in the main text are robust."

**Internal evidence.** Fig. S5: t = 1.31, 1.28, 1.23, 1.19 at 6-20 K with R^2 0.992-0.986, all with nc = 5.57 x 10^12, the floor. Curved residuals are visible in all four panels. In Fig. S6 the value closest to 4/3 is at 1.35 V for 15 K (1.34, against 1.24 at 1.4 V) and at 1.30 V for 20 K (1.38, against 1.20), and at 10 K 1.15 V does as well as 1.4 V. The test that picks 1.4 V at 6 K does not repeat.

**Literature.** [15] also finds temperature dependence of the fitted exponent below and above 0.2 K [C-001].

**Alternatives.** Four temperatures sharing one imposed nc do not test robustness to the choice that controls t.

**Standard practice.** Robustness tests vary the influential parameter (P-8).

**Strongest reading.** Under the same constraint, t varies by 0.12 between 6 and 20 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Figs. S5, S6
- **Would settle it:** Unconstrained fits at each temperature.
- **Summary:** The repeated fits share the same imposed nc, and at 15 and 20 K Fig. S6 no longer favours 1.4 V.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
