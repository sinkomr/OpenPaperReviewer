# Group B: Data and Fourier analysis

### B-01: Onset of voltage with field

**Claim (verbatim).** "It is seen that in magnetic fields |B| < 3 T, with electric currents up to j = 0.6 mA, the voltage across the Hall contacts is not fixed." (Sec. 4.1, p.8)

**Internal evidence.** Fig. 3 starts at -3 T, which is flat on its scale. The text also attributes the onset to depinning, citing [31], [32].

**Literature.** [31] and [32] are Russian-language items, one in press, not available.

**Alternatives.** An instrument noise floor would look the same.

**Standard practice.** The noise floor is not stated (P-2).

**Strongest reading.** At -3 T the voltage is below 1 mV.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Plot the curves below 3 T.
- **Summary:** No curve below 3 T is shown; the evidence is in references that could not be obtained.

### B-02: Jump amplitude versus field

**Claim (verbatim).** "In the current-voltage characteristics on Hall contacts in a constant magnetic field, we observe resonant current jumps, the amplitude of which increases with increasing field B" (Sec. 4.1, p.8)

**Internal evidence.** Read from Fig. 3 at negative j: at -5 T the trace swings by about 10 mV (near -28, -40, -29 mV); at -4.5 T by about 7 mV; at -9 T by about 2 to 4 mV. Amplitude grows from 3 to 5 T and falls at 9 T.

**Literature.** A Fiske step amplitude should oscillate with B at period Phi0/Ls, not grow monotonically [C-002], [C-007].

**Alternatives.** Noise or instability growing with dissipated power would give growth with voltage.

**Standard practice.** No amplitude is extracted (P-11).

**Strongest reading.** Structure is larger at 4.5 and 5 T than at 3 to 3.5 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** A plot of rms residual after a common background fit against B.
- **Summary:** In Fig. 3 the jumps at -9 T are smaller than at -5 T and -4.5 T.

### B-03: Clearly defined oscillations

**Claim (verbatim).** "In the flux-flow regime, the dependencies Uy(j) show clearly defined oscillations" (Conclusions, p.14)

**Internal evidence.** Figs. 3 and 4 show irregular point-to-point structure on a rising background. Each curve is one trace of about 31 points at 0.0196 mA spacing; no repeat or error bar is shown. My check: I digitized Fig. 4b (-3 T; six j+ points hidden under other markers read by eye), subtracted a polynomial of degree 2 to 4 over 0.08 to 0.59 mA and took the Fourier transform. Residual rms is 0.05 to 0.07 mV. Fisher g-test for one periodic component against white noise: j- p = 0.47 to 0.96; j+ p = 0.08 to 0.80, depending on degree and first point. The strongest j+ component is near 1.7e-4 A, which is not among the five listed periods. The test has little power against several weak components, so it does not show that no periodicity exists.

**Literature.** Periodic Fiske series in small stacks are equidistant and visible by eye [C-001].

**Alternatives.** Voltage noise, vortex-motion noise, contact fluctuations and self-heating give irregular structure; nothing in the paper excludes them.

**Standard practice.** Missing: repeat sweeps, a noise floor, a null measurement (P-3, P-8).

**Strongest reading.** The curves carry irregular structure larger than the smooth background. Its periodicity and reproducibility are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, A2-A4
- **Would settle it:** Repeated sweeps at each field showing the same structure at the same j.
- **Summary:** Point-to-point structure is visible, but no periodicity is shown to stand above noise.

### B-04: Five discrete periods

**Claim (verbatim).** "It is important that we observe a very limited set of periods ∆j± (five values)" (Sec. 4.1, p.9)

