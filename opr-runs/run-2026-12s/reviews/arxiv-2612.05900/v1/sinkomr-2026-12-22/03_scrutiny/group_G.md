# Group G: Dephasing lengths

### G-01: Choice of the 2D weak-localization formula

**Check.** W = 1 um, t = 56 nm (SI Table 1), l_phi about 110-345 nm. Sheet conductance normalisation is not stated (see B-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** For the 1 um bar, W > l_phi > t holds for the fitted values.

### G-02: WL coherence length and e-e dephasing

**Claim (verbatim).** "phase-coherence lengths approaching 200 nm at 1.6 K, following an approximate lφ ~T-0.5 dependence, consistent with electron–electron interactions being the dominant low-temperature dephasing mechanism" (Sec. 3.6, p. 16, Fig. 4e)

**Internal evidence.** Fig. 4e: 232, 345, 215, 218 nm at 1.6, 2, 3, 4 K; fitted T^-0.46. The scatter (2 K point) indicates uncertainties of tens of percent, none given. 2D electron-electron dephasing gives T^-0.5.

**Literature.** Ref 37 is the standard theory of this dephasing rate [C-037], unverified (record only).

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** l_phi of roughly 200-350 nm at the lowest temperatures, falling approximately as T^-0.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Error bars from the fits.
- **Summary:** The exponent agrees, but the plotted WL values are about 230 nm at 1.6 K and 345 nm at 2 K.

### G-03: UCF coherence length

**Claim (verbatim).** "Analysis of the UCF amplitudes yields systematically shorter phase-coherence lengths of approximately 100 nm at low temperature." (Sec. 3.6, p. 16; SI Eq. 7)

**Internal evidence.** SI Eq. 7 with dG_rms = 0.078 e^2/h, L = 800 nm, W = 1 um gives 115 nm, matching Fig. 4e. Combining independent l_phi squares in parallel (W/l_phi) and series (L/l_phi) gives dG ~ (e^2/h) l_phi W^1/2 / L^3/2 and, with the same 0.86, about 65 nm. Thermal averaging (L_T about 80 nm at 1.6 K, below l_phi) would raise the inferred value. The two corrections oppose; the number is uncertain by about a factor of two.

**Literature.** Ref 31 gives the (l_phi/L)^3/2 series scaling and the thermal-length interpolation [C-031].

**Alternatives.** None that changes the verdict.

**Standard practice.** Formula matched to geometry and temperature (P-7).

**Strongest reading.** UCF amplitude implies l_phi of order 100 nm, within about a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eq. 7; Fig. SI-4b; C-031
- **Would settle it:** Analysis with the finite-temperature 2D expression.
- **Summary:** The number follows from SI Eq. 7, which does not combine coherent segments as a 2D conductor should and ignores thermal averaging.

### G-04: Why UCF and WL lengths differ

**Claim (verbatim).** "The difference is expected because weak localization probes ensemble-averaged interference corrections, whereas UCF originate from sample-specific interference trajectories" (Sec. 3.6, p. 16)

**Internal evidence.** No calculation is offered. The difference could come from the amplitude formula (G-03), thermal averaging, or background subtraction.

**Literature.** Ref 42, which the paper cites elsewhere, finds WL and UCF phase-breaking rates in Si:P and Ge:P layers agree over 0.3-4.2 K [C-042].

Of the works cited with the sentence, ref 38 (ITO nanowires) reports semiquantitative agreement between UCF- and WL-derived lengths, with the UCF value slightly higher [C-038]; the abstract of ref 39 does not compare them [C-039]; ref 40 was not read [C-040].

**Alternatives.** Analysis-formula error and thermal smearing.

**Standard practice.** Show which assumption differs (P-5).

**Strongest reading.** The two analyses give different lengths.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-042; C-038; paper: SI Eq. 7
- **Would settle it:** Reanalysis including L_T and geometry; agreement would follow if these are the cause.
- **Summary:** Sample specificity does not by itself imply a shorter length, and two studies the paper cites report agreement. The conclusions do not rest on the explanation.

### G-05: Autocorrelation method agrees

**Claim (verbatim).** "auto-correlation function method30,41 which also yields values of approximately 100 nm (Fig. SI-4c), showing the two UCF relevant analyses result in similar values" (Sec. 3.6, p. 16)

**Internal evidence.** Fig. SI-4c: 117 to 101 nm from 1.6 to 6 K. Fig. 4e amplitude method: 112 to 45 nm. SI-S6 itself notes the autocorrelation length hardly depends on temperature. SI Eq. 8 as printed, l_phi = h/(e Bc), has units of area; a square root is missing.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The two methods agree at the lowest temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e; Fig. SI-4c
- **Would settle it:** Explain the temperature dependence mismatch.
- **Summary:** They agree near 1.6-2 K only; at 6 K they differ by a factor of about two.

### G-06: Electron-phonon contribution

**Claim (verbatim).** "thermal averaging and electron–phonon interactions likely contribute to the suppression of the conductance fluctuations36,43. This interpretation is consistent with the experimental observation that the conductance fluctuations become difficult to resolve above approximately 6 K" (Sec. 3.6, p. 17)

**Internal evidence.** The T^-0.78 exponent is that of dG_rms, converted linearly to l_phi by SI Eq. 7, so any thermal averaging appears as a steeper l_phi(T). Being "difficult to resolve above approximately 6 K" sits uneasily with UCF lengths plotted up to 10 K (Fig. 4e, SI-4b).

**Literature.** Ref 36 reports electron-phonon scattering as a secondary dephasing source in Bi2Te2Se [C-036], a different material.

**Alternatives.** Thermal averaging; noise floor.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The amplitude falls faster than the WL length implies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; Fig. SI-4b
- **Would settle it:** Fit including L_T(T); a residual would then need another mechanism.
- **Summary:** Thermal averaging alone can steepen the exponent; nothing isolates electron-phonon scattering below 10 K.

### G-07: Second device reproduces

**Claim (verbatim).** "Similar conductance fluctuations and comparable phase-coherence lengths are obtained from independently fabricated nano-Hall-bar devices (Fig. SI-4e,f)" (Sec. 3.6, p. 17)

**Internal evidence.** Fig. SI-4f: WL about 310 nm (up to 420 nm at 7 K) and UCF about 200 nm at 1.6 K, UCF falling as T^-1 (device 1: 232, 112 nm, T^-0.78). SI-S6 text gives WL T^-0.6 and an ACF T^-0.79, which do not match the panel (T^-0.44, UCF T^-1), and an average amplitude of 0.01 e^2/h where the panel shows about ten times that.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** A second device shows fluctuations of similar origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. SI-4e,f; SI-S6
- **Would settle it:** Correct the SI values and overlay both devices.
- **Summary:** Fluctuations recur, but the second device's lengths are about twice as long for UCF, with a different exponent.

### G-08: Coherence lengths of 100-200 nm

**Claim (verbatim).** "enables the observation of universal conductance fluctuations, with phase-coherence lengths of 100–200 nm" (Abstract; Sec. 3.6; Conclusion)

**Internal evidence.** Fig. 4e UCF: 112 nm at 1.6 K falling to 28 nm at 10 K; WL 110-345 nm. Device 2: UCF 25-200 nm, WL 100-420 nm. No temperature or uncertainty is attached to the range. The abstract and conclusion state it for the UCF observation, and the UCF values at 1.6 K are 112 nm (Fig. 4e) and about 200 nm (Fig. SI-4f). The same range applied to WL in Sec. 3.6 is judged under G-09.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** State method, temperature and uncertainty (P-4).

**Strongest reading.** UCF-derived lengths of about 100-200 nm at 1.6-2 K, falling to about 30 nm at 10 K, subject to the factor-of-two uncertainty of SI Eq. 7 (G-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two devices give UCF lengths of about 110 and 200 nm at base temperature; the abstract omits that they fall on warming.

### G-09: WL and UCF consistent

**Claim (verbatim).** "Weak-localization and UCF analyses yield consistent coherence scales, indicating that mesoscopic interference survives on technologically relevant length scales" (Conclusion, p. 18)

**Internal evidence.** Fig. 4e ratios WL/UCF: 2.1 at 1.6 K, about 3.5 at 2 K, about 4 at 10 K, with different exponents (-0.46, -0.78). The second device agrees better (about 1.5 at 1.6 K). Sec. 3.6 says both methods give 100-200 nm, but WL gives about 230-345 nm at 1.6-2 K.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Agreement within stated uncertainties (P-4).

**Strongest reading.** Both methods give lengths of order 100 nm or more at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** Reanalysis as in G-03.
- **Summary:** In the main device the two methods differ by a factor of 2-4: the same order of magnitude, not agreement.

### G-10: Comparable to other mesoscopic systems

**Claim (verbatim).** "These coherence lengths are comparable to those reported for established group-IV and III–V mesoscopic semiconductor systems under similar experimental conditions14,40,42" (Sec. 3.6, p. 17)

**Internal evidence.** No values are quoted for comparison.

**Literature.** Ref 14 extracts l_phi from UCF in InAs nanowires and ref 42 compares dephasing rates in Si:P and Ge:P layers; neither abstract gives lengths [C-014] [C-042]. Ref 40 concerns multilayer graphene (record only, unverified) [C-040].

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-014; C-042
- **Would settle it:** A table of the cited lengths with temperatures.
- **Summary:** The abstracts reached give no lengths, and one cited system is graphene, not the stated class under matched conditions.

## Group G summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
