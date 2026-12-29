# Group B: Tunneling and STM: CDW and gap

### B-01: CDW period retained

**Claim (verbatim).** "unidirectional stripe patterns with a period of about 8.1 nm, obtained from the Fourier transform and equal to the parent compound CDW period 14a ≈ 8.26 nm within the image resolution" (Sec. 2.2; Fig. 2a,b)

**Internal evidence.** Stripes and peaks are visible in Fig. 2b,c. 14 x 5.89 Å = 8.25 nm. With a 70 nm frame, the FFT bin is about 0.014 nm^-1 on a wave number of 0.12 nm^-1, so 'equal' means equal within roughly 10%.

**Literature.** q = 0.07a* for the parent is reported [C-002, C-008].

**Alternatives.** Tip or scan artefacts would not give the lattice-commensurate value.

**Standard practice.** No parent surface imaged; acceptable given the literature value.

**Strongest reading.** The modulation period agrees with the parent within about 10%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c
- **Summary:** Period read from the FFT agrees with the literature.

### B-02: Phase correlation over several periods

**Claim (verbatim).** "phase correlations over several periods" (Abstract; Sec. 2.2)

**Internal evidence.** The filtered map in Fig. 2c shows stripes continuing over several 8 nm periods across a 70 nm field. A Gaussian filter of width 0.025 nm^-1 itself imposes smoothness over a few nanometres, less than one period.

**Alternatives.** Filtering can create continuity; its width corresponds to a length shorter than the period, so it cannot create correlation over 35 nm.

**Standard practice.** Correlation length from a fit is in the SI.

**Strongest reading.** Stripes remain correlated over several periods in the field shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Visible in the filtered map.

### B-03: Correlation at least four to six periods

**Claim (verbatim).** "the phase of the modulation remains correlated over at least four to six CDW periods, 35 to 50 nm; across the chains, the correlation length differs between fields of view" (Sec. 2.2)

**Internal evidence.** The definition of 'correlated', the correlation function and the other fields of view are only in the SI.

**Alternatives.** Cannot be checked.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2
- **Would settle it:** The correlation functions for all fields of view.
- **Summary:** Analysis is in missing SI.

### B-04: Amplitude suppression limited to a tenth of the area

**Claim (verbatim).** "The modulation amplitude is below half of its mean in at most about one tenth of the imaged area in large scans" (Sec. 2.2)

**Internal evidence.** Only stated; the data are in the SI. Fig. 2c shows visibly weak regions.

**Alternatives.** Filter width affects the fraction.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2
- **Would settle it:** Amplitude maps and histograms for several filter widths.
- **Summary:** Data in missing SI.

### B-05: CDW gap signatures retained

**Claim (verbatim).** "the CDW retains its spatial periodicity, electronic gap signatures" (Abstract)

**Internal evidence.** Fig. 2d: a broad, nearly V-shaped conductance with a shallow depression within about ±20 meV and faint slope changes near -46 and +50 meV. There is no spectrum above the CDW temperature, on a parent crystal, or away from the CDW, so the assignment rests on energy coincidence with ARPES gaps of 19 to 51 meV, a wide window. The Raman narrowing (D-01) is separate evidence that CDW-coupled electronic states still lose decay channels on cooling.

