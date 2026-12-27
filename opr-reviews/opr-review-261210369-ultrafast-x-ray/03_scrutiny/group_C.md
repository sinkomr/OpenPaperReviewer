# Group C: Time-resolved diffraction and the 1.7 THz oscillation

Re-read: pp. 7–11, Fig. 3 (p. 26), Suppl. Notes 3–5 (pp. 33–36), Figs. S2–S3 (pp. 49–50), Table S1.

### C-01: Initial changes follow E(t); an even term is needed near 0.5 ps

**Check.** Fig. 3a shows ΔI/I0 (at φ = 31.373°, near the peak) dipping and rising in step with the first cycle of E_THz(t), with a feature near 0.5 ps that tracks −|E|² (orange). The need for an E² term is consistent with the field-even rocking-curve response (B-08). No error bars or I0 normalization are described (P-44), but the effect is large (tens of per cent) compared with the scatter before time zero.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Residual oscillation at 1.7 THz with 1.6-ps decay (headline)

**Claim (verbatim).** "After subtracting these instantaneous contributions from the experimental data, a pronounced oscillatory component remains (purple circles in Fig. 3a), which is described by a damped sinusoidal function with a frequency of 1.7 THz and a decay time of 1.6 ps (purple line)." (p. 8; Abstract)

**Internal evidence.** The residual in Fig. 3a (purple circles) shows two or three clear cycles in the first ~2 ps and then noise-level scatter; its FFT (Fig. 3b) has a sharp peak at ~1.7 THz. A 1.6-ps amplitude decay corresponds to a Lorentzian FWHM of 1/(π × 1.6 ps) ≈ 0.20 THz, consistent with the width in Fig. 3b. So a 1.7 THz component beyond a·E + b·E² is shown. Three points limit what it means:
1. The subtracted terms are built from the free-space waveform measured by EO sampling in GaP. Inside LiNbO3 the field is changed by Fresnel transmission, dispersion and absorption, and the X-ray integrates over a depth through which the THz pulse propagates (P-37, P-39). Any such difference between the true driving field and the model leaves a residual concentrated where the field spectrum is strongest, at ~1.7 THz.
2. The incident waveform itself (green, Fig. 3a) keeps oscillating with large amplitude for the whole 8-ps window, so the field is present during the "decay". The paper notes that discrepancies at long delays "may arise from the re-excitation of the 1.7 THz oscillation by subsequent features in ETHz(t)" (p. 8).
3. No fitted parameter carries an uncertainty, the other parameters of Eq. (1) (a, b, A, t_on, t_phase, ϑ) are not reported, and no residual of the full fit is shown (P-3, P-47, P-48, P-50).

**Literature.** Not applicable to the extraction itself.

**Alternatives.** (a) Mismatch between the free-space and internal waveforms (not tested); (b) driven response to the ringing tail of the pump (acknowledged in part, not modelled); (c) a genuine damped mode. Nothing in the paper separates (c) from (a) and (b); C-07 makes (a)–(b) more plausible, not less.

**Standard practice.** A decay time presented as a property of a mode needs a fit that convolves the model with the actual driving field, with uncertainties, and ideally a test with a different pump spectrum (P-28, P-39, P-46).

**Strongest reading.** After subtracting terms in E(t) and E²(t) built from the free-space waveform, ΔI/I0 at one angle retains a ~1.7 THz component lasting about 2 ps, which a damped sine with τ ≈ 1.6 ps describes. That 1.6 ps is a decay time of a lattice mode is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a (green waveform rings to 8 ps), Fig. 3b, p. 8
- **Would settle it:** A fit of the full delay trace with a linear response function convolved with the internal THz field (calculated from the measured waveform), with parameter uncertainties, repeated with a pump spectrum peaked elsewhere.

### C-03: FFT peaks at 1.7 THz

**Check.** Fig. 3b shows both spectra peaking at ~1.7 THz. As a statement about the residual's spectrum it holds; "the coherent oscillation" is judged under C-02 and C-10.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Eq. (1) reproduces the overall temporal evolution

**Check.** The red line in Fig. 3a follows the main excursions of the data over 8 ps, with visible misfits at later delays that the paper acknowledges (p. 8). No goodness of fit, residual or parameter values are given (P-47, P-48), so "reproduces the overall temporal evolution" is a visual statement, and it holds at that level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Polarity reversal reproduced by reversing E and the oscillation

