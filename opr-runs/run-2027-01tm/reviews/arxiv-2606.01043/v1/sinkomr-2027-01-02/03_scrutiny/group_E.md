# Phase 3: Group E, Quantum oscillations

### E-01: SdH oscillations observed
**Claim (verbatim).** "clear SdH oscillations are observed in the high-field region of the TMR data [Fig. 5(c)]" (Sec. V; Abstract)

**Internal evidence.** Digitized maxima of Fig. 5c lie at 0.104, 0.116, 0.141, 0.166/0.175, 0.213, 0.272 and 0.347 T^-1: the spacing of neighbouring maxima grows from 0.012–0.03 T^-1 at high field to 0.06–0.075 T^-1 at low field, and a 24 T oscillation needs 0.042 throughout. A Fourier transform of the plotted trace gives 25 T for 1/H < 0.25 T^-1 but mainly 7 and 17 T over the whole trace. Amplitude does not fall toward low field. From Fig. 4: μ = 1/(n e ρ) = 1/(1.5×10^27 × 1.6×10^-19 × 6.7×10^-5) = 6×10^-5 m²/V·s, so μB ≈ 7×10^-4 at 12 T, and k_F l ≈ 0.5. If ρ were in µΩ·cm, μB would still be below 1 at 12 T and about 0.2 at 2.5 T.

**Literature.** The cited precedents concern other materials; [24], [36], [38] were not opened.

**Alternatives.** Background-subtraction residue, noise or instrumental structure; the oscillation (±15 µΩ) is about 10^-5 of the 6.7 Ω fit resistance.

**Standard practice.** Temperature and angle dependence with Lifshitz–Kosevich mass and Dingle analysis, stated background, and repeat sweeps (P-9, P-10). None is given.

**Strongest reading.** The trace has structure, part of which is near 24 T above 4 T. It is not shown to be quantum oscillation. The units conflict (Ω in Eq. 2, mΩ·cm in Fig. 4a) and a surface channel of much higher mobility than the average could change the estimate, hence Medium.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d; Fig. 4a,b
- **Would settle it:** Raw R(H) on several sweeps and temperatures showing LK damping at a stable frequency.
- **Summary:** Extrema are not evenly spaced in 1/H over the plotted range, and the mobility implied by the transport data is far too low for quantization.

### E-02: Dominant frequency
**Check.** The plotted spectrum has points about 6 T apart, so the peak is 24 T with roughly ±3 T, not four-figure precision. The window and padding are not stated; including the low-field part of Fig. 5c moves the weight below 20 T (see E-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c,d
- **Would settle it:** State the window and show its effect.
- **Summary:** The spectrum is sampled every 6 T and its dominant peak depends on the field window.

### E-03: Fermi wave vector
**Check.** k_F = (2eF/ħ)^1/2 = 2.70×10^8 m^-1. As a 2D pocket this is n = k_F²/4π ≈ 6×10^11 cm^-2; as a 3D sphere 7×10^17 cm^-3, about 2000 times below the Hall density, and much smaller than the ≈0.09 Å^-1 contour of Fig. 2e. The paper does not relate it to any calculated or measured band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 6
- **Summary:** The arithmetic is correct.

### E-04: Berry phase
**Claim (verbatim).** "the extracted intercept corresponds to a Berry phase close to π, supporting the existence of topologically non-trivial surface states" (Sec. V, Fig. 5e; Abstract)

**Internal evidence.** A least-squares line through the eight plotted points gives slope 26.5 ± 0.4 T and intercept 0.34 ± 0.06 (statistical), which the dashed line of Fig. 5e also shows. By the paper's relation γ = φB/2π this is φB = 0.68π. With the slope fixed at the FFT value the intercept is 0.77 ± 0.13. The points at N = 3 and 3.5 do not sit on the extrema of Fig. 5c that their indexing implies.

**Literature.** Assigning integers to ρxx maxima is consistent, for ρxx ≫ ρxy, with Ando [C-002], who also advises fixing the slope from the Fourier frequency. [40] could not be opened.

**Alternatives.** A phase from non-periodic structure has no meaning (E-01); bulk bands can also give shifted phases.

**Standard practice.** Stated convention, fixed slope, uncertainty on the intercept (P-13).

**Strongest reading.** The authors can reply that 0.34 is nearer 1/2 than 0, and "close" is loose. The plotted points therefore do not exclude a non-zero phase, but with a free slope 11 % above the FFT value, 0.77 at fixed slope and no established periodicity (E-01), they do not determine it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5c,e; C-002
- **Would settle it:** Fan analysis of σxx at higher field with the slope fixed and several samples.
- **Summary:** The plotted fan points extrapolate to 0.34 ± 0.06, not 0.5, and to 0.77 if the slope is fixed at 23.93 T.

### E-05: Dirac-like surface states from SdH
**Claim (verbatim).** "Shubnikov-de Haas oscillations observed for H ∥ c yield a Berry phase close to π, consistent with Dirac-like surface states" (Abstract; Sec. VIII)

**Internal evidence.** The Berry phase is not established (E-04). No tilt or thickness dependence of the oscillation is reported, and the pocket is not matched to Fig. 2e or Fig. 3.

**Literature.** None further.

**Alternatives.** A small bulk pocket, or no quantum oscillation at all.

**Standard practice.** Angle dependence scaling with B cos θ and thickness dependence (P-5, P-7).

**Strongest reading.** Nothing beyond E-03: if the 24 T structure is a quantum oscillation, it is a small pocket of unknown location.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Fig. 5; Sec. V
- **Would settle it:** Tilted-field SdH at several angles.
- **Summary:** A π phase is not established, and nothing ties the pocket to a surface.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
