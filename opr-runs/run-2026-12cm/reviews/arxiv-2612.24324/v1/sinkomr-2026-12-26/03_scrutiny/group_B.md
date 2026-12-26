# Group B: Resistivity and weak antilocalization

### B-01: Fig. 2a shows metallic behaviour

**Check.** Fig. 2a shows ρ falling from about 2.26 to 1.23 mΩ·cm between 300 and 2 K. This corresponds to about 440–810 S/cm; ref. [18] reported 33 S/cm with metallic temperature dependence for its sample [C-002], a difference the paper does not discuss but which does not affect the sign of dρ/dT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-002
- **Summary:** Fig. 2a shows metallic behaviour.

### B-02: The functional forms fit; the mechanism attribution is not unique

**Check.** The fits (about 2–58 K and 127–300 K) follow the data, but a T² form over that window can also arise from the low-temperature tail of phonon scattering; no coefficient, uncertainty or fit range is stated (P-16).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Fitted coefficients and the dependence of the exponent on the fit window.
- **Summary:** The functional forms fit; the mechanism attribution is not unique.

### B-03: The evidence is in an unsupplied figure

**Check.** The cited figure is supplementary and was not supplied. Fig. 2c shows MR rising at high B/ρ(0), but its field scale does not match Fig. 2a (see B-05).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. S3b not supplied
- **Would settle it:** The raw MR(B) curves.
- **Summary:** The evidence is in an unsupplied figure.

### B-04: The cusp has the sign and temperature trend of weak antilocalization

**Claim (verbatim).** "Our magnetotransport measurements reveal weak antilocalization" (Abstract; Sec. 2.3, Fig. 2b)

**Internal evidence.** Fig. 2b shows a negative magnetoconductance cusp at zero field at 2 and 5 K that weakens on warming. Its sign, symmetry and temperature trend are those of weak antilocalization. The absolute scale is uncertain: Δσ(3 T) ≈ −11 mS/cm against σ(0) ≈ 813 S/cm (from Fig. 2a) is a relative change of about 0.0014 %, while Fig. 2c gives an MR of order 0.1 % at the corresponding field (see B-05).

**Literature.** Weak antilocalization is reported in the related GeSb2Te4 [C-006].

**Alternatives.** A second conduction channel with high mobility gives a low-field MR cusp; a parallel superconducting or filamentary inclusion is also possible. A tilted-field or parallel-field measurement, which would test a two-dimensional origin, is not shown.

**Standard practice.** Angle dependence of the cusp (P-5).

**Strongest reading.** A low-field MR cusp of antilocalization sign that grows on cooling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-006
- **Summary:** The cusp has the sign and temperature trend of weak antilocalization.

### B-05: Scaling fails only at low field, and the axis scale conflicts with Fig. 2a

**Claim (verbatim).** "The deviation from a universal scaling indicates that the magnetotransport cannot be described by a single scattering process." (Fig. 2 caption (c), p. 5)

**Internal evidence.** The low-field branches differ strongly with temperature, while at high B/ρ(0) all curves collapse. The deviation is therefore confined to the low-field quantum-correction region and to noisy points at MR below 0.01 %. The abscissa reaches about 56 T/(mΩ·cm); with B ≤ 9 T and ρ(2 K) = 1.23 mΩ·cm the maximum should be 9/1.23 = 7.3, a factor of about 7.7 smaller.

**Literature.** No outside source needed.

**Alternatives.** Quantum interference corrections violate Kohler's rule without a second Drude scattering time.

**Standard practice.** Consistent units between Figs. 2a and 2c (P-11).

**Strongest reading.** Kohler scaling fails at low field, where the cusp is; at high field the curves scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2c
- **Would settle it:** The Kohler plot recomputed from raw data with stated units.
- **Summary:** Scaling fails only at low field, and the axis scale conflicts with Fig. 2a.

### B-06: The fits miss the 2 K data, and less clearly 5 K, below 1 T

