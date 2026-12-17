# Group D: The ~1.4-THz coherent oscillation

### D-01: A damped ~1.4 THz oscillation with the stated parameters

**Claim (verbatim).** "The resulting residual reveals a clear damped coherent oscillation, which is described well by a damped-sinusoid fit (Methods), yielding a period of T = 715.9 ± 13.2 fs (frequency f = 1.397 THz), decay time of τ = 411.8 ± 29.3 fs, and phase of φ = 26.6 ± 4.6°." (p. 15)

**Internal evidence.** The modulation is visible in the raw XFEL trace (Fig. 2b: first minimum at ≈ 0.25 ps, partial recovery to ≈ 0.6 ps, then slow decline) and in the residual of Fig. 3a (≈ +0.04 at t ≈ 0.02 ps, -0.03 at ≈ 0.28 ps, +0.012 at ≈ 0.64 ps, ≈ -0.005 at ≈ 1 ps, then small; digitised in Phase 7), with the same shape at 0.93, 1.86 and 3.7 mJ cm-2 after division by fluence (SI Fig. 7b). Recomputed: 1/0.7159 ps = 1.397 THz ✓ (46.6 cm-1). The visible record is about two cycles with a decay time of 0.41 ps, sampled every 30 fs; the quoted uncertainties are statistical fit errors (Methods p. 28), conditional on the background model (single monotonic exponential, C-02). With only ~2 cycles, the period in a different model would carry a larger systematic uncertainty than ±13 fs; I cannot quantify it from the paper.

**Literature.** Coherent oscillations of diffraction intensities after photoexcitation are well established; Rettig et al. found a ~2.2-2.3 THz oscillation of a resonant superlattice-type signal in Pr0.5Ca0.5MnO3 [C-041].

**Alternatives.** Part of the first dip-and-recovery could be non-oscillatory electronic recovery (C-02, D-08). The later extrema (≈ 0.9 ps and beyond) are small (≈ 0.01) but reproducible across fluences.

**Standard practice.** Parameter robustness to the background (P-10), reported uncertainties including systematic ones (P-3).

**Strongest reading.** The superlattice intensity contains a damped modulation with a period of about 0.7 ps (≈ 1.4 THz, FFT width ≈ 0.8 THz), reproducible across fluences; the parameter values and their uncertainties are model dependent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 3a; SI Fig. 7
- **Summary:** A reproducible damped modulation of ~0.7-ps period is visible in the superlattice trace; the fit parameters are model dependent.

### D-02: The phase is close to cosine, supporting the displacive assignment

**Claim (verbatim).** "The phase obtained from fitting the oscillation residual, φ = 26.6 ± 4.6° (Methods), lies close to the cosine limit (φ = 0°) and well away from the sine limit expected for an impulsively driven mode (φ = 90°), providing independent support for the displacive assignment." (p. 19)

**Internal evidence.** With cos(2πt/T + φ) and φ = +26.6° the fitted maximum lies at t = -φT/360° = -53 fs relative to the fit's time zero, comparable to the 30-fs IRF; the statistical ±4.6° corresponds to ±9 fs, but the absolute time zero and its systematic uncertainty are not stated (the XFEL arrival-time correction is ~7 fs rms, but the zero definition is not given). A systematic t0 error of ±50 fs would move φ by ±25°, still far from 90°. The cosine rule assumes a quasi-instantaneous (step) drive of the mode. Here the electronic drive (η) is stated to partly recover within ~1 ps (p. 18), comparable to the 0.72-ps period, so the drive is not clearly a step on the mode's timescale.

**Literature.** Zeiger et al. (abstract only): reflectivity oscillations excited by DECP have a cos(ω0 t) dependence with t = 0 at the pump peak; conditions: A1 modes and electronic quasi-equilibrium fast compared with nuclear times [C-040]. Stevens, Kuhl and Merlin (abstract only): impulsive and displacive generation are two limits of one Raman-tensor description, the displacive one reached when the imaginary term dominates [C-042]; I could not read the full text, so I do not claim that it says phase is non-discriminating. Ref. 47 is cited correctly for the cosine rule as far as its abstract goes; ref. 49 (Dhar, Rogers and Nelson, Chem. Rev. 1994) was not opened and its use for the sine (impulsive) limit is unchecked [C-059].