**Literature.** ARPES at this composition reports momentum-dependent CDW gaps [C-005, abstract], and at higher Se content (x = 0.04 in the paper's account) a gap persists on the quasi-one-dimensional band without long-range order [C-009].

**Alternatives.** A tip- or matrix-element-related background, or a V-shaped density of states, would give a similar curve. Not tested.

**Standard practice.** A reference spectrum or temperature dependence is the usual way to assign a tunneling suppression (P-3).

**Strongest reading.** Signatures of a CDW gap persist, carried by Raman narrowing and published ARPES at this composition, with the tunneling spectrum compatible. That establishes the claim; the tunneling assignment alone would not.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; Sec. 2.4; C-005
- **Would settle it:** Tunneling spectra above T_CDW or on a parent crystal under the same conditions.
- **Summary:** Raman and cited ARPES carry the claim; the tunneling suppression alone has no reference spectrum.

### B-06: Superconducting gap on the sample

**Claim (verbatim).** "a sample gap of ∆s = 0.53 to 0.55 meV" (Sec. 2.2; Fig. 2e)

**Internal evidence.** Sample peaks at ±1.67 meV against ±1.34 meV on Ag(111). A check in this review (BCS density of states with small Dynes broadening at 1.4 K, tip gap 1.1 meV, sample gap 0.54 meV) puts the peak at 1.64 to 1.71 meV and the Ag peak at 1.27 to 1.39 meV, consistent with the fit.

**Alternatives.** A tip change between sample and reference would alter Δt; not discussed.

**Standard practice.** Fit details are in the SI.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** Peak positions are consistent with the quoted gaps.

### B-07: BCS temperature of the gap

**Claim (verbatim).** "The sample gap corresponds to a weak-coupling BCS temperature of 3.7 to 3.9 K, about 0.3 to 0.1 K below the diamagnetic onset" (Sec. 2.2)

**Internal evidence.** Tc = Δ/(1.764 kB): 0.53 meV gives 3.49 K and 0.55 meV gives 3.62 K, not 3.7 to 3.9 K. Sec. 2.7 gives 3.4 to 3.7 K and '0.3 to 0.6 K above' for the same quantity, and Fig. 1d plots about 3.55 K.

**Strongest reading.** The weak-coupling temperature is about 3.5 to 3.6 K, 0.4 to 0.5 K below the onset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.2; Sec. 2.7; Fig. 1d
- **Would settle it:** Correct the value in Sec. 2.2.
- **Summary:** Arithmetic and the paper's own Sec. 2.7 give a lower value.

### B-08: The surface is superconducting

**Claim (verbatim).** "shows that the surface of the substituted crystal itself is also superconducting" (Sec. 2.2)

**Internal evidence.** The shift of the coherence peaks from 1.34 to 1.67 meV with the same kind of tip indicates a sample gap.

**Alternatives.** A different tip state could shift peaks; the narrow zero-bias feature in Fig. 2d with a normal tip independently indicates a gap.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d,e
- **Summary:** Two tip types show a low-energy gap.

### B-09: Gap-to-temperature ratio

**Claim (verbatim).** "2∆CDW /kB TCDW is 8 to 22, whereas weak-coupling mean-field theory gives 3.5" (Sec. 2.2)

**Internal evidence.** With 19 to 51 meV and 55 K the ratio is 8.0 to 21.5, as quoted. It assumes the quoted photoemission energies are Δ (not 2Δ).

**Literature.** The gap values are in the body of Zhang et al., which could not be opened; only the abstract was read [C-005].

**Strongest reading.** Arithmetic is right; inputs not checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; C-005
- **Would settle it:** The values and their definition from the source.
- **Summary:** Input gap values could not be verified.

### B-10: No resolved local response at defects

**Claim (verbatim).** "the modulation is not measurably suppressed at the defects at a resolution of about 5 nm, and its phase shows no strong preference there" (Sec. 2.3; Sec. 3)

**Internal evidence.** The test has a resolution of about 5 nm while the defects are 4.2 to 4.3 nm apart on average (Sec. 2.3), so each resolution element holds about one defect or more and a suppression localized at a defect is averaged with its surroundings. The text also reports a correlation of about 0.05 between modulation and defect positions.

**Literature.** Weak pinning is one reading [C-005 reports weakened coherence].

**Alternatives.** A short-range suppression or phase distortion on 1 to 3 nm scales would not be seen.

**Standard practice.** A real-space method without narrow filtering, or a sparser-defect region, is needed (P-19).

**Strongest reading.** No suppression larger than what survives 5 nm averaging is seen. The claim states that resolution (Secs. 2.3, 3), so it holds as written; it does not test individual defects, despite the wording "individual defects" in Sec. 3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** Phase and amplitude extraction with resolution well below the defect spacing, with a sensitivity test on injected local suppression.
- **Summary:** Holds with its stated 5 nm resolution, which is coarser than the defect spacing.

### B-11: Weak collective pinning

**Claim (verbatim).** "is consistent with weak collective pinning [4, 7]" (Sec. 2.3)

**Internal evidence.** A hedged consistency statement; long phase correlation with many impurities is what weak pinning means.

**Literature.** Theory references not opened.

**Alternatives.** Strong pinning at a small subset of defects is not excluded.

**Strongest reading.** Consistent with, not a test of, weak pinning.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Summary:** Stated only as consistency.

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06, B-10
- Registry changes made in this phase: none
