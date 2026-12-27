# Group D: Raman spectroscopy

### D-01: Eleven ambient Raman modes

**Check.** Fig. 5 (ambient) shows modes near 118, 165, 242, 256, 313, 340, 431, 553, 720, 885 and 958 cm-1, eleven in all, against 12 predicted Raman-active modes (8Ag + 4Bg, p. 11). Agreement with the literature [31] (full text not opened, C-002) and with Baran et al. [46] (record not checked) is not verified here; the fitted spectrum is in Fig. S5a (not supplied).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Eleven modes are visible at ambient; the comparison with the literature is unchecked.

### D-02: Rearrangement of the Raman spectrum at 1.3 GPa

**Check.** Fig. 5 (0.9 vs 1.3 GPa) and Fig. 6 show the M-mode set up to 0.9 GPa replaced by a new set (N1-N10) at 1.3 GPa; M1 and M4-M11 are no longer followed, M3 continues as a branch. The step is clear in the figure; the first change is located between 0.9 and 1.3 GPa, coinciding with the XRD onset (B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Fig. 6
- **Summary:** A clear change of the mode set between 0.9 and 1.3 GPa, in agreement with the XRD onset.

### D-03: Raman corroborates the structural phase boundaries

**Claim (verbatim).** "High-pressure Raman scattering corroborates the structural phase boundaries" (Abstract; p. 4)

**Internal evidence.** Boundaries: XRD onset ~1.0 GPa and completion at 4.4-5.2 GPa; Raman change between 0.9 and 1.3 GPa and discontinuities in nearly all plotted modes at 5.2 GPa (Fig. 6, step sizes 5-13 cm-1). The two sets of boundaries coincide to the resolution of the pressure steps. This holds as written. Two caveats are handled elsewhere: Raman shows no C2/m modes between 1.3 and 4.8 GPa where XRD gives 18-82% C2/m (B-02), and a Raman discontinuity at 5.2 GPa has no counterpart in the XRD volume (continuous 4.4 → 5.2 GPa, Fig. 3), which suggests two separate events in the Raman data (Q-4).

**Literature.** None needed.

**Alternatives.** Pressure-scale offsets between runs (Ag against ruby).

**Standard practice.** Compare in the same loading, or state the scale offset (P-26).

**Strongest reading.** Raman anomalies occur at ≈1 and ≈5 GPa, matching the XRD-defined onset and completion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 5, 6
- **Summary:** Both techniques show changes at ~1 and ~5 GPa; they disagree about the phase content between.

### D-04: Mode Grüneisen parameters in the mixed phase

**Check.** From the 300 dpi crop of Fig. 6 (±1 cm-1 on each end): M3 falls from 236 to 231 cm-1 between 1.3 and 4.8 GPa (slope −1.4 cm-1/GPa); N9 falls from 841 to 831 cm-1 between 1.3 and ~3.5 GPa and is flat to 4.8 GPa. With γ = (B0/ω0)dω/dP: M3 gives −0.30 (B0 = 49.1 GPa) and −0.48 (B0 = 80 GPa); N9 gives −0.27 to −0.43 over 1.3-3.5 GPa and −0.17 to −0.27 over 1.3-4.8 GPa. The abstract's −0.42 and −0.46 are reproduced only with B0 ≈ 80 GPa and an early window. The paper states neither B0 nor w0 nor the window for the mixed-phase values, gives no uncertainty, and the quoted low-pressure value for M1 (−1.34) rests on three points (0, 0.6, 0.9 GPa, ~3 cm-1 total shift against 1.2 cm-1 resolution). The modes M3 and N9 soften in the plotted data; the magnitudes depend on choices the paper does not give.

- **Headline:** no (see registry)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 (readings); calculation above
- **Would settle it:** the fit windows, B0 and w0 used, with uncertainties
- **Summary:** M3 and N9 soften; −0.42 and −0.46 depend on an unstated B0 and window (−0.17 to −0.48 on the same data).

### D-05: Negative γ as the instability that drives the transition

**Claim (verbatim).** "A negative Mode-Grüneisen parameter serves as a signature of optical phonon instability, and therefore represents a progressive reduction of the structural restoring force that ultimately drives the structural collapse into the C2 symmetry above 1 GPa." (p. 12)

**Internal evidence.** The softest case in Fig. 6 is M3, which falls only from 242 to 231 cm-1 (−4.5%) over 0-5 GPa and does not approach zero; M1 falls ~3 cm-1 over 0.9 GPa and then disappears at the transition. The mixed-phase values (γ3, γ9) belong to modes measured after the transition began (1.3-5.2 GPa), so they cannot have driven its onset at ~1 GPa. The transition is first order with a 9-10% volume difference (B-07) and a coexistence window, not a continuous soft-mode transition. The pre-transition values (γ1 = −1.34, γ3 = −0.79, 0-0.9 GPa in the single C2/m phase) are the authors' best case for a precursor, but they rest on three points and a ≤3 cm-1 shift against the 1.2 cm-1 resolution (D-04). A negative mode Grüneisen parameter is a common property of framework oxides with tilting modes and is not an instability by itself (a calculation of mode frequencies against volume or of the dispersion would be needed).

**Literature.** None needed.

**Alternatives.** A reconstructive first-order transition driven by enthalpy crossing, with modes that harden or soften as consequences.

**Standard practice.** A soft mode requires a frequency that falls toward zero before the transition, or a phonon calculation (P-27, P-7).

**Strongest reading.** Two low-frequency modes soften slightly with pressure around the transition; their role in driving it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 (M3 242 → 231 cm-1; M1 disappears at 1 GPa), B-07
- **Would settle it:** a phonon (DFT) calculation of the mode frequencies versus volume, or a soft-mode frequency approaching zero before the transition
- **Summary:** Small softening of two modes, mostly after the transition began, is read as the instability that drives it.

### D-06: Mode discontinuities at 5.2 GPa

**Check.** Fig. 6: N2, N3, N4/P2, N5, N6, N7, N8, N9, N10 and P1 all show steps or kinks at ~5 GPa (5-13 cm-1), and a new mode appears near 770 cm-1 and another near 177-189 cm-1. The figure only goes to ~10 GPa. "Every single mode" is slightly strong (N1 and M3-N branch show small kinks only) but the discontinuities are plain. "mirroring the macroscopically observed jump in bulk modulus from 80.0 GPa to 117.1 GPa" is an association (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 7
- **Summary:** Steps in most plotted modes at 5.2 GPa; "every single mode" slightly overstated.

### D-07: Lifetime and the interpretation of narrowing

**Check.** Lifetimes follow τ = 1/(π c Γ) (recomputed: Γ = 11.8 cm-1 gives 0.90 ps; 5.4 cm-1 gives 1.97 ps; 40 cm-1 gives 0.27 ps), as plotted in Fig. 7. The N1 mode narrows (11.8 → 5.4 cm-1) between 1.3 and 4.5 GPa, but N7 broadens (13 → 40 cm-1) over the same range and narrows abruptly at 5.4 GPa; the "reduction in scattering rates" is not general. The FWHM includes the ~1.2 cm-1 instrument width and inhomogeneous broadening from coexisting phases, overlapping modes of two phases and strain; none of these is anharmonic decay. No temperature dependence is measured, which is the usual way to separate anharmonic from disorder contributions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; recomputed lifetimes
- **Would settle it:** temperature-dependent linewidths, or deconvolution of the instrument and two-phase contributions
- **Summary:** Lifetimes are computed correctly; the mechanism ("quenching anharmonic decay") is not shown.

### D-08: Broadening of N10 and P3

**Check.** Fig. 7: P3 FWHM is ≈7 cm-1 near 15 GPa, 12 cm-1 at 18 GPa, 20 cm-1 at 19.5 GPa and 59 cm-1 at 25.5 GPa; N10 rises from 9 cm-1 (8 GPa) to 16.4 cm-1 (21 GPa) and then is flat. The rise of P3 begins near 17 GPa and that of N10 near 12 GPa, before the "above 20 GPa" of the text; most of the change is a steady broadening, not a step, with onset points depending on the mode. Fig. 5 shows the P3 and N10 features at 20-24 GPa already close to the noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 5
- **Would settle it:** Raman data with intensity normalization and a hydrostatic medium
- **Summary:** Broadening is real but starts at 12-17 GPa and coincides with signal loss.

### D-09: Absence of change "confirms" the isosymmetric transition

**Check.** An absence of a discontinuity and of a drastic change cannot confirm a transition; it is also what no transition gives. The premise is itself disputable: Fig. 5 shows that between 17 and 24 GPa the Raman spectrum loses almost all its features (a drastic change in intensity, though possibly from absorption by the darkening sample rather than from the structure). "Driven by only elastic anomalies" has no support: no elastic constants or lattice-dynamics results are given. Christy [C-009] makes the expected signatures first-order discontinuity or crossover with an order parameter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 3, p. 13; C-009
- **Would settle it:** the same as C-06
- **Summary:** An inference from absence; Fig. 5 itself shows a large loss of Raman signal above 17 GPa.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (D-05), D-08 (C-06)
- Registry changes made in this phase: none
