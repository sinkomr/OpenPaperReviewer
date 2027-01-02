# Phase 3: Group B: Two-carrier analysis and sample comparison

### B-01: Low-field Hall coefficient drop

**Claim (verbatim).** "In Fig. 2f, ρxy /B drops from 800 Ω/T to 400 Ω/T as the magnetic field increases from 0 to 1 T." (p.2, Fig. 2f)

**Internal evidence.** Read from Fig. 2f: about 800 Ohm/T near zero field (noisy), 340 ± 10 Ohm/T at 1 T, 180 at 5 T. Fig. 2e gives rho_xy(1 T) about 0.34 kOhm, consistent with 340.

**Strongest reading.** rho_xy/B falls by more than half between 0 and 1 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f; paper: Fig. 4b
- **Would settle it:** Quote the value at 1 T, or the field at which 400 Ohm/T is reached (about 0.7 T).
- **Summary:** At 1 T the plotted value is about 340 Ohm/T, not 400.

### B-02: Two-carrier fit fails over the full range

**Claim (verbatim).** "It turns out that the data can only be well-fitted within limited ranges of magnetic fields." (p.3, Fig. 2d-f)

**Internal evidence.** The red and blue curves are reproduced here from Fig. 3 parameters to within the line width. Refits of the digitized 60 K data over 0.4 to 5 T with two carriers leave rms residuals of 16 to 65 Ohm in rho_xx and 16 to 28 Ohm/T in rho_xy/B depending on weighting: closer than the red curve, but with visible systematic misfit.

**Strongest reading.** As written for a two-carrier model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-f
- **Summary:** Plotted fits and an independent refit both show that two constant-mobility carriers cannot follow both curves over 0 to 5 T.

### B-03: Fit functional

**Claim (verbatim).** "To address this issue, we minimize the functional:" (p.3, Eq. (2))

**Internal evidence.** Eq. (2) as printed multiplies the squared rho_xx residual by the squared rho_xy residual over B_i. The text says B_r weights the Hall data so that the two contributions are about equal, which implies a sum with B_r. The value of B_r is not given.

**Standard practice.** The objective function and weights must be stated to reproduce a fit (P-4).

**Strongest reading.** A weighted simultaneous least-squares fit was done.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Would settle it:** Print the correct functional and the B_r values.
- **Summary:** The printed functional is a product of the two squared residuals and omits the weight B_r described in the text.

### B-04: Low-field mobility near 20000

**Claim (verbatim).** "The low-field mobility for one group of carriers is approximately 20000 cm2 /Vs" (p.3, Fig. 3b)

**Internal evidence.** Fig. 3b, 0-1 T, 60 K: mu1 = 19.5e3, n1 = 3.9e10 cm^-2, n2 = 4.7e12, mu2 = 660. Evaluating Eq. (1) with these reproduces the blue curve of Fig. 2d,f. This is a fit parameter at one temperature, without uncertainty (P-2); its physical meaning is judged in E-01.

**Strongest reading.** As written: a fit value of a two-carrier model in the low-field window.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 2d-f
- **Summary:** The 0-1 T two-carrier fit at 60 K gives 19500 and reproduces the plotted curve.

### B-05: High-field mobility 5 to 8 times lower

**Claim (verbatim).** "whereas at high magnetic fields, the mobility is 5-8 times lower" (p.3)

**Internal evidence.** At 60 K Fig. 3b gives mu1 = 19.5e3 (0-1 T) and 5.5e3 (2.5-5 T), a ratio of 3.5. Below 25 K the 2.5-5 T fit gives the larger mu1 (about 9.8e3 against 5.7e3 at 12 K), and also at 200 K against the 0-5 T fit.

The Fig. 3 high-field parameters at 60 K (n1 3.4e11, mu1 5.5e3, n2 5.6e12, mu2 375) give rho_xx(0) = 1.57 kOhm and rho_xy/B(0) = 0.44 kOhm/T, but the green curve of Fig. 2d,f starts at 2.00 and 0.24. A fit to the green curve itself gives n1 3.9e11, mu1 2.8e3, n2 5.8e12, mu2 350, which implies a ratio of 7. So the text agrees with the Fig. 2 curve and Fig. 3b does not.

**Strongest reading.** In the Fig. 2 high-field fit at 60 K the leading mobility is about 7 times lower than in the low-field fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. 2d-f
- **Would settle it:** Release the fit parameters and redo Fig. 3 from them.
- **Summary:** Fig. 3b gives 3.5 times at 60 K and the opposite ordering below 25 K; the plotted high-field curve needs different parameters.

### B-06: Mobility rises on cooling above 20000

