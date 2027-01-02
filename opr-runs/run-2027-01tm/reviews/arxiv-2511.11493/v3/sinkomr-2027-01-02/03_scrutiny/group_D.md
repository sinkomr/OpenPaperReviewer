# Group D: THz measurements

### D-01: lower integrated power

**Check.** Fig. 4a: peak ≈0.16 for PdTe2 against ≈0.24 for the mirror; Fig. 4b is lower over 0.3–1.6 THz. True as a statement about the recorded traces. A metal should reflect almost all of it (see D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The recorded sample trace is clearly weaker than the mirror trace.

### D-02: excess bands

**Claim (verbatim).** "for particular frequency bands, f < 0.2 THz and 1.5 < f < 2.7 THz, the spectral intensity emitted by PdTe2 is higher than the spectral intensity of the reference pulse." (Sec. IV)

**Internal evidence.** Fig. 4b: the sample trace lies above the mirror trace over much of 1.8–2.55 THz, by factors up to about 4, at levels 10^-3 to 10^-5 of the peak. Near 1.5–1.7 THz the two are equal within line width, and Fig. 4c shows almost nothing below 1.75 THz. Below 0.2 THz the excess is about one point. The off-scale spike at 2.7 THz is where both traces are at the scatter floor. No noise floor or repeat scan is shown (P-16).

**Literature.** Not applicable.

**Alternatives.** Noise floor differences; see D-03.

**Standard practice.** A noise spectrum and repeated scans with errors.

**Strongest reading.** In one pair of traces the sample exceeds the mirror over roughly 1.8–2.5 THz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** repeated sample and mirror scans with a measured noise floor.
- **Summary:** An excess is visible near 1.8–2.5 THz; the stated lower edge and the sub-0.2 THz band are barely supported.

### D-03: excess shows nonlinearity

**Claim (verbatim).** "This is a clear indication of nonlinear optical activity that enhances the output at these frequencies." (Sec. IV)

**Internal evidence.** The intensity ratio PdTe2/mirror read from Fig. 4b is about 0.3 at 0.5 THz, 0.2 at 0.66, 0.5 at 0.9, 0.85 at 1.5 and 2.5 at 2.0 THz: a broad rise with frequency, crossing one.

**Literature.** PdTe2 is a good metal: ρ0 ≈ 0.1 µΩcm with ρ(300 K)/ρ0 = 290 [C-007], so ρ(300 K) ≈ 29 µΩcm, σ ≈ 3.4×10^6 S/m. The Hagen–Rubens estimate R ≈ 1 − sqrt(8 ε0 ω/σ) at 0.7 THz (ω = 4.4×10^12 s^-1) gives 1 − sqrt(9×10^-5) = 0.99. A flat PdTe2 surface placed like the gold mirror should return about 99% of its intensity across this band.

**Alternatives.** The recorded ratio of 0.2–0.5 below 1 THz therefore points to how the sample is collected relative to the mirror: tilt, height, surface steps or a smaller flat area. Such differences act differently at different frequencies (diffraction, focal size), so a ratio that rises through one at high frequency is expected without any nonlinearity. Drift and water-vapour changes between the two scans would add to it. Nothing in the paper excludes these (P-4, P-15). The paper's own Drude model (App. D) gives at most unit reflection.

**Reply from the paper.** Fig. 5a shows superlinear power dependence on the sample at 0.1 THz (strong) and at 2.0 THz (about a fifth of the output). A collection mismatch cannot produce that, so some nonlinear output in these bands is indicated (D-06, D-07), though not its size relative to the mirror.

**Standard practice.** A power series on the mirror, a reflectivity check below 1 THz, and alignment of the sample in the reference plane.

**Strongest reading.** Some nonlinear output is indicated at 0.1 and 2.0 THz by the power series of Fig. 5a; the excess over the mirror is not by itself an indication of it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Fig. 5a, App. D; C-007
- **Would settle it:** the same comparison after in-situ overcoating of the sample with gold, and field-strength dependence of the ratio.
- **Summary:** Nonlinear output is indicated by the power series, but the excess over the mirror does not show it: the sample returns far less than a metal should at low frequency.

### D-04: no excitation at low frequency

**Claim (verbatim).** "the excitation pulse does not have spectral contributions at such low frequencies" (Sec. IV)

**Internal evidence.** In Fig. 4b the reference trace is not zero below 0.2 THz: it is about 10^-4 to 10^-3 near 0.15–0.2 THz, about half of the sample value at 0.15 THz (Fig. 4c shows an excess of about 1 there) and crossing it near 0.2 THz. The reference is the paper's measure of the excitation.

**Literature.** Not applicable.

**Alternatives.** If those values are noise, then the sample values at the same level are noise too, and there is no low-frequency excess.

**Reply from the paper.** The reference there is about 10^-4 of its peak and may be noise; the paper's power series (Fig. 5a, 0.1 THz) supports a second-order part without using the reference.

**Standard practice.** A noise floor (P-16).

**Strongest reading.** The excitation is weak below 0.2 THz, as is the sample signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** spectra with noise floor on a linear scale below 0.3 THz.
- **Summary:** The reference is not zero below 0.2 THz and no noise floor is shown; the second-order reading rests on the power series instead.

### D-05: high-frequency excess is THG

**Claim (verbatim).** "we can conclude that the enhanced spectral output at high frequencies in Fig. 4c is due to THG" (Sec. IV)

**Internal evidence.** Fig. 5a at 2.0 THz: at full field the data are ≈0.9 against ≈0.75 for the linear part, so the superlinear part is about 20% of the output. Fig. 4b at 2.0 THz has the sample about 2.5 times the mirror (a 150% excess). The linear part alone would then be about 2 times the mirror. The superlinear part is then about 0.5 mirror units of an excess of 1.5, so about two thirds of the excess is linear in the input (between about half and three quarters over the reading uncertainty). In Fig. 5b the linear coefficient exceeds the cubic one by about ten at 2.0 THz. The figures may come from different scans (Fig. 5 uses two polarizers); this is not stated.

**Literature.** No THz field strength is given, so the size of third-harmonic generation from a metal surface cannot be estimated (P-16).

**Alternatives.** Collection mismatch (D-03); noise-floor bias at large attenuation; polarizer leakage. None tested.

**Standard practice.** Narrow-band pumping with harmonics separated by filters, or at least a mirror power series.

**Reply from the paper.** The authors could say that the mirror is not a one-to-one measure of the input, so that the linear part need not be compared with it. Then the size of the excess in Fig. 4c is not established either (D-03), and the claim still has no support as a statement about that excess. The quadratic and cubic terms are also nearly collinear by the paper's own account, so the superlinear fifth is not securely third order.

**Strongest reading.** Some bins near 2 THz grow somewhat faster than linearly.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b, Fig. 4b
- **Would settle it:** excess spectrum versus field for sample and mirror, with narrow-band input.
- **Summary:** The paper's own power fit leaves most of the 2 THz output linear, so third-harmonic generation cannot account for the excess over the mirror.

### D-06: low-frequency excess is second order

**Claim (verbatim).** "the low-frequency excess is indeed due to a second-order process." (Sec. IV)

**Internal evidence.** The 0.1 THz panel of Fig. 5a rises as a parabola from a non-zero value at zero field. Eq. 4 has no constant term, so the fit used one that is not stated. The horizontal axis is labelled "rel. |E|", yet the 0.7 THz panel, fitted as ~P^1, is a straight line, so the axis must be power (or the ordinate amplitude); the label is wrong (P-9). Read that way, the 0.1 THz points rise quadratically from an offset of about 0.15 of full scale to about 0.95, following the fit closely.

**Literature.** Not applicable.

**Alternatives.** Linear reflection of the weak input, noise and window leakage would not give a quadratic rise in power while the 0.7 THz bin of the same series stays linear. Detector or polarizer effects specific to low frequency are not excluded, since no mirror series is shown.

**Standard practice.** Noise floor, mirror power series, correctly labelled axes, fit parameters with errors.

**Strongest reading.** In one power series the 0.1 THz signal grows as expected for a second-order process.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, Eq. 4, Fig. 4b
- **Would settle it:** the same bin, and its neighbours below 0.2 THz, for a gold mirror and the sample, with noise floor and coefficient errors.
- **Summary:** The 0.1 THz bin rises quadratically with power, but this is one bin and one series, with an unstated offset, no errors and no mirror control.

### D-07: both orders extracted

**Claim (verbatim).** "we are able to extract fingerprints of both second- and third-order processes in the THz regime" (Abstract)

**Internal evidence.** Eq. 4 is fitted bin by bin. The text states that the quadratic and cubic terms are nearly collinear over the range and that the fit "converges to the dominant higher-order term rather than distributing weight across both". Then the choice between P² and P³ in Fig. 5b is not determined by the data, yet conclusions about which order acts in which band rest on it. No uncertainties, residuals or detection threshold are shown for the coefficients, which are mostly 1–10% of the linear one (P-2, P-6, P-17). The three-term form also treats the terms as coherent with unstated relative phases.

**Literature.** Not applicable.

**Alternatives.** Any small curvature, from noise bias, drift during the polarizer series, polarizer leakage or detection response, is assigned to P² or P³. A mirror series would test this; none is shown (P-4).

**Reply from the paper.** At 0.1 THz the linear coefficient vanishes and the quadratic rise is clear (D-06), so the second-order fingerprint does not depend on separating collinear terms. At 2.0 THz the superlinear part is visible but its order is not.

**Standard practice.** Control series, identifiable model, errors.

**Strongest reading.** Superlinear power dependence is seen in some bins, second-order-like at 0.1 THz; a separate third-order contribution is not securely identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Fig. 5a,b, Sec. IV
- **Would settle it:** mirror and sample field-dependence measured identically, with coefficient errors.
- **Summary:** A second-order-like bin is shown at 0.1 THz; the third-order assignment is not secure, and there are no errors or mirror control.

### D-08: third-order enhancement of the fundamental

**Claim (verbatim).** "there is a strong third-order fundamental enhancement at the THz spectral peak" (Sec. IV)

**Internal evidence.** At 0.7 THz Fig. 5a is labelled "~P^1" and the fit lies on the linear line. Fig. 5b has a cubic peak near 0.65–0.7 THz, the largest cubic value in the spectrum, but only about 0.04 against 1 for the linear one, and it is absent at 0.9 THz, the other part of the spectral peak. The sample also returns less than the mirror at the peak (Fig. 4b).

**Literature.** Not applicable.

**Alternatives.** Fit noise (D-07).

**Standard practice.** A field-dependent reflectivity or phase at the peak with a narrow-band or high-field source.

The fit gives magnitudes of coefficients only, so whether the term adds to or subtracts from the fundamental is not shown.

**Strongest reading.** A cubic term of a few per cent in a narrow range near 0.7 THz, within what the fit can assign by chance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b
- **Would settle it:** peak-field dependence of the complex reflectivity.
- **Summary:** The cubic coefficient peaks near 0.7 THz at only a few per cent of the linear one, with no error or sign, so a strong enhancement is not shown.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-07
- Registry changes made in this phase: none
