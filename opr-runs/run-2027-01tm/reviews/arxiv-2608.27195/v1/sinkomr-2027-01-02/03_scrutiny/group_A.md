# Group A: Measurement procedure

### A-01: Field history

**Check.** A statement of what was done. The field is removed at 50 K, well below the Curie temperature of about 175 K reported for this compound [C-002], so a remanent state at 5 to 100 K is expected, though the paper shows no magnetization data.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Appendix B
- **Summary:** A plain statement of procedure; whether it leaves a single-domain film is judged under E-01.

### A-02: Substrate index

**Claim (verbatim).** "The film thickness is d = 50 nm, and the substrate refractive index is ns = 1.6." (Fig. 5 caption, p. 4)

**Internal evidence.** Appendix B names a bare sapphire substrate as the reference. Eq. 7 uses ns of that substrate. The paper does not say what ns was used to extract σxx in Fig. 3(a).

**Literature.** An open THz/mid-IR ellipsometry paper gives sapphire n⊥ = 3.067 and n∥ = 3.407 from THz time-domain spectroscopy [C-005]. A c-cut substrate at normal incidence gives n⊥.

**Alternatives.** The substrate under the film could differ from the sapphire reference, but the paper names no other substrate, and the Tinkham ratio needs the same substrate in both measurements.

**Standard practice.** P-9. Calculation: (1+ns) is 2.6 for 1.6 and 4.07 for 3.07. In Fig. 5(b) conditions at 5 K the model θF at 0.25 THz falls from 132 to 119 mrad. If ns = 1.6 also entered the Tinkham analysis, every measured σxx would be low by 4.07/2.6 = 1.57.

**Strongest reading.** The model curves were computed with ns = 1.6; that value is not the THz index of sapphire. Whether the data analysis used it is unknown.
- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 caption; paper: Appendix B; C-005
- **Would settle it:** State the substrate and the ns used in both the model and the Tinkham analysis; redo Figs. 3 and 5 with the measured index of the reference substrate.
- **Summary:** Sapphire has a THz ordinary index near 3.07, not 1.6; the value enters Eq. 7 and possibly the measured conductivity.

### A-03: Extraction of the Faraday angle

**Claim (verbatim).** "Subsequently, the complex Faraday rotation angle ΘF (ω) was obtained by ΘF (ω) = arctan (Ey (ω)/Ex (ω)).22" (Appendix B, p. 7)

**Internal evidence.** Ex and Ey come from the sum and difference of two polarizer settings. The ratio gives the complex rotation of the transmitted polarization.

**Literature.** Ref. 22 uses the same arctan formula after "anti-symmetrizing the rotatory components under positive and negative magnetic ﬁelds" and field cooling at ±1 T [C-002].

**Alternatives.** A zero-field Ey can contain polarizer misalignment, setup polarization leakage, or substrate and window effects. None is excluded by a measurement shown: no opposite-field run, no bare-substrate rotation, no run above the Curie temperature.

**Standard practice.** P-3 and P-8 are not met. A misalignment δ between the two polarizer settings and the input adds directly to θF.

**Strongest reading.** The formula gives the total polarization rotation; it equals the Faraday angle of the magnetized film only once the magnetization-even background is removed or shown to be negligible.
- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Appendix B; C-002
- **Would settle it:** Repeat with the opposite cooling field and take the half-difference, or show the rotation vanishing above Tc.
- **Summary:** The formula is standard, but the cited work also antisymmetrized in ±magnetization, which the paper does not report.

### A-04: Origin of the ripples

**Claim (verbatim).** "Here, the oscillations are an artifact of the fast Fourier transform (FFT) after applying a step-function cutoff to remove back-reflection in the time-domain THz signal." (Sec. III A, p. 3)

**Internal evidence.** No time-domain trace, cut position or alternative window is shown.

**Literature.** Ripples of similar spacing appear in the THz spectra of Ref. 22 [C-002], which does not settle their cause here.

**Alternatives.** Standing waves in the setup, residual echoes or noise would also ripple the spectra. A step cut can ripple them, and also sets the frequency resolution.

**Standard practice.** P-4: a tapered window or a changed cut position would show whether the ripples move.

**Strongest reading.** The ripples may be a truncation artifact.
- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III A, no raw trace or window test
- **Would settle it:** Show the time traces and the spectra for two cut positions and a tapered window.
- **Summary:** Plausible, but no time trace or window variation is shown.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
