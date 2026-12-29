# Group D: gap modulation

### D-01: Gaps at all positions

**Claim (verbatim).** "Well-defined superconducting gaps with symmetric coherence peaks are observed at all spatial locations along the linecut, demonstrating that superconductivity in bilayer Nb2Pd3Te5 is globally robust." (p. 9, Fig. 3e)

**Internal evidence.** Fig. 3e shows a dip in all 20 spectra. Peaks are uneven (negative side often much stronger) and the drawn fits, restricted to ±0.2 mV, often do not reach them. A 2.5 nm line cannot show "global" behaviour.

**Literature.** None.

**Alternatives.** —

**Standard practice.** Area-scale mapping (P-12, P-13).

**Strongest reading.** A gap-like dip persists along this 2.5 nm line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Gap map over areas far larger than the coherence length.
- **Summary:** Gap present along one short line; "globally" is not shown.

### D-02: Gap magnitude varies in space

**Claim (verbatim).** "the spatial variations in both the superconducting gap magnitude and coherence peak intensity are clearly resolved." (p. 9, Fig. 3e,f)

**Internal evidence.** Widths of the dips in Fig. 3e do change by eye. The magnitudes in Fig. 3f come from Dynes fits whose Γ and background are not given; in several narrow-fit spectra the data maxima (near −0.15 to −0.2 mV) lie outside the fitted curve shoulders. Caption says error bars come from "BCS fitting"; a BCS fit does not give Δ at a point. The spectra are normalized at −0.4 mV, but stabilization setpoint and linecut temperature are not stated (P-14, P-15).

**Literature.** Kong et al. take the gap from coherence-peak positions and map it in two dimensions [C-008].

**Alternatives.** Position-dependent Γ or background traded against Δ; setpoint effect over topographic corrugation; tip changes.

**Standard practice.** Gap from peak positions or with all fit parameters; repeated lines.

**Strongest reading.** The low-energy spectral width varies along the line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; C-008
- **Would settle it:** Raw spectra, peak-position gaps and fit covariance, repeated forward and backward.
- **Summary:** Spectral widths vary; the fitted Δ values are not shown to be reliable.

### D-03: Gap follows topography

**Claim (verbatim).** "closely following the underlying quasi-1D structural modulation (Figure 3f), with the gap maxima spatially correlated with the topographic maxima and the gap minima aligned with the topographic minima." (p. 9, Fig. 3f)

**Internal evidence.** Review calculation from the values read off Fig. 3f (20 points): Pearson r between height and Δ is +0.26 over the whole line (+0.24 after removing the linear height tilt). Over the first nine points (0–1.04 nm) r = −0.75 (−0.36 detrended); over the last eleven it is +0.60. Within the first 1 nm the height minimum at 0.52 nm has Δ ≈ 69 µeV and the height maximum at 0.78 nm has Δ ≈ 53 µeV. Δ's largest variation is on a ~1.5–2 nm scale while the height oscillation compared with it has ~0.45 nm spacing.

**Literature.** None needed.

**Alternatives.** Chance agreement in part of a short line; setpoint cross-talk.

**Standard practice.** Cross-correlation over many periods, with significance allowing for autocorrelation (P-13, P-15).

**Defence (Phase 7).** Between about 1.3 and 2.2 nm several height maxima and minima do coincide with Δ maxima and minima (r ≈ +0.6 over the last eleven points), and Fig. 3d shows a bright patch near the first part of the line that might disturb it; the paper does not say so or restrict the claim. The split after nine points was chosen after looking at the data (over the first eleven points r ≈ −0.1). The verdict rests on the whole line: r ≈ +0.26, and the lowest Δ (0.65 nm) falls at a high point of the topography. An independent re-reading of the embedded figure gave r = +0.24, −0.78 and +0.58.

**Strongest reading.** Height and Δ maxima roughly coincide between about 1.3 and 2.2 nm only.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Simultaneous topograph and gap map over many unit cells with their cross-correlation.
- **Summary:** The plotted data barely correlate overall and run opposite over the first 1 nm.

### D-04: No modulation in NbTe2

**Claim (verbatim).** "we did not observe the similar pair density modulation in another superconductor NbTe2 which has comparable superconducting gap size and quasi-1D topographic feature" (p. 9)

**Internal evidence.** Evidence is Fig. S7, not supplied.

**Literature.** [36] is a study of 1T″-NbTe2 vortices and a 3×1×3 CDW with Δ ≈ 0.082 meV and Tc ≈ 0.4 K; its preprint text does not itself report a gap linecut across stripes showing no modulation [C-003].

**Alternatives.** Even if S7 shows none, NbTe2 is a different material with a different stripe origin and does not control for tip or setpoint effects on Nb2Pd3Te5.

**Defence (Phase 7).** Figure S7 may well show what p. 9 says. Because NbTe2 is a different material, it cannot control for tip or setpoint effects either way, so D-05 is assessed the same with or without it.

**Standard practice.** A null measured with the same tip and settings (P-4).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9 (Fig. S7 not available); C-003
- **Would settle it:** Fig. S7 with the same analysis, tip and setpoint.
- **Summary:** The null comparison is in a supplementary figure that was not available, and uses another material.

### D-05: Quasi-1D pair density modulation state

**Claim (verbatim).** "Thus, this observation provides direct evidence for the formation of a quasi-1D pair density modulation state in the bilayer Nb2Pd3Te5." (p. 9; title; abstract)

**Internal evidence.** Evidence is one linecut of 2.5 nm (about 1.3 unit cells of c = 1.87 nm), one film, fitted gaps only. No Fourier analysis, map, second area, second tip or bias/setpoint test. Periodicity of Δ is not established, and D-03 fails.

**Literature.** Lattice-periodic pair density modulation has been established in FeTe0.55Se0.45 with gap maps and peak-position analysis [C-008], and half-unit-cell modulations reported in monolayer MoTe2 [C-009]; such an effect is therefore possible, not implausible.

**Alternatives.** Fit-parameter trade-off, setpoint/topography cross-talk, random gap inhomogeneity (Δ varies by a factor of 2 with large local disorder visible in Fig. 3d), tip effects. None is excluded by measurement.

**Standard practice.** Maps over many periods showing a Fourier peak at a lattice vector (P-7, P-13).

**Strongest reading.** Spatially varying fitted gap along one short line.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d-f; C-008
- **Would settle it:** Gap map on several areas and tips with a sharp Fourier peak that survives setpoint changes.
- **Summary:** One short linecut over about one unit cell does not establish a periodic modulation.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
