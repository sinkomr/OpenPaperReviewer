# Group B: conduction-band regime and transport analysis

### B-01: Hall resistance linear at low field

**Claim (verbatim).** "the dependence Rxy(B) is linear when B < (0.3–0.4) T" (p. 2, Fig. 4(a))

**Internal evidence.** Slopes read from Fig. 4(a) at 400 dpi give the same density (within about 2 %) at 0.1, 0.3 and 0.6 T for labels 1.75–4.0 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Digitized slopes are constant to about 2 % up to 0.6 T.

### B-02: beats and two peaks at positive gate voltage

**Claim (verbatim).** "Fig. 4(b) shows that above Vg ≃ 1.5 V, the oscillations develop a complex shape due to the onset of beats. Accordingly, two peaks emerge in the Fourier spectra" (p. 2, Fig. 4(b,c))

**Internal evidence.** Fig. 4(c) shows one peak at the label 1.25 V and two from 1.75 V. The Hall slopes digitized from Fig. 4(a) give n = 1.87, 2.12, 2.63, 3.15, 3.66, 4.14 (±0.03)×10^11 cm^-2 for labels 1.75, 2.0, 2.5, 3.0, 3.5, 4.0 V. Fig. 3 plots the same densities at 1.5, 1.75, 2.25, 2.75, 3.25, 3.75 V. The FFT peaks agree: at 4.0 V, 7.2 and 10.3 T give 1.74 and 2.49×10^11 (n = f e/h), the Fig. 3 points at 3.75 V. One of the two sets of gate voltages is offset.

**Alternatives.** Two different cooldowns with a threshold shift would do this, but the paper reports one data set.

**Strongest reading.** Two peaks appear from a Hall density of about 1.9×10^11 cm^-2; the gate voltage of that onset is 1.5 or 1.75 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** The raw gate voltages of the traces in Fig. 4.
- **Summary:** Two peaks are seen, but Fig. 4's gate-voltage labels sit 0.25 V above those of Fig. 3.

### B-03: n1 + n2 equals the Hall density

**Claim (verbatim).** "As seen in Fig. 3, the sum n1 + n2 coincides with the electron density obtained from the Hall effect" (p. 2, Fig. 3)

**Internal evidence.** From Fig. 4(c) peaks (n = f×2.418×10^10 cm^-2/T): 1.75 label, 3.5 + 4.3 T gives 1.89×10^11 against 1.87; 2.0: 3.9 + 4.9 gives 2.13 against 2.12; 2.5: 5.0 + 6.1 gives 2.68 against 2.63; 4.0: 7.2 + 10.3 gives 4.23 against 4.14. The 3.1 T peak at 4.0 matches the difference frequency.

**Alternatives.** Two spin-degenerate subbands would give twice the Hall density, so n = f e/h per peak is fixed by the sum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Summary:** The FFT sums reproduce the Hall densities to a few percent.

### B-04: two-carrier model describes the data well

**Claim (verbatim).** "It is seen that the experimental results in both ranges are well described in this model" (p. 3, Fig. 5)

**Internal evidence.** In Fig. 5(a) the data at B near 0 are about 0.13 kΩ and both fits about 0.09 kΩ, about 30 % low; at 0.4 T the fits are 0.69–0.72 against 0.75 kΩ. Fig. 5(c) departs by about 0.03 kΩ at high field. RH is reproduced closely apart from the lowest fields. The text gives Vg = −0.75 V for the first example; the figure shows −1.75 V. The annotated parameters reproduce the plotted RH(0) and fitted ρ(0) on recomputation.

**Standard practice.** No parameter covariance is given; the quoted 5–15 % (P-3, P-18) is not derived.

**Strongest reading.** The model reproduces RH(B) and the overall shape of Rxx(B).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; p. 3 text
- **Would settle it:** Residuals and parameter uncertainties, and the correct gate voltage.
- **Summary:** The fits miss the data near zero and high field, and the text and figure disagree on one gate voltage.

### B-05: n and p follow 0.44 + 1.0 Vg

**Claim (verbatim).** "the gate voltage dependences of n and p follow a linear relation (0.44 + 1.0 Vg [V] × 1011)cm−2" (p. 3, Fig. 3)

**Internal evidence.** Line 1 runs through series 3, the difference n − p. At Vg = −4.75 V it gives −4.31×10^11 (data −4.05), while n is 0.45 and p 4.5. The Fig. 3 caption calls series 3 the sum n + p; the values (for example 1.15 − 1.47 = −0.32 at −0.5 V) show it is n − p.

**Strongest reading.** The net charge n − p is approximately linear in Vg with slope about 1.0×10^11 cm^-2/V.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Corrected wording in the text and caption.
- **Summary:** The plotted n and p do not follow the line; their difference does.

### B-06: slope agrees with gate capacitance

**Claim (verbatim).** "whose slope agrees within experimental uncertainty with that derived from the 2D gas–gate capacitance of the same structure" (p. 3)

**Internal evidence.** The sentence asserts agreement, and the Fig. 3 caption repeats it, but no capacitance is stated.

**Literature.** C-003 (same group, 32 nm structure) reports a similar slope, 1.05×10^11 cm^-2/V, matching its capacitance, but the structure used here is not identified.

**Strongest reading.** The slope is about 1.0×10^11 cm^-2/V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** The measured capacitance per area with its uncertainty.
- **Summary:** No capacitance value, uncertainty or measurement is given.

### B-07: mobility rises smoothly with density

**Claim (verbatim).** "the mobility of electrons existing against the background of the valence band increases smoothly with increasing density, which is consistent with the electron mobility dependence in the positive gate voltage range" (p. 3, Fig. 6)

**Internal evidence.** The filled points from −4.75 to −2.25 V rise smoothly. A filled point near −0.23 V falls to 3.1×10^5 cm²/Vs. No two-carrier points appear between −2 and −0.5 V, although Fig. 8 has densities there, and the 4.5×10^5 value of Fig. 5(a) at −1.75 V is absent. In Fig. 6(a) the open symbols sit at x = 1.86, 2.13, 2.65, 3.14, 3.66, 4.14, the densities of panel (b), not the gate voltages (about 1.5–3.75 V).

**Strongest reading.** Mobility rises with density for the filled points between −4.75 and −2.25 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Fig. 6 replotted with all fitted voltages.
- **Summary:** Fig. 6 has misplaced open symbols, one outlying point and omits fitted voltages.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