**Alternatives.** Resonant impulsive excitation giving a mixed phase; a non-step drive; contamination by non-oscillatory electronic recovery in the residual.

**Standard practice.** Phase of a coherent phonon is a recognised, but not unique, indicator; it is normally accompanied by an independent calibration of t0 and by the mode's symmetry (P-27).

**Strongest reading.** The fitted phase is far from sine-like and compatible with displacive (cosine-like) generation of a mode coupled to the electronic excitation; whether this is unique to DECP was not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 18-19; Methods p. 27-28; C-040; C-042
- **Would settle it:** An independent t0 calibration and the phase fit with background models that allow partial recovery.
- **Summary:** The fitted phase is far from sine-like, but it is not shown to be a unique signature given an unspecified t0 and a non-step drive.

### D-03: The FFT is "dominated by a single, well-defined frequency"

**Check.** The residual covers -0.5 to 3 ps, so the frequency resolution is ≈ 1/3.5 ps ≈ 0.3 THz. Fig. 3b has its maximum (≈ 0.35, arb.) at ≈ 1.4 THz, with features of ≈ 0.21 near 0.8-1.0 THz and ≈ 0.21 near 2.2 THz (read from Fig. 3b in Phase 7) and a baseline of 0.1-0.2; the plotted points are spaced 0.2 THz. A damped sinusoid with τ = 0.41 ps has an amplitude-spectrum Lorentzian FWHM of 1/(πτ) = 0.77 THz, so a broad peak is what the fit itself predicts. The FFT is of a residual obtained by subtracting a model that contains one sinusoid, so it can only show whether the residual is consistent with that sinusoid; it cannot independently corroborate the assignment. Strongest reading: the residual's spectrum peaks near 1.4 THz with a width of order 0.8 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The FFT peaks at ~1.4 THz but is broad (~0.8 THz) and was computed on a residual built from a single-sinusoid fit.

### D-04: Acoustic deformations cannot account for the oscillation

**Check.** A q → 0 acoustic mode of a film of thickness d has f ≈ v/(2d) = 5.88e3 m/s / (2 × 100e-9 m) = 29.4 GHz (33.3 GHz for 6.7 km/s; v/(4d) ≈ 15-17 GHz for a film clamped on its substrate), 48 times (42 times) below 1.4 THz; higher harmonics would need an order of ~48 and are not physical for coherent excitation by a ~µm-penetrating pump. The conclusion does not depend on the unverified velocity [C-020]: sound velocities of oxides are a few km/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Uniform acoustic modes of a 100-nm film lie near 30 GHz, far below 1.4 THz.

### D-05: The mode is an in-plane anti-phase shear of the Fe2+- and Fe3+-rich sheets

**Claim (verbatim).** "This frequency correspondence suggests an optical-phonon-like shear motion within the W layer, involving coherent, time-dependent, anti-phase displacements of the Fe2+-rich and Fe3+-rich sheets away from their static, charge-ordered registration, δ." (p. 17)

**Internal evidence.** The only support is a frequency coincidence (1.397 THz = 46.6 cm-1 against 43.5 cm-1 for bulk graphite and 32 cm-1 for bulk MoS2) and the (0 0 9) null (D-06). No Raman or THz spectrum, no phonon calculation and no Q-dependence of the oscillation amplitude is shown.

**Literature.** The numbers are right (1.29 and 0.96 THz) and the sources describe rigid-layer shear modes of van der Waals materials, with ω ∝ √(shear force constant / layer mass); none says anything about ionic oxides or about frequencies of sheets inside a bonded layer [C-030, C-031, C-032]. Ref. 46 (abstract only: a central resonance of LuFe2O4 that hardens from 0.85 to 1.15 THz on cooling from 300 to 40 K, attributed to a charge-density-wave collective excitation) [C-021]; at the temperature of the experiment the quoted range gives about 0.85 THz, so 1.4 THz is 65% above it and 22% above the 40-K value.

**Alternatives.** The primitive cell has 7 atoms, so there are 18 optical modes; a mode near 46 cm-1 could be any low-frequency optical mode, such as motion of the heavy Yb-O slabs against the W layers, or a collective charge-density mode. A "frequency correspondence" with vdW shear modes does not discriminate among these. Nothing in the paper excludes them.

