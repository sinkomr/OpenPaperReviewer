# Group C: Thickness scaling and surface channel

### C-01: 1/t dependence of σxx

**Claim (verbatim).** "reveal an approximately 1/t dependence of both the longitudinal and Hall conductivities" (Introduction, p. 1 (judged here for σxx only; σxy in C-02))

**Internal evidence.** At 1.8 K and 8 T, σxx·t = 9.6, 8.6, 9.9, 6.7 and 6.0 µΩ⁻¹cm⁻¹·µm for t = 6.5, 12, 46, 280, 580 µm (Figs. S5, S7a). Over a 90-fold range of thickness the product stays within a factor 1.65, while σxx changes 140-fold.

**Literature.** Ordinary metals have σxx independent of t at these thicknesses, so σxx ∝ 1/t means the measured resistance is nearly independent of thickness. No cited work reports this for EuTi3Bi4; Shu et al. [C-001] report a crystal resistivity close to this paper's thick samples.

**Alternatives.** Surface conduction; current confined to a layer of fixed depth under the contacts in an anisotropic or delaminated crystal; sample quality that varies with thickness. The data show the scaling but not its cause (C-03).

**Standard practice.** One sample per thickness and no geometry uncertainty (P-4, P-14, P-17). Optional for the phenomenological statement.

**Strongest reading.** The nominal σxx of these five samples scales approximately as 1/t.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; paper: Fig. S7a
- **Summary:** σxx·t stays within a factor 1.65 across the series.

### C-02: 1/t dependence of σxy

**Claim (verbatim).** "σxy exhibits an approximately linear dependence on inverse thickness over the investigated range, while the same systematic evolution is also evident on logarithmic axes." (p. 2; Fig. 2b)

**Internal evidence.** At 1.8 K and 8 T, σxy·t = 4.0, 3.5, 3.0, 0.92 and 0.30 µΩ⁻¹cm⁻¹·µm: it falls 13-fold across the series. Local exponents d ln σxy/d ln t are −1.2 (6.5-12 µm), −1.1 (12-46), −1.7 (46-280) and −2.5 (280-580). With σs = 3.9, Eq. S4 predicts σxy(280) = 0.00052 + 3.9 (1/280 − 1/580) = 0.0077, against 0.0033 measured (factor 2.3). The linear axes of Fig. 2b hide this, because the two thickest points lie at the origin and the slope is set mainly by the two thinnest samples; the log-log inset shows the steeper slope at large t.

**Literature.** No source needed: arithmetic on the paper's own values.

**Alternatives.** Reading error of the two smallest values is about 5-10%, far less than the factor of 2.3. A separate bulk term cannot repair it (C-04).

**Standard practice.** A scaling law should be tested with relative residuals or on logarithmic axes (P-12).

**Strongest reading.** σxy scales roughly as t^−1.1 to t^−1.2 between 6.5 and 46 µm and falls faster above; it rises monotonically on thinning throughout.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Fig. S7c; paper: Eq. S4
- **Would settle it:** A log-log fit with free exponent and relative residuals, over more than one sample per thickness.
- **Summary:** Roughly 1/t only below 46 µm; above, σxy falls as fast as t to the −2.5.

### C-03: substantial surface transport channel

**Claim (verbatim).** "signaling a substantial surface transport channel" (Abstract, sentence 3; Conclusion)

**Internal evidence.** Three tests on the paper's own numbers fail. (a) Size: σs_xx = 9.4 µΩ⁻¹cm⁻¹·µm is a sheet conductance of 9.4×10⁶ Ω⁻¹cm⁻¹ × 10⁻⁴ cm = 940 S = 2.4×10⁷ e²/h; σs_xy = 3.9 is 390 S = 1.0×10⁷ e²/h. Surface states supply a few e²/h; even spread over every layer of a 6.5-µm flake (about 10⁴ layers of 0.6 nm) this is of order 10³ e²/h per layer, so it is the whole flake conducting, not its surfaces. (b) Bulk term: Eq. S3 gives σbulk = σ(580) − σs/580 = 0.0104 − 0.0162 = −0.0058 µΩ⁻¹cm⁻¹ for xx at 1.8 K. A negative longitudinal conductivity is impossible; it stays negative at 75 K (0.0043 − 0.0081). For xy the implied bulk term is 0.0005 − 0.0067 = −0.0062, opposite in sign to every sample. (c) The xy law fails at large t (C-02).