**Claim (verbatim).** "The mobility tends to increase as the temperature decreases, exceeding 20,000 cm2 /Vs below 50 K." (Introduction, p.2)

**Internal evidence.** Flake (Fig. 3b, 0-1 T): 19.5e3 at 60 K, 11e3 at 40 K, about 5.7e3 at 2-25 K. Crystal 3.2 um (Fig. S6b, 0-1 T): 17.8e3 at 50 K, 11e3 below 20 K. Neither reaches 20000 below 50 K, and both decrease on further cooling. No 70 um fit is shown.

**Strongest reading.** Low-field two-carrier mobility peaks at about 18000 to 20000 near 50 to 60 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. S6b
- **Would settle it:** State the sample and temperature at which more than 20000 was obtained.
- **Summary:** No plotted value below 50 K exceeds about 18000, and the flake mobility falls on cooling below 60 K.

### B-07: Low-mobility density grows above 100 K

**Claim (verbatim).** "the n2 values (see Fig. 1c) clearly demonstrate growth with temperature above 100 K, signifying their bulk nature" (p.3-4, Fig. 3c)

**Internal evidence.** Growth is clear in the flake and larger in the 3.2 um crystal, as expected for activated bulk carriers. The figure reference should be Fig. 3c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Fig. S6c
- **Summary:** n2 rises from about 5e12 at 100 K to 2e13 at 300 K in every fit window.

### B-08: Bulk crystal gives quantitatively similar results

**Claim (verbatim).** "quantitatively similar results for the bulk crystal, where the top and bottom surfaces are equivalent (see Fig. S2 in the Supplementary Information)" (p.4)

**Internal evidence.** At about 2 K, 0-5 T (crystal against flake): n1 1.3e11 against 6.5e11 cm^-2; n2 1.2e12 against 8e12; mu1 9.5e3 against 4.2e3; mu2 1.1e3 against 0.4e3. The appendix notes only the difference in n2 at high temperature. No fit of the 70 um crystal is shown.

**Defence.** The peak 0-1 T high mobility does agree (17.8e3 at 50 K against 19.5e3 at 60 K). The sentence is used about the second, low-mobility group, whose n2 and mu2 differ by factors of about 3 to 7 at 2 K.

**Alternatives.** Different parts of the parent crystal, and Ga-beam processing of the flake, which the paper mentions for rho(T).

**Strongest reading.** The 3.2 um crystal shows the same qualitative features and a high-mobility component of the same order.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6; paper: Fig. 3
- **Would settle it:** Fits for all three samples side by side.
- **Summary:** Fitted densities and mobilities differ between the 3.2 um crystal and the flake by factors of about 2 to 7 at 2 K.

### B-09: Similarity identifies surface nature

**Claim (verbatim).** "The similarity of the results obtained on crystals and thin flakes at low temperatures clearly identifies the surface nature of the observed features." (Introduction, p.2)

**Internal evidence.** Positive magnetoresistance and nonlinear Hall effect appear in all samples. Sheet quantities do not scale in a simple way with thickness, which favours a surface contribution. But the fitted parameters differ by factors of about 2 to 7 (B-08), the 70 um Hall curves differ in shape (B-10), and one device per thickness is measured.

**Alternatives.** Any inhomogeneity or multi-band mechanism present in both thicknesses would give the same qualitative features.

**Standard practice.** Angle dependence or a systematic thickness series (P-3, P-7).

**Strongest reading.** The features persist from 200 nm to tens of micrometres, which is consistent with a dominant surface origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; paper: Fig. S6
- **Would settle it:** Tilted-field measurements showing dependence on the perpendicular field only.
- **Summary:** Only qualitative similarity is shown; magnitudes differ and one crystal differs in shape.

### B-10: Bulk Hall coefficient resembles flake

**Claim (verbatim).** "At low temperatures, the Hall coefficient has a peak at zero field and a smooth behavior, also similar to the curves in Fig. 2c of the main text." (Appendix A)

**Internal evidence.** Fig. S5c (3.2 um) matches the description. Fig. S5f (70 um) has rho_xy/B rising from its zero-field value to a maximum near 0.5 T, with structure between 2.5 and 5 T; Fig. S5e shows non-monotonic rho_xy at 4 and 8 K. Separately, rho_xx(0) of the 70 um crystal is about 0.34 kOhm in Fig. S5d and 0.58 kOhm at the lowest temperatures of Fig. 1c; the difference is not explained.

**Strongest reading.** The description holds for the 3.2 um crystal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5e,f
- **Would settle it:** Explain the 70 um curves and the resistivity difference.
- **Summary:** The 70 um crystal curves rise from zero field to a maximum near 0.5 T and are not smooth at high field.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
