# Group C: Magnetisation, transport, photoconductivity and XAS

### C-01: Deviation from Curie-Weiss at T* marks short-range order

**Claim (verbatim).** "The fit deviates from experimentally observed 1/χ around T*~120 K indicating setting in of short-range spin order." (Sec. 3A, p. 5)

**Internal evidence.** The inset of Fig. 1f shows 1/χ against T with a red line labelled "Linear fit"; the data leave the line below about 120-140 K and lie above it. Fig. S3 shows the same at 2 T. So a departure from a straight line in that range is shown. The fit range, Curie constant, Weiss temperature and effective moment are not reported (P-25). Read from the inset, the line reaches zero at about 65 ± 10 K and 4.5 × 10⁵ g Oe/emu at 300 K, so C = (300 − 65) K / 4.5 × 10⁵ g Oe/emu = 5.2 × 10⁻⁴ emu K/(g Oe); with a molar mass of 211.2 g/mol this is 0.11 emu K/mol, and μeff = √(8C) ≈ 0.94 μB per Cr. The spin-only value for S = 3/2, which the paper uses in Eq. 3, is 3.87 μB (C = 1.875 emu K/mol). The plotted susceptibility is therefore about 17 times smaller than a Cr³⁺ paramagnet gives (P-14). This affects the scale, possibly through the mass normalisation, and not the shape; the paper does not comment on it.

**Literature.** S = 3/2 for Cr³⁺ in CrPS4 is confirmed by the entropy analysis reported in [C-002].

**Alternatives.** The Curie-Weiss law is the leading term of a high-temperature expansion and fails progressively as T approaches the Weiss temperature; with θ ≈ 65 K a visible departure below roughly 2θ is expected for any magnet and does not mark a characteristic temperature. Where the departure appears also depends on the fit range and on any temperature-independent background, neither of which is given.

**Standard practice.** P-25, P-3.

**Strongest reading.** 1/χ departs from the fitted straight line below roughly 120-140 K, as expected on approaching θ and TN and as correlated moments would give; the data do not single out 120 K as an onset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f inset; Fig. S3; Eq. 3 (S = 3/2); C-002
- **Would settle it:** The Curie-Weiss parameters with the fit range varied, the mass normalisation checked against 3.87 μB, and a plot of χT or of d(1/χ)/dT.
- **Summary:** A departure from the straight line below 120-140 K is shown, but no fit parameters are given, the slope implies about 0.94 μB per Cr, and such a departure is generic near θ.

### C-02: TN of about 38 K

**Check.** The value is imported from [24], not opened. An independent source gives "about TN = 36 K" [C-002], and the paper's own Fig. 1f shows the cusp at 37-40 K. The paper writes "~38K" (abstract, p. 2), "around 40 K" (p. 5), "TN ~ 40 K" (Fig. 1 caption) and "TN (40 K)" (p. 5); the difference is cosmetic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The paper's own susceptibility and an independent report agree on a Néel temperature of 36-40 K.

### C-03: Two anomalies in the resistance

**Check.** Fig. 4a (cooling, 0.1 μA) shows the resistance rising from about 2.5 MΩ at 270 K to a plateau of about 8.6 MΩ between about 110 and 150 K, rising again below about 110 K to 13.5 MΩ, and flat below about 40 K. Both features are plain in the curve. This is one sample and one cooling run; no warming curve, second sample, dimensions or contact description is given (P-19, P-27), and the T* marker in this panel is at about 133 K. The description as an observation stands; what it means is C-04 and C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The single cooling curve shows a plateau near 110-150 K followed by a rise, and saturation below about 40 K.

### C-04: Flat resistance below TN from reduced spin scattering

**Claim (verbatim).** "It is to be noted that the long-range spin ordering reduces spin dependent scattering, which is reflected in a decrease in the slope of resistance as a function of temperature below TN, making it almost T-independent." (Sec. 5, p. 15)