**Internal evidence.** Five values: 4.25, 5.1, 6.4, 8.5, 12.7 (x1e-5 A). Arithmetic: 0.51/12 = 0.0425, 0.51/10 = 0.0510, 0.51/8 = 0.0638, 0.51/6 = 0.0850, 0.51/4 = 0.1275 mA. All five match to rounding. A record of length W has Fourier frequencies k/W, and the analysed records are about 0.49 to 0.51 mA long. The plotted Fig. A4 insets have a frequency step of 2.04 mA^-1 (1/0.49 mA). Each listed value is 4% longer than the reciprocal of one of the inset frequencies 8.2 to 24.5 mA^-1, and matches a 1.96 mA^-1 grid (hypothesis: a 0.51 mA record). The j- maxima near 8 and 20 mA^-1 agree with the 12.7 and 5.1 listed for j- at 3 T, but the highest j- peak (near 12) is not listed, and the j+ entry (12.7) has no maximum in the j+ inset, whose maxima are near 4, 16 and 24 mA^-1.

**Literature.** No source needed: this is sampling arithmetic.

**Alternatives.** Noise gives spectra with several maxima at arbitrary bins; the coarse grid limits how many distinct values can appear. The data spacing puts Nyquist at 25.6 mA^-1, so maxima near or above it come from the interpolation.

**Standard practice.** Window, padding, peak rule and threshold are not stated (P-5, P-8). Periods of 2.2 to 6.5 samples each are analysed (P-9).

**Strongest reading.** The listed values are approximately reciprocals of spectral bins, and some match maxima in the one example shown. That these maxima exceed noise, or are five physical periods, is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 2, Figs. A4, 5
- **Would settle it:** Publish all spectra with resolution, peak rule and a noise threshold, from repeated sweeps.
- **Summary:** The five values are 0.51 mA divided by 4, 6, 8, 10, 12, no peak criterion or noise test is given, and the example spectra do not reproduce the tabulated peak list.

### B-05: Field independence of the periods

**Claim (verbatim).** "with a set of periods that are independent on the magnetic field strength." (Conclusions, p.14)

**Internal evidence.** Fig. 5 shows each value present at some fields and absent at others, differently for j+ and j-. The paper itself calls them "randomly distributed in a set of different B". No single period appears in all twelve spectra.

**Literature.** Field-independent step voltage is a property of Fiske steps [C-002]; this claim is about current periods, see C-04.

**Alternatives.** Drawing from the same few Fourier bins at every field gives the same "set" whatever the field.

**Standard practice.** No null or repeat (P-8).

**Strongest reading.** The listed values show no systematic trend with B.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Table 3, Fig. 5
- **Would settle it:** The same peaks, above a stated threshold, at every field and in repeated sweeps.
- **Summary:** The values that recur across fields are grid-like numbers without a noise test, and most appear only at some fields and one current sign.

### B-06: Fig. 5 reproduces Table 3

**Claim (verbatim).** "In Fig.5. the same information is presented in the form of a graph, which shows the values of the periods" (Sec. 4.1, p.11)

**Internal evidence.** At 3 T Fig. 5 puts 5.1 on j+, Table 3 lists SL under j-. At 3.5 and 4 T Fig. 5 puts 4.25 (N,1) on j+, Table 3 lists (N,3), which is the 12.7 value. Rows 4.5, 5 and 9 T agree.

**Alternatives.** Typing errors in Table 3 would explain it.

**Strongest reading.** The two agree for three of six fields.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3, Fig. 5
- **Would settle it:** Publish the peak list per field and sign.
- **Summary:** Fig. 5 and Table 3 disagree at 3, 3.5 and 4 T.

### B-07: Self-consistency by inverse transform

**Claim (verbatim).** "from which the self-consistency of the experimental data processing performed can be seen." (Appendix 2, p.21)

**Internal evidence.** IFFT1 and IFFT2 are inverses of two disjoint parts of one spectrum. Their sum is the inverse of the whole, which is the input, apart from the bins set to zero.

**Literature.** Linearity of the Fourier transform.

**Alternatives.** Pure noise would reconstruct equally well.

**Standard practice.** Robustness to the hand-chosen "monotonous part" is not tested (P-5).

**Strongest reading.** The paper claims only self-consistency of the processing (App. 2, p.21), and the reconstruction does show that the transform pair was computed consistently. It does not verify the periods, and no conclusion of the paper cites it as evidence for them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. A4
- **Would settle it:** Test processing on repeated sweeps, varied background and synthetic noise.
- **Summary:** The reconstruction shows computational consistency only; a split spectrum returns its input by construction, so it verifies nothing about the periods.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
