# Group C: Transverse Peltier measurement at f

### C-01: Imaged transverse temperature modulation

**Claim (verbatim).** "We also directly visualize the transverse temperature modulation consistent with the corresponding transverse Peltier effect by using lock-in thermography under an applied ac current." (abstract)

**Internal evidence.** Figs. 3b and 4c-e show one lobe warm at the top of the crystal and one cold at the bottom, with the current along x. The top-minus-bottom contrast grows with current (Fig. 4k). Its sign follows from the Seebeck result: with S_yx > 0 in the drawn axes, Π_yx J_x sends heat toward +y at positive current, so the top warms. At 3 A the difference is about 0.73 K. The off-crystal signal differs between top and bottom by only about 0.06-0.12 K (embedded images).

**Literature.** Lock-in thermography images current-induced temperature modulation, with phase giving its sign [C-008].

**Alternatives.** Joule heating is even in current and goes to 2f. Ordinary Peltier heating at the Cu contacts is mainly left-right (see C-07). Image offsets (C-03) are mainly left-right and do not produce two localized lobes.

**Standard practice.** No control with current along a or c (P-3): optional here. Phase images are in the unavailable Fig. S4 (P-9). At 0.6 A the crystal contrast is not visible above the background (Fig. 4a).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 4c-e, 4k; C-008
- **Summary:** Current-odd top-bottom contrast with the sign the Seebeck data require.

### C-02: f images represent the Peltier response

**Check.** Demodulation at f isolates terms odd in current, which for this geometry are Peltier terms; Fig. 4k grows with current. The f images also hold offsets that are not Peltier (C-03), so "represent" applies to the structured signal on the crystal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard separation; see C-03 for offsets.

### C-03: Off-crystal variation is small noise

**Claim (verbatim).** "Note that small temperature variations in areas other than the crystal and the copper clips may be considered noise." (p. 4)

**Internal evidence.** I converted the embedded lock-in images to kelvin with their linear +/- 0.4 K colour map. Off the crystal the signal is not random. In frame corners at 3 A it is about +0.07 and -0.05 K on the left and -0.15 and -0.20 K on the right; at 0.6 A it is -0.03 and +0.02 K left and +0.19 and +0.21 K right, against a crystal signal of 0.03 K. At 1.8 A the corners are uniformly positive (+0.04 to +0.08 K); at 2.4 A they are within 0.03 K of zero. The offsets do not scale with current. The clip regions, which the claim excludes, hold real contact heating and are not counted.

**Literature.** Not needed: the paper's own images.

**Alternatives.** Thermal drift not removed by the lock-in at 0.02 Hz, too few periods, reflections or a camera non-uniformity could all give this; the paper gives no information to choose. Real heat spreading cannot explain signal in empty corners that reverses between currents.

**Standard practice.** State periods averaged and drift handling; show a zero-current or background-subtracted image (P-4, P-8).

**Strongest reading.** The off-crystal variations are not part of the Peltier signal, and their top-bottom part is small beside the transverse contrast at 2.4-3 A. They are structured background rather than random noise, and at 0.6 A exceed the crystal signal. The paper's ROI half-difference (p. 4) cancels a uniform offset but not a gradient.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4a-e; p. 4
- **Would settle it:** Repeat the current series with many more periods and a zero-current reference, or show the drift correction.
- **Summary:** Off-crystal signal is structured background, small beside the 3 A transverse contrast but larger than the 0.6 A signal.

### C-04: Fitted temperature vector and its errors

**Claim (verbatim).** "The fitting gives (∆Teff,x , ∆Teff,y ) = (−0.106 ± 0.003, 0.172 ± 0.003) and C = 0.002 ± 0.002 in K, and the vector ∆Teff is directed toward 121.72 ± 0.92 degrees" (p. 4)

