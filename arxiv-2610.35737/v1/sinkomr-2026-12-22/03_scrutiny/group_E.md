# Group E: Probe response and simulations

### E-01: A response extending tens of µm cannot come from a 0.3 µm loop; an

**Claim (verbatim).** "it is the contact lead geometry which determines the PSF, not the geometry of the SQUID" (Sec. 4, p. 8)

**Internal evidence.** The simulated local field (blue) has sharp edge peaks that are absent in the data; the area-integrated flux (green) is smooth like the data.

**Literature.** [57] treats the DC point spread function of SQUID-on-lever probes [C-006].

**Alternatives.** Capacitive pickup by the same leads would leave the conclusion about lead geometry unchanged.

**Standard practice.** A quantitative PSF would be normal (P-10) but the qualitative statement does not need it.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e; Fig. 4
- **Summary:** A response extending tens of µm cannot come from a 0.3 µm loop; an extended part of the probe must set it.

### E-02: Simulations indicate non-local pickup; no resolution is quantified,

**Claim (verbatim).** "Electromagnetic simulations reveal how coupling through the superconducting probe leads limits spatial resolution and guides localized detector designs" (Abstract)

**Internal evidence.** The model integrates the normal field of a probe-free simulation over the areas of two planar superconducting arms, at arbitrary normalization. Screening by the arms, which would exclude that flux and set the induced current, is not included. No PSF width or resolution is stated. The only design statement is to reduce contact area; no alternative design is simulated. The conclusion calls the simulations "Experimentally validated"; the validation is agreement of normalized shapes, with a stated failure near position 1 of Fig. 4.

**Literature.** [57] computes a PSF with a London model including the leads [C-006].

**Alternatives.** Another extended pickup route would give similar smoothing. Defence: SI 7.7 (p. 17) states that the model ignores local dynamics and interference between the arms and recommends smaller contacts; it does not address the omitted screening, which determines how flux couples to superconducting arms.

**Standard practice.** A PSF computed with screening and compared quantitatively (P-10).

**Strongest reading.** The simulations support that extended pickup by the probe arms blurs the microwave image on a scale of tens of µm, suggesting smaller arms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 7.5, p. 15; Fig. 10; paper: Fig. 3d
- **Would settle it:** A screening-inclusive simulation giving a resolution figure, checked on a second probe geometry.
- **Summary:** Simulations indicate non-local pickup; no resolution is quantified, the model is approximate, and no detector design is studied.

### E-03: Peak and decay are reproduced in outline, with differences up to

**Claim (verbatim).** "The resulting normalized total flux through the probe, shown as green curves in Figures 3d and e, reproduces the main experimental trends" (Sec. 4, p. 8)

**Internal evidence.** Read from Fig. 3d (± 0.03): at y = -650 µm data 0.65, model 0.40; at y = -740 µm data 0.13, model 0.03. The kink the text reports at the edge crossing is visible in the green curve.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** A residual or goodness measure.

**Strongest reading.** The model captures the peak position approximately and the general decay.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e
- **Would settle it:** Residuals between model and data.
- **Summary:** Peak and decay are reproduced in outline, with differences up to about a quarter of full scale.

### E-04: Both panels show the tail toward the upper

**Claim (verbatim).** "the simulations reproduce the smearing out into the upper right corner that is seen in the experimental data" (Sec. 5, p. 9; Fig. 4)

**Internal evidence.** Visible in Fig. 4a and b. The image is stated to be skewed by piezo non-linearity; the measurement power and frequency are not given; the model uses 13 dBm and fWb units, so only the shape is compared.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Qualitative comparison suffices for the sentence.

**Strongest reading.** As a qualitative statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b
- **Summary:** Both panels show the tail toward the upper right.

### E-05: The cancellation explanation is argued from colour maps and not

**Claim (verbatim).** "This inconsistency arises because the model considers only the total flux coupled to the probe, thereby discarding information about the phase of the flux in the left and right arms" (Sec. 5, p. 9)

**Internal evidence.** No calculation of per-arm induced currents is given. A signed total already cancels opposite contributions, so the proposed correction needs a circuit model of how each arm drives the SQUID.

**Literature.** None.

**Alternatives.** Screening currents in the arms, omitted from the model, or electric coupling could equally produce the mismatch.

**Standard practice.** A calculation with per-arm weighting showing the signal vanishing at position 1.

**Strongest reading.** The total-flux model fails near position 1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, c; SI 7.5
- **Would settle it:** A per-arm circuit model or screening simulation evaluated at position 1.
- **Summary:** The cancellation explanation is argued from colour maps and not computed.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