**Defence.** The paper calls the term phenomenological and leaves its microscopic origin open (p. 3). Reading it as a near-surface layer does not save it: 940 S in a 1-µm layer needs ρ ≈ 0.11 µΩ cm, about 400 times below the 370-µm crystal. Independently of the fit, a fixed non-negative bulk plus surface term cannot let σxx·t fall with t, yet it falls from about 9.6 to 6.0.

**Literature.** Ref. [17] [C-001] reports a crystal resistivity of order 100 µΩ cm, consistent with this paper's thick samples and 100 times above its flakes; it does not report surface conduction.

**Alternatives.** A thickness-independent resistance also follows if current flows in a layer of fixed depth d (top contacts on a layered crystal with poor c-axis conduction, or cracked or delaminated layers), since the reported σ is then the true value times d/t for both components. Different defect density or mounting of flakes and crystals, a geometry-factor error, and ambient degradation are others. The paper tests none. The fall of tan θH from 0.42 to 0.05 shows that the samples also differ in more than an effective thickness.

**Standard practice.** A surface channel is normally shown by one crystal thinned in steps, or by side or through-thickness contacts, gating or surface treatment, with raw resistances and dimensions (P-13 to P-16).

**Strongest reading.** The nominal conductivities depend strongly on sample thickness. No surface channel is established, and the model as fitted is internally impossible.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. S1-S4; paper: Fig. S5e; paper: Fig. 2c
- **Would settle it:** Report R(H) and dimensions of every sample, then thin one Hall bar (FIB or cleaving) with full-thickness contacts and follow R against t.
- **Summary:** The fit implies negative bulk conductivity and a surface sheet conductance near 10⁷ e²/h.

### C-04: 580-µm sample as bulk-dominated reference

**Claim (verbatim).** "we use the 580-µm sample as a bulk-dominated experimental reference" (p. 2; SI III.A)

**Internal evidence.** Within the fitted model the surface term at 580 µm is σs/580 = 0.0162 µΩ⁻¹cm⁻¹, 156% of the measured σxx (0.0104), and 13 times the measured σxy. The sample is therefore not bulk dominated under the model that uses it as such. Forcing the line through it also removes the freedom to show a bulk term.

**Defence.** Eq. S4 holds for any reference, and the text does not call it an ideal bulk limit (p. 2); the slopes therefore do not need the label. But the study then has no measured bulk term. The 580-µm resistivity resembles ordinary crystals [C-001], which is just what the fitted surface term cannot accommodate.

**Literature.** No source needed.

**Alternatives.** Fitting σ = a + b/t with a free intercept would test whether a physical bulk value exists.

**Standard practice.** A free intercept with its uncertainty, constrained to be non-negative for σxx (P-15).

**Strongest reading.** The 580-µm sample is the thickest measured. It is not shown to be a bulk limit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. S3; paper: Fig. S5e; paper: Fig. S6e
- **Would settle it:** A free-intercept fit of all samples with uncertainties.
- **Summary:** The model assigns more than the whole measured conductivity of this sample to the surface.

### C-05: surface conductivities from the slopes

**Claim (verbatim).** "The slopes yield the surface contribution σs_xy , whose temperature dependence is summarized in Fig. 2(c)." (p. 2; Fig. 2c,d)

**Internal evidence.** The slopes and their one-standard-error bars are shown (Fig. 2c, d). With tref fixed and the thick samples at 1/t ≈ 0, each slope is set by the two thinnest samples (about three quarters of the weight on 6.5 µm, most of the rest on 12 µm). Refitting from the read values reproduces 9.4 and 3.9; without the 6.5-µm point they become about 8.8 and 3.5. The error bars are regression errors only and omit geometry. Fig. 2c also carries the label t = 6.5 µm on quantities meant to be thickness independent.

**Literature.** No source needed.

**Alternatives.** The slopes may describe only how thin and thick samples differ.

**Standard practice.** A stated sensitivity to leaving out points, and free-intercept fits (P-4, P-16).

**Strongest reading.** The numbers are reproducible slopes of the constrained fit; their reading as surface conductivities depends on C-03.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2c; paper: Eq. 2
- **Would settle it:** As for C-03.
- **Summary:** Slopes are not shown to be surface properties; the two thinnest samples fix them.

### C-06: first 1/t observation in a kagome metal

**Check.** A novelty statement with no survey. A search in this run found no earlier 1/t report, which cannot show there is none; and the observation itself holds only in part (C-02).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction
- **Would settle it:** A systematic literature survey.
- **Summary:** Priority cannot be judged from the material available.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
