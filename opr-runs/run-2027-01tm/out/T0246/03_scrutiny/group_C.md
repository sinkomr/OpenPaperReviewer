# Phase 3: Group C, Magnetoresistance, Kohler scaling and angular dependence

### C-01: Positive anisotropic MR

**Claim (verbatim).** "The magnetoresistance exhibits a positive anisotropic response" (Abstract; Sec. III.C)

**Internal evidence.** Plotted points at 3 K and 9 T: 7.6% (H ∥ a), 2.8% (H ∥ c), 1.5% (H ∥ b). The differences far exceed the point scatter of about 0.1%. At 300 K the H ∥ a MR is slightly negative (−0.2%), which the paper does not mention.

**Literature.** Not needed.

**Alternatives.** Current jetting or contact geometry can distort MR, but the AMR amplitudes (C-13) agree with these values.

**Standard practice.** Field symmetrisation is not described (P-6).

**Strongest reading.** Positive, field-direction-dependent MR at low temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** At 3 K the 9 T MR is 7.6, 2.8 and 1.5% for H along a, c and b.

### C-02: MR maximum direction

**Claim (verbatim).** "attaining a maximum of 8% for H ∥ b" (Abstract)

**Internal evidence.** Fig. 3(a) gives 7.6% for H ∥ a and 1.5% for H ∥ b at 9 T. Sec. III.C and the Conclusions both name H ∥ a as the maximum and the Conclusions name H ∥ b as the minimum. The arXiv listing abstract also says H ∥ b.

**Literature.** Not needed.

**Alternatives.** None: an axis-label exchange is ruled out by the AMR in Fig. 4(b), which has its maximum along a.

**Standard practice.** Numbers in the abstract match the figures (P-7).

**Strongest reading.** A maximum MR of about 8% occurs for H ∥ a.

Registered as not headline: the body, Fig. 3(a) and the Conclusions all give H ∥ a, so the paper's conclusions rest on C-03 and not on this sentence. Correcting the letter leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); Conclusions
- **Would settle it:** Correct the direction in the abstract.
- **Summary:** The 8% maximum is for H ∥ a; H ∥ b gives the smallest MR, 1.5%.

### C-03: MR ordering

**Check.** Fig. 3(a) and the angular data of Fig. 4 agree on this ordering. The Sb net from Table II lies in the bc plane, so a is its normal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** 7.6, 2.8 and 1.5% for a, c, b.

### C-04: Quadratic-to-linear crossover

**Claim (verbatim).** "with a pronounced crossover from quadratic to nearly linear field dependence." (Abstract; Sec. III.C)

**Internal evidence.** The paper fits one power law over 0 to 9 T (n = 1.19, 1.58, 1.72), which is not a crossover analysis. Refitting the plotted points by window: H ∥ a gives n = 1.47 for 0–3 T, 0.88 for 3–9 T and 0.80 for 5–9 T, so the field dependence does flatten towards linear. At 0–3 T the fit residual with n = 2 (0.105%) is much worse than with n = 1.47 (0.074%), so quadratic behaviour is not seen. For H ∥ b and H ∥ c the exponents for 3–9 T are 1.75 and 1.46 and the low-field data are within noise, so no crossover is shown.

**Literature.** Ref. 22 shows such a crossover in PrAgBi2 using its field dependence [C-005]; that is the kind of analysis missing here.

**Alternatives.** Current jetting, a mixing of Hall signal, disorder-induced linear MR [C-015] or a sum of carriers with different mobilities can bend MR(H); none is tested.

**Standard practice.** A crossover is normally shown from dMR/dH or from separate low- and high-field fits (P-10).

**Strongest reading.** For H ∥ a, MR is superlinear below a few tesla and close to linear above.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); C-005
- **Would settle it:** Plot dMR/dH against H, with low-noise data, and show a linear-in-H region and a constant region.
- **Summary:** Only H ∥ a steepens less at high field; no quadratic low-field law is shown for any direction.

### C-05: Power-law exponents

**Check.** Refitting the plotted points with MR = A + B H^n gives n = 1.19, 1.60 and 1.67. The H ∥ a fit needs A = −0.2%, a sign that one power law is only a summary; no uncertainties are quoted in the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** A refit of the plotted points gives 1.19, 1.60 and 1.67.

### C-06: Exponents and Fermi surface

**Claim (verbatim).** "The direction-dependent power-law exponents are further associated with the anisotropic Fermi surface topology and carrier dynamics associated with the layered electronic structure" (Sec. III.C)

**Internal evidence.** Nothing in the paper measures or calculates the Fermi surface.

**Literature.** Ref. 20 explains quasi-linear MR in La3ScBi5 with first-principles anisotropic Fermi surfaces [C-006]; ref. 21 attributes an angle-dependent power law in Pd3In7 to uncompensated pockets and anisotropic scattering [C-007]. Both support the idea as possible, not its application here.

**Alternatives.** Direction-dependent scattering or sample geometry would give the same.

**Standard practice.** A cause needs its own test (P-11).