**Claim (verbatim).** "The modified HLN model reproduces the experimental magnetoconductivity well over the entire fitting range for all investigated temperatures." (Sec. 2.3, p. 4, Fig. 2b; abstract)

**Internal evidence.** At 100, 50, 20 and 10 K the curves follow the data. At 2 K, and less clearly at 5 K, between about 0.1 and 1 T, the fit lines leave the data, by up to roughly 0.5 mS/cm, a sizeable fraction of a cusp of 2–3 mS/cm. The 8 K data stop near ±1 T. No fit window, β values or residuals are given.

**Literature.** The HLN expression is a two-dimensional sheet-conductance result [C-005]; here it is applied to Δσ in mS/cm.

**Alternatives.** A second channel or a non-HLN contribution at 0.1–1 T would produce the misfit and bias α and Lφ.

**Standard practice.** Residuals, fit-window dependence and parameters with uncertainties (P-16).

**Strongest reading.** The model plus a B² term follows the data at 10 K and above and less well at 2 K (and 5 K) below 1 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-005
- **Would settle it:** Residual plots and fit parameters against fit window at 2 and 5 K.
- **Summary:** The fits visibly miss the 2 K data, and less clearly 5 K, below 1 T.

### B-07: α has no meaning without the thickness used, which is not given

**Claim (verbatim).** "At 2 K, α is close to unity, indicating that two independent coherent conducting channels contribute to the quantum interference correction" (Sec. 2.3, pp. 4-5, Fig. 2b inset)

**Internal evidence.** α is set by the absolute sheet conductance. The crystals are about 2 mm thick and no thickness or conversion is stated. A rough estimate: with α = 0.95 and Lφ = 180 nm, Bφ = ħ/(4eLφ²) = 5.1 mT and the HLN correction at 1 T is about −3.9×10⁻⁵ S; matching a WAL part of order −0.25 S/m needs a thickness of order 0.1–0.2 mm, and α scales in proportion to whatever thickness is used.

**Literature.** α = 1 is expected for two decoupled surfaces of a thin topological-insulator slab with insulating bulk [C-005]; this sample has a metallic bulk.

**Alternatives.** An arbitrary normalisation; many parallel quasi-2D layers; three-dimensional antilocalization.

**Standard practice.** State thickness and report α per sheet (P-18).

**Strongest reading.** The fit returns α ≈ 0.95 in the authors' unstated normalisation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 2b, Sec. 2.1; C-005
- **Would settle it:** The thickness, the conversion to sheet conductance and a thickness-dependence study.
- **Summary:** α has no meaning without the thickness used, which is not given.

### B-08: An order-of-magnitude length that depends on an untested 2D model and a poor 2 K fit

**Claim (verbatim).** "weak antilocalization ... with a phase-coherence length of ∼ 180 nm at 2 K" (Abstract; Sec. 2.3, Fig. 2d)

**Internal evidence.** Fig. 2d shows 180 nm at 2 K. No uncertainty is given, and the 2 K fit is one of the two that miss the data (B-06). Lφ of 180 nm is far below the millimetre crystal thickness, so a two-dimensional formula needs a reason, such as decoupled layers; none is tested.

**Literature.** The HLN form is two-dimensional [C-005].

**Alternatives.** Three-dimensional antilocalization in a bulk metal would give a different field dependence and length.

**Reply considered.** Lφ follows from the width of the cusp, so the missing thickness (B-07) does not by itself move it. It still depends on the 2D form and on the 2 K fit.

**Standard practice.** Uncertainty, dimensionality test with in-plane field (P-3, P-18).

**Strongest reading.** A coherence length of order 100 nm, within a 2D-model assumption that is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2d; C-005
- **Would settle it:** A 3D-versus-2D fit comparison and field-angle dependence of the cusp.
- **Summary:** An order-of-magnitude length that depends on an untested 2D model and a poor 2 K fit.

### B-09: 0.62 is compatible as an average, but no single power law describes the points

