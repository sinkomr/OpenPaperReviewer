# Group C: Magnetoconductance in the fluctuation regime

Passages re-read for this group: pp. 4–6, Eqs. 8–18, Fig. 2a–h, Fig. S2, Fig. S3a. Sources opened: [C-001], [C-002] (the paper's refs. [6]/[7] and [5]).

### C-01: A low-field cusp over a broad temperature range

**Check.** Fig. 2a–g (B08D, 30–90 K), Fig. S2 (B18, 80–110 K) and Fig. S4b–f (B06C, 72–90 K) all show a dip in R(B), equivalently a downward cusp in ΔG(B), centred on zero field, shrinking by about four orders of magnitude from the transition to the highest temperature shown. Whether ΔG was symmetrized in field is not stated (P-9); the plotted curves and the residual of Fig. S6 are exactly even in B.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cusp is plotted for three superconducting films from the transition up to 90–110 K.

### C-02: Two-dimensional theories are appropriate

**Claim (verbatim).** "Therefore, two-dimensional theories of SF and WAL are appropriate for describing the present MC data." (p. 4)

**Internal evidence.** The condition the paper itself uses is a phase-coherence length "much larger than the film thickness". The fitted lengths are 277.81 nm at 68 K and 135.69 nm at 72 K, which exceed the 35 nm thickness of B08D, and then 28.00 nm at 78 K, 21.9 nm at 80 K, 27.5 nm at 82 K and 34.8 nm at 90 K (labels of Fig. 2d–g), which do not. So in the whole window where the HLN formula is applied, and at the top of the SF window, the paper's own criterion for two-dimensionality is not met. The other two supports are the BKT analysis (B-09, B-11) and τφ ≫ τ (B-12), neither of which stands as given.

A second condition is not addressed. The HLN, AL and MT expressions are for the conductance per square. The paper fits ΔG = 1/R(B) − 1/R(0) of a Hall bar whose length and width are not stated, so every fitted amplitude (α′, C) carries an unknown geometric factor. If the two-dimensional units are instead the CuO2 bilayers, as the layered structure would suggest, the thickness condition is moot, but the prefactors then count layers and the test of α′ against unity (D-05) fails for that reason; the paper argues from the film thickness, not from the layers.

**Literature.** [C-002], the source of the paper's formulas, justifies its 2D treatment this way: the dephasing length "is much more than the thickness, hence, 2-dimensionality is justified", for a film a few nm thick.

**Alternatives.** Not applicable.

**Standard practice.** P-25: sheet conductance; lφ compared with thickness at every temperature fitted.

**Strongest reading.** The 2D condition lφ > t is met by the fitted lengths at 68 and 72 K only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-12
- **Basis:** paper: p. 4; Fig. 2b–g labels; Table S3; Sec. 4.1; C-002
- **Would settle it:** the Hall-bar dimensions, so that sheet conductances can be fitted, and lφ against thickness at each temperature.
- **Summary:** By the paper's own lφ > thickness test the 2D formulas apply at 68–72 K but not at 78–90 K, and ΔG is not a sheet conductance.

### C-03: Range of the diffusion constant

**Claim (verbatim).** "the corresponding 𝐷 was constrained to the range of 10−4–10−6 m2/s during the fitting procedure" (p. 6)

**Internal evidence.** The sentence derives the range from Hc2(0) "in the range of 50 and 150 T" through Eq. (13), D = (π/2γ)·kB·Tc/(e·Bc2(0)) with γ = 1.78. Recomputed with Tc = 66.5 K: kB·Tc/e = 5.73 × 10⁻³ V; π/(2 × 1.78) = 0.882; so D = 5.06 × 10⁻³ V / Bc2. For 50 T, D = 1.0 × 10⁻⁴ m²/s; for 150 T, D = 3.4 × 10⁻⁵ m²/s. The stated lower bound, 10⁻⁶ m²/s, corresponds to Bc2(0) ≈ 5 × 10³ T. The upper bound follows from the quoted field range; the lower bound is about 34 times below what it implies.

The fitted D is also not constant. From the labels of Fig. 2 and the τφ values of p. 6 (taking the ends of the stated τφ range to belong to the ends of the temperature range), D = lφ²/τφ = (277.81 nm)²/(4 × 10⁻¹⁰ s) = 1.9 × 10⁻⁴ m²/s at 68 K and (28.0 nm)²/(4 × 10⁻¹¹ s) = 2.0 × 10⁻⁵ m²/s at 78 K. Eq. (13) makes D a constant of the material, yet it changes tenfold in 10 K, and the 68 K value lies above the stated upper bound.

**Literature.** [48], [49] for the Hc2 range; [48] exists as cited, neither was opened; the arithmetic does not depend on them.

**Alternatives.** Not applicable.

**Standard practice.** P-17.

**Strongest reading.** D was allowed to vary between 10⁻⁶ and 10⁻⁴ m²/s, a range whose upper end matches Hc2(0) = 50 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Eq. 13; Fig. 2b,d labels
- **Would settle it:** D fixed to one value from a measured Hc2 slope, the same at all temperatures.
- **Summary:** Eq. 13 turns 50–150 T into 1.0 × 10⁻⁴–3.4 × 10⁻⁵ m²/s, not 10⁻⁴–10⁻⁶; the fitted D also drifts tenfold with temperature.

### C-04: The SF model describes the MC at 68–78 K

**Claim (verbatim).** "Overall, the experimental MC in the temperature range of 68 K–78 K is well described by the SF model." (p. 6)

**Internal evidence.** In Fig. 2b–d the red curves pass through the data points within the symbol size over the fitted ±0.8 T at 68, 72 and 78 K, for cusps that differ in size by a factor of 300 and change shape from sharp to rounded. Fig. S2b–e shows the same for B18 at 80–100 K. As a statement about the curves, this is what the figures show.

Three qualifications belong with it. The fit has four free quantities (Tc, C, τφ, D), one of which, C, is "an additional fitting coefficient introduced to improve the agreement"; none of the fitted values except lφ is reported. Three temperatures are shown for B08D. And the formulas are perturbative: at 68 K the measured R ≈ 46 Ω against a normal-state extrapolation of 246 Ω, so the zero-field conductance is about five times the normal conductance, and the parameter-free AL amplitude G00·π²/(8ε) is 0.68 mS for ε = ln(68/66.5) = 0.022, against a measured ΔG of −11.5 mS (unknown squares). The agreement is therefore carried by the free MT coefficient.

**Literature.** [C-002] introduces the same coefficient C and notes that the MT form holds "at the limit ε ≪ 1 and for higher magnetic field up to B < kBT/4eD".

**Alternatives.** Any smooth cusp with a width and a height can be matched by a four-parameter form; what the match means is the subject of C-07.

**Standard practice.** P-2, P-21: report the fitted values and a goodness-of-fit figure.

**Strongest reading.** The claim as written: the AL + MT expression with a free coefficient reproduces ΔG(B) at the temperatures shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fitted curves follow the data at 68, 72 and 78 K; the fit has four free quantities, one of them a free amplitude.

### C-05: lφ grows on cooling and signals long-range coherence

**Claim (verbatim).** "𝓁𝜙 increases with decreasing temperature, reaching approximately 278 nm at 68 K, indicating the development of long-range phase coherence as the system approaches 𝑇𝑐." (p. 6)

**Internal evidence.** Within the SF fits the labels give 28.00, 135.69 and 277.81 nm at 78, 72 and 68 K, so the fitted length does grow on cooling there. Across the whole set it is not monotonic: 34.8 nm at 90 K, 27.5 nm at 82 K, 21.9 nm at 80 K, then 28.0 nm at 78 K. The length is given to five significant figures with no uncertainty, and it is the product of two fitted quantities, D and τφ, of which D is not stable (C-03). On p. 4 the same number is "≈ 277 nm". "Long-range phase coherence" is used on the same page for the state below T_BKT; a single-particle dephasing length of a fluctuation fit is a different thing.

**Literature.** None needed.

**Alternatives.** The width of the cusp in field narrows as the transition is approached for any superconductivity-related magnetoresistance; expressed through Bφ = ħ/(4e·lφ²), any such narrowing reads as a growing length.

**Standard practice.** P-3, P-4.

**Strongest reading.** The field scale of the cusp falls by a factor of about 100 between 78 and 68 K, which in the model is a tenfold growth of lφ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b–g labels; p. 4; p. 6
- **Would settle it:** lφ(T) plotted with uncertainties for all fitted temperatures and both models.
- **Summary:** The fitted length grows on cooling from 78 to 68 K, but rises with temperature from 80 to 90 K, and carries no uncertainty.

### C-06: Dephasing time from the MC fits

**Claim (verbatim).** "The extracted dephasing time, 𝜏𝜙, increases from approximately 4 × 10−11 s to 4 × 10−10 s as the temperature approaches 𝑇𝑐." (p. 6)

**Internal evidence.** No figure or table shows τφ(T); the two numbers are the only evidence. Combined with the lφ labels they imply a diffusion constant that changes tenfold (C-03), so τφ is not determined independently of how D was allowed to float. The values are 400 to 4000 times ħ/(kB·T) ≈ 1 × 10⁻¹³ s at 70–80 K. The paper does not remark on this; the review notes it as a scale an expert should check and does not rest the verdict on it.

**Literature.** [C-002], the source of the fitting scheme, obtains τφ ≈ 0.74 ns and Lφ ≈ 223 nm for a 7 nm TiN film at 3.25 K. The present values are of the same size at 68–78 K, about twenty times that temperature.

**Alternatives.** In the MT expression τφ acts as a pair-breaking cutoff; its fitted value absorbs whatever sets the low-field width of the cusp.

**Standard practice.** P-3, P-15.

**Strongest reading.** The fits return a pair-breaking time of order 10⁻¹¹–10⁻¹⁰ s that grows toward Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 2b,d labels
- **Would settle it:** a table of all fitted parameters with uncertainties at every temperature.
- **Summary:** Two approximate values are stated with no plot; they imply a diffusion constant that drifts tenfold, so τφ is not independently fixed.

### C-07: Fluctuation Cooper pairs dominate below about 80 K

**Claim (verbatim).** "As the temperature is further reduced below ∼ 80 K, SF become significant, and the MC is well described by the SF model, indicating that fluctuation-induced Cooper pairs provide the dominant contribution to the conductivity." (p. 6)

**Internal evidence.** Shown directly: between 68 and 78 K the cusp is from about ten to 10⁴ times larger than at 82–90 K, and at 68 K it removes about half of the zero-field conductance in 0.8 T (−11.5 mS of ≈ 22 mS). A magnetoconductance of that size inside the resistive transition is tied to superconductivity; no interference correction of order e²/h = 38.7 µS could supply it.

Not shown: that the carriers are fluctuation pairs in the sense of the AL and MT theory. These temperatures lie on the steep part of R(T) (Fig. 2h: 46 Ω at 68 K, 88 Ω at 72 K, about 200 Ω at 78 K), where the conductance is about 5.3, 2.8 and 1.25 times its normal value (the line of Fig. S3a), not a small correction to it. For the other film the paper itself says "Below Tc (76.19 K) the SF model is no longer applicable … the low-field cusp in the MC can be attributed to vortex-driven transport" (SI p. 12). For B08D, 68–78 K is above Tc only for the fitted 66.5 K; Table S3 gives 74 K.

**Literature.** [C-002] gives the validity limits of the MT form (ε ≪ 1, limited field). [C-001] separates MT fluctuations from superconducting clusters with a susceptibility measurement.

**Alternatives.** (i) Flux flow in regions already superconducting. (ii) A field-shifted, broadened transition: at 72 K the cusp takes R from 88 Ω to about 119 Ω in 0.8 T, a shift of about 2 K on the steep part of Fig. 2h; Fig. 2a shows fields of this order restoring resistance well below Tc. A free-amplitude fit does not separate these from Gaussian fluctuations (P-8, P-13, P-25).

**Standard practice.** Amplitude fixed by theory, or a second observable.

**Strongest reading.** Below about 80 K the magnetoconductance of B08D is dominated by a superconductivity-related contribution far larger than any interference correction; its assignment to AL and MT fluctuations is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d,h; p. 6; SI p. 12; Table S3; C-001; C-002
- **Would settle it:** the MC as a sheet conductance against the AL term with no free amplitude, together with a magnetization measurement above Tc.
- **Summary:** The size of the cusp ties it to superconductivity; that it is Gaussian AL/MT fluctuation and not vortex motion in a broadened transition is not shown.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (applicability of the HLN fit, used by D-04 and D-05), C-04 and C-07 (used by F-01)
- Registry changes made in this phase: none
