# Group F: Models

### F-01: Three-mode model reproduces qualitatively and validates the hypothesis

**Claim (verbatim).** "this rather simple model qualitatively reproduces the experimental results, which validates our hypothesis about the influence of the inhomogeneous magnetic flux on the JTWPA performance." (Sect. V)

**Internal evidence.** Fig. 4b shares with 4a the fall of the upper gain band with flux and the growth of gain below it. It combines 3WM and 4WM as a pointwise maximum, has phenomenological loss with κleak = 0.02, κnl = 0.9, Qi = 200, and an adjustable coil calibration. No uniform-field run is shown.

**Literature.** None needed.

**Alternatives.** Agreement with a model that includes inhomogeneity does not show that a model without it fails.

**Standard practice.** Show the null model (P-15).

**Strongest reading.** A model with the fitted inhomogeneity reproduces the main features qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b, App. B
- **Would settle it:** Fig. 4b recomputed with Δ0 = 0.
- **Summary:** Qualitative resemblance holds; validation needs the uniform-field comparison.

### F-02: A model reproduces the observations quantitatively

**Claim (verbatim).** "To test this interpretation, we have developed a quasiclassical model that quantitatively reproduces the experimental observations and supports the proposed fieldinduced, phase-matching mechanism." (Sect. VI)

**Internal evidence.** Sect. V calls the three-mode result qualitative. Fig. 4c shows strong narrow gain (about 20 dB) around and above the pump at low flux that Fig. 4a lacks; Fig. 2d theory lies about 3 dB below the measured mean; model pump power is −74 dBm against −71 and −72 dBm in two experiments. No residual or metric is given. The two models use different devices: Cg 100 against 80 fF, and minimum plasma frequency 27.6 GHz (calculated from App. B) against "approximately 18 GHz" (App. C); App. C gives no Ic or CJ. Validity: the pump travelling wave at −74 dBm in 50 Ω has a peak current of 1.26 µA against a linear-inductance current scale i1 = 0.45–0.95 µA, so the pump phase amplitude is above 1 rad (at 0.354 Φ0 and 12 GHz about 1.5 rad for the 50 Ω current, 1.8 rad in the local 73 Ω) and a third-order expansion is not controlled. App. B also uses i3/4 in the pump's own admittance (Eq. B7), where the single-tone self-term of its expansion (B3) is i3/8.

**Literature.** The cited quasi-phase-matching model uses a pump phase amplitude of about 0.5 rad [C-001].

**Alternatives.** The authors could point to Fig. 2c,d, where theory follows the measured smooth level to within a few dB; that supports approximate agreement at two working points, not across the maps. Phenomenological loss and calibration freedom can absorb discrepancies.

**Standard practice.** Quantitative agreement needs one parameter set, a stated metric and a convergence test (P-1, P-17).

**Strongest reading.** The models reproduce the main features qualitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sect. V p.7, Fig. 2d, Fig. 4, App. B and C
- **Would settle it:** one stated parameter set, convergence in expansion order and harmonics, and overlaid line cuts with residuals.
- **Summary:** The paper's figures and text show only qualitative agreement.

### F-03: Models predict the pump-frequency dependence of Φt

**Check.** Fig. 4b,c show later onsets at higher pump frequency, by eye. The arrows drawn on the model panels sit at the same positions as on the data (about 2.0, 3.3, 5.9), so they are not thresholds extracted from each model; no criterion is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Φt extracted by one rule from data and both models.
- **Summary:** The trend is visible; no thresholds are extracted from the models.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