**Claim (verbatim).** "The observed temporal response could be reasonably reproduced by reversing the signs of both ETHz(t) and the 1.7 THz oscillatory component while keeping the E²THz(t) component unchanged." (p. 8; Suppl. Note 3)

**Internal evidence.** Fig. S2b (0–2 ps only) shows the negative-polarity data with a calculated curve, not a fit. The calculated curve captures the sign of the main dip near 0 ps and the oscillation phase after ~0.5 ps; Suppl. Note 3 itself notes "deviations remain in the initial response". The green and orange waveforms in Fig. S2b are not the exact negatives of those in Fig. S2a (their shapes differ), so the reversed pulse is not a pure sign change. No quantitative comparison (residuals, fitted amplitudes for each polarity) is given.

**Literature.** Not applicable.

**Alternatives.** If the oscillatory residual is a mismatch between internal and modelled field (C-02), it is also odd in E, so oddness does not discriminate.

**Standard practice.** Fitting both polarities with shared parameters and reporting the oscillation amplitude and phase for each would test the claim (P-6, P-46).

**Strongest reading.** The negative-polarity trace is qualitatively consistent with an oscillation whose sign follows the field, over 2 ps.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; Suppl. Note 3
- **Would settle it:** A joint fit of both polarities with the oscillation amplitude free for each, with uncertainties.

### C-06: Field-odd character consistent with direct coupling of a lattice mode

**Check.** A response odd in E is what direct linear coupling to the field gives; the sentence says "consistent with", which is true. It does not distinguish a resonant lattice mode from the linear driven response to the field (C-02 alternatives).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-07: Oscillation frequency coincides with the pump spectral maximum

**Check.** Fig. 3b and Fig. 3c both peak at ~1.7 THz. This is an observation and it holds. It is also the observation that most weakens the assignment of 1.7 THz as an intrinsic frequency (C-10): the oscillation is at the frequency where the drive is strongest.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-08: (0012) is sensitive to A1 distortions to first order

**Check.** For a scattering vector along c*, the first-order change in the structure factor is proportional to G·u, so only displacements along c (A1 modes in 3m) contribute; E-mode displacements perpendicular to c do not. Standard symmetry argument.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-09: Phonon-polariton dispersion and A1 branches (Fig. 3d)

**Claim (verbatim).** "Figure 3d shows the phonon-polariton dispersion (yellow circles) determined from the measured terahertz-to-far-infrared reflectivity spectrum (Supplementary Fig. S3) and the reported data (Supplementary Note 4), together with the spectrum of the imaginary part of the dielectric function ε2 spectrum (pink line), revealing the A1 phonon-polariton branches of LiNbO3 [39, 40]." (p. 9)

**Internal evidence.** In Fig. S3 the measured reflectivity and the Kramers-Kronig ε1, ε2 (red) start at about 5 THz; below that only the model (green) is drawn. The model (Table S1) inserts four oscillators at 1.3, 2.4, 3.4 and 4.1 THz, each with Δε = 1.0 fixed, described as "the reported parameters of the A1 modes … obtained from pump–probe spectroscopy [S4–S8]", plus ε∞ = 7 fixed. The vertical "branches" in Fig. 3d at those frequencies come from these inserted oscillators. So the dispersion near 1.7 THz is not determined from the measured spectrum; it is set by the model. The KK range, extrapolations and reflectance reference are not given (P-30). The model's static limit, ε∞ + ΣΔε = 7 + 11.5 = 18.5, differs from the ε33 = 30 used in Suppl. Notes 9–10 (P-16).

**Literature.** Kojima et al. [40], cited for this sentence, measured the A1 dielectric function by far-infrared ellipsometry from 40 to 700 cm⁻¹ and report that "All the four TO modes with A1(z) symmetry were clearly observed", the lowest at 254 cm⁻¹ (7.6 THz), and that "any anticrossing predicted by the previous impulsive Raman scattering experiment was not observed" [C-007, abstract]. Kaminow and Johnston [43] list LiNbO3's polar modes as "4A1 + 9E" [C-003, abstract]. Barker and Loudon [39] fitted the infrared reflection from 70 cm⁻¹ (2.1 THz) upward [C-004, abstract]. None of these reports A1 TO modes at 1.3–4.1 THz. The frequencies inserted from ISRS work are polariton frequencies observed at the wavevectors those experiments selected (as the paper itself says on p. 9), not TO resonances of ε(ω).