**Claim (verbatim).** "Its temperature dependence follows Lϕ ∝ T −0.62" (Abstract; Sec. 2.3, Fig. 2d)

**Internal evidence.** Refitting the seven plotted values (180, 154, 100, 74, 48, 31, 12 nm) in this review gives n = 0.69 ± 0.07 over 2–100 K and 0.60 ± 0.11 over 2–20 K. The log–log inset is not a straight line: the local exponent is about 0.2 from 2 to 5 K, 0.9–1.4 from 5 to 10 K, 0.5–0.6 from 10 to 50 K and 1.4 from 50 to 100 K. The quoted 0.62 lies within about one standard error of both refits, so the number is not wrong as an average slope; the power law itself is what is not shown. No fit range or uncertainty is stated.

**Literature.** No outside source needed.

**Alternatives.** Saturation at the lowest temperature, a crossover between mechanisms, and fit-window choice all change n.

**Standard practice.** Fit range and uncertainty (P-16).

**Strongest reading.** Lφ falls with temperature with an average exponent of about 0.6–0.7, not as a demonstrated single power law.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** The fit with stated range and uncertainty, and more temperatures below 10 K.
- **Summary:** 0.62 is compatible as an average slope, but the points follow no single power law.

### B-10: Compatible at best; the exponent alone does not identify the mechanism

**Claim (verbatim).** "consistent with dephasing dominated by electron–electron interactions" (Abstract; Sec. 2.3)

**Internal evidence.** The text first says n ≈ 1/2 in 2D and ≈ 1 in 3D electron–electron scattering, then argues from 1/2 < n < 3/4; the two upper limits disagree. The dimensionality is not established, and the data extend to 100 K where the paper itself invokes electron–phonon scattering (Sec. 2.3, resistivity).

**Literature.** Altshuler et al. state that the small-energy-transfer electron–electron processes control dephasing in one and two dimensions and are less important in three [C-007, abstract]. A study of GeSb2Te4 films needed both electron–electron (rate linear in T) and electron–phonon terms [C-006].

**Alternatives.** Electron–phonon scattering, a mixture of the two, or spin-flip saturation at low T.

**Standard practice.** Separate contributions to 1/τφ, with the diffusion constant (P-6).

**Strongest reading.** The exponent is compatible with a sizeable electron–electron contribution at low temperature if transport is quasi-2D.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 5; C-006; C-007
- **Would settle it:** Fit of 1/τφ(T) with separate e–e and e–ph terms after establishing dimensionality.
- **Summary:** Compatible at best; the exponent alone does not identify the mechanism.

### B-11: Antilocalization does not show topological protection

**Claim (verbatim).** "The WAL is commonly observed in topological insulators [33–35], indicating the existence of time-reversal symmetry-protected topology in GeSb4 Te4" (Sec. 2.3, p. 4)

**Internal evidence.** The only evidence is the cusp.

**Literature.** Antilocalization arises from spin-orbit scattering in ordinary disordered metals, and is seen in GeSb2Te4 films analysed without any topological surface state argument being required [C-006].

**Alternatives.** Bulk spin-orbit coupled carriers. The Hall density of 5×10²⁰ cm⁻³ (Fig. 3c) indicates a dominant bulk metal.

**Standard practice.** A measurement that isolates surface carriers (P-6).

**Strongest reading.** Spin-orbit coupling is strong enough to give antilocalization.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.3; Fig. 3c; C-006
- **Would settle it:** Gating, thickness dependence or photoemission isolating surface states.
- **Summary:** Antilocalization does not show topological protection.

### B-12: The feature is in a figure that was not supplied

**Check.** The deviation below 8 K is shown only in an unsupplied supplementary figure; the paper itself says zero-field resistivity cannot identify its origin.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. S3a not supplied
- **Would settle it:** The supplementary figure and a thickness dependence.
- **Summary:** The feature is in a figure that was not supplied.

## Group B summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
