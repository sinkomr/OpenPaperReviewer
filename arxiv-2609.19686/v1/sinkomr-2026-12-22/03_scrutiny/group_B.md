# Group B: Magneto-transport

### B-01: Abrupt drops at 7 K and 15 K

**Claim (verbatim).** "Abrupt drops were observed in µ0H=0 T at TC ≈ 7 K [Figs. 2(a) and 2(b)] and TC ≈ 15 K" (Results, p. 7)

**Assessment.** LPNO falls from about 2.3 to 0.9 mΩ m between 10 and 6.5 K. The LYNO feature is much weaker: roughly 35 to 28 mΩ m, on a background that keeps falling to 24 mΩ m at 2 K. Extended Data Fig. 3 places the zero-field 50 % points near 7.6 K and 16 K, slightly above the quoted round values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; Extended Data Fig. 2a,b; Extended Data Fig. 3
- **Summary:** The drops are plainly visible; their 50 % points are about 7.6 K and 16 K.

### B-02: Field suppresses LPNO drop anisotropically

**Claim (verbatim).** "H//c suppresses the resistivity downturn much more effectively than H//ab, reflecting strong anisotropy" (Results, p. 7; Fig. 2)

**Assessment.** In both the temperature and the field sweeps the H//c feature is destroyed at far lower field than the H//ab one (Extended Data Fig. 3a: about 1 T against 10 T near 5–6 K). The current direction relative to the in-plane field is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a–d; Extended Data Fig. 3a
- **Summary:** Seen both in temperature sweeps and in field sweeps.

### B-03: Transport data determine Hc2(T)

**Claim (verbatim).** "The magneto-transport data shown in Fig. 2 and Extended Data Fig. 2 allows for determination of the superconducting H-T phase diagrams" (Results, p. 8)

**Assessment.** Nominally identical states disagree in Fig. 2 (LPNO, x = 0.55). H//c, 2 K, 14 T: about 2.23 mΩ m in (a) and 1.56 mΩ m in (c), while at 0 T the two read 0.60 and 0.53. At 10 K, (c) shows 1.90 mΩ m and (a) about 2.5. H//ab: (b) has a normal-state magnetoresistance at 10–20 K that is clearly negative (about −18 % at 20 K, 14 T), while (d) at 10 K is nearly flat. Reading uncertainty is about ±0.05 mΩ m. The LYNO panels (Extended Data Fig. 2) agree between sweep types within a few per cent. The paper does not mention different crystals, contacts, currents or thermal histories. The 50 % points from R(T) and R(H) still agree roughly (Extended Data Fig. 3a), so the critical-field trends survive, but the absolute resistivity and the state of the sample need explaining.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a vs 2c; Fig. 2b vs 2d
- **Would settle it:** State whether the sweeps used the same crystal, contacts, current and cooling history, and show R(T) and R(H) cuts that agree at common (T, H).
- **Summary:** For LPNO the temperature sweeps and field sweeps give resistivities differing by up to about 40 % at the same T and H.

### B-04: LYNO anisotropy about 3

**Claim (verbatim).** "µ0Hc2 of LYNO (Extended Data Fig. 3(b)) does not display a distinct 2D-behavior but is rather more typical of an anisotropic superconductor with an anisotropy of ~3." (Results, p. 8–9)

**Assessment.** At 12.2 K the in-plane value is 14 T and the c-axis value about 5 T (ratio 2.8); the ratio of slopes over the full range is about 2. The paper calls the analysis error-prone at such low volume fraction. It also means LYNO is less anisotropic than LPNO, as p. 8 states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 3b
- **Summary:** Reading Fig. 3b gives a ratio of roughly 2–3; the paper flags the uncertainty.

### B-05: LPNO coherence length 6 nm

**Claim (verbatim).** "With an extrapolated value 𝜇0 𝐻𝑐2 𝑐 (0) ≃ 9 T , corresponding to 𝜉𝐺𝐿 ≃ 6 𝑛𝑚" (Results, p. 8)

**Assessment.** ξ = sqrt(Φ0/(2π μ0Hc2)) = sqrt(2.068e-15 Wb / (2π × 9 T)) = 6.05 nm. A linear extrapolation of the c-axis points (about 7 T at 2 K, Tc about 7.6 K) gives 9–10 T. No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 3a
- **Summary:** Recomputed: sqrt(2.07e-15 Wb / (2π·9 T)) = 6.0 nm.

### B-06: Superconducting layer 10 nm thick

**Claim (verbatim).** "we deduce from the square-root fit a layer thickness of 𝑑 ≈ 10 𝑛𝑚." (Results, p. 8)

**Assessment.** With ξ = 6 nm and the plotted curve (14 T at 3.3 K, Tc 7.6 K, prefactor 18.6 T), d = √12 Φ0/(2πξ·18.6 T) = 10 nm, so the number follows. The square-root form is fitted only near Tc and the data fall below it at low T. No angular dependence, which would test two-dimensionality (Tinkham form), is shown, and a percolating or inhomogeneous network is not tested as an alternative source of downward curvature. The value should be read as a model length scale without an uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 3a
- **Would settle it:** Angular dependence of Hc2 near Tc, compared with the 2D Tinkham and 3D anisotropic forms.
- **Summary:** The arithmetic is right; that the sample is a single thin film of this thickness is an untested model assumption.

### B-07: LYNO low-resistance state survives 14 T

**Claim (verbatim).** "the low-resistance state in LYNO persists up to 14 T for both magnetic-field orientations at low temperatures" (Results, p. 7)

**Assessment.** At 2 K the resistivity changes by only about 4 % between 0 and 14 T. That is consistent with a critical field above 14 T and also with a residual resistance that is mostly normal-state; the sentence as an observation holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 2a–d
- **Summary:** The 14 T curves keep the downturn and change little at 2 K.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-06
- Registry changes made in this phase: none
