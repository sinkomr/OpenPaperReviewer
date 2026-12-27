# Group A: device and cavity

### A-01: Doubly resonant microcavity used for SHG

**Claim (verbatim).** "use second-harmonic generation (SHG) to study Rydberg excitons in a doubly resonant optical microcavity designed to enhance both the pump and second-harmonic fields." (Abstract; Fig. 1)

**Internal evidence.** Fig. 1b shows high DBR reflectivity at both wavelengths; Fig. 1c,d show cavity modes in both bands; Fig. 1e shows ESH and 2Ep tuning with position and overlapping exciton energies within their widths.

**Literature.** Orfanakis and Makhonin report Cu2O microcavities for the second-harmonic band [C-002] [C-003]; the double resonance is the new element.

**Alternatives.** Modes could be etalon fringes of the crystal alone; the DBR stopbands and the measured finesses make a cavity the straightforward reading.

**Standard practice.** Mode spectra in both bands are shown (P-22). The finesse is low (NA-integrated: 4.0 pump, 1.2–2.5 SH), so the SH resonance is weak; that does not make the claim false.

**Strongest reading.** The device has resonances at both pump and SH and is used for SHG.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Modes at both wavelengths are shown; the SH resonance is weak but present.

### A-02: SH-cavity Q and finesse

**Claim (verbatim).** "the quality factor (finesse) is measured to be QSH = 1880 ± 70 (FSH = 5.3 ± 0.2), but falls to QSH = 820 ± 20 (FSH = 1.22 ± 0.05) just above the bandgap at 2.18 eV." (p. 2)

**Internal evidence.** For one cavity Q/F = E/(mode spacing). The quoted values give 1880/5.3 = 355 at 2.15 eV and 820/1.22 = 672 at 2.18 eV, implying spacings of 6.1 and 3.2 meV. Fig. 1c shows T(0) peaks spaced 5.3 ± 0.2 meV from 2.154 to 2.175 eV. With 5.3 meV, Q = 820 (linewidth 2.7 meV) gives F ≈ 2.0, not 1.22. The value 1.22 ± 0.05 is also quoted, identically, for the NA-integrated finesse at 2.18 eV.

**Literature.** Not needed; standard Fabry–Pérot relations.

**Alternatives.** A strong change of group index near 2.18 eV could change the spacing, but Fig. 1c shows no such halving.

**Standard practice.** The fits used for Q and F are not shown (P-2, P-22).

**Strongest reading.** Q and F fall towards the band edge; at least one of the 2.18 eV values is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 text (two values of 1.22 ± 0.05); Fig. 1c mode spacing
- **Would settle it:** The fitted T(0) linewidth and mode spacing at 2.18 eV.
- **Summary:** Q and finesse at 2.18 eV are incompatible with the mode spacing in Fig. 1c; 1.22 also appears as the NA-integrated finesse.

### A-03: Pump-cavity Q

