# Group C: Tunnelling spectroscopy and quantum-well assignment

### C-01: QWS resolved by STS in flakes

**Claim (verbatim).** "High resolution scanning tunneling spectroscopy on exfoliated flakes with atomically flat terraces reveals QWS" (Abstract, p. 1; Fig. 5a; Fig. 7c,d)

**Internal evidence.** Fig. 5a shows oscillations in dI/dU whose spacing changes systematically from about 0.35 V (3 QL) to 0.10 V (10 QL). The 32 energies of Fig. 5c also fall on one phase-accumulation dispersion to about 0.05 eV (see D-02), and match the calculation at 9-10 QL (D-07). A fixed-period instrumental ripple would not behave this way. All spectra were taken at room temperature (p. 8), with 10-50 mV rms modulation.

**Caveat on the 8-10 QL data (calculation).** Thermal broadening (FWHM 3.5 kT = 90 meV at 300 K [C-002]) transmits a DOS ripple of period 0.099 eV by a factor 0.060, so amplitude/mean cannot exceed about 0.12 for a non-negative DOS. A colour-map reading of Fig. 7c gives about 0.27-0.29. That would conflict only if the colour-scale zero were zero conductance. The map runs from exactly its darkest to its reddest pixel, as a min-max normalised plot does, so the zero is probably arbitrary and the comparison decides nothing. The paper does not state the zero level.

**Literature.** MBE Sb2Te3 films show valence-band QWS in STS at 4.8 K [C-003].

**Alternatives.** Tip states or pickup in the bias sweep; neither explains a period that follows thickness.

**Standard practice.** Raw spectra, processing parameters and a substrate or bulk control (P-3, P-4, P-6) are absent; these are notes.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 5c; Sec. 4, p. 8-9; C-003
- **Would settle it:** For the caveat, unprocessed 10 QL spectra with their zero level and modulation amplitude.
- **Summary:** Peak spacing follows thickness systematically, as quantization predicts; raw spectra and zero level, needed to check the 10 QL contrast at room temperature, are not given.

### C-02: The states are QWS of Dirac electrons

**Claim (verbatim).** "High resolution scanning tunneling spectroscopy on exfoliated flakes with atomically flat terraces reveals QWS, driven by quantum confinement of Dirac electrons." (Abstract, p. 1; title)

**Internal evidence.** The introduction says the hybridization gap has "negligible influence on the bulk-derived quantum well states (QWS), which are primarily governed by finite-thickness confinement". The conclusion places them "within the bulk valence band", and Sec. 4 analyses them as a bulk Γ-L (intended: confinement-direction) dispersion with a particle-in-a-box model. Nothing measured has Dirac character: no Dirac point, no Landau levels, no linear surface-state dispersion.

**Literature.** MBE Sb2Te3 spectra are read the same way: valence-band peaks are bulk-like QWS, distinct from surface states [C-003].

**Alternatives.** The ordinary reading is quantization of bulk valence-band states along c, which needs no Dirac physics.

**Standard practice.** To claim confinement of Dirac electrons one would show the surface-state dispersion or its gap and quantization.

**Strongest reading.** Quantization of bulk valence-band states in thin flakes of a topological insulator (subject to C-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 1, p. 2; Sec. 4; Sec. 5, p. 13; C-003
- **Would settle it:** Identification of the surface-state Dirac point in each spectrum and a demonstration that the quantized features belong to it.
- **Summary:** The paper itself places the states in the bulk valence band, not in the Dirac surface states.

### C-03: Rarely observed because of Klein tunnelling

**Claim (verbatim).** "This effect is rarely observed due to the electrons resistance to electrostatic confinement caused by Klein tunneling." (Abstract, p. 1)

**Check.** The paper's own introduction says finite thickness supplies physical boundaries, and that MBE films show QWS. Thickness quantization of bulk bands is reported for Sb2Te3 films of 1-8 QL and still seen at 50 QL [C-003], and for Bi2Se3 films [C-004].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1, p. 2; C-003; C-004
- **Would settle it:** A source showing that thickness QWS in TI films are rare for this reason.
- **Summary:** Klein tunnelling concerns electrostatic barriers for Dirac carriers, not thickness quantization of bulk bands, which is routinely observed.

### C-04: Peak number and spacing follow thickness

**Claim (verbatim).** "With increasing flake thickness, the number of observed peaks grows correspondingly, while the energy spacing between successive peaks decreases." (Sec. 4, p. 8; Fig. 5a,d)

**Check.** Peak positions marked in Fig. 5a go from two (3 QL) to ten (10 QL), and the spacings in Fig. 5d fall from 0.35 to about 0.10 eV. The statement is about the plotted spectra; C-01 covers what produces them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a,d
- **Summary:** The trend is visible in the plotted spectra.

### C-05: QWS vanish at 11 QL

**Claim (verbatim).** "By 11 QL, the QWS are no longer observed (Supplemental Material [66], Fig. 3). This may be attributed to the flake becoming sufficiently thick such that quantum confinement is strongly weakened" (Sec. 4, p. 8)

**Check.** The 11 QL spectrum is not available. At 10 QL the measured spacing is about 0.10 eV with ten clear peaks; one more layer would reduce it by about a tenth (to about 0.09 eV), so resolution cannot by itself remove the structure. At 4.8 K, valence-band QWS oscillations persist in 13 and 50 QL Sb2Te3 films [C-003]; at room temperature they would be much weaker. The conclusion also says "In flakes thinner than 10 QLs", while 10 QL data are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, p. 8; C-003
- **Would settle it:** The 11 QL spectrum plotted beside the 10 QL spectrum at identical settings.
- **Summary:** The data are in a supplement that is not available, and the offered explanation predicts no abrupt loss.

### C-06: Resolution limits the number of peaks

**Check.** Where the theory has more states than marked peaks (3 QL: three calculated in the window, two marked), the spacing is about 0.3 eV, well above the 0.09 eV thermal width [C-002]. At 10 QL, where spacing is about 0.1 eV, ten peaks are marked for ten calculated. Resolution does not explain this pattern.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; C-002
- **Would settle it:** Overlay calculated and measured energies on each spectrum.
- **Summary:** The missing peaks are in the thinnest flakes, where the states are most widely spaced.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
