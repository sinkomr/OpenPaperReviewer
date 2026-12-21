# Phase 3, Group E: Coherent phonons

Passages re-read: p. 10, p. 11; Fig. 4a, 4b cropped at 300 dpi and measured in pixels.

Calibration of Fig. 4a: the x ticks at 0, 0.5, 1.0 and 1.5 ps fall at 229, 348.5, 468.5 and 589.5 px, i.e. 240 px/ps.
- The red fitted curve has maxima at 240, ≈ 375, 508 and 643 px, i.e. t ≈ 0.05, 0.61, 1.16 and 1.73 ps, and a minimum at 441 px (0.88 ps).
- Its period is therefore 0.56 ± 0.02 ps, i.e. 1.8 ± 0.1 THz.
- The data markers are ≈ 17 px apart, i.e. ≈ 71 fs, giving a Nyquist frequency of 1/(2 × 0.071 ps) ≈ 7.0 THz.
- The window after t0 is ≈ 1.9 ps, giving an FFT resolution of ≈ 0.5 THz.
- The 10–90 % rise of the trace runs from ≈ −0.07 to ≈ +0.07 ps.

Fig. 4b, with x ticks at 2, 4 and 6 THz falling at 237, 415.5 and 595.5 px:
- Peaks lie at 1.52, 3.51, 5.06 and 6.06 THz (±0.1).
- Their heights relative to the 3.51 THz peak are 0.63, 1.00, 0.77 and 0.85.

### E-01: Period 270 fs (3.6 THz)

**Claim (verbatim).** "The kinetic profile and a fit curve display a time-dependent modulation of intensity with a periodicity of 270 fs (3.6 THz) (Fig. 4a)." (p. 10)

**Internal evidence.**
- The fit curve drawn in Fig. 4a has a period of 0.56 ± 0.02 ps (header), twice 270 fs. Its frequency is ≈ 1.8 THz, not 3.6 THz.
- The FFT maximum (Fig. 4b) is at ≈ 3.5 THz, which matches the text. That peak is one bin about 0.5 THz wide, and peaks at 5.1 and 6.1 THz are 77 % and 85 % as high.
- 1/270 fs = 3.70 THz, against the 3.6 THz stated; the difference is within the 0.5 THz resolution.
- A 3.6 THz oscillation sampled every ≈ 71 fs gets ≈ 3.9 points per period.
- No background subtraction before the FFT is stated (P-9).

**Literature.** Not needed for the internal check.

**Alternatives.**
- The drawn fit might not be the fit the text refers to; the caption says it is "fitted with a sine function".
- The 270 fs figure may be a half-period.

Either way the figure and the text disagree.

**Standard practice.** A damped-cosine fit with the frequency, phase and their uncertainties; a background-subtracted FFT with a noise floor (P-31).

**Strongest reading.** The FFT of one trace has its largest peak near 3.5 THz. The fit curve shown has a period near 0.56 ps. Which frequency is the coherent mode is not settled by the figure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a (fitted maxima at 0.05, 0.61, 1.16, 1.73 ps); paper: Fig. 4b; paper: p. 10
- **Would settle it:** The fitted frequency with uncertainty from a damped-cosine fit, and the FFT of the background-subtracted trace with its noise floor.
- **Summary:** The sine fit drawn in Fig. 4a has a ~0.56 ps period (1.8 THz), twice the 270 fs stated; the FFT peak at 3.5 THz is one bin.

### E-02: Phonon oscillations are observed

**Claim (verbatim).** "We measure phonon oscillations in our transient XUV absorption spectra at the Re O2 edge (Fig. 2a)." (p. 10; abstract: "We observe phonon oscillations")

**Internal evidence.**
- The evidence is one trace averaged over 45.9–46.3 eV.
- After the rise it shows ≈ 3 maxima and minima with peak-to-peak ≈ 2–3 × 10⁻⁴ on a ≈ 8 × 10⁻⁴ level. The pre-t0 scatter is ≈ 1 × 10⁻⁴ peak-to-peak, so the modulation is ≈ 2–3 times the baseline noise.
- The maxima of the data are unevenly spaced (≈ 0.21, 0.63, 1.19 ps).
- The FFT has four peaks of comparable height (0.63–1.0) and no noise floor.
- No other window, no other edge, no repeat scan and no FFT map is shown (P-6, P-11, P-22). The claim that it is "only present in the positive absorption signal" (E-05) is not illustrated.

