# Group B: Fit model and analysis

### B-01: Confinement within layers

**Claim (verbatim).** "with a small prefactor α < 1 as shown in Fig. 1(d), suggests that the quantum interference responsible for WAL is effectively confined within the conducting layers." (p. 5)

**Internal evidence.** The fits in Fig. 1c follow the data only near zero field. α is 0.02–0.07 at 1.7 GPa and about 6×10⁻⁶ at 1.05 GPa (Fig. 4b), against 0.5 for one full symplectic 2D channel per 1.7 nm layer. A small α does not discriminate 2D from 3D interference.

**Literature.** No cited work is offered.

**Alternatives.** A small interfering volume fraction, or a wrong functional form, gives a small α in the same way.

**Standard practice.** A dimensionality test is field-angle dependence (P-24).

**Strongest reading.** The high conductivity anisotropy makes a quasi-2D description a reasonable working choice.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 4b, p. 4
- **Would settle it:** Angle-dependent magnetoconductivity of the cusp.
- **Summary:** Neither fit quality nor a small α shows two-dimensional confinement.

### B-02: Strong spin–orbit limit

**Claim (verbatim).** "This condition is expected to hold in this system at temperatures below 1.7 K, as first-principles calculations by S. M. Winter et al. indicate that the spin-orbit interaction energy is approximately 1–2 meV." (p. 4)

**Internal evidence.** The HLN strong-SOC form needs the spin–orbit scattering time to be much shorter than τφ, not only a finite SOC energy.

**Literature.** Winter et al. give 1–2 meV for S-based ET salts [C-006].

**Alternatives.** Valley scattering also changes the prefactor and field scale; the paper says so.

**Standard practice.** A fit with a finite spin–orbit field would test the limit (optional).

**Strongest reading.** SOC of meV order exists and the cusp has the WAL sign, so the strong-SOC form is a plausible choice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Fit with the spin–orbit scattering field free.
- **Summary:** The SOC energy is sourced; that the scattering-time condition holds is inferred, not shown.

### B-03: Reliability of the HLN extraction

**Claim (verbatim).** "the low-field magnetoconductivity is well described by the HLN formula, enabling reliable extraction of the phase coherence length." (p. 4; Figs. 1c, 2)

