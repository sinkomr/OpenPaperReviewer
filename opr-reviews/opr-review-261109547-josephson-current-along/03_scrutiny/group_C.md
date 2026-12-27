# Group C: Quantitative analysis of Ic(B)

Re-read: Sec. III p. 5, Sec. IV pp. 5-6, Fig. 6 and inset (220 dpi). Φ0 = h/2e = 2.068 × 10^-15 Wb used throughout.

### C-01: Equidistant oscillations with periods 0.25 T and 0.09 T

**Claim (verbatim).** "For both orientations, we observe equidistant Ic(B) oscillations. The oscillations are characterized by high ∆B = 0.25 T period for the parallel field and by low ∆B = 0.09 T for the perpendicular one" (Sec. III, p. 5)

**Internal evidence.** The minima are taken from the smoothed curves (open symbols in Fig. 6) and plotted against an index N in the inset, with straight lines through them. Points scatter visibly about the lines, particularly for the parallel field, where some marked "minima" are slope changes rather than dips (e.g. near ±0.5-0.6 T). No uncertainty, no residuals, no Fourier analysis (P-3, P-13, P-23). Because the minima come from a smoothed version of data that scatter by ±30-50% point to point (B-06), the minima positions depend on the smoothing window, which is not stated (P-2, P-10): a smoother much wider than 0.09 T would remove the normal-field oscillations, a narrower one would add more. In the normal orientation, several dips (Fig. 6, about -0.28, -0.2, -0.04, 0.07, 0.2, 0.28 T) are spaced unevenly between 0.07 and 0.15 T. The index assignment (which dip is N, whether one is skipped) is not explained.

**Alternatives.** Smoothed random scatter generates quasi-regular extrema at a spacing set by the smoothing window. The equidistance has not been tested against this.

**Standard practice.** Periods from a Fourier transform or fit of the raw data, with uncertainty, and robustness to smoothing shown (T-QUANTUM-TRANSPORT item 3; P-13).

**Strongest reading.** The smoothed curves have extrema with typical spacings of order 0.1 T (normal) and a few tenths of a tesla (parallel).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 and inset; Fig. 5
- **Would settle it:** A Fourier analysis of the raw Ic(B) with an uncertainty on each period, repeated for two or three smoothing windows.

### C-02: S ≈ 0.4 × 10^-10 cm² for ΔB = 0.25 T

**Claim (verbatim).** "The effective area can be estimated from these periods, S∆B ∼ Φ0 = h/2e, which gives S ≈ 0.4 · 10−10 cm2 for ∆B = 0.25 T in parallel magnetic field." (Sec. III, p. 5)

**Internal evidence.** Recomputed: Φ0/0.25 T = 8.27 × 10^-15 m² = 0.83 × 10^-10 cm², about twice the stated value. Over L = 2 µm this is a thickness of about 4 nm (the paper says "several nanometers", which still holds). The error does not change the order of magnitude.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III p. 5 (stated relation and values)
- **Would settle it:** Corrected arithmetic.

### C-03: Current concentrated near the sample surface

**Claim (verbatim).** "For the micrometer-length junction, the obtained S is equivalent to the thickness of several nanometers, so the Josephson current is indeed concentrated near the sample surface." (Sec. III, p. 5)

**Internal evidence.** The inference needs (i) that 0.25 T is the Fraunhofer period in parallel field (questioned in B-10: the central lobe implies about 0.85 T); (ii) that the field is perpendicular to the current within the plane (not stated; if it is along the current, the area is W × t and t is below 1 nm); (iii) that the relevant length is L = 2 µm, ignoring penetration of the field into the Nb and the flake overlap region, which normally adds to the effective length (L + 2λ, or the overlap). Every one of these readings gives a current-carrying layer of order 0.2-5 nm. So the field scale of the parallel-field suppression does indicate that the current is confined to a thin layer, whichever reading is taken. Since the Nb leads contact only the flake's bottom face, current entering the flake is near that face in any case; the result does not by itself distinguish surface states from bulk states within a short distance of the interface.

**Literature.** Under the narrow-junction condition the paper's own ref 63 [C-009] predicts monotonic decay over a field set by the layer thickness, so the thin-layer reading survives even if the pattern is not Fraunhofer.

**Alternatives.** Pair breaking in the Nb leads or at the interface (both suppressed near 1 T, B-05) could set the field scale of the decay instead of flux through the junction; then no thickness follows. Not excluded.

**Strongest reading.** If the parallel-field decay is set by flux through the junction, the supercurrent flows in a layer at most a few nm thick at the contacted face.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01, C-02, B-10
- **Basis:** paper: Fig. 5b, Fig. 6, Sec. III p. 5; C-009
- **Would settle it:** Ic(B) for in-plane fields along and across the current, and its temperature dependence compared with the Nb-lead critical field.

### C-04: S ≈ 10^-10 cm² for ΔB = 0.09 T

**Claim (verbatim).** "the effective area S ≈ 10−10cm2 for ∆B = 0.09 T in normal magnetic field" (Sec. IV, p. 5)

**Internal evidence.** Recomputed: Φ0/0.09 T = 2.30 × 10^-14 m² = 2.3 × 10^-10 cm², 2.3 times the stated value. Divided by L = 2 µm this gives 11.5 nm, which matches the paper's "about 10 nm" (C-05); the stated area and the stated distance are not consistent with each other, though the distance is.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV p. 5
- **Would settle it:** Corrected arithmetic.

### C-05: Channels about 10 nm apart, comparable with AFM domain size

**Claim (verbatim).** "...is equivalent to the lateral distance of about 10 nm between the conductive channels, which is comparable with the antiferromagnetic domain size70." (Sec. IV, p. 5)

**Internal evidence.** The 10 nm follows from C-01 and a two-channel SQUID picture over L = 2 µm, without flux focusing (which would make the real spacing smaller still). A regular 0.09 T period needs a dominant pair of channels, or a regular array, about 10 nm apart. With many walls spread randomly over the 10 µm lead width, as Fig. 7 draws, the pattern would be set by the spread of all channel positions and would decay or scramble on the sub-mT scale, not oscillate regularly at 0.09 T (see E-01). The claim is internally in tension with the paper's own multi-domain picture.

**Literature.** Ref 70 [C-006] is a review of AFM-domain imaging techniques. It gives no typical AFM domain size of 10 nm; its examples include micron-size domains (e.g. MnBi2Te4 by cryogenic MFM), domain walls of about 1.6 nm width seen by SP-STM, and imaging resolutions of 10-30 nm. It says nothing about Ti2MnAl. Ref 43 [C-002] estimates AFM domain-wall widths of about 110 nm in Mn3Sn/Ge, making walls themselves larger than 10 nm in that system. Does not support.

**Alternatives.** Two dominant conduction paths at the contact (local pressure points of the pressed flake, a crack or a step edge) would give the same period.

**Strongest reading.** The normal-field structure is compatible with interference between a few narrow paths separated by order 10 nm; nothing links the spacing to magnetic domains.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01, C-04, E-01
- **Basis:** paper: Fig. 6, Fig. 7, Sec. IV p. 5; C-006; C-002
- **Would settle it:** Imaging of the domain pattern at the device's contacted face (e.g. magnetic force or NV microscopy), compared with the inferred spacing.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05 (E-01, E-07)
- Registry changes made in this phase: none