**Internal evidence.** The curve is flat at 13.5 MΩ from about 40 K to 4 K (Fig. 4a). The paper describes the material as a semiconductor (band gap 1.30-1.48 eV, p. 2) and cites [52] for semiconducting resistance. From Fig. 4a, R(150 K)/R(270 K) = 8.6/2.5 = 3.4, which for an activated law gives Ea = k ln(3.4)/(1/150 K − 1/270 K) = 0.036 eV. The dark current at −10 V in Fig. S7c changes by a factor of about 4 between 300 and 5 K.

**Literature.** [52] reports that "The electrical resistivity ρ(T) shows a semiconducting behavior with an energy gap Ea = 0.166 eV" [C-002], fitted there between 175 and 300 K (full text). With that activation energy the resistance would rise by exp[(0.166 eV/k)(1/150 − 1/270) K⁻¹] ≈ 300 between 270 and 150 K, and, if extrapolated, by about 10¹⁷ between 270 and 40 K; the paper's curve rises by 3.4 and 5.4.

**Alternatives.** In a semiconductor the resistance on cooling is governed by the carrier density, not by a scattering rate, so a reduction of spin scattering cannot make it temperature-independent. A resistance that saturates at a fixed value at low temperature is the ordinary signature of a parallel conduction path (surface, impurity band or substrate), of contact-limited transport, or of an instrument limit. None is examined; sample dimensions, contact geometry and the voltage reached (1.35 V at 0.1 μA) are not discussed (P-27). The coincidence of the saturation with TN is shown once.

**Standard practice.** Resistivity with geometry, I-V linearity at low temperature, a second sample, and warming and cooling curves.

**Strongest reading.** The measured resistance stops rising near 40 K in this run.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. S7c; Sec. 2 (resistance); C-002
- **Would settle it:** Four-probe resistivity on a second crystal with stated geometry, I-V curves below 40 K and a measurement in a magnetic field across TN.
- **Summary:** The weak, saturating temperature dependence is not that of bulk activated transport in a gapped semiconductor, and the spin-scattering explanation is not tested against leakage or contact limits.

### C-05: Transport and optoelectronic response change at T*

**Claim (verbatim).** "Furthermore, both the electrical transport and optoelectronic response also change significantly at T*." (Abstract, p. 1)

**Internal evidence.** Transport: the plateau and upturn of Fig. 4a (C-03), with the T* line drawn at about 133 K. Photoconductivity: Fig. 4b shows the light-induced current at −10 V at 12 temperatures; it is about 4.6 × 10⁻⁵ A at 150 and 200 K, 3.1 × 10⁻⁵ A at 100 K and 1.2-1.9 × 10⁻⁵ A below 70 K. There is no point between 100 and 150 K, and the T* line is drawn at 150 K. The values agree with Fig. S7c, d (dark current of order 10⁻⁶ A, current under light of order 10⁻⁵ A), so Fig. 4b is in effect the current under illumination. T* is given as about 120 K in the abstract and Fig. 2, about 133 K in Fig. 4a, 150 K in Fig. 4b, 140 K in Fig. 5f and 110 K in Fig. 8 (P-15). Each measurement is on one sample, in one run, and the transport is not that of bulk CrPS4 in any simple sense (C-04).

**Literature.** None opened for this claim.

**Alternatives.** The photocurrent of a semiconductor commonly peaks at an intermediate temperature through the competition of carrier lifetime, trapping and mobility, without any phase change. A plateau in a two-channel (bulk plus leakage) resistance appears where the channels cross over. Neither is examined (P-7).

**Standard practice.** Denser temperature sampling across the feature, repetition on a second sample, and thermometry common to the probes (P-19, P-3).