**Internal evidence.** (1) Fit quality. The data points and red curves of Fig. 2b–g are vector graphics and were extracted. The curves (refitted with Eq. (1), reproducing Fig. 3a within about 3% at 1.1–1.3 GPa) fall below the data at higher field: by 14–65% of the cusp height (zero-field value minus data minimum) at 0.2 T for 1.1–1.3 GPa, and at 0.5 K, 1.2–1.3 GPa, by 30–35% at 0.1 T rising to 57–65% at 0.2 T; data flatten or turn up where the curve keeps falling. At a few mT the first points also lie above the curves, by up to about 20% of the cusp height. No background term and no fit window are stated. (2) Window dependence. Refitting the same points with σ(0) fixed at the measured value, Lφ at 1.2 GPa, 0.5 K is 361, 478, 662 and 941 nm for |B| < 0.02, 0.04, 0.07 and 0.1 T (paper's curve: 724 nm). The fitted field ħ/4eLφ² (about 0.3 mT at 0.5 K) is below or comparable to the field of the first plotted points (0.1–2.5 mT at 0.5 K), so Lφ depends on how σ(0) is set. See Topic 2. (3) Validity. HLN is a diffusive theory. With the paper's vF = 4.5×10⁴ m/s and τtr = 7×10⁻¹¹ s, l = vFτtr = 3.15 µm, so Lφ/l = 0.7/3.15 = 0.22 and τφ/τtr = 2(Lφ/l)² ≈ 0.1: phase is lost before the first scattering. The field up to which the formula applies, ħ/4el² ≈ 17 µT, is far below the fitted range. Either τtr is wrong (F-01) or the model does not apply. (4) Size. Sheet conductance per layer σc is 3×10⁻⁵ e²/h at 1.05 GPa and 0.08–0.17 e²/h at 1.2–1.7 GPa, where a perturbative interference correction needs σ ≫ e²/h for homogeneous layers.

**Literature.** The diffusive condition is as stated in the theory of ref. 34 [C-012].

**Alternatives.** A cusp from another mechanism, or from a minority conducting path, can be fitted locally by the same logarithm.

**Standard practice.** The fit window, background treatment, residuals and parameter uncertainties are needed (P-2, P-9, P-20, P-22).

**Strongest reading.** The cusp near zero field has a logarithm-like shape, and HLN gives an effective field scale of order 0.1–1 mT for a chosen window.

**Defence pass.** The authors call Eq. (1) "an effective phenomenological description of the low-field behavior" and restrict it to "a low-field region where a characteristic cusp structure is dominant" (p. 4), so departures at high field do not by themselves defeat the claim. A narrower statement survives: for a stated, common fitting procedure HLN gives an effective length whose comparison between pressures is roughly reproducible (C-05, C-06). The absolute length is not reliably extracted. The mean-free-path argument is not decisive on its own, because the review finds τtr unsuitable (F-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2, 3, p. 9; C-012
- **Would settle it:** Publish the data, show Lφ against fit window with a stated background model, and give an independent in-plane mean free path.
- **Summary:** HLN gives only an effective, window-dependent length; the diffusive condition is not shown.

### B-04: Lφ as a lower limit

**Claim (verbatim).** "Thus, the obtained L ϕ likely provides a lower limit for the true phase coherence length." (p. 5)

**Internal evidence.** Only an argument about extra scattering channels. In the refits, Lφ moves both below and above the published values as the window changes (B-03).

**Literature.** None offered.

**Alternatives.** A missing background or a minority path can bias Lφ either way.

**Standard practice.** A multi-channel fit would show the direction of the bias.

**Strongest reading.** Added dephasing channels shorten an effective length; other biases are not bounded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Fit with the valley-scattering terms of the graphene theory.
- **Summary:** The direction of the bias is not established.

### B-05: α proportional to σ in Fig. 1e

**Claim (verbatim).** "The observed scaling relationship α ∝ σ xx (0) in Fig. 1(e) suggests that α represents the effective weight of coherent transport channels" (p. 5, Fig. 1e)

**Internal evidence.** The points read from Fig. 1e are (38, 0.021), (44.5, 0.033), (51, 0.046), (63, 0.070), in Ω⁻¹cm⁻¹ and dimensionless. They lie on a straight line of slope 0.0020 that reaches α = 0 at σ ≈ 27 Ω⁻¹cm⁻¹, not at zero. α/σ doubles from 5.5×10⁻⁴ to 1.11×10⁻³. This is linear, not proportional; the reading uncertainty (±1 in σ, ±0.002 in α) cannot move the intercept to zero.

**Literature.** None needed.

**Alternatives.** A common temperature dependence of two quantities gives a line without any channel-weight meaning.

**Standard practice.** Show the fit with its intercept (P-16).

**Strongest reading.** α rises linearly with σxx(0) at 1.7 GPa.

**Defence pass.** Across pressures α does follow σxx(0) roughly proportionally (Fig. 3c, p. 6), which is the relation the later discussion uses. Replacing "∝" with "rises linearly with" at 1.7 GPa changes no conclusion; whether α validates Lφ is judged under B-06.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** A proportional fit with residuals, or a model for the offset.
- **Summary:** Fig. 1e is a line with a large offset, so α is not proportional to σxx(0).

### B-06: Validation from Fig. 3c

**Claim (verbatim).** "as shown in Fig. 3(c) demonstrates the validity of evaluating Lϕ ." (p. 6, Fig. 3c)

**Internal evidence.** Across pressures α follows σxx(0) over about four decades, with α/σ between about 4×10⁻⁴ and 8×10⁻⁴. This shows that the cusp height is a roughly constant fraction of the conductivity; it does not test Lφ, which comes from the cusp width.

**Literature.** None offered.

**Alternatives.** Conduction through a pressure-dependent fraction of the sample, each part with the same local properties, gives exactly α ∝ σ with Lφ unchanged (E-04).

**Standard practice.** Validation of a width parameter needs a test of the width (P-11).

**Strongest reading.** α and σxx(0) scale together across pressure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 4
- **Would settle it:** An independent measure of Lφ, or a test of the volume-fraction picture.
- **Summary:** Proportional α does not validate Lφ and is what a changing conducting fraction would give.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