**Literature.** Coherent cluster-twisting, breathing and interlayer phonons in Re6Se8Cl2 have been seen by optical transient reflectance [C-002]. A coherent phonon in this material is therefore plausible.

**Alternatives.** Noise or a residual from the stage or the source. Edge-pixel referencing (Supp. Note 2) reduces source noise, but no noise spectrum is shown.

**Standard practice.** An oscillation map over energy, an FFT with a noise floor, and reproducibility over scans (P-31).

**Strongest reading.** One averaged trace shows a modulation about 2–3 times the baseline noise, consistent with a coherent phonon. Its frequency (E-01) and statistical significance are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b; C-002
- **Would settle it:** An energy-resolved oscillation map (residual after removing the population kinetics), with an FFT noise floor from the pre-t0 region and a repeat scan.
- **Summary:** A modulation ~2–3× the noise appears in one averaged trace; its significance and frequency are not established.

### E-03: Assignment to cluster twisting

**Claim (verbatim).** "The periodicity aligns with a coherent phonon motion associated with the twisting of superatomic clusters in an Re6Se8Cl2 layer, primarily driven by the displacement of the corner Se atoms (Figs. 4b and 4c).18" (p. 10)

**Internal evidence.**
- Only the citation supports the assignment. The paper adds that the modes "fall within the frequency range of 1.69–5.25 THz", a range covering most of the optical spectrum, which extends to ≈ 10 THz [C-003]. It does not discriminate between modes.
- Fig. 4c is a schematic.
- The frequency itself is uncertain (E-01).

**Literature.**
- Lee et al. [C-002] identify "2D synchronized twisting of superatoms in layers" by transient reflectance. Only the abstract was reached, and it gives no frequency, so whether 3.6 THz matches could not be checked.
- In the DFT phonon bands of Shih & Berkelbach [C-003], "the three lowest frequency optical phonons are cluster twisting modes, which are followed at higher frequency by all of the intracluster normal modes". In their Fig. 2 these lowest optical branches lie at ≈ 1.5–2.5 THz at Γ. That puts 3.6 THz among intracluster modes. The ≈ 1.8 THz period of the drawn fit (E-01) would instead fall in the twisting range.

**Alternatives.** An intracluster mode near 3.6 THz, or a twisting mode near 1.8 THz.

**Standard practice.** Compare the frequency with a computed phonon spectrum (the paper has DFT but no phonons) or with measured Raman frequencies (P-31).

**Strongest reading.** Cluster-twisting coherent phonons exist in this material [C-002]. The match of this oscillation to them is not shown, and DFT places twisting modes below the stated frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Low
- **Blocked by:** E-01
- **Basis:** paper: p. 10; C-003; C-002
- **Would settle it:** The mode frequencies reported by Lee et al., or a DFT phonon calculation in this paper, compared with a fitted frequency.
- **Summary:** The cited range is too broad to identify a mode; DFT puts twisting modes at ~1.5–2.5 THz, below 3.6 THz; ref. 18's frequencies were not read.

### E-04: Cosine phase implies DECP rather than ISRS

**Claim (verbatim).** "The oscillation has a cosine character at t0 that suggests the mechanism of this oscillation is due to displacive excitation of coherent phonons (DECP) rather than impulsive stimulated Raman scattering (ISRS).18,37,38" (p. 10)

**Internal evidence.**
- No phase value, uncertainty, t0 or IRF is given (P-23, P-30).
- The rise spans ≈ −0.07 to +0.07 ps, and the step is ≈ 71 fs, so t0 is known to about ±35 fs.
- At 3.6 THz, a 40 fs error in t0 shifts the phase by 360° × 0.040 ps × 3.6 THz ≈ 52° (calculation). That is over half the 90° separating cosine from sine.
- The drawn fit starts near its maximum at ≈ 0.05 ps, inside the rise. With a 0.56 ps period (E-01) the reading changes again.

