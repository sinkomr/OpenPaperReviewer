# Scrutiny, group C: Size distributions

### C-01: time- and mass-independent scaling function

**Claim (verbatim).** "the temporal evolution of the droplet size distribution obeys a time- and mass-independent scaling function" (Conclusion, p. 7)

**Internal evidence.** Fig. 3B shows time collapse for three runs at 60, 225 and 900 min. Fig. 3C shows all ten runs on one curve after division by phi_v A Lz, at 900 min. Fig. S4D shows coacervates at six times. The coefficient of variation of R/<R>, from the Fig. 3A data, is 0.22 to 0.26 for the eight curves read.

**Literature.** Self-similar distributions are expected from Smoluchowski theory with a homogeneous kernel.

**Alternatives.** Log axes and scatter of a factor of 2 to 3 in the tails limit how small a drift could be seen; no quantitative collapse test is given.

**Standard practice.** A distance measure between distributions would make the test quantitative (optional).

**Strongest reading.** As claimed, within the scatter shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3B, 3C, S4D
- **Summary:** Three runs collapse over three times and ten runs collapse at 900 min.

### C-02: collapse across all times for all conditions

**Check.** The Fig. 3 caption says the time point of panel C is 900 min. Time collapse is shown only in Fig. 3B, for three of the ten runs at three times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption
- **Would settle it:** Fig. 3C with all times overlaid.
- **Summary:** Fig. 3C shows one time, 900 min, not all times.

### C-03: near-symmetric, unlike positively skewed 3D

**Claim (verbatim).** "the droplet-size distribution becomes nearly symmetric, in contrast to the positively skewed distribution predicted for the classical 3D theory." (Abstract)

**Internal evidence.** Moments of the vector curves of Fig. 3C, taken in R/<R>: Smoluchowski 3D-3D has coefficient of variation (CV) 0.34 and skewness +0.26; Smoluchowski 2D-3D has CV 0.23 and skewness +0.27; the simulations have skewness +0.16 (3D) and +0.04 (2D). A mean-field Monte Carlo made for this review gives CV 0.34, skewness about 0.27 for the 3D Brownian kernel and CV 0.22, skewness 0.2 to 0.3 for the 2D kernel with gamma = 2.2. The measured distributions (Fig. 3A data, eight curves) have skewness -0.15 to -0.73 and CV 0.22 to 0.26; the ten runs of Fig. 3C give -0.14 to -0.46. The experiment is therefore no closer to zero skewness than the 3D prediction; it is narrower and leans the other way.

**Literature.** No outside source is needed: the comparison is between curves in the paper.

**Alternatives.** The experimental negative skew could come from the detection of small droplets or the threshold radius; it is not discussed. On the log axis of Fig. 3C the 3D curve looks broad on both sides.

**Standard practice.** A claim about symmetry should report skewness with an uncertainty (P-2).

**Strongest reading.** The measured distribution is distinctly narrower than the classical 3D prediction (CV about 0.23 against 0.34) and agrees in width with the 2D-3D calculation. That is established. The contrast in symmetry is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3A, 3C
- **Would settle it:** Tabulated skewness and CV of data, 2D-3D and 3D-3D distributions.
- **Summary:** The paper's 3D and 2D-3D curves have equal skewness; what differs is width.

### C-04: 3D strongly skewed, 2D-3D low skew

**Claim (verbatim).** "While the 3D-3D case is strongly positively skewed, the 2D-3D case exhibits a nearly Gaussian profile with low skewness" (Results, p. 6)

**Internal evidence.** From the plotted curves, skewness in R/<R> is +0.26 for Smoluchowski 3D-3D and +0.27 for Smoluchowski 2D-3D. A mean-field Monte Carlo made for this review gives about 0.27 for 3D and 0.2 to 0.3 for 2D-3D with gamma from 1 to 2.2. Neither case is strongly skewed, and they are not separated by skewness. The simulation curves do differ a little (+0.16 against +0.04).

**Literature.** No outside source is needed.

**Alternatives.** Skewness in droplet volume is large and positive for both kernels; the paper plots radius, so the radius moments are the relevant ones.

**Standard practice.** Quote the moments (P-2).

**Strongest reading.** The 3D distribution is about 1.5 times wider than the 2D-3D one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Would settle it:** The skewness values the authors computed, and in which variable.
- **Summary:** Plotted Smoluchowski curves give skewness +0.26 (3D) and +0.27 (2D-3D).

### C-05: 2D-3D agrees better than 3D-3D

**Claim (verbatim).** "These results show excellent agreement with the experimental data, notably outperforming the standard 3D-3D collision-coalescence model" (Results, p. 6)

