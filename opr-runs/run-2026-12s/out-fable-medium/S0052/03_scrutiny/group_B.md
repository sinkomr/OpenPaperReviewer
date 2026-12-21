# Group B: Conventional FMR characterization

### B-01: Single resonance in the FMR spectrum

**Claim (verbatim).** "A single, well-defined resonance peak is observed, indicating a homogeneous magnetic response with negligible evidence of secondary resonance modes." (p. 4, Fig. 2a)

**Internal evidence.** Fig. 2(a) shows one main dip with its minimum at 218 ± 5 Oe, annotated 3.52 GHz. The dip is asymmetric, with a shoulder on the high-field side, and there is a smaller separate feature near 375 Oe. One spectrum, at one frequency, is shown; the caption calls it "representative". The caption says a solid Lorentzian fit curve is drawn; only data points are visible.

**Literature.** None needed.

**Alternatives.** The shoulder and the 375 Oe feature could be noise or a second mode; one trace cannot tell.

**Standard practice.** The fit drawn over the data, with residuals small against the noise (P-17).

**Strongest reading.** One dominant resonance near 220 Oe at 3.52 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) and its caption
- **Would settle it:** The fit curve drawn on the data, and spectra at the other frequencies.
- **Summary:** One dominant dip near 220 Oe is shown; it is asymmetric, a small feature sits near 375 Oe, and the fit curve the caption mentions is not drawn.

### B-02: Narrow linewidth and film quality

**Claim (verbatim).** "The relatively narrow linewidth further confirms the good structural and magnetic quality of the sputtered Co film, which is essential for achieving efficient resonant magnetoelastic coupling." (p. 4 to 5)

**Internal evidence.** No linewidth is given. From Fig. 2(a) the full width at half depth is 130 ± 20 Oe at 3.52 GHz, which is 60% of the resonance field of 220 Oe. The paper says a damping analysis is "beyond the scope of this study" (p. 5), a limitation it states itself.

**Literature.** For sputtered Co films thicker than 5 nm the zero-frequency linewidth is reported as close to 0 Oe, with linewidth growing linearly with frequency [C-007]; that source gives no value at 3.5 GHz for a 60 nm film, so it does not decide whether 130 Oe is narrow.

**Alternatives.** Not applicable.

**Standard practice.** A linewidth value with its uncertainty and a comparison value (P-3).

**Strongest reading.** The film has a resonance about 130 Oe wide at 3.52 GHz. "Relatively narrow" has no stated comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); p. 5
- **Would settle it:** The fitted linewidth with uncertainty at each frequency.
- **Summary:** No linewidth is quoted; read from Fig. 2(a) it is about 130 Oe at 3.52 GHz, and nothing shows that this is narrow.

### B-03: Kittel fit and 4πMeff = 6900 G

**Claim (verbatim).** "where the gyromagnetic ratio was fixed at γ = 2.8 GHz/kOe, yielding an effective magnetization of 4πM eff = 6900 G [27-30]" (p. 5)

**Internal evidence.** The fit reproduces the plotted points. With f = γ√(H(H + 4πMeff)), γ = 2.8 GHz/kOe and 4πMeff = 6.9 kG: H = 220 Oe gives 3.50 GHz (plotted 3.5); 450 Oe gives 5.09 (5.0); 630 Oe gives 6.10 (6.0); 815 Oe gives 7.02 (7.0); 1040 Oe gives 8.05 (8.0). All agree within the reading uncertainty of ± 0.1 GHz. There are five points for one free parameter, no error bars and no uncertainty on 4πMeff. The vertical axis of Fig. 2(b) is labelled "FMR Signal (a. u.)" where the frequency in GHz is meant.

**Literature.** Bulk fcc Co has 1400 emu/cm³ and sputtered Co films 1333 emu/cm³ [C-007], that is 4πMs = 17.6 and 16.8 kG. The fitted 6.9 kG is about 40% of those. An effective magnetization can lie below 4πMs through perpendicular anisotropy, but a gap of about 10 kG in a 60 nm film is large and the paper does not mention it. Refs [27]–[30] are, by their titles, on Pt–Co permanent magnets, spin Hall angles and an interfacial effect; none was opened, and the value is in any case a fit result.

**Alternatives.** A film that is not dense Co, or a fixed γ that is too low, would lower the fitted value.

**Standard practice.** An uncertainty, and a comparison with the material's magnetization (P-3, P-28).

**Strongest reading.** A Kittel curve with γ = 2.8 GHz/kOe and 4πMeff = 6.9 kG passes through the five measured points between 3.5 and 8 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 5; C-007
- **Would settle it:** The fit uncertainty, a magnetometry value of Ms for this film, and a fit with γ free.
- **Summary:** The stated parameters reproduce the five plotted points, but 6.9 kG is about 40% of the magnetization of Co, with no uncertainty and no comment.

### B-04: Uniform precession mode

**Claim (verbatim).** "The excellent agreement between the experimental data and the theoretical fit confirms that the measured resonance corresponds to the uniform precessional mode of the Co film." (p. 5)

**Internal evidence.** The agreement with a Kittel form is real (B-03). A curve of that form with one free parameter fits five points whatever the parameter means; the identification as the uniform mode of Co rests on the parameter being reasonable for Co, and it is about 40% of the Co value (B-03).

**Literature.** As B-03 [C-007].

**Alternatives.** A resonance of a magnetically different layer or region of the film; the fit does not distinguish.

**Standard practice.** The fitted magnetization compared with an independent value (P-28); the FMR taken on the device film in the SAW field geometry (P-29), which is not stated.

**Strongest reading.** The resonance follows a Kittel-type in-plane dispersion from 3.5 to 8 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 5; C-007
- **Would settle it:** An independent Ms and the angular dependence of the FMR field.
- **Summary:** The dispersion has the Kittel form, but the fitted magnetization is far from that of Co, so the mode identification is not confirmed by the fit alone.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-04, D-03, D-04, D-05, D-06)
- Registry changes made in this phase: none