**Strongest reading.** The exponents differ with field direction; an anisotropic Fermi surface is a plausible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; C-006; C-007
- **Would settle it:** Band-structure calculation with a Boltzmann transport model for the three field directions.
- **Summary:** No Fermi surface of LaNiSb3 is measured or calculated.

### C-07: Similar behaviour elsewhere

**Claim (verbatim).** "Similar quasi-linear MR behavior has been reported in related layered compounds such as LaAgSb2 , LaSbTe [24], and other materials [24–27]." (Sec. III.C)

**Internal evidence.** Not applicable.

**Literature.** LaAgSb2 has linear MR above a crossover field [C-003]. Ta4Pd3Te16 has quasi-linear MR [C-004]. The LaSbTe preprint reports MR ∝ B^1.6 scaling and an MR of about 5000% [C-002], not quasi-linear behaviour. Ref. 26 was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Cited results should match (P-14).

**Strongest reading.** Quasi-linear MR has been reported in several layered compounds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004
- **Would settle it:** Drop LaSbTe from the sentence or point to the passage meant.
- **Summary:** LaAgSb2 and Ta4Pd3Te16 show it; the LaSbTe source reports an exponent of 1.6 and MR of thousands of percent.

### C-08: Where Kohler scaling fails

**Claim (verbatim).** "a slight deviation from this scaling is observed in Fig. 3(c and f) and the inset of Fig. 3(d) at temperatures above 10 K, which becomes increasingly pronounced at temperatures exceeding 100 K." (Sec. III.C; Fig. 3(c,d,f))

**Internal evidence.** H ∥ a (Fig. 3(c)): at H/R = 2500 the 3–20 K curves give 3.9–4.4%, the 40–50 K curves 3.6% and the 100 K curve 2.4%. H ∥ c (Fig. 3(f)): at H/R = 2000 all curves from 2 to 50 K lie at 0.95–1.18% with no order in temperature, inside the scatter. H ∥ b: 3–20 K only, overlapping. No data above 100 K appear in any of the Kohler plots, and the one 100 K curve conflicts with Fig. 2(b) (0.4% against 2.6%, B-08). The x axes are labelled T/µΩ cm but run to about 4300 at 9 T, which is 9 T divided by a resistance near 0.002 Ω.

**Literature.** Not needed.

**Scope.** The paper already calls the deviation "slight" (Sec. III.C). The correction needed is to say where it is seen; the abstract's statement that Kohler scaling is violated stands on the H ∥ a data.

**Alternatives.** Noise and a small temperature-independent offset account for the spread in H ∥ b and c.

**Standard practice.** A claimed violation should exceed the scatter (P-12).

**Strongest reading.** Kohler scaling fails for H ∥ a at 100 K, with a smaller departure at 30–50 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); Fig. 3(f); inset Fig. 3(d)
- **Would settle it:** Show Kohler plots with uncertainties for all directions up to 100 K or above, on data consistent with Fig. 2(b).
- **Summary:** A deviation is clear only for H ∥ a at 100 K and weak at 30 to 50 K; for H ∥ b and c the curves overlap.

### C-09: Kohler violation and multiband character

**Claim (verbatim).** "The multiband character is further corroborated by the violation of Kohler’s scaling" (Abstract; Sec. III.C; Sec. III.D)

**Internal evidence.** The violation is clear mainly at 100 K for H ∥ a (C-08), where Fig. 2(b) and 3(b) disagree. The paper does not compute what its two-band parameters predict: they give an MR of 4.9% at 3 K and 0.5% at 100 K (9 T, current along an isotropic two-band model), against 7.6% and 2.6% measured.

**Literature.** Ref. 25 reports a Kohler violation with quasi-linear MR and attributes it to carrier loss from density-wave fluctuations [C-004], so a violation has causes other than multiple bands.

**Alternatives.** A temperature-dependent carrier density, a change in the anisotropy of the scattering rate, or the crossover from impurity to phonon scattering all break the scaling.

**Standard practice.** A mechanism inferred from scaling needs the alternatives tested (P-11, P-12).

**Strongest reading.** The H ∥ a Kohler violation is consistent with multiband transport.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); C-004
- **Would settle it:** Predict MR(H,T) from the Hall-derived carrier parameters and compare.
- **Summary:** A violation is compatible with multiband transport but does not identify it.

### C-10: Twofold angular MR

**Claim (verbatim).** "Angular-dependent MR measurements reveal a pronounced twofold symmetry upon magnetic field rotation within both the ab and ac crystallographic planes" (Abstract; Sec. III.C; Conclusions)

**Internal evidence.** Fig. 4(b,c) show twofold oscillations far above the noise. The amplitudes, 5.7% (ab) and 4.6% (ac) at 3 K, match the differences between the field sweeps of Fig. 3(a): (7.6 − 1.5)/107.6 = 5.7% and (7.6 − 2.8)/107.6 = 4.5%. This is an independent consistency check that the data pass.

**Literature.** Not needed.

**Alternatives.** A twofold term is required by orthorhombic symmetry, so its presence says little about electronic structure.