**Internal evidence.** Experimental CV of R/<R> is 0.22 to 0.26; 2D-3D Smoluchowski 0.23, 3D-3D 0.34. The visual separation in Fig. 3C is large. Model amplitudes are rescaled to the data peak, as Methods says, so only shape is tested.

**Literature.** No outside source is needed.

**Alternatives.** Ripening gives a different, negatively skewed and mass-dependent shape; mass independence argues against it.

**Standard practice.** The comparison changes gamma and dimension together; Fig. S5 (2D, gamma = 1) shows that gamma = 1 in 2D already fits much better than 3D.

**Strongest reading.** As claimed, for shape and width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Summary:** Data width matches 2D-3D (CV 0.23) and not 3D-3D (0.34).

### C-06: best-fit gamma of 2.2

**Check.** Fig. S5: RSS is about 0.160 at gamma = 1, 0.131 at the minimum and 0.150 at 3, evaluated only for R/<R> between about 0.55 and 1.45, which leaves out the tails where the curves differ most. 2.2 is the minimum of this statistic; without an interval the data do not pin gamma to better than about 1.5 to 3 by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** A bootstrap interval on gamma, including the tails.
- **Summary:** The minimum is shallow and no interval is given.

### C-07: radius axis of Fig. 3A

**Claim (verbatim).** "Distribution of droplet radii 𝜌(𝑅, 𝑡)." (Fig. 3A caption and axis (R [um]), p. 4)

**Internal evidence.** The mean radius of each Fig. 3A distribution (vector data) is 1.515 to 1.519 times <R> of the same run and time in Fig. 2A: 7.03 against 4.64 um (run 0.018,30, 60 min), 19.69 against 12.96 um (0.025,127, 900 min), 29.56 against 19.49 um (0.082,127, 225 min). SI S2 gives 0.66 um per pixel and 1/0.66 = 1.515. The integral of rho over that axis also equals the number of droplets in the field, N times the image area. Fig. 2A agrees with phi_v in the legends and with the radii of Fig. 5.

**Literature.** No outside source is needed.

**Alternatives.** A different definition of radius could not give one constant factor equal to the inverse pixel size.

**Standard practice.** Axis units must match (P-3).

**Strongest reading.** Fig. 3A shows radii in pixels. Fig. 3B is unaffected in R/<R>; its ordinate and the normalization of Fig. 3C carry the pixel unit and should be checked. Shapes and collapse are unchanged, so this is a correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2A, 3A; SI S2
- **Would settle it:** Corrected axis, and a check of the units in Figs. 3B and 3C.
- **Summary:** Radii are 1.515 times those of Fig. 2A, that is 1/0.66: pixels labelled um.

### C-08: printed scaling function

**Claim (verbatim).** "The approximate closed-form of the scaling function 𝑓 that follows the asymptotic behavior of the Smoluchowski equation" (Materials and Methods, p. 8)

**Internal evidence.** With f(z) = (Wz)^(gamma+2) exp(-Wz) the mean of z is (gamma+3)/W, not 1, for the stated W = Gamma(gamma/3+4/3)/Gamma(gamma/3+1). With exp[-(Wz)^3] the mean is exactly 1, so a cube was evidently dropped. Even then, at gamma = 2 the form gives f(0.5)/f(1) = 0.21 and f(1.7)/f(1) = 0.041, while the plotted black curve has 0.10 and 0.014; the curve is matched by z^6.3 exp(-(1.41 z)^2.65).

**Literature.** [53] is cited for the form; its equations are images that could not be read [C-013]. [52] was not reached [C-012].

**Alternatives.** A plotting variant with another gamma could give the curve; the paper states gamma = 2.

**Standard practice.** State the plotted expression exactly.

**Strongest reading.** The black curve still tracks the data; the formula and the curve need to be reconciled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 8; Fig. 3C
- **Would settle it:** The exact expression and parameters used for the black curves of Figs. 3C and S4D.
- **Summary:** As printed the form does not have unit mean with the stated W and is not the plotted curve.

### C-09: first demonstration of collapse across volume fractions

**Claim (verbatim).** "our work marks the first time that the collapse of radius distributions has been confirmed across a wide range of droplet volume fractions" (Results, p. 4)

**Internal evidence.** Asserted, with "to our knowledge".

**Literature.** Searches in this run found no earlier study of droplet coalescence showing this across volume fractions, but dynamic scaling across coverage has a long history in breath-figure and ripening studies, which were not searched systematically.

**Alternatives.** Not applicable.

**Standard practice.** A priority claim needs a systematic search.

**Strongest reading.** New to the condensate examples the paper cites.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Would settle it:** A systematic search of the droplet-pattern literature.
- **Summary:** A priority claim over a large literature cannot be settled by this review's searches.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