**Alternatives.** Weak defect- or disorder-related absorption below 5 THz could exist, but at Δε = 1 each the inserted oscillators would carry a third of the model's total static dielectric strength, which [40] would have seen.

**Standard practice.** Polariton dispersion is computed from a dielectric function measured (or reliably known) at the frequencies of interest (P-30, P-46, P-49).

**Strongest reading.** Above ~5 THz the measured reflectivity and KK analysis give A1 phonon features consistent with the literature. The "A1 phonon-polariton branches" at 1.3–4.1 THz shown in Fig. 3d are inconsistent with the source the paper cites for them.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3 (no data below ~5 THz), Table S1, Suppl. Note 4; C-007; C-003
- **Would settle it:** The measured THz dielectric function of the same crystal along c from 0.5 to 5 THz (e.g. THz time-domain transmission), and the dispersion recomputed from it.

### C-10: Assignment to a coherently driven A1 phonon-polariton (headline)

**Claim (verbatim).** "On the basis of this dispersion, the symmetry selectivity of the X-ray probe, and the field-odd character of the observed oscillation, we attribute the 1.7 THz oscillation to a coherently driven phonon-polariton involving an A1-symmetry lattice vibration." (p. 9; Abstract)

**Internal evidence.** The three grounds: the dispersion (C-09, its low-frequency part contradicted by [40]); A1 selectivity (C-08, sound); field-oddness (C-05/C-06, consistent but not discriminating). The oscillation frequency equals the pump's spectral peak (C-07). The p. 12 model then treats 1.7 THz as "the phonon-polariton resonance" with ω_pp = 1.7 THz.

**Literature.** Below the lowest A1 TO mode (7.6 THz [C-007]), a THz wave inside LiNbO3 polarized along c is itself the lower-branch A1 phonon-polariton: "In ferroelectric materials, terahertz radiation propagates by driving infrared-active lattice vibrations, resulting in phonon-polariton waves" [C-009, abstract of [41]]. Dastrup et al. [30] show that a broadband THz pulse drives the forward polariton, detected at 3.9 THz in their geometry [C-008]. On that reading the attribution is true in a broad sense: any lattice response to the THz field inside the crystal is a driven polariton, and its frequency is the drive frequency. What is not supported is a resonance or a free mode at 1.7 THz: [40] reports no A1 mode or anticrossing there.

**Alternatives.** The 1.7 THz component may be the field-following (forced) response at the drive's dominant frequency, left over by subtracting a model built from the free-space waveform (C-02). That is the same physical object (the THz field and its lattice polarization) but not a mode with a 1.6-ps lifetime.

**Standard practice.** An intrinsic-mode assignment normally rests on a frequency that does not move with the pump spectrum, free oscillation after the drive has passed, and agreement with the measured dispersion at the probed wavevector (P-28, P-39).

**Strongest reading.** The THz-driven lattice response seen in (0012) diffraction includes a field-odd A1-type component at the pump's dominant frequency, as expected for the THz field propagating as a lower-branch polariton. That 1.7 THz is a polariton resonance with an intrinsic 1.6-ps decay is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Fig. 3b,c, Fig. S3, Table S1, p. 12; C-007; C-009; C-008
- **Would settle it:** The delay scan repeated with a THz spectrum peaked at a different frequency (or narrowband pulses at two frequencies): an intrinsic mode stays at its frequency, a driven response follows the pump.

### C-11: Oscillation amplitude ≈ 0.6 mÅ at 0.42 MV/cm

**Claim (verbatim).** "This oscillatory component is comparative with the observed lattice response, corresponding to a c-axis lattice deformation with an amplitude of approximately 0.6 mÅ at 0.42 MV/cm (purple line in Fig. 2a)." (p. 9)

