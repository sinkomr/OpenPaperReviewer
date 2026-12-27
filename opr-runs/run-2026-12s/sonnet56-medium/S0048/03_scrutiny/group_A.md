# Group A

### A-01: STEM order

**Check.** Fig. 1b,c show periodic lattice images with a model overlay. This supports local order in the imaged regions, not the crystal as a whole.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Lattice images show no evident defects in the fields shown.

### A-02: EDS uniformity

**Check.** Fig. S2 element maps are uniform at micrometre resolution (P-6). The SI caption calls panel (a) an optical image although it is labelled HAADF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Maps are uniform at the resolution shown.

### A-03: XRD orientation

**Check.** Fig. 1d shows only (001), (002), (003). At 10 keV, 2theta = 11.6 deg gives d = 1.2398/(2 sin 5.8 deg) = 6.13 A, matching c sin(beta). This supports orientation; a theta-2theta scan alone says little about crystal quality.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reflections and spacing fit c-oriented CrPS4.

### A-04: Neel transition

**Check.** Fig. 1f shows the peak near 38 K; other work gives 36-38 K [C-001] [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Susceptibility peak agrees with reported TN.

### A-05: susceptibility scale

**Claim (verbatim).** "Susceptibility χ vs T under 100 Oe external magnetic field applied perpendicular to the c-axis measured in zero-field-cooled condition." (Sec. 2 and Fig. 1(f) caption)

**Internal evidence.** Figs. 1f and S3 plot chi in emu/g/Oe with chi(300 K) about 2e-6 and an inset line of 1/chi with slope about 4.55e5/(300-65) = 1.94e3 g Oe/(emu K). The molar Curie constant is then 211.2 g/mol / 1.94e3 = 0.109 emu K/mol, an effective moment 2.83*sqrt(0.109) = 0.93 muB.

**Literature.** Cr3+ (S = 3/2) gives C = 1.875 emu K/mol (3.87 muB). Pei et al. report 4.13 emu K/mol for H perpendicular to c [C-003]. The plotted values are 17 times below spin-only and 38 times below that report.

**Alternatives.** A wrong sample mass, a unit or normalisation slip, or a different plotted quantity. Nothing in the paper separates these.

**Standard practice.** P-19: no Curie constant, moment, mass or fit window is given.

**Strongest reading.** The temperature dependence, including the peak near 38 K, can be used; the absolute scale cannot.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f, Fig. S3; C-003
- **Would settle it:** Sample mass, raw moment in emu, and the fitted C.
- **Summary:** Plotted susceptibility implies a Curie constant far below any Cr3+ value.

### A-06: Curie-Weiss departure at T*

**Claim (verbatim).** "The fit deviates from experimentally observed 1/χ around T*~120 K indicating setting in of short-range spin order." (Sec. 3A)

**Internal evidence.** The 1/chi data leave the line gradually. In Fig. S3 they cross it and lie below it between roughly 140 and 280 K, so no range is linear to within the line width and the departure point depends on the fit window, which is not stated (P-10). The line intercept is about 65 K.

**Literature.** Fas et al. report Curie-Weiss behaviour above 60 K with a Weiss temperature of 40.0 K [C-001]; Pei et al. give 19.4 K [C-003]. Neutron mPDF finds in-chain correlations persisting to 100 K, without a special scale at 120 K [C-005].

**Alternatives.** A temperature-independent susceptibility term, holder background, mass or unit error (A-05), or the fit window can each bend 1/chi.

**Standard practice.** A residual plot, a stated window and a chi0 term are needed for an onset temperature (P-19).

**Strongest reading.** 1/chi is curved at low temperature, as expected when correlations build up above TN. An onset at 120 K is not fixed by these data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1f, S3; C-001; C-005
- **Would settle it:** Curie-Weiss fit with chi0 over several windows, with residuals.
- **Summary:** Curvature is real but the 120 K onset depends on an unstated fit.

### A-07: cusp at 2 T

**Check.** Fig. S3 (2 T) shows a sharp maximum at about 37 K. It is less structured than at 100 Oe, but it is plainly present.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** Overlay of normalised 100 Oe and 2 T data, or a corrected sentence.
- **Summary:** The 2 T data still show a cusp at TN.

### A-08: material imaged by STEM

**Check.** The next sentences and Figs. 1b,c and S2 concern CrPS4, so "In2Se3" appears to name the wrong material.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2; Fig. 1
- **Would settle it:** Corrected methods sentence.
- **Summary:** Methods name In2Se3 where the images shown are CrPS4.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