**Standard practice.** A mode assignment normally rests on symmetry-resolved spectroscopy or phonon calculations, or on the Q dependence of the diffraction oscillation (P-28): none is shown.

**Strongest reading.** A damped ~1.4-THz low-frequency optical mode, of unidentified eigenvector, modulates the superlattice structure factor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 17; Fig. 3c; C-030; C-031; C-032
- **Would settle it:** Raman (or THz) spectra with a phonon calculation of the eigenvector, or the oscillation amplitude measured over several (h k l) reflections and compared with structure-factor derivatives.
- **Summary:** A frequency coincidence with van der Waals shear modes is the only support for the in-plane anti-phase shear assignment.

### D-06: The (0 0 9) null excludes breathing and identifies in-plane shear

**Claim (verbatim).** "This excludes breathing-type motion of comparable amplitude and identifies in-plane shear as the oscillating coordinate." (p. 17)

**Internal evidence.** SI Fig. 4b,d: the (0 0 9) height and width change by less than ≈ ±2.5% per point (1σ bands), and the XFEL Δq has a band of ±0.2-0.3e-3 Å-1; the superlattice oscillates by ≈ 4% of its intensity. A null excludes breathing only if the (0 0 9) is at least about as sensitive per unit displacement as the superlattice; no structure-factor calculation is shown. My reasoning, not a calculation: an anti-phase displacement along c of two sheets of nearly equal scattering power changes a fundamental Bragg amplitude to first order only through the difference between them, whereas the superlattice is built from that difference, so the (0 0 9) could be much less sensitive than assumed (speculation, sensitive to the unknown structure factor). Excluding breathing, moreover, does not identify in-plane shear: other in-plane or mixed motions remain. Phase 7: the sentence itself asserts that the null "identifies in-plane shear as the oscillating coordinate"; without a sensitivity calculation that conclusion (used in D-05, Fig. 3c and the Landau picture) has no evidence from this source and must be narrowed to "no oscillation of (0 0 9) above ≈ ±2.5%", which the rubric rates Major, as for D-05.

**Strongest reading.** No oscillation of (0 0 9) position, intensity or width above ≈ ±2.5% is observed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 4; SI Note 3
- **Would settle it:** The structure-factor calculation of (0 0 9) and (1/3 1/3 14.5) against sheet breathing and shear amplitudes.
- **Summary:** The null is real but its sensitivity is not quantified, so it neither excludes breathing nor identifies shear.

### D-07: The oscillation is consistent with a phonon that follows, not drives, charge-order melting

**Claim (verbatim).** "A coherent oscillation at ~1.4 THz in the charge-order reflection is consistent with a phonon mode that follows, not drives, charge-order melting." (Abstract)

**Internal evidence.** The argument has three parts: the electronic drop occurs within the first ~0.1-0.3 ps (C-02, C-03), the mode starts from rest at t0 (cosine phase, D-02), and the Landau bilinear coupling g(η0 - η)u gives a displaced equilibrium (p. 18). A coherent phonon that starts from rest cannot be what produces a step in the diffracted intensity in the first ~100 fs: at 100 fs a cosine of period 0.716 ps has moved only 36% of its amplitude from its initial value (1 - cos(2π × 0.1/0.716) = 0.36, which is 18% of the first half-swing from +1 to -1; corrected in Phase 7 from "36% of its first half-swing"). No values of a, K or g are given, so the expansion is qualitative.

**Literature.** Rettig et al. observed a coherent lattice mode launched by suppression of charge order without appreciable back-action on the charge order in Pr0.5Ca0.5MnO3, with the charge-order parameter separated directly [C-041]; Zeiger et al. for the cosine phase [C-040].

**Alternatives.** The mode and the charge order may be coupled without a time ordering that can be resolved with a 30-fs response; the first minimum of the superlattice may contain non-oscillatory electronic recovery (D-08).

**Standard practice.** An independent determination of the ordering of the electronic step and the first extremum of the mode (P-27).

**Strongest reading.** The data are consistent with a displacively excited ~1.4-THz mode following an electronic drop; they do not exclude a coupling in the other direction at the level of tens of fs. The claim is hedged ("consistent with"), and that is what is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 18-19; Fig. 3a; C-040; C-041
- **Summary:** A cosine-phase oscillation after a prompt electronic drop is consistent with a displacively excited mode, as the hedged claim says.