**Internal evidence.** Fig. 2a has no purple line; Fig. 3a has. The paper does not describe how an intensity change at one angle was converted into a lattice-constant amplitude. Recomputed: the rocking-curve strain scaled linearly from 0.14 to 0.42 MV/cm is 4.3 × 10⁻⁵, which with c ≈ 14.3 Å (from the paper's Q = 5.276 Å⁻¹ for (0012)) gives 0.61 mÅ. The quoted amplitude appears to equal the scaled rocking-curve shift, not a quantity derived from the oscillation. "comparative" presumably means "comparable".

**Literature.** Not applicable.

**Alternatives.** Not applicable; the issue is the missing derivation.

**Standard practice.** P-9, P-17.

**Strongest reading.** If the 1.7 THz residual is read as a shift of the rocking curve, its size is of the same order as the field-odd shift of Fig. 2. The 0.6 mÅ value is not derived in the paper.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: p. 9; Fig. 2a; Fig. 3a
- **Would settle it:** The conversion from ΔI/I0 at φ = 31.373° to Δc, with the rocking-curve slope used.

### C-12: Polariton wavevector smaller than the Bragg width

**Check.** Recomputed: 1.5 × 10³ cm⁻¹ = 1.5 × 10⁻⁵ Å⁻¹, against a rocking-curve width of 5.276 Å⁻¹ × 0.007° (1.22 × 10⁻⁴ rad) ≈ 6.4 × 10⁻⁴ Å⁻¹, a factor ~40. The conclusion holds. Suppl. Note 5 takes the polariton along the external propagation direction (58.6° from c) without refraction into a medium with n ≈ 4–5, where the internal angle is about 10–12°; this changes the split between kx and kz but not the conclusion (Q-13). The wavevector implies n = k c/(2πf) ≈ 4.2 at 1.7 THz, which rests on the C-09 model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-13: No comparable delayed lattice expansion

**Claim (verbatim).** "In bulk LiNbO3, here we instead observe a 1.7 THz coherent phonon-polariton oscillation superimposed on the prompt lattice response, without a comparable delayed lattice expansion." (p. 10)

**Internal evidence.** Fig. 3a reaches 8 ps at a single angle near the peak. A delayed expansion in a bulk crystal launched at the surface would grow over a depth that sound crosses in tens of ps or more, beyond the window; a rocking curve at late delay is not shown.

**Literature.** In the BaTiO3 film of [14], the expansion has an onset of ≈ 15 ps for a 90-nm film [C-010].

**Alternatives.** An expansion developing after 8 ps, or one too small to show at the chosen angle.

**Standard practice.** Rocking curves at long delays.

**Strongest reading.** No slow intensity change at φ = 31.373° within 8 ps.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-010
- **Would settle it:** Rocking curves at delays of 10–100 ps.

### C-14: Subcycle coherent lattice deformation through polariton excitation

**Claim (verbatim).** "This contrast highlights the ability of strong terahertz electric fields to drive coherent lattice deformation on subcycle timescales through phonon-polariton excitation, distinct from the acoustic-mode-mediated strain dynamics in thin films." (p. 10)

**Internal evidence.** Subcycle field-following changes in the (0012) diffraction are shown (C-01). That they are a lattice deformation (strain) is the open point of B-03; the paper sets them against acoustic-mediated strain in films without explaining how a bulk lattice spacing can change faster than sound allows.

**Literature.** [C-010] (strain set by thickness / sound velocity).

**Alternatives.** As under B-03: optical-mode (structure-factor) and refraction effects, which are subcycle and are not strain.

**Standard practice.** P-38.

**Strongest reading.** Strong THz fields drive subcycle, field-following changes in the (0012) diffraction of bulk LiNbO3, unlike the delayed acoustic responses reported in thin films. That these are "lattice deformation through phonon-polariton excitation" is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, C-10
- **Basis:** paper: p. 10; Fig. 3a; C-010
- **Would settle it:** As for B-03.

### C-15: BaTiO3 films [14]: slower, heating-driven expansion on acoustic timescale

**Check.** Chen et al. [14] (C-010, full text, arXiv version) report that transient polarization modulations "are followed by long-lived vibrational heating effects driven by resonant excitation of the ferroelectric soft mode", and a Bragg shift with an onset "determined by the sample thickness divided by the longitudinal sound velocity". The citation supports the sentence. A published Comment on [14] (C-012) disputes its modelling of the diffracted intensities with a simplified structure-factor model, not the heating-induced strain used here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-16: LaAlO3 films [42]: expansion quadratic in field with acoustic oscillations

**Check.** Gollwitzer et al. [42] (C-011, full text, arXiv version) report an immediate lattice expansion and an acoustic breathing mode, with the long-time signal "linear in the fluence of the incident pulse (or quadratic in the peak electric field)". The citation supports the sentence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 9 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-09, C-10
- Registry changes made in this phase: none
