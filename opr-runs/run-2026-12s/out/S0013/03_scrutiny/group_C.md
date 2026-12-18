# Group C: Delay-time response and the 1.7 THz oscillation

### C-01: Prompt response followed by oscillations

**Check.** Fig. 3a (red) shows ΔI/I0 swinging between about +0.25 and −0.35 (± 0.03) within the first ≈ 1 ps, tracking E_THz(t), followed by oscillation of decreasing amplitude out to ≈ 2–3 ps that, at the noise level of the data (scatter ≈ ± 0.1), is not clearly distinguishable beyond that. The measured E_THz(t) (green) itself oscillates: its first peaks are spaced by ≈ 0.6 ps (near 0, 0.6, 1.2, 2.1, 2.6 and 3.2 ps, read from Fig. 3a at 300 dpi) and weaker, more irregular structure continues through the 8-ps window, so "oscillations persisting for several picoseconds" describes the data and the drive alike.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trace shows a field-following transient and subsequent oscillation; the drive waveform also rings.

### C-02: A 1.7 THz oscillation with 1.6-ps decay

**Claim (verbatim).** "a pronounced oscillatory component remains (purple circles in Fig. 3a), which is described by a damped sinusoidal function with a frequency of 1.7 THz and a decay time of 1.6 ps (purple line)." (p. 7)

**Internal evidence.** The residual is what is left after subtracting a E_THz(t) + b E_THz²(t), with a and b fitted together with six oscillator parameters (Eq. 1, eight free parameters), using the free-space waveform. The FFT of the residual peaks at 1.7 THz (Fig. 3b; ± 0.1 THz, with an 8-ps window giving 0.125 THz spacing) and the FFT of E_THz(t) peaks at the same 1.7 THz (Fig. 3c), which the paper notes ("nearly coincides with the spectral maximum", p. 8). The decay time and frequency come without uncertainties; the purple data show scatter comparable to the oscillation after ≈ 2 ps (Fig. 3a, purple circles).

**Alternatives.** (1) The prompt response is not necessarily a frequency-independent multiple of the free-space field: the field inside the crystal differs from the measured free-space waveform by a frequency-dependent amplitude and phase (interface Fresnel factor, dispersion and absorption in LiNbO3), so a subtraction using one real constant a leaves a residual at the frequencies where the drive is strongest, i.e. at 1.7 THz. (2) The drive itself rings with a ≈ 0.6-ps spacing for its first ≈ 3 ps and with weaker structure through the window (Fig. 3a, green), so the residual is expected to contain a component at the drive's own frequency. That the residual's line is narrow (Fig. 3b, about the 0.125 THz resolution of the window) against a drive spectrum ≈ 1.5 THz wide (Fig. 3c) does not separate the two: a drive that rings for several cycles also has a narrow component at its ringing frequency. The paper's own text attributes the late-time discrepancies to re-excitation by "subsequent features in E_THz(t)", which acknowledges that the drive continues. Nothing in the paper separates these from a resonance: no variation of the drive spectrum, no field-strength scan of the oscillation, no alternative subtraction.

**Standard practice.** A coherent-oscillation claim would normally show that the frequency does not follow the drive, an amplitude-versus-field dependence, and the unsubtracted data with fit uncertainties (P-3, P-8, P-9, P-10, P-24). Only a polarity-reversal check (C-03) is shown.

**Strongest reading.** After removal of the best-fit prompt terms, the diffraction signal contains a residual with spectral weight at 1.7 ± 0.1 THz, which is the frequency of the driving pulse's maximum. That it is an oscillation with an intrinsic frequency and a 1.6-ps lifetime is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b,c; Eq. (1); p. 8
- **Would settle it:** the oscillation measured with the THz spectrum shifted (different DSTMS pump wavelength or a filter) to see whether 1.7 THz stays fixed, plus a fit with uncertainties and the internal-field transfer function.
- **Summary:** A residual at the drive's own peak frequency is found; its separation from the driving waveform and the fitted lifetime are not demonstrated.

### C-03: Polarity reversal and "direct coupling of a lattice mode"

