# Group F: Comparison with STEM and significance

### F-01: SNR two orders of magnitude higher

**Claim (verbatim).** "scanning-induced noise greatly degrades the signal-to-noise ratio (SNR) of ABF and DPC images, which is two orders of magnitude lower than that of Cs-TEM" (p. 15)

**Internal evidence.** Table 1: 147.45 / 6.30 = 23 (ABF); 147.45 / 2.48 = 59 (DPC). Neither is 100. SNR is not defined and STEM doses are not given.

**Alternatives.** The difference may reflect dose or processing.

**Standard practice.** Matched dose (P-2).

**Strongest reading.** The quoted SNR is 23-59 times higher for the TEM image.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** SNR definition, doses and raw frames.
- **Summary:** The table's ratios are 23 and 59, not about 100.

### F-02: Ptychography of TiH2 gave at most 5% and 63.6 pm

**Claim (verbatim).** "RH/Ti ≤ 5% and dFH-H ≈ 63.6 pm reported in another ptychography study of TiH225" (p. 15)

**Internal evidence.** Not applicable.

**Literature.** Ref. 25 [C-002], published full text: TiHx relative phase (7.4 ± 1.9)% at 1.77 H/M. Values of 3.0 and 4.8% are for TiZrHfMoNbHx. I found no 63.6 pm width in the main text; its supplement was not read, so that number is not judged.

**Alternatives.** The number could come from the supplement; the preprint arXiv:2507.18906v1 main text also gives 7.4%. The paper's comparison in F-03 also rests on its own ptychography (3%, p. 15), so correcting this citation leaves that conclusion where it was.

**Standard practice.** Quote the value for the stated material.

**Strongest reading.** Ptychography reports a column phase ratio of several percent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The place in ref. 25 or its supplement giving both numbers for TiH2.
- **Summary:** The published TiHx value is 7.4 ± 1.9%; the values at or below 5% belong to a different alloy.

### F-03: Unparalleled advantages for hydrogen dynamics

**Claim (verbatim).** "these quantitative metrics underscore that Cs-TEM offers unparalleled advantages for probing atomic-scale hydrogen dynamics" (p. 15)

**Internal evidence.** Table 1 includes star ratings, self-assessed; contrast and width from ABF and DPC equal the TEM values within scatter (0.21-0.24; 37-41 pm). Calculation: a 24 mrad probe at 1.97 pm has a diffraction-limited FWHM of about 0.51 λ/α = 42 pm, so ABF "H columns" of 36.8 pm are slightly narrower than the probe. ABF is not a linear incoherent signal, so this does not prove it, but it is a reason to test whether such widths come from noise, for the TEM values too. Ptychography and ABF specimens' thicknesses and doses are not matched or given.

**Literature.** [C-002] reports H detection by ptychography calibrated against simulation; its authors report lower required dose than ABF.

**Alternatives.** Higher per-frame SNR from more dose and broader noise grain.

**Standard practice.** Same area, matched dose, detection statistics with a null (P-2, P-3).

**Strongest reading.** As run here, single TEM frames are quicker and have higher SNR than the ABF and DPC frames.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. S14; C-002
- **Would settle it:** A matched-dose benchmark on a specimen of known H content.
- **Summary:** Speed and SNR per frame are shown; superiority for detecting hydrogen is not, because detection by any of the frames is unvalidated.

### F-04: Resolution of 14 pm and contrast of ~24%

**Claim (verbatim).** "achieving a resolution down to 14 pm and a robust hydrogen contrast of ~24%" (abstract)

**Internal evidence.** 14 pm is the smallest fitted spacing (D-06); 24% is from selected maxima (B-04).

**Alternatives.** As D-06 and B-04.

**Standard practice.** P-8.

**Strongest reading.** Neither number is a validated performance figure.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06, B-04
- **Basis:** paper: Figs. 4a,f, S9c, Table 1
- **Would settle it:** As D-06 and B-03.
- **Summary:** The headline resolution is a smallest fitted spacing three times below the information limit.

### F-05: Ballistic propagation enables super-resolution of light atoms

**Claim (verbatim).** "ballistic propagation of particle-like electrons in Cs-corrected TEM enables super-resolution imaging (SRI) of light atoms" (abstract)

**Internal evidence.** Rests on C-02, C-03 and C-05.

**Alternatives.** Noise maxima explain the narrow experimental features without new physics; wave channelling explains the narrow in-specimen intensity.

**Standard practice.** P-5, P-9.

**Strongest reading.** Simulated wave intensity along light columns is narrow inside the specimen.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, C-03, C-05
- **Basis:** paper: pp. 9, 20; Figs. 3, S9d
- **Would settle it:** As C-03.
- **Summary:** The proposed mechanism is not established and conflicts with the wave optics the paper otherwise uses.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
