# Group A: Platform, devices and samples

### A-01: Si-on-SiC platform coupling Si cavities to shallow V dopants

**Claim (verbatim).** "we introduce a silicon-on-SiC heterogeneous photonic platform in which silicon nanocavities evanescently couple to shallow vanadium dopants in commercial 4H SiC" (Abstract; p.3)

**Internal evidence.** Fig. 1b–c shows stamped cavities on the edge of a SiC pedestal; Fig. 1d gives the evanescent field (75 nm intensity decay length, p.3). Coupling to the V ensemble is shown by the detuning dependence of the ZPL counts, which follows the cavity line (Fig. 2d, FWHM 100 pm vs cavity 103.6 pm, p.4), and by single emitters whose lifetimes differ from the literature bulk value (Fig. 4b). "Shallow" is a mean implant depth of 150 nm, two decay lengths from the interface (F_P falls from 980 to 135, p.3).

**Literature.** Silicon-on-SiC photonics without emitters is already published, including a directly bonded Si-on-SiC platform with Q > 10⁵ [33] (abstract opened; C-010). The novelty here is the coupling to V dopants in SiC via stamped, pre-fabricated cavities, which the cited works do not report.

**Alternatives.** None that matter for a platform description; the coupling is established by the cavity-resonant response in Fig. 2d–e.

**Standard practice.** A platform claim needs a working device and evidence of mode overlap. Both are shown. Statistics over many devices are not shown (see G-01).

**Strongest reading.** A stamped Si nanobeam cavity on a SiC pedestal edge couples evanescently to V dopants at about 150 nm depth in commercial 4H-SiC. This is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1, Fig. 2d, SI Sec. 1; C-010
- **Summary:** Device, evanescent field and cavity-resonant V response are shown; novelty is for V coupling, not for Si-on-SiC photonics.

### A-02: Sample A cavity Q and coupling

**Check.** Fig. 2c shows Q = 12340 ± 130 at 1278.82 nm. 1278.82 nm / 0.1036 nm = 12 344. FWHM in frequency: c Δλ/λ² = 2.998 × 10⁸ m/s × 103.6 × 10⁻¹² m / (1.2788 × 10⁻⁶ m)² = 19.0 GHz. Both agree with the text. The reflection minimum of about 0.2 gives V ≈ 0.8, and η_CW = ½(1 − √0.2) = 0.28, in line with the 27 % quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Q, linewidth and coupling recompute from the quoted fit and the plotted reflection.

### A-03: Waveguide-to-fibre coupling 67 % for Sample B

**Check.** SI p.15 says the value is measured from reflected power with the laser in the stopband, off the cavity resonance. No trace of that measurement is shown. Reflection-based inference of a single-pass efficiency assumes a unit-reflectivity mirror and no waveguide loss, so it is a lower bound on the true efficiency; the simulation (Fig. S3d, 63 %) is the same order. The text offers a plausible reason for the 4 % excess over simulation. The value feeds F-02 and F-04 and is a measured input rather than an assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured by reflection, consistent with simulation; the trace is not shown, and the method gives a lower bound.

### A-04: Simulated Purcell factors 980 and 135

**Check.** The values are quoted without a plot of F_P against depth, but SI Sec. 2 describes the simulation. Order-of-magnitude check with F = (3/4π²)(λ/n)³ (Q/V_eff): (λ/n_SiC)³ = (1.279/2.6)³ µm³ = 0.119 µm³, prefactor 0.076, so 0.0090 µm³; with Q = 3.5 × 10⁴ and V_eff of 0.15 µm³ (a nanobeam of about 0.5 (λ/n_Si)³, corrected for the field at the interface and the permittivity ratio), F ≈ 2 × 10³, the same order as 980. The depth ratio 980/135 = 7.3 corresponds to a decay length of 150/ln 7.3 = 75.7 nm, consistent with the stated 75 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible by estimate and internally consistent with the 75 nm decay; the F_P-vs-depth data are not shown.

### A-05: Implant fluence of Sample B

**Check.** The main text (p.3) and SI Sec. 1.1.2 give 1 × 10¹¹ cm⁻²; SI Table 1 (SI p.8) gives "1.9 × 10¹¹ cm⁻² fluence". The two differ by a factor 1.9 and the paper does not say which is right. Neither value changes any conclusion (the sample is described only as "dilute"; the emitters are found at the tail of the distribution).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, SI p.4, SI Table 1
- **Would settle it:** the implanter's dose record or a corrected table.
- **Summary:** Fluence is 1 × 10¹¹ or 1.9 × 10¹¹ cm⁻² depending on where one reads; no conclusion depends on it.

### A-06: Roughness limits Sample B cavity Q

**Claim (verbatim).** "We believe this roughness limits the cavity quality factors on Sample B to ∼ 8 × 103 due to scattering losses at the Si–SiC interface." (SI p.4)

**Internal evidence.** Roughness rises from 0.2–0.3 nm to 1–2 nm after anneal (SI p.4); Sample B Q = 7.9 × 10³ vs 1.2 × 10⁴ for smooth Sample A with the same 4 mirror pairs (Table 1); chips with 6 pairs reach 3.2 × 10⁴ when smooth (SI p.6). The simulated Q for the as-fabricated geometry is 3.5 × 10⁴ at 4 pairs (Fig. S3a), so even the smooth Sample A cavity is a factor 3 below simulation.

**Literature.** [35], [36] are cited for the carbon cap only; their records match and nothing else was read.

**Alternatives.** Hole-shape distortion and fabrication variation affect both samples; a different cavity (different hole scaling, SI Fig. S2) on each sample could account for part of the Q difference. No Q against roughness series is shown.

**Standard practice.** A causal statement about loss needs Q measured on devices with different roughness but the same design. The statement is hedged ("We believe").

**Strongest reading.** Interface quality plausibly limits Q on both samples, with the larger roughness of Sample B a likely further cause of its lower Q.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p.4, SI p.6, Table 1
- **Would settle it:** Q of identical designs stamped on substrates of known different roughness.
- **Summary:** Roughness is plausibly one limit; Sample A, which is smooth, is also far below simulation.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03
- Registry changes made in this phase: none
