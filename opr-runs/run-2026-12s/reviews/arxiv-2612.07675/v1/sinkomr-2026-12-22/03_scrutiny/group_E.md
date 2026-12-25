# Group E: Optical response

### E-01: Screened plasma frequency rises on cooling

**Claim (verbatim).** "The value of ωpscr changes from approximately 230 cm−1 at 295 K to around 278 cm−1 at 5 K." (Sec. III D; Figs. 4(a), 5(b))

**Internal evidence.** 28.8 meV = 232 cm^-1 and 34.4 meV = 277 cm^-1 in Fig. 5b, matching the text and the loss-function peaks. The reflectivity edge shifts in the same sense. The increase on cooling is opposite to GdPtBi [C-001], as the paper says.

**Literature.** Hutt et al. report the GdPtBi screened plasma frequency decreasing toward low T [C-001].

**Alternatives.** Kramers-Kronig extrapolation choices can move the value slightly; they are not described.

**Standard practice.** Extrapolations stated and an uncertainty (P-13).

**Strongest reading.** The statement as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); paper: Fig. 5(b)
- **Summary:** Values agree across text, loss function and Fig. 5b.

### E-02: Drude response consistent with transport

**Claim (verbatim).** "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." (Abstract; Fig. 5(a))

**Internal evidence.** Both curves have a minimum near 35 K and similar size. I recomputed Eq. 3 at 5 K: omega_p = 180 meV and gamma = 265 cm^-1 give 133 S/cm, matching Fig. 5a. The agreement is semi-quantitative: optical values run 0.129-0.162 against 0.119-0.220 (10^3 S/cm), up to about 30 % apart at room temperature. The paper states that transport shows stronger variation.

**Literature.** None needed.

**Alternatives.** A Drude term fitted with L1 overlapping it at low frequency is partly degenerate; no fit uncertainties are given.

**Standard practice.** Fit uncertainties and Lorentzian parameters (P-13).

**Strongest reading.** Order of magnitude and the position of the minimum agree; the temperature variation is weaker in optics.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Summary:** Agreement in size and minimum position, with a stated difference in amplitude.

### E-03: No clear linear-in-frequency conductivity

**Claim (verbatim).** "the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (Abstract; Fig. 4(b))

**Internal evidence.** In the 5 K inset sigma1 falls from about 0.12 to 0.05 x 10^3 S/cm between 100 and 500 cm^-1 (Drude tail), stays flat and then curves upward above about 1500 cm^-1. No extended linear range is present.

**Literature.** GdPtBi shows linear sigma1 over 50-800 cm^-1 [C-001], a contrast visible with the same method.

**Alternatives.** A Drude tail could mask a weak linear interband term; the claim says only that none is clear.

**Standard practice.** Spectra and a fit are shown.

**Strongest reading.** The statement as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** No linear range is visible in the measured spectra.

### E-04: Absence of triple-point crossings

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III D)

**Internal evidence.** The inference is from a non-observation. A free-carrier density near 10^18 cm^-3 with a large Drude width places the Fermi level and scattering scale such that low-energy interband terms can be hidden or Pauli-blocked.

**Literature.** Hutt et al. stress that linearity depends on where the chemical potential sits relative to the node [C-001].

**Alternatives.** Crossings present but away from the chemical potential, or masked by the Drude term. Not excluded.

**Standard practice.** A calculated sigma1(omega) from the paper's own bands (P-13).

**Strongest reading.** There is no optical signature of low-energy linear bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-001
- **Would settle it:** sigma1 computed from the MBJGGA and GGA bands, compared with data.
- **Summary:** A missing linear term does not show the crossings are absent.

### E-05: Plasma frequencies against GdPtBi

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46]" (Sec. III D)

**Internal evidence.** DyPtSb: unscreened 180 meV (1450 cm^-1) and screened 278 cm^-1 at 5 K; about 1210 and 232 cm^-1 at 295 K. The sentence names no temperature.

**Literature.** Hutt et al. give an unscreened plasma frequency of about 300 cm^-1 at 10 K for GdPtBi, and a screened value that falls toward zero temperature [C-001]. At low temperature DyPtSb's unscreened value is therefore about 5 times larger, not 'slightly'. At 300 K the GdPtBi screened value, read from the eps1 zero crossing in their Fig. 2(b), is about 200 cm^-1, so the screened values are then comparable, DyPtSb slightly larger, as the sentence says.

**Alternatives.** The authors may have compared room-temperature values; the sentence does not say so.

**Standard practice.** Numbers for both materials at one temperature.

**Strongest reading.** The screened plasma frequencies of the two compounds are comparable, DyPtSb's slightly larger, near room temperature; not at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 5(b)
- **Would settle it:** Quote both values at 10 K and 295 K.
- **Summary:** Holds for screened values near 300 K; at 10 K ref. [46] gives about 300 cm^-1 unscreened against 1450 here.

### E-06: No dominant massless-Dirac response

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp , and the multiband Hall response argue against a dominant massless-Dirac contribution." (Sec. III D)

**Internal evidence.** omega_p falls on warming, unlike omega_p^2 proportional to T^2 for a neutral Dirac system. The paper states that doping, chemical-potential shifts and mass changes could mask a Dirac term, and words the conclusion as 'argue against a dominant' one.

**Literature.** Not checked against the Dirac-semimetal sources.

**Alternatives.** A doped Dirac system need not follow the neutral-point scaling; the paper's caveat covers this.

**Standard practice.** Adequate for a hedged statement.

**Strongest reading.** The statement as worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b), 5(b)
- **Summary:** A suitably hedged reading of the optical trends.

### E-07: Energy gap of 2.5 eV

**Claim (verbatim).** "a broad absorption band centered at around 2.4 eV, which serves as an estimate for the energy gap Egap" (Fig. S6)

**Internal evidence.** Reflectivity was measured to 18000 cm^-1 (2.23 eV), so a band centred at 2.4 eV is beyond the data and rests on extrapolation or model. A band centre is also not a gap: sigma1 is already about 10^3 S/cm at 1 eV, and the paper's own calculations give 27 meV.

**Literature.** None.

**Alternatives.** The 2.4 eV feature is a strong interband transition between high-DOS regions.

**Standard practice.** Onset analysis within the measured range (P-13).

**Strongest reading.** Strong interband absorption rises through the near-infrared and visible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6; paper: Sec. II A; paper: Sec. IV
- **Would settle it:** Ellipsometry to above 3 eV; an onset analysis.
- **Summary:** The band centre lies outside the measured range and is not a gap.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