**Internal evidence.** Refit of the 51 plotted points of Fig. 3g: (-0.107, 0.172), C = -0.002, angle 121.8 deg, RMSE 0.031 K, all matching. The standard errors are not: the same points give +/- 0.0064 on each component, +/- 0.0045 on C and +/- 1.8 deg, about twice the quoted values. The plotted data give R^2 = 0.954, not the printed 0.916. Residuals are correlated in angle, so even these errors are likely too small. Background gradients (C-03) add to the x component: the frame corners at 3 A differ left to right by about 0.18 K, roughly -0.03 K at the 0.54 mm radius if linear. The clip regions give nearer -0.05 K but include real contact heating. Either is a noticeable part of -0.106 K.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Errors from residuals and a systematic term for background and circle centre (P-2, P-7).

**Strongest reading.** Central values of the fit to this image are right; their precision is overstated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3g, h
- **Would settle it:** Recompute errors and R^2, and repeat the fit after background removal with varied circle radius and centre.
- **Summary:** Central values reproduce; errors are about half what the plotted data give and R^2 does not match.

### C-05: Rotation demonstrates the transverse Peltier effect

**Claim (verbatim).** "The significant rotation of temperature gradient vector ∇T relative to the direction of the current density Jc demonstrates the transverse Peltier effect in MoSi2" (p. 4)

**Internal evidence.** The y component (0.17 K at 0.54 mm radius) is robust (C-01). The full angle of 122 deg is not a property of the crystal: its x component mixes contact Peltier heating and image background (C-04).

**Literature.** For transverse effects the temperature field depends on thermal boundary conditions [C-006].

**Alternatives.** Contact Peltier heating alone would give a gradient along the current, not across it. Clip asymmetry could give some y gradient; the interface-only calculation that addresses this is in the unavailable supplement (C-07). Its size would be a fraction of the x component, too small and without the matched sign argument of C-01.

**Standard practice.** A current-along-axis control would be direct (P-3); optional.

**Strongest reading.** The transverse component demonstrates the effect. The claim does not assert the angle is intrinsic.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-i
- **Summary:** The transverse component is robust, though the angle itself mixes other contributions.

### C-06: Linear profile

**Check.** In Fig. 3i the profile rises from about 0.25 K at edge A to about 0.45 K near 1.0 mm, falls close to linearly to about -0.37 K near 3.0 mm, and returns to about -0.2 K at edge E. It is linear over the central part only; the turn-over at the edges may be image blur.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3i
- **Would settle it:** Give the fitted range and residuals.
- **Summary:** Linear between about 1.1 and 2.9 mm, not up to the edges.

### C-07: Interface Peltier effect is small

**Claim (verbatim).** "Note that the ordinary Peltier effect at the Cu/MoSi2 interfaces is relatively small compared with the transverse effect (Fig. S6 in Supplementary Material)." (p. 3)

**Internal evidence.** Fig. S6 was not available (not in arXiv ancillary files; publisher page refused access). The measured vector has an x component 0.6 times its y component. An estimate from coefficients, (S_Cu - S_xx) about 1.8 + 2.5 = 4 uV/K (S_Cu from recollection) against S_yx about 10 uV/K, gives a ratio near 0.4, before geometry. "Relatively small" may hold, but not negligible.

**Literature.** Seebeck components from ref. 25 [C-001].

**Alternatives.** Not applicable: this claim is itself the exclusion of an alternative.

**Standard practice.** Show the interface-only result and its amplitude against the full calculation (P-3, P-12).

**Strongest reading.** Cannot be judged without the figure. No headline claim depends on it: the top-bottom contrast develops across a current along x (Figs. 3b, 4c-e, p. 3), and the full FEM, which includes the interfaces, reproduces it (Fig. 3c).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 3h
- **Would settle it:** Fig. S6 with amplitudes, placed in the main text.
- **Summary:** The one figure that sizes the main competing source was not available.

### C-08: Current bending is minor

**Check.** Rests wholly on Fig. S5, which was not available. The clips contact only part of an irregular crystal, so the current field is not uniform.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S5.
- **Summary:** Evidence is only in the supplement.

### C-09: FEM qualitatively reproduces the f image

**Check.** Fig. 3c shows warm top, cold bottom and weak warm-left, cool-right clips on the same +/- 0.4 K scale as the data. The agreement is qualitative as claimed; inputs and thickness are not stated (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Pattern and rough size agree.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