**Strongest reading.** In single runs, the resistance shows a plateau and upturn between 110 and 150 K, and the photocurrent falls on cooling somewhere between 150 and 100 K. Both changes fall in the broad range 100-150 K in which the Raman anomalies set in; neither is located at 120 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b; Fig. S7; T* markers in Figs. 2, 4, 5f, 8
- **Would settle it:** Resistance and photocurrent on a second crystal with points every 5-10 K between 80 and 180 K, on warming and cooling, with the same thermometer as the Raman run.
- **Summary:** Changes are seen between 100 and 150 K in single runs, but the photocurrent has no data between 100 and 150 K and T* is drawn at 110 to 150 K in different figures.

### C-06: Photoconductivity drop from octahedral distortion

**Claim (verbatim).** "The photoconductivity with temperature also shows a sudden drop around T*, indicating a modification of the electronic structural environment due to octahedral distortion." (Sec. 5, p. 15)

**Internal evidence.** The drop is from 4.6 × 10⁻⁵ A at 150 K to 3.1 × 10⁻⁵ A at 100 K with no point between (Fig. 4b), so "sudden" is not resolved; a further, larger drop occurs between 100 and 70 K. The attribution to octahedral distortion rests on B-09, which is not established, and no measurement links the photocurrent to the structure.

**Literature.** None opened.

**Alternatives.** Trapping and recombination kinetics, mobility, the temperature dependence of the absorption edge at 632.8 nm (1.96 eV, against a gap the paper says moves from 1.30 to 1.48 eV), and contact barriers, which the non-linear I-V curves of Fig. S7a, b show are present. None is excluded.

**Standard practice.** Spectral and power dependence of the photocurrent, and a four-probe or transient measurement to separate contacts (P-7).

**Strongest reading.** The photocurrent decreases on cooling below 150 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 4b; Fig. S7
- **Would settle it:** Photocurrent against temperature in 5-10 K steps with its excitation-energy dependence, beside structural data on the same crystal.
- **Summary:** With no data between 100 and 150 K the drop is not shown to be sudden, and nothing connects it to an octahedral distortion.

### C-07: XAS reveals a change of the local ligand field

**Claim (verbatim).** "Subtle but observable modification in the spectral line shape and broadening at low temperature (~T*) further reveals the modification in the local ligand field environment of the Cr atom." (Sec. 5, p. 15)

**Internal evidence.** Fig. S8 overlays two Cr L-edge spectra, "RT" and "LT", in arbitrary units. They differ slightly on the high-energy side of the L3 peak (587-590 eV) and in the L2 height. The baseline before the edge and above 598 eV oscillates with an amplitude comparable to those differences, and no normalisation procedure, repeat scan or difference spectrum is given (P-21). The low temperature was not measured: "it was expected that the temperature reached at the sample would be ~ 100 K" (p. 22). Two temperatures, one above and one below T*, cannot show that a change occurs at T*.

**Literature.** The paper itself lists other origins of such changes ("core hole potential, core hole induced charge transfer effect, crystal field, core hole–valence hole exchange and multipole interaction", p. 15, citing [60], [61]); [60] was read in abstract only [C-014] and is not about temperature dependence.

**Alternatives.** Thermal narrowing of multiplet features between 300 and 100 K; differences of normalisation and background in total-electron-yield data; surface condensation on a cold sample in total electron yield. None is addressed.

**Standard practice.** Repeated scans with error bands, a temperature series through T*, and a multiplet simulation (the paper cites the CTM4XAS program but shows no calculation).

**Strongest reading.** Two spectra taken at room temperature and at a lower, unmeasured temperature differ slightly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; SI Sec. 8 (p. 22); Sec. 5 (p. 15)
- **Would settle it:** A temperature series of normalised Cr L-edge spectra with repeat scans, from 60 to 200 K with measured sample temperature.
- **Summary:** Two spectra with an unmeasured low temperature and differences comparable to the baseline ripple cannot show a ligand-field change at T*.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 and C-05 (F-01), C-07 (F-02)
- Registry changes made in this phase: none