**Check.** Supp. Fig. S2b shows the signal for the reversed polarity; the calculated purple curve with sign-reversed E and oscillation but unchanged E² "reasonably reproduces" it, with admitted deviations at early times (the first ≈ 0.5 ps in S2b are visibly off). A linear response of any kind (a lattice mode, but equally the residual of a linear model mismatch, as in C-02) changes sign with the field. So the field-odd character is consistent with the interpretation and does not distinguish it from the alternative in C-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. S2; Supp. Note 3
- **Would settle it:** an amplitude-versus-field series of the oscillation, which for a linear mode scales as E.
- **Summary:** Sign reversal is shown with early-time deviations, but is not specific to a lattice mode.

### C-04: The oscillation is a coherently driven phonon-polariton (A1)

**Claim (verbatim).** "we attribute the 1.7 THz oscillation to a coherently driven phonon-polariton involving an A1-symmetry lattice vibration." (p. 9; Abstract)

**Internal evidence.** Three arguments: the dispersion in Fig. 3d, the symmetry selectivity of (0012) (C-09), and the field-odd sign (C-03). Fig. 3d does not discriminate: its dispersion is built from a dielectric model whose low-frequency part is not measured (C-05), and any frequency within the THz band has a polariton wavevector (k ≈ n·ω/c, n ≈ 5.3 in the paper's own model). In the paper's Table S1 the lowest oscillators that are lattice resonances are at 5.63, 6.92 and 7.4 THz; at 1.7 THz the dielectric constant is ≈ 28 (ε1 = 27.8, from Table S1), i.e. the polariton is on the lower branch, mostly electromagnetic. A lattice displacement there follows the field quasi-statically; the frequency of such a mode at a given k is fixed by the drive, not by a lattice resonance. The paper adds that the X-ray probe has no wavevector selection (the polariton wavevector, 1.5 × 10⁻⁵ Å⁻¹ by Supp. Note 5, is much smaller than the peak width), so nothing picks 1.7 THz out of the broadband drive.

**Literature.** The cited work on direct THz driving of LiNbO3 polaritons (C-001) found that the detected frequency (3.9 THz) was fixed by the probe's wavevector selection, with an optical probe; for the X-ray probe here that selection is absent by the paper's own estimate. [39] is cited for an 800-nm ISRS list that a 1967 record cannot carry (C-005, F-04).

**Alternatives.** (a) Residual of the drive (C-02): not excluded by any measurement. (b) A reflected or multiply-scattered THz component in the sample or optics. (c) A polariton wave-packet which is the THz pulse itself in the crystal, so that "phonon-polariton" describes the drive's propagation rather than a separately excited coherent mode. The paper supplies no experiment that tells (a)–(c) from a resonance: no variation of the drive, of the crystal orientation or thickness, and no field scan.

**Standard practice.** Mode assignment needs a frequency independent of the drive (P-24), an amplitude-versus-field relation, and a control (P-6, P-7).

**Strongest reading.** The diffraction signal contains a THz-driven component at the pulse's spectral maximum whose symmetry is compatible with A1 lattice displacement along c; the assignment to a resonantly excited phonon-polariton with its own frequency and damping is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c,d; p. 8; Supp. Note 4, Supp. Note 5, Table S1; C-001
- **Would settle it:** the oscillation frequency and lifetime versus THz spectrum, field strength and crystal thickness; if they stay at 1.7 THz and 1.6 ps, a resonance is shown.
- **Summary:** A driven component compatible with A1 symmetry is present; nothing separates a polariton resonance from the drive's own ringing.

### C-05: The polariton dispersion in Fig. 3d

**Check.** Supp. Fig. S3 (read at 300 dpi) shows the measured reflectivity (red) starting at ≈ 5.0 THz (± 0.3 THz); below that only the model curve is drawn. Table S1 sets the oscillators at 1.3, 2.4, 3.4 and 4.1 THz (Δε = 1.13, 1.42, 0.79, 0.25, γ = 1.0 THz) from "reported parameters … obtained from pump–probe spectroscopy" [S4]–[S8], which are polariton frequencies detected at particular probe wavevectors, not oscillators of the dielectric function. Within the paper's own formula the resulting ε2 at 1.7 THz is ≈ 5.6 and the intensity attenuation length ≈ 27 µm (α ≈ 370 cm⁻¹; field amplitude 1/e length ≈ 53 µm) (recomputed from Table S1; ε1 = 27.8), an absorption length far shorter than the 0.5-mm thickness that the analysis of Fig. 4 assumes (D-05). With this table k(1.7 THz) = 1.9 × 10³ cm⁻¹, not the 1.5 × 10³ cm⁻¹ of Supp. Note 5 (25% apart; either is ≪ the peak width, C-06). The sum of oscillator strengths plus ε∞ = 7 gives 28.6, matching the static ε33 by construction. Thus the statement "determined from the measured … reflectivity" holds for ≳ 5 THz only; the 1.7 THz point rests on assumed oscillators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. S3; Supp. Note 4; Table S1; Fig. 3d
- **Would settle it:** reflectivity or transmission (THz-TDS) data below 4 THz and a fit without borrowed polariton frequencies.
- **Summary:** The measured spectrum does not reach 1.7 THz; low-frequency oscillators are borrowed polariton frequencies and imply a very lossy crystal at 1.7 THz.

### C-06: Polariton wavevector is smaller than the Bragg peak width

**Check.** Recomputed: FWHM 0.007° → ΔQ = Q cot φ Δφ = 5.276 × 1.64 × 1.22 × 10⁻⁴ = 1.06 × 10⁻³ Å⁻¹. The polariton wavevector 1.5 × 10³ cm⁻¹ (or 1.9 × 10³ cm⁻¹ from Table S1) corresponds to 1.5 × 10⁻⁵ to 1.9 × 10⁻⁵ Å⁻¹, i.e. 55–70 times smaller. The claim is hedged ("may remain unresolved"). Its consequence is that the probe integrates over all polariton wavevectors up to ≈ 10⁵ cm⁻¹, with no wavevector selection (unlike the optical probes of C-001), which is also noted in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The estimate is right to an order of magnitude and robust to the 25% difference between k values.

### C-07: Amplitude of about 0.6 mÅ

**Check.** 0.6 mÅ ÷ 13.87 Å = 4.3 × 10⁻⁵ (c-axis constant from C-013, unverified), the same as the prompt strain scaled to 0.42 MV/cm (1.43 × 10⁻⁵ × 3 = 4.3 × 10⁻⁵), so "comparative" is consistent. The conversion from ΔI/I0 to a displacement is not shown; it assumes a pure peak shift on the rising side of the rocking curve, while a field-even intensity change of comparable size exists (B-08) and the free-space field is used. The figure reference "Fig. 2a" appears to mean Fig. 3a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9; Fig. 3a
- **Would settle it:** the conversion shown from a rocking curve at the delay of the oscillation, with the even part removed.
- **Summary:** The number is self-consistent with the prompt strain, but its derivation is not shown and a wrong figure is cited.

### C-08: Contrast with thin-film dynamics

**Check.** The cited thin-film work (C-002) has a delayed expansion at a time set by film thickness divided by sound velocity (90 nm / 6000 m/s = 15 ps), together with a prompt response; for a 0.5-mm crystal probed at its surface layer, an acoustic delay is set by the probed depth and is far beyond the 8-ps window, so the absence of a delayed expansion in 8 ps is expected from the sample geometry, not evidence of a different mechanism. The other cited contrast, [42] (C-015), is also a thin-film study (LaAlO3 films). The statement also depends on C-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 10; Fig. 3a; C-002
- **Would settle it:** a thin-film LiNbO3 sample or a nanosecond delay scan.
- **Summary:** No delayed expansion is seen in 8 ps, as expected for a bulk crystal whatever the mechanism.

### C-09: (0012) is first-order sensitive to A1 distortions

**Check.** For a (00l) reflection the structure factor depends on atomic displacements along c; E-symmetry displacements are perpendicular to c and enter only in second order. This is standard diffraction symmetry; no source was opened (judgement from established crystallography).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard symmetry argument for a (00l) reflection.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (D-07, D-08, F-01, F-02)
- Registry changes made in this phase: none
