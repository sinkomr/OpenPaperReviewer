# Phase 3: Group E, Azimuthal modulation and annulus

### E-01: Azimuthal modulation of the edge

**Claim (verbatim).** "for ϵdd ≳ 1.6 we also observe significant azimuthal density modulation of the fluid's boundary" (p. 4; abstract; Figs. 1d, 4)

**Internal evidence.** Single shots at ε_dd = 1.7 and 1.8 show separate bright spots along the edge (Fig. 1d). The disc contrast rises from about 0.3 at ε_dd ≤ 1 to 0.66 near 1.85, with a steeper part above 1.6. The floor of 0.3 shows that max–min contrast includes noise.

**Literature.** Predicted for box traps [C-002].

**Alternatives.** Noise growth alone would not give the ordered spots; bulk modulation appears at the same ε_dd.

**Standard practice.** An azimuthal power spectrum would be a better measure than max–min.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 4c
- **Summary:** Images and contrast show the modulation appearing.

### E-02: Modulation period

**Claim (verbatim).** "we observe a pronounced growth in density modulation with a lengthscale that closely matches the rotonic expectation 2πℓz" (p. 4; Fig. 4a)

**Internal evidence.** No spectrum or fitted period is given. The reviewer's azimuthal Fourier transform of the published ε_dd = 1.9 single shot has its strongest broad weight at mode numbers 15–18 on a radius of 7.35 µm (period about 2.7 µm), with other peaks at 4 and 8; the 2πℓ_z bar measures about 3.2 µm, and 2πℓ_z at 193 Hz is 3.5 µm. This is one published image after colour mapping, so it is indicative only.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** An ensemble-averaged azimuthal power spectrum (P-3).

**Strongest reading.** A period of the order of 2πℓ_z.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Mean azimuthal power spectrum over all shots, with ω_z stated.
- **Summary:** The order of magnitude fits; a close match is not quantified.

### E-03: Random modulation phase

**Check.** The averaged image is nearly smooth (azimuthal rms about 0.15 of the mean against 0.60 in the single shot, reviewer's estimate from the image).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The average is far smoother than a single shot.

### E-04: Simulation against experiment

**Claim (verbatim).** "We also simulate our experiment via real-time evolution under the GP equation and show illustrative images in Fig. 4b, which closely match the observed profiles." (p. 4-5; Fig. 4b; Fig. S2)

**Internal evidence.** Both show spots on a ring. The simulated contrast is near zero until ε_dd ≈ 1.83 and near 1 by 1.92, while the data rise smoothly to 0.8; the simulated disc modulates only between 2.00 and 2.10 (Fig. S2), against about 1.6–1.7 observed, and shows radial rings not seen. The paper states a somewhat higher critical value and sensitivity to atom number, without showing the latter.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show the atom-number and wall sensitivity; convolve images with resolution (P-20).

**Strongest reading.** Qualitative similarity at higher ε_dd.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; Fig. S2
- **Would settle it:** Finite-temperature simulation with measured wall and resolution, scanned in N.
- **Summary:** Qualitative resemblance, with a shifted and much sharper onset.

### E-05: Analogy with the annulus

**Claim (verbatim).** "Increasing the dipolar character leads to an azimuthal density modulation of the fluid's boundary, which we show to be analogous to the behaviour of a quasi-one-dimensional fluid confined in an annular optical potential." (Abstract, p. 1; Fig. 4)

**Internal evidence.** Disc-edge and annulus contrasts rise together, the annulus about 0.05–0.15 higher, with matched radius, density and sequence. Both show spots.

**Literature.** Roccuzzo et al. describe the box edge as a quasi-1D ring [C-002].

**Alternatives.** The shared noise floor contributes to the similarity below ε_dd ≈ 1.4; the rise above 1.6 is common to both and is not noise alone.

**Standard practice.** Compare periods and spectra as well.

**Strongest reading.** As written, as a qualitative analogy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-002
- **Summary:** Contrast grows similarly in the two geometries.

### E-06: Dynamical instability in the simulation

**Claim (verbatim).** "This indicates that the modulation observed under real-time evolution of the GP equation corresponds to a dynamical instability associated with an azimuthal rotonic mode" (p. 5)

**Internal evidence.** The onset of modulation in real time coincides with the ground state changing to a droplet (Fig. S2 annulus 1.80 to 1.90; arrow at 1.81). No Bogoliubov frequencies are computed, so an imaginary roton frequency is inferred, not shown.

**Literature.** An edge supersolid transition is found in box-trap simulations [C-002].

**Alternatives.** Nonlinear excitation by the ramp; the coincidence with the ground-state change argues against it for the annulus.

**Standard practice.** Bogoliubov spectrum would be optional.

**Strongest reading.** As written, hedged by "indicates".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. S2; C-002
- **Summary:** The coincidence with the ground-state transition supports the reading.

### E-07: Why the measured onset is gradual

**Claim (verbatim).** "In the experiment, the non-zero temperature necessarily results in substantial thermal density fluctuations as we approach this instability, which makes the growth in contrast more gradual." (p. 5)

**Internal evidence.** No finite-temperature simulation is shown. The measured contrast is already 0.3 at ε_dd = 0.6, far from the instability, so imaging and shot noise contribute to the gradual curve.

**Literature.** Not needed.

**Alternatives.** Noise floor of the max–min statistic, three-body loss, ramp dynamics; none excluded.

**Standard practice.** Stochastic or finite-temperature GP (P-20).

**Strongest reading.** Thermal fluctuations are one plausible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Finite-temperature simulation processed with the same contrast definition.
- **Summary:** No calculation or control isolates thermal fluctuations as the cause.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