### D-08: The oscillation reflects u_IS alone, without oscillation of η

**Claim (verbatim).** "The oscillation observed in the (1/3 1/3 14.5) reflection therefore reflects uIS(t) alone, without any accompanying oscillation of η." (p. 18)

**Internal evidence.** η is not measured: its absence of oscillation is inferred from the SHG trace of Fig. 2c, taken at 3.2 mJ cm-2 in a different experiment, with no error bars, and in which SHG is not shown to follow η (C-04). In the SHG trace the intensity falls to ≈ -0.32 at ≈ 0.15-0.2 ps and recovers by ≈ 10% of the dip by 0.45 ps and by ≈ 20-25% by 0.7-0.9 ps (digitised in Phase 7); in the XRD the first dip (-0.098) is at ≈ 0.25 ps with a recovery of ≈ 40% (to -0.057, reading ± 0.007) by 0.65 ps: both channels show a dip and a partial recovery at similar times, which a common electronic origin would also explain. The sensitivity of the SHG trace to an oscillation of η of the size seen in the XRD (≈ 4% in intensity) is not stated; the SHG points are spaced ≈ 0.05-0.25 ps (read from Fig. 2c).

**Literature.** Rettig et al. separated the charge-order parameter in the same reflection via dispersion corrections and found no oscillation above the noise [C-041]; this paper has no such separation.

**Alternatives.** η may oscillate at a level below the SHG noise; η and u may be mixed in the superlattice intensity (the paper itself says the (1/3 1/3 14.5) intensity "can, in principle, reflect changes in both η and the structurally coupled displacement", p. 12).

**Standard practice.** Measure η independently (resonant diffraction at the Fe K edge) or show a structure-factor calculation (P-7, P-26).

**Strongest reading.** An oscillation is seen in the superlattice intensity and not obviously in the SHG trace; its attribution to u alone is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; p. 12; p. 18; C-041
- **Would settle it:** Resonant X-ray diffraction at the Fe K edge, or SHG with finer sampling, error bars and a stated sensitivity to η.
- **Summary:** The absence of an η oscillation is inferred from a differently measured SHG trace that is not shown to track η.

### D-09: THz collective mode of LuFe2O4 at 0.85-1.15 THz

**Check.** Ref. 46 was read as an abstract only (Phase 7, via OpenAlex [C-021]): "Upon cooling from 300 to 40 K, the central resonance frequency showed a pronounced hardening from 0.85 to 1.15 THz", attributed to charge-density-wave collective excitations of bulk LuFe2O4. The quoted range, the temperature dependence and the collective-excitation assignment are confirmed; the polarization geometry and the full text were not seen. "Similar" is the paper's judgement: at room temperature the range gives about 0.85 THz, so 1.4 THz is 65% above it (22% above the 40-K value). First pass: Cannot Evaluate (source not opened); changed in Phase 7 when the abstract was reached.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-021
- **Summary:** The cited study reports a temperature-dependent THz collective excitation at 0.85-1.15 THz in bulk LuFe2O4; "similar" to 1.4 THz is generous.

### D-10: 1.4 THz lies close to van der Waals interlayer shear modes (<100 cm-1)

**Check.** Recomputed: 1.397 THz × 33.356 cm-1/THz = 46.6 cm-1; 43 cm-1 = 1.289 THz; 32 cm-1 = 0.959 THz. The sources (full text of arXiv versions): Pizzi et al. say rigid-layer modes are "typically" below 100 cm-1 and intralayer modes above, for van der Waals layered materials [C-030]; Tan et al.: 43.5 cm-1 in bulk graphite [C-031]; Zhao et al.: 32 cm-1 for bulk MoS2 (the paper does not say "bulk") [C-032]. 1.4 THz is 7% above the graphite value and 46% above MoS2. As a statement about van der Waals materials the claim holds; any optical mode below 100 cm-1 would satisfy it, so it does not discriminate (see D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted numbers match the three sources; the inference drawn from them is judged in D-05.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (D-07), D-05, D-06 (D-05)
- Registry changes made in this phase: none
- Phase 7 changes: D-09 Cannot Evaluate to Supported (ref. 46 abstract reached); D-06 Minor to Major (see 07_verification.md)
