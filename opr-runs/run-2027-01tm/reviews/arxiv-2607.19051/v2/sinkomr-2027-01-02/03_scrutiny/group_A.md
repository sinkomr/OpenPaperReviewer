# Group A: Structure and electrostatics

### A-01: Structure matches design

**Claim (verbatim).** "The extracted layer thicknesses are consistent with the designed values, confirming precise control of the trilayer architecture." (Sec. II, p. 3; Fig. 1, Fig. S1)

STEM images show a symmetric trilayer; the quoted thicknesses agree with the design within their uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM p. 14
- **Summary:** STEM thicknesses 8.92 ± 0.30 and 3.13 ± 0.31 nm agree with 9 and 3.1 nm.

### A-02: Calculated inverted gap

**Claim (verbatim).** "The top-right inset displays the calculated band structure at zero electric field, revealing an inverted band ordering with a finite topological gap between the E2 and E1 subbands and a band gap energy of 27 meV." (Sec. II, p. 3; Fig. 1 inset)

A routine k·p calculation with cited parameters. Ref. [21] reports 27 meV for the same nominal structure [C-001]. The calculation was not repeated here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-001
- **Summary:** Standard eight-band k·p result; the same value appears in earlier work on the same structure.

### A-03: Back gate without leakage

**Claim (verbatim).** "These results demonstrate that substantial band-structure tuning via the back gate is achievable over at least a 20 V range without leakage." (Sec. II, p. 5)

Fig. 2a shows that the resistance ridge moves smoothly over VBG = -10 to +10 V, which establishes the tuning. No back-gate leakage current, compliance setting or limit is given anywhere. The noisy stripes near +9 V in Fig. 2a are not discussed. Narrower statement: the back gate tunes the ridge over 20 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** A plot or stated bound of back-gate current over the full range.
- **Summary:** Tuning over 20 V is shown; no leakage current is reported for the back gate.

### A-04: Back-gate capacitances

**Claim (verbatim).** "Extracted back-gate capacitances are: C1,BG ≈ 15 nF/cm2, C2,BG ≈ 6 nF/cm2, and C3,BG ≈ 22 nF/cm2" (Sec. II, p. 5; SM p. 16; Fig. 2a)

Dotted lines in Fig. 2a pass through (VBG, VTG) = (-10, -0.55), (-4, -1.95), (7, -2.82), (10, -4.05) V, read to ±0.1 V. Slopes are -0.23, -0.079 and -0.41. Since C12 = C23 = 2.28 µF/cm² is far larger than CBG, Eq. S1 reduces to CBG = |slope|·CTG to about 1 %, giving 11 ± 1, 3.8 ± 0.6 and 20 ± 2 nF/cm². The first two disagree with 15 and 6; so the quoted dn/dVBG values for regions I and II are high by the same factor (calculation). The SM distances 480, 1200, 330 nm also do not follow from d = ε/C with the stated εAlSb = 10.9, which gives 640, 1600, 440 nm; they correspond to ε ≈ 8.1. Eq. S1 as printed contains an undefined C2. The claim that the back-gate coupling differs between regions survives.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a dotted lines; SM Eq. S1
- **Would settle it:** The fitted slopes with uncertainties and the formula actually used.
- **Summary:** The slopes drawn in Fig. 2a give about 11, 4 and 20 nF/cm², not 15, 6 and 22.

### A-05: Disorder ruled out by AFM

**Claim (verbatim).** "these AFM images indicate minimal surface roughness and excellent sample uniformity, confirming high structural quality and ruling out disorder-related effects that could influence transport measurements." (SM p. 25, Fig. S9)

AFM shows a smooth cap surface (Ra 0.20-0.38 nm). It does not probe charged point defects, buried-interface charge or potential fluctuations. The paper's own finite edge scattering length (a few µm) shows that some disorder does affect transport. Narrower statement: the surface is smooth.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p. 25; Fig. 3b
- **Would settle it:** Transport or local-probe measures of potential disorder (for example quantum scattering time).
- **Summary:** Surface topography cannot exclude charged defects or interface disorder that affect transport.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
