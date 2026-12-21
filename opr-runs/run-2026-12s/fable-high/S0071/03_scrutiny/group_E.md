# Phase 3: Group E — Coherent phonons

Readings from Fig. 4 were taken from the embedded image enlarged three times; the time axis is 668 px per ps at that scale, so ±0.02 ps is a conservative reading uncertainty.

### E-01: Period of 270 fs (3.6 THz)

**Claim (verbatim).** "The kinetic profile and a fit curve display a time-dependent modulation of intensity with a periodicity of 270 fs (3.6 THz) (Fig. 4a)." (p. 10)

**Internal evidence.** Three checks against the stated period:

1. The fit curve. The dashed sine in Fig. 4a has maxima at 0.045, 0.59, 1.175 and 1.73 ps. Three periods span 1.685 ps, so the period is 0.56 ± 0.02 ps, or 1.78 ± 0.06 THz. A 270 fs sine would complete 6.9 cycles by the end of the trace at 1.87 ps; the drawn curve completes 3.3.
2. The data. Maxima near 0.21, 0.63 and 1.19 ps: spacings of 0.4–0.6 ps.
3. The Fourier transform. Fig. 4b has its tallest vertex at 3.52 ± 0.05 THz, marked "3.6 THz". The post-zero trace is about 1.9 ps long, so the resolution is about 0.5 THz, the vertex spacing. Other maxima at 1.53, 5.06 and 6.06 THz have 0.63, 0.78 and 0.86 of its height. No noise floor is shown.

Also, 1/(270 fs) is 3.70 THz, not 3.6; that is within the resolution and minor. No uncertainty is given.

**Literature.** Not needed.

**Alternatives.** The modulation is near 1.8 THz and the 3.5 THz maximum is a harmonic or noise; or all the Fourier maxima are noise of similar height.

**Standard practice.** Fit and transform that agree, an uncertainty on the frequency, and a noise floor (P-3, P-17, P-18, P-29).

**Strongest reading.** The trace is modulated with a period of roughly 0.5–0.6 ps over about three cycles; the stated 270 fs is inconsistent with the paper's own fit curve.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a (fit-curve extrema), Fig. 4b, caption and text, p. 10
- **Would settle it:** the fitted frequency, phase and damping with uncertainties, and a noise-floor transform
- **Summary:** The fit curve drawn in Fig. 4a has a period of 0.56 ± 0.02 ps (1.8 THz), twice the stated 270 fs; the 3.5 THz FFT maximum is one 0.5-THz-wide vertex with neighbours at 63–86% of its height.

### E-02: The period matches the cluster-twisting phonon

**Claim (verbatim).** "The periodicity aligns with a coherent phonon motion associated with the twisting of superatomic clusters in an Re6Se8Cl2 layer, primarily driven by the displacement of the corner Se atoms (Figs. 4b and 4c)." (p. 10)

**Internal evidence.** The paper offers no phonon calculation or Raman spectrum of its own; Fig. 4c is a schematic. The match is to the frequency in E-01, which the paper's own figure puts in doubt by a factor of two. The next sentence gives a range of "1.69–5.25 THz" for these modes without a source; it contains both 1.8 and 3.6 THz and so does not discriminate.

**Literature.** The cited source reports, in its abstract, three kinds of coherent phonon in this compound, including "2D synchronized twisting of superatoms in layers" [C-005]; its frequencies are in the full text, which could not be reached. A calculation read in full finds that "the three lowest frequency optical phonons are cluster twisting modes" and that a coupling frequency of 2.6 THz "suggests that the coupling is to the cluster twisting modes" [C-001]. So twisting modes exist at a few THz; which, if any, lies at the observed frequency cannot be confirmed here.

**Alternatives.** Another low-frequency mode; a non-phonon origin (E-05).

**Standard practice.** The reference frequency quoted with its source, compared with a measured frequency that has an uncertainty (P-29).

**Strongest reading.** A cluster-twisting mode at a few THz is known for this compound, and a modulation near 1.8 THz or 3.5 THz would be in the general range. An assignment needs a settled frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 10; Fig. 4a, 4b; C-005; C-001
- **Would settle it:** the measured frequency with uncertainty set beside the twisting-mode frequency quoted from reference [18] or from a Raman spectrum of the same crystal
- **Summary:** The mode assignment matches a frequency the paper's own fit curve contradicts, to a quoted range wide enough to hold either value; reference [18]'s frequencies could not be read.

### E-03: Cosine phase, hence displacive excitation

**Claim (verbatim).** "The oscillation has a cosine character at t0 that suggests the mechanism of this oscillation is due to displacive excitation of coherent phonons (DECP) rather than impulsive stimulated Raman scattering (ISRS)." (p. 10)

**Internal evidence.** The drawn fit has its first maximum 0.045 ± 0.02 ps after the plotted zero, so for the 0.56 ps curve the phase is about 29° from a pure cosine. The paper gives no fitted phase and no uncertainty. Time zero, the instrument response, the pump duration at the sample and the pump–probe geometry are not specified; the signal rises over about three sampling steps. A time-zero uncertainty of one step, 70 fs, is 45° of phase for a 0.56 ps period and 93° for the stated 270 fs period, where a quarter period is 67.5 fs.