**Standard practice.** Angle zero and alignment uncertainty are not stated (P-13).

**Strongest reading.** Twofold AMR in both planes, indicating field-direction anisotropy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); Fig. 4(c)
- **Summary:** Both rotations show clear twofold oscillations of a few percent.

### C-11: Range of the angular data

**Claim (verbatim).** "within both the ab and ac crystallographic planes up to 50 K" (Abstract)

**Internal evidence.** Fig. 4(b) runs to 50 K. Fig. 4(c) shows 3, 10, 20, 30 and 40 K only.

**Literature.** Not needed.

**Alternatives.** A 50 K curve may exist and not be plotted.

**Standard practice.** Stated ranges match the figures (P-7).

**Strongest reading.** Twofold symmetry up to 50 K (ab) and 40 K (ac).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Show the 50 K ac-plane curve or change the range.
- **Summary:** The ac-plane data stop at 40 K.

### C-12: Which angle is which plane

**Claim (verbatim).** "The measurements were performed for rotations within the ab-plane (ϕ) and the ac-plane (θ)." (Sec. III.C; Fig. 4(a))

**Internal evidence.** The Fig. 4 caption and panel labels give θ for H ∥ ab and φ for H ∥ ac, the reverse of the text. Fig. 4(a) draws θ in the a–c plane and φ in the a–b plane, and draws the current arrow parallel to c, while the caption says I ∥ b. The amplitudes agree with Fig. 3(a) if the caption is right (C-10), so the slip is in the text and the schematic.

**Literature.** Not needed.

**Alternatives.** If the schematic were right the current would be along c; that conflicts with Sec. III.B and the captions.

**Standard practice.** Text, schematic and captions agree (P-13).

**Strongest reading.** ab rotation is θ (Fig. 4(b)), ac rotation is φ (Fig. 4(c)), with I ∥ b.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption; Fig. 4(a)
- **Would settle it:** Correct Fig. 4(a) and the text.
- **Summary:** The caption assigns θ to ab and φ to ac, and the schematic draws the current along c.

### C-13: Anisotropy larger in ab

**Check.** From the plotted points at 3 K the ab amplitude is 5.7% and the ac amplitude 4.6%, as expected from Fig. 3(a). "ab-plane" here follows the captions (see C-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); Fig. 4(c)
- **Summary:** 5.7% against 4.6% at 3 K.

### C-14: Temperature independence of AMR

**Claim (verbatim).** "the nature and magnitude of AMR are least affected by increases in temperature." (Sec. III.C)

**Internal evidence.** Fig. 4(d): the ratio falls from 0.056 at 3 K to 0.042 at 50 K, a 26% decrease.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Agreement with Fig. 4(d) (P-7).

**Strongest reading.** The twofold form persists to 50 K; its amplitude changes little below 20 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Give the percentage change.
- **Summary:** The shape persists, but the ratio falls by a quarter from 3 to 50 K.

### C-15: Zeeman effect

**Claim (verbatim).** "The similar nature of AMR in both configurations suggests the least Zeeman effect in the scattering." (Sec. III.C)

**Internal evidence.** Only the visual similarity is offered; the amplitudes differ by a quarter.

**Literature.** No source is cited.

**Alternatives.** Orbital MR alone gives twofold patterns in both planes.

**Standard practice.** A mechanism needs a discriminating observation (P-11).

**Strongest reading.** Both rotations give twofold patterns of similar size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b,c)
- **Would settle it:** State the mechanism and test it, for example through the field dependence of the AMR.
- **Summary:** No argument or test links the similarity of the two rotations to Zeeman coupling.

### C-16: Cosine fit

**Claim (verbatim).** "we have fitted the AMR data using equation 3." (Sec. III.C, Eq. (3); Fig. 4(b))

**Internal evidence.** Fig. 4(b) shows the fit lines missing the minima and maxima systematically at low T. Refitting the plotted 3 K points, adding a cos 4θ term (coefficient about −0.17 of the cos 2θ one) lowers the rms residual from 0.0078 to 0.0033 in units of 1e-3 Ω. The text calls θ the angle between current and field, but θ = 0 is H ∥ a, which is perpendicular to I ∥ b.

**Literature.** Not needed.

**Alternatives.** Angle offset or contact misalignment adds harmonics; not tested.

**Standard practice.** Residuals are examined and the angle defined correctly (P-9, P-13).

**Strongest reading.** A cos 2θ term captures the leading angular dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); Eq. (3)
- **Would settle it:** Add a cos 4θ term and define θ from the a axis.
- **Summary:** One cos 2θ term leaves systematic residuals, and θ is mis-defined.

### C-17: AMR ratio against temperature

**Check.** Plotted values: 0.0418, 0.0466, 0.0518, 0.0547, 0.0560, 0.0563, 0.0562 at 50, 40, 30, 20, 10, 6, 3 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Summary:** 0.042 at 50 K to 0.056 below 10 K.

## Group C summary

- Verdicts: 6 Supported, 6 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