**Literature.**
- DECP gives "a cos(ω0t) dependence, where t=0 is the time of arrival of the pump pulse peak" [C-005], so t0 must be known.
- Stevens et al. [C-011] treat both as stimulated Raman tensors: "If the imaginary term dominates, the mechanism for two-band processes is displacive in nature." Above-gap excitation is expected to look displacive in either description, so "DECP rather than ISRS" is not a clean either/or.
- Adelman et al. fit the phase, "−0.05(2)π rad", with t0 from a separate measurement [C-006].

**Alternatives.** A sine-like phase hidden by the t0 uncertainty, or a mixed drive.

**Standard practice.** A fitted phase with uncertainty and an independent t0 (P-30).

**Strongest reading.** The drawn fit is near a maximum close to t0, which is compatible with a displacive drive. The phase is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 10; C-005; C-011; C-006
- **Would settle it:** The fitted phase with uncertainty, with t0 and the IRF measured independently (e.g., a reference gas or a known material at the sample position).
- **Summary:** No phase, t0 or IRF is given; ±35 fs in t0 is ~±45° at 3.6 THz, so cosine against sine is not resolved.

### E-05: Hole-mediated displacive excitation

**Claim (verbatim).** "We observe phonon oscillations driven by hole-mediated displacive excitations." (abstract; p. 10: "this coherent oscillation is only present in the positive absorption signal at the Re O2 edge, suggesting that DECP is hole-mediated.39")

**Internal evidence.**
- "Only present in the positive absorption signal" is asserted. No trace or map from the negative (electron) regions, or from the Se edge, is shown.
- The averaging window, 45.9–46.3 eV, sits next to the line the paper labels BGR (46.5 eV, Fig. 2a), where the SVD residue it calls BGR has its weight (Fig. S2b). A modulation there is what a phonon-modulated band edge gives: a deformation-potential shift of the transition energy.
- Which spectral region shows the oscillation identifies where the probe is sensitive. It does not identify which carriers exert the displacive force. In DECP the force comes from the whole excited distribution [C-005].
- The DECP part itself is not established (E-04).

**Literature.** Adelman et al. [C-006] attribute the displacive force in tellurium to "Depopulation of lone pair states near the Fermi level", a hole-side mechanism in a different material, established there with a measured phase and a carrier-temperature model. It supports the idea in principle, not the inference made here.

**Alternatives.** An electron-driven or total-density-driven displacive force; an edge-shift modulation probed on the hole feature; ISRS or mixed drive (E-04). None is excluded (P-6, P-8).

**Standard practice.** Oscillation amplitude and phase across the whole spectrum at both edges, with fluence dependence, and a model of which carrier distribution produces the force (P-30).

**Strongest reading.** A modulation is seen in one trace on the hole-dominated, near-edge part of the Re spectrum (E-02). Neither its displacive character nor its hole mediation is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: p. 10, Fig. 4a; paper: Fig. 2a, S2b; C-006; C-005
- **Would settle it:** An energy-resolved amplitude and phase map of the oscillation across 40–60 eV, showing absence in the electron features, plus a fitted phase with independent t0.
- **Summary:** An oscillation on a near-edge feature is shown; its absence elsewhere, its displacive phase and hole mediation are not shown.

### E-06: Hole transport excites twisting phonons that transfer energy between clusters

**Claim (verbatim).** "We further find that hole transport from Re to Se atoms displacively excites coherent cluster twisting phonons, which facilitate energy transfer towards adjacent interclusters within 2D metal layers." (p. 11)

**Internal evidence.** No measurement of energy transfer between clusters is made. The causal chain rests on D-04 (partially supported), E-03 (unsupported) and E-05 (partially supported). "2D metal layers" describes a semiconductor's layers.

**Literature.** None cited for the energy-transfer step.

**Alternatives.** Coherent phonons generated by the total photoexcited density, independent of any site transfer.

**Standard practice.** A causal claim needs a measurement that varies the cause, such as the hole excess energy (pump photon energy) or the density, and tracks the effect.

**Strongest reading.** Hole cooling and a coherent modulation occur on overlapping timescales. A causal link and energy transfer are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04, E-03, E-05
- **Basis:** paper: p. 11; paper: p. 10
- **Would settle it:** Phonon amplitude against pump photon energy (hole excess energy) at fixed density, and a probe of inter-cluster energy flow.
- **Summary:** No energy transfer is measured, and the causal chain rests on unsupported links.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05 (F-01, F-03, F-05)
- Registry changes made in this phase: none
