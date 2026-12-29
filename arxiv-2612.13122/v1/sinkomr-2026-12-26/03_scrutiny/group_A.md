# Group A: Samples, data and reconstruction

### A-01: SEM surface domains

**Claim (verbatim).** "SEM of polished DyInO3 polycrystals reveals the corresponding surface domain structure, with the red arrows in Figure 1c,d marking the meeting points" (Sec. 2, p.3; Fig. 1c,d)

**Internal evidence.** Enlarged at 500 dpi, panels c and d show faint light/dark contrast with 500 nm bars. No meeting of six domains, or of three wall pairs, can be made out at the arrow tips.

**Literature.** DyInO3 vortex domain patterns are reported after chemical etching [C-001].

**Alternatives.** Grain contrast or charging could give similar faint patches; nothing shown excludes it.

**Standard practice.** A larger field with visible domain walls, or PFM, would normally be shown (P-5).

**Strongest reading.** Weak domain-like contrast is visible in polished DyInO3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d
- **Would settle it:** A larger, higher-contrast SEM or PFM field in which the six-fold meeting points can be seen.
- **Summary:** Domain-like contrast is faint; the marked meeting points cannot be resolved in the panels shown.

### A-02: Four reconstructions

**Claim (verbatim).** "we have successfully reconstructed the morphologies of four crystals labelled from A to D" (Sec. 2, p.5; Fig. 2)

**Internal evidence.** Fig. 2 shows four particle shapes; S.13 shows measured and back-transformed amplitudes that agree in envelope and orientation.

**Strongest reading.** Four particle morphologies were reconstructed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Supplementary Fig. S.13
- **Summary:** Shapes are shown and agree with the measured diffraction envelopes.

### A-03: Resolution

**Claim (verbatim).** "The determined spatial resolutions are 30.8 nm, 16.9 nm, 26.1 nm, and 22.7 nm for Crystals A through D, respectively." (Methods, p.17; Fig. S.12)

**Internal evidence.** S.12 gives 1/e crossings of 0.033, 0.059, 0.038 and 0.044 nm^-1, whose inverses (30, 17, 26, 23 nm) match. The curves fall steeply from 1 at the origin, reaching about 0.5 well before the quoted crossing.

**Standard practice.** PRTF with a 1/e threshold is a usual choice.

**Strongest reading.** The stated PRTF limits follow from the plotted curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S.12
- **Summary:** Quoted values agree with the plotted PRTF crossings.

### A-04: Diffraction agreement

**Claim (verbatim).** "the fidelity of the results was verified by visual comparisons of the Fourier transforms of the final reconstructions against the initial experimental diffraction data, confirming that the key structural features and speckle patterns were accurately recovered" (Methods, p.17; Fig. S.13)

**Internal evidence.** S.13 shows good agreement of the central envelope and main streaks in all twelve slices; weak outer speckle is less well reproduced.

**Strongest reading.** Envelope and main streaks of the data are reproduced.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S.13
- **Summary:** The main features of the measured patterns are reproduced.

### A-05: chi-squared as validation of strings

**Claim (verbatim).** "These low residuals provide a rigorous confirmation that the three-dimensional displacement fields and the associated topological string networks described in the main text are grounded in a precise fit" (Supp. S6, p.17; Table S.1)

**Internal evidence.** Table S.1 gives chi2 = 0.011 to 0.039. A global, intensity-weighted residual is dominated by the bright central peak and does not test any particular local phase feature. Eq. 1 takes square roots of D and R; the text calls D the diffraction pattern and R the Fourier transform, so whether these are intensities or amplitudes is not clear, and S6 describes a '4% residual error' for a squared ratio.

**Literature.** Phase retrieval has known stagnation modes [C-005, abstract]; that a solution with spurious features can still give a small residual is this review's judgement.

**Alternatives.** A reconstruction with spurious phase singularities in weak-amplitude regions can give a similarly small global residual; nothing shown excludes it.

**Standard practice.** Reproducibility of the individual features across independent starts is the direct test (P-10).

**Authors' reply.** The PRTF over 10 starts and the Fourier comparison (p.17; S5) show consistency. Both are global or shell-averaged; neither shows that a given core recurs.

**Strongest reading.** The reconstructions reproduce the measured intensities to a small global residual.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1, p.17; Table S.1; C-005
- **Would settle it:** Show the traced lines recurring in independent reconstructions that were not seeded from a common average.
- **Summary:** A small global residual does not validate particular phase features such as vortex lines.

### A-06: c-axis displacement

**Claim (verbatim).** "these data resolve the c-axis displacement of the Dy ions – which, as the heaviest species, dominate the X-ray scattering and undergo significant trimerisation-induced longitudinal shifts" (Sec. 2, p.5)

**Internal evidence.** The phase is Q·u with Q = (112). With a = 6.301 Å and c = 12.298 Å [C-001], d(112) = 2.804 Å, which matches the paper's |Q| and 2θ, and Q lies 63° from c (cos = 0.455). The phase therefore measures the displacement along Q, mixing in-plane and c components; it does not isolate c. The same sentence ends by saying it is a single component (p.5), which answers the wider reading: no conclusion of the paper states a c-axis value, so correcting this wording is enough.

**Strongest reading.** One projection of the displacement, at 63° to c, is measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, p.16 (reflection (112), |Q|); C-001
- **Would settle it:** Measure reflections along and across c (for example (00l) and (hk0)) and solve for u.
- **Summary:** (112) is 63 degrees from c: the phase mixes c and in-plane displacement and does not resolve the c-axis part.

### A-07: Below transition temperature

**Claim (verbatim).** "no sample was heated above the ferroelectric transition temperature" (Methods, p.16)

**Internal evidence.** The sentence follows the substrate treatment (650 °C) and is right for that step. The same Methods section states that the powder was calcined at 1200 and 1450 °C with 200 K/h cooling before grinding; 1400 °C is reported as above the DyInO3 Curie temperature [C-001].

**Literature.** [C-001]; [15] was not opened [C-007].

**Strongest reading.** The post-deposition heat treatment stayed below the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p.15–16; C-001
- **Would settle it:** State that the synthesis cooled the powder through the transition at 200 K/h.
- **Summary:** True for the substrate treatment only; the powder was synthesised above the transition.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