**Check.** Q/F = 136 gives a mode spacing of 7.9 meV in Ep (15.9 meV in 2Ep), matching Fig. 1d (17 ± 1 meV). Energy independence is asserted from two visible modes (P-22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the mode spacing in Fig. 1d.

### A-04: Finesse limited by mirror misalignment

**Claim (verbatim).** "The discrepancy is attributed to the angular misalignment of the microcavity mirrors as absorption losses at the pump wavelength are minimal." (p. 2)

**Internal evidence.** The 19000 estimate follows from R = 97.8% (finesse 141 × mode order 136). A 3.5 mrad wedge is stated; no walk-off or thickness-variation calculation is given.

**Literature.** No source checked.

**Alternatives.** Interface scattering, thickness roughness, the epoxy and DBR interfaces against Cu2O rather than vacuum can also lower Q; none is tested.

**Standard practice.** A wedge-limited linewidth estimate for the measurement spot would test it (P-8).

**Strongest reading.** Losses other than bulk absorption limit the pump Q; the wedge is a plausible contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 2
- **Would settle it:** A walk-off calculation with the measurement spot size, or Q of a parallel-mirror device.
- **Summary:** Plausible, but no estimate is given and other losses are not excluded.

### A-05: Avoided crossings in Fig. 1c

**Claim (verbatim).** "The exciton absorption lines are visible as dark horizontal lines and avoided crossings are observed where they intersect the cavity modes, signifying the creation of Rydberg exciton-polaritons [6, 7]." (p. 2)

**Internal evidence.** At 600 dpi Fig. 1c shows dark horizontal lines at the P excitons and parabolic modes interrupted there. No mode bending or splitting is visible, and no coupled-oscillator fit or Rabi splitting is given.

**Literature.** Strong coupling in Cu2O cavities has been reported [C-002] [C-003]; that does not show it for this device.

**Alternatives.** Absorption lines crossing weakly coupled modes (weak coupling) give the same picture.

**Standard practice.** A dispersion fit with the coupling strength compared with the linewidths (P-16).

**Strongest reading.** Exciton absorption is seen inside the cavity spectrum; strong coupling may be present but is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** Line cuts through a crossing with a coupled-oscillator fit.
- **Summary:** No avoided crossing is resolvable in Fig. 1c and none is fitted.

### A-06: Polaritons observed to n = 7 in Ref. [6]

**Claim (verbatim).** "Rydberg exciton-polaritons have recently been observed up to n = 7 [6], with enhanced nonlinearities compared to conventional polaritonic systems [7]." (p. 1)

**Internal evidence.** Citation statement.

**Literature.** The abstract of Ref. [6] states strong coupling "up to n = 6" [C-002]. Ref. [7] reports states up to n = 7 [C-003].

**Alternatives.** The number may have been taken from Ref. [7].

**Standard practice.** Cite [7] for n = 7.

**Strongest reading.** Polaritons have been reported up to n = 7, in Ref. [7], not Ref. [6].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Correct the citation.
- **Summary:** Ref. [6] reports n = 6; n = 7 is from Ref. [7].

### A-07: Coherence length of 20 µm

**Claim (verbatim).** "The Cu2 O sample was polished to ≈ 25 µm thick, which is close to the calculated coherence length of the SHG process (20 µm)." (p. 1)

**Internal evidence.** No indices, formula or calculation is given. For forward SHG l_c = λp/(4|n(2ω) − n(ω)|); l_c = 20 µm at λp = 1.142 µm needs |Δn| = 0.014. The paper's own mode spacings give group indices of about 2.9 (pump) and about 4.7 (SH) for 25 µm thickness. These are not phase indices, but they indicate strong dispersion between the two bands.

**Literature.** No source for n at both wavelengths could be opened in this run. From recollection, Cu2O has |Δn| of a few tenths here, giving l_c below 1 µm; this is unverified and is not the basis of the verdict.

**Alternatives.** A different definition, or an orientation-dependent mechanism, might be meant; none is stated.

**Standard practice.** State n(ω), n(2ω) and the formula (P-24).

**Strongest reading.** The sample is about 25 µm thick; its relation to the coherence length is not established. It bears on the phase design only: p. 5 leaves the phase free ("so we also consider an uncontrolled phase").

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1 (no calculation); Fig. 1c,d
- **Would settle it:** The refractive indices used and the resulting phase of the SH round trip.
- **Summary:** Asserted without indices or calculation; the implied index difference of 0.014 needs support, but no measured result depends on it.

### A-08: 3 GPa thermal-pressure estimate

**Claim (verbatim).** "If the Cu2 O is assumed to be rigidly clamped between the two mirrors, the thermal expansion would correspond to an estimated pressure of 3 GPa." (p. 7, Appendix B)

**Internal evidence.** By the paper's own calibration (1 meV per 0.1 GPa) 3 GPa would shift the lines about 30 meV. Clamped pressure is P = 3Bε; 3 GPa with B ≈ 112 GPa needs ε = 0.9%.

**Literature.** Cu2O has a negative expansion coefficient of at most 8×10⁻⁶ K⁻¹ in magnitude, weakly positive above 200 K, and measured bulk modulus 112 GPa [C-005]. Even 8×10⁻⁶ K⁻¹ over all 300 K gives ε ≤ 0.24% and P ≤ 0.8 GPa.

**Alternatives.** Including CaF2 substrate contraction could change the estimate, but the text attributes it to Cu2O expansion.

**Standard practice.** Show the expansion data used (P-15).

**Strongest reading.** Differential thermal strain can exceed the 0.1 GPa needed; the 3 GPa figure is too large.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-005
- **Would settle it:** The integrated ΔL/L taken from Ref. [44].
- **Summary:** Thermal-expansion magnitudes allow at most about 0.8 GPa even as a generous bound.

### A-09: Blue shift from thermal strain

**Check.** The band-gap pressure coefficient of 12.5 meV/GPa [C-004] makes 1 meV equal to about 0.08 GPa, a modest strain that differential contraction of a glued stack can plausibly give. Alternatives are not tested, and the word used is "consistent".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 1 meV shift needs only about 0.1 GPa of strain.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