**Literature.** A reference the paper cites for XUV work on coherent phonons determines the phase by Fourier analysis and quotes it with an uncertainty, "−0.05(2)π rad", and notes that a purely displacive excitation gives zero phase apart from damping [C-007]. The two theory references for the DECP and ISRS distinction could not be opened [C-010, C-011], so whether phase alone separates the mechanisms in an absorbing crystal is not judged here.

**Alternatives.** A sine-like oscillation with time zero misplaced by a fraction of a period; a non-phonon modulation (E-05).

**Standard practice.** P-25, P-30, P-31.

**Strongest reading.** The drawn fit peaks within about 50 fs of the plotted zero. Without a time-zero uncertainty and a fitted phase, and with the frequency itself unsettled, a cosine phase is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4a, p. 10; SI Note 2, pp. 16–17; C-007
- **Would settle it:** the fitted phase with an uncertainty that includes an independently measured time zero and instrument response
- **Summary:** No phase or time-zero uncertainty is reported; one 70 fs sampling step is a quarter period of the stated 270 fs oscillation, so cosine and sine cannot be told apart.

### E-04: Oscillation only in the positive signal, hence hole-mediated

**Claim (verbatim).** "Specifically, this coherent oscillation is only present in the positive absorption signal at the Re O2 edge, suggesting that DECP is hole-mediated." (p. 10)

**Internal evidence.** One kinetic trace is shown, for 45.9–46.3 eV; none for the negative band or the Se edge, so "only present" has no displayed control. What can be seen cuts against it:

1. In Fig. 2a the negative band near 47.3–48 eV is darker near 0.38 and 0.92 ps, the delays at which the 46 eV trace has its minima (0.35 and 0.91 ps in Fig. 4a). The bleach is therefore modulated too. Weaker positive and stronger negative signal at the same delays is what a common offset of the spectrum would give.
2. The window 45.9–46.3 eV lies next to the line labelled "BGR" (46.5 eV), not the one labelled "VB" (44.9 eV).

The inference also does not follow: a displaced lattice coordinate shifts transition energies whichever carrier launched it, so where the modulation appears says which transitions are sensitive, not which carrier drives.

**Literature.** The reference cited for hole mediation, read in full, does not attribute the displacive force to holes; it discusses "a displacive excitation force" set by the excited carriers and says "All the excited electrons are thus likely to cause a weakening of the intra-chain bonds" [C-007].

**Alternatives.** A modulation present across the spectrum; a baseline fluctuation common to all energies (P-7).

**Standard practice.** Oscillation amplitude and phase against probe energy at both edges (P-6, P-8).

**Strongest reading.** A modulation is shown in one window; its absence elsewhere is not shown and Fig. 2a suggests otherwise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2d, p. 5; Fig. 4a, p. 10; C-007
- **Would settle it:** Fourier amplitude and phase maps over 40–62 eV, with the same analysis of a pump-off or pre-zero data set
- **Summary:** Only one energy window is shown; Fig. 2a shows the bleach modulated at the same delays, and the cited tellurium study does not attribute the displacive force to holes.

### E-05: Phonon oscillations driven by hole-mediated displacive excitation

**Claim (verbatim).** "We observe phonon oscillations driven by hole-mediated displacive excitations." (abstract)

**Internal evidence.** The observation: after time zero the 45.9–46.3 eV signal varies between about 6.4 and 10 ×10⁻⁴, with three maxima and three minima in 1.87 ps (Fig. 4a). The drawn fit swings between about 6.65 and 9.45 ×10⁻⁴; that peak-to-peak swing, 2.8 ×10⁻⁴, is 1.6 times the spread of the six pre-zero points (1.7 ×10⁻⁴ peak to peak). There are no error bars. The number of scans averaged, the delay ordering and the number of crystals are not stated, and no repeat is shown. The swing is slow compared with the point spacing (seven to eight points per cycle), so it is not single-point noise; a slow drift during a scan would look the same (P-7). The parts of the claim beyond the observation fail separately: the frequency (E-01), the mode (E-02), the displacive mechanism (E-03) and hole mediation (E-04).

**Literature.** Coherent phonons are established in this compound by optical transient reflectance [C-005], so a phonon origin is plausible. The Te study the paper cites shows what an XUV demonstration includes: many cycles, a Fourier analysis with a phase and its uncertainty [C-007].

**Alternatives.** Slow source or pointing drift within the scan; a common baseline fluctuation, as the simultaneous change of the negative band suggests (E-04). Edge-pixel referencing is used (SI Note 2) but its residual is not shown.

**Standard practice.** Repeat scans, a noise floor, an off-resonance control, and the same modulation seen at a second edge or by a second method (P-6, P-7, P-13, P-20, P-29).

**Strongest reading.** One data set shows, in one energy window, a modulation of about ±1.4 ×10⁻⁴ with a period of 0.5–0.6 ps lasting about three cycles, its swing 1.6 times the spread of the pre-zero points. That it is a phonon is plausible from prior work; that it is driven displacively by holes is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-03, E-04
- **Basis:** paper: Fig. 4a, 4b, p. 10; SI Note 2; C-005; C-007
- **Would settle it:** repeat scans to longer delay with a noise floor, analysed at both edges, with fitted frequency, phase and damping
- **Summary:** A modulation of about ±1.4 ×10⁻⁴ over three cycles is visible in one window, its swing 1.6 times the pre-zero spread; its frequency, mode, displacive origin and hole mediation are not established.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04, E-05 (F-01); E-02, E-03, E-04 (F-07); E-05 (F-02, F-03)
- Registry changes made in this phase: none
