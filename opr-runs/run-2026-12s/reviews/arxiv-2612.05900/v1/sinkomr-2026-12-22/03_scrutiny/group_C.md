# Group C: Angle dependence

### C-01: Extrema and frequency against angle

**Claim (verbatim).** "the oscillation amplitudes gradually decrease owing to the modified Landau quantization under tilted magnetic fields, whereas the positions of the oscillation extrema remain nearly unchanged" (Sec. 3.2, p. 9, Fig. 2e)

**Internal evidence.** In Fig. 2e the first maximum stays at 1/B = 0.126-0.128 T^-1 at all angles. At 45 degrees the first two maxima are about 0.043 T^-1 apart, which corresponds to about 23 T, not 19.2 T. The FFT (Fig. 2f) uses about two visible periods at 45 degrees in a window of about 0.235 T^-1, a resolution of about 4 T, comparable to the 5.6 T shift.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Frequency from extremum positions with uncertainties, and the FFT window stated (P-8).

**Strongest reading.** The period changes little up to 45 degrees.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** Landau-fan plot at each angle with error bars.
- **Summary:** The high-field extrema stay put, but the text also reports a 23% fall in FFT frequency that the traces do not clearly show.

### C-02: Not an interface-confined 2D channel

**Claim (verbatim).** "This behaviour is opposite to the characteristic 1/cos θ increase expected for a two-dimensional electron system25, which would yield a ratio of 1.41 at 45°, thereby ruling out an interface-confined transport channel." (Sec. 3.2, p. 10)

**Internal evidence.** A strictly 2D pocket would move the 45-degree extrema to 0.71 times their 1/B positions; Fig. 2e shows no such motion.

**Literature.** Ref 25 reports 2D angle dependence of SdH oscillations from topological-insulator surface states, the behaviour used here as the contrast [C-025].

**Alternatives.** Frequency is extracted against total field, as the paper states; the conclusion relies on that.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No 1/cos(angle) rise of the frequency is seen.

### C-03: Three-dimensional origin of the quantization

**Claim (verbatim).** "the weak angular dependence demonstrates that the Landau quantization of the Γ-electron transport channel originates from a weakly anisotropic three-dimensional Fermi surface26,27" (Sec. 3.2, p. 10; Abstract; Conclusion)

**Internal evidence.** A 3D pocket that is isotropic predicts a constant frequency; the reported fall from 24.8 to 19.2 T is not what an ordinary weakly anisotropic ellipsoid near a cubic Γ valley would give, and no ellipsoid fit is made. With k_F = 2.75e8 m^-1 (B-03) and t = 20 nm, k_F t/pi = 1.8: only one or two size-quantized subbands would be occupied if the carriers fill the whole thinned layer, so the layer is not obviously in the 3D limit. The cyclotron diameter at 8 T is about 45 nm, larger than the thickness.

**Literature.** Ref 26, cited for this inference, reports quasi-2D electronic structure in ZrSiSe, confirmed by angle-dependent SdH [C-026]; it does not support a 3D reading. Ref 27 maps an anisotropic 3D Fermi surface in Cd3As2 by the same method over a wide angle range [C-027].

**Alternatives.** Quasi-2D subbands with finite thickness, or carriers in the undoped or lower GeSn region rather than the thinned n-layer, could give weak angle dependence; neither is examined.

**Standard practice.** Angles toward 90 degrees, a quantitative comparison with 2D and ellipsoidal models, and a subband estimate (P-4, P-5).

**Strongest reading.** The oscillating channel is not a single strictly two-dimensional sheet.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; SI-S3; C-026
- **Would settle it:** Rotation to in-plane field with Landau-fan analysis, plus a self-consistent Poisson-Schroedinger calculation of the thinned stack.
- **Summary:** The data exclude a single strictly 2D subband, but do not show an ellipsoidal 3D surface in a layer only one to two half-wavelengths thick.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
