# Phase 3: Group E, Normal-state relaxation, DOS and Tc

### E-01: Fermi contact dominance

**Claim (verbatim).** "our experimental observations provide clear evidence that the former mechanism dominates the relaxation process" (Sec. 4.4.1, p.13)

**Check.** The "clear evidence" is not named. Temperature-independent 1/T1T at low T is expected for either coupling to itinerant electrons. The later use of Eq. (3) needs a pressure-independent average coupling, not contact dominance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.4.1, p.13
- **Would settle it:** A K-chi analysis giving the hyperfine coupling.
- **Summary:** No observation separating contact from transferred coupling is presented.

### E-02: Korringa behaviour

**Claim (verbatim).** "the nuclear spin-lattice relaxation rate divided by temperature, 1/T1T, follows the Korringa relation at ambient pressure" (Abstract; Fig. 10)

**Check.** Supported in the sense used: constant 1/T1T at low T (about 0.58 (s K)^-1). The Korringa ratio K^2 T1T against the shift is not evaluated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Summary:** 1/T1T is constant within scatter from 1.7 to about 30 K.

### E-03: Agreement with DFT

**Claim (verbatim).** "The temperature and pressure dependence of 1/T1T is consistent with the prediction from the DFT calculations." (Sec. 5, p.18)

**Internal evidence.** Only ambient and 0.24 GPa were calculated; nothing covers the saturation above 0.4 GPa, which is the part the later argument rests on. The curves are "normalized to the experimental value obtained at low temperature"; if each was normalised separately, the step from 0.58 to 0.98 is not a prediction. At 100-200 K the ambient curve lies visibly below the data (about 0.65 against 0.75-0.8 at 100 K). N(E_F) read from Fig. 2 rises by about 1.3, whose square (1.7) matches the measured ratio: a real point of agreement.

**Strongest reading.** A DFT DOS reproduces qualitatively the warming rise at ambient and 0.24 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 10
- **Would settle it:** DFT at all pressures, including 1T′, with one common scale factor.
- **Summary:** DFT was computed at two of nine pressures, after scaling, and under-predicts the ambient rise.

### E-04: Rise of 1/T1T with pressure

**Claim (verbatim).** "the temperature independent 1/T1T increases (from 0.6) to 1.5(sec · K)^−1 with increasing the pressure to approximately 0.7 GPa" (Sec. 4.4.1, p.14)

**Check.** Matches Fig. 10. Fig. 11(a) gives 1.73 at 0.68 GPa instead (see E-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Summary:** Fig. 10 shows about 0.58 rising to about 1.56.

### E-05: DOS increase from relaxation

**Claim (verbatim).** "the increase in 1/T1T with pressure up to approximately 0.7 GPa indicates an increase in the density of states (DOS), N(EF)" (Abstract)

**Check.** Fig. 10 supports sqrt(1.56/0.58) = 1.6; DFT gives about 1.3 at 0.24 GPa, close to the measured ratio there. This assumes a pressure-independent hyperfine coupling and Stoner factor, which is not tested; the probe weights states coupled to Te.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 10
- **Summary:** A threefold rise of a Korringa rate, with a DFT rise of the same sense, indicates a larger DOS.

### E-06: Tc against N(EF) at low pressure

**Claim (verbatim).** "This trend mirrors the pressure dependence of Tc in the low-pressure region, consistent with the BCS mechanism." (Abstract; Sec. 4.4.1, Fig. 12)

**Internal evidence.** Fig. 12 uses Tc(P) = Tc(0) exp[-a(N0/N - 1)] with a not given. Fitting the plotted squares gives a = 11 and Tc(0) = 0.02 K; with those two free numbers, agreement below 0.7 GPa is a fit. The exponent is very sensitive: at N/N0 = 1.5 an error bar of +-0.2 changes Tc by a factor of about 2.7 either way (a dN/N^2 = 11 x 0.2/2.25 = 0.98 in ln Tc). No value of Theta_D or coupling is checked against a.

**Alternatives.** Any mechanism in which Tc rises with pressure would correlate with N(E_F) here.

**Standard practice.** State a and Tc(0), and propagate the error bars (P-3).

**Strongest reading.** Both N(E_F) inferred from 1/T1T and Tc increase from ambient to about 0.7 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 12; Eq. (4)
- **Would settle it:** Independent estimate of V0 and Theta_D, giving a predicted curve without fitted constants.
- **Summary:** N(EF) and Tc both rise, but the BCS curve uses an unstated free constant.

### E-07: Decrease of N(EF)

**Claim (verbatim).** "Above 0.7 GPa, however, N(EF) slightly decreases" (Abstract; Sec. 4.4.1; Fig. 11(b))

**Internal evidence.** Fig. 11(b) goes from 1.73 to 1.65 with error bars of about +-0.22. Fig. 11(a) also disagrees with Fig. 10: its 1.73 at 0.68 GPa lies above every 0.68 GPa point there (mean 1.56, highest about 1.67), and its 0.40 and 2.17 GPa values (1.32, 1.58) differ from the Fig. 10 means (1.39, 1.50). The Fig. 10 means at 0.68, 1.35, 2.03, 2.17 GPa are 1.56, 1.64, 1.61, 1.50: no monotonic decrease and no maximum at 0.68 GPa.

**Alternatives.** Scatter, or an analysis behind Fig. 11(a) that differs from the plotted points and is not described.

**Standard practice.** State how Fig. 11(a) values and errors are obtained.

**Strongest reading.** 1/T1T, hence N(E_F) at fixed coupling, is roughly constant (within about 10%) from 0.4-0.7 to 2.17 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 10, 11
- **Would settle it:** Tabulated 1/T1T values with uncertainties and the averaging range.
- **Summary:** No decrease is resolved; what holds is that N(EF) stops rising.

### E-08: Tc above 0.7 GPa

**Claim (verbatim).** "Tc continues to rise" (Abstract; Fig. 12)

**Internal evidence.** Stars: about 1.9, 2.85, 3.86 K at 0.68, 1.35, 2.17 GPa.

**Literature.** Piva et al. report a monotonic rise of Tc with pressure [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12; C-001
- **Summary:** This work and published transport data show Tc rising to above 2 GPa.

### E-09: Pairing beyond BCS

**Claim (verbatim).** "suggesting an additional pairing contribution beyond the conventional BCS picture" (Abstract; Sec. 4.4.1)

**Internal evidence.** The inference holds Theta_D and V0 fixed across a change of crystal structure. Eq. (4) with a pressure- or phase-dependent V0 is still BCS. The conclusion does not need the slight decrease: a flat N(E_F) with rising Tc is enough. With a = 11, matching 3.86 K needs N/N0 = 1.96, at the upper edge of the 1.65 +- 0.22 error bar; a smaller a widens the gap needed.

**Literature.** A mixed Td/1T′ region with enhanced disorder lies at about 0.75-1.4 GPa [C-001]. DFT finds similar electron-phonon coupling in both phases, which favours the assumption of a fixed V0, although it also does not account for the Tc rise [C-006].

**Alternatives.** Changes of phonon frequencies or coupling with pressure and structure; changes of DOS on states weakly coupled to Te; interband effects.

**Standard practice.** Vary Theta_D and V0 within known ranges before invoking a new channel.

**Strongest reading.** The rise of Tc above about 0.7 GPa is not accounted for by the Te-probed N(E_F).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 12; Eq. (4); C-001; C-006
- **Would settle it:** Pressure-dependent phonon and electron-phonon calculations, or specific heat under pressure.
- **Summary:** The data show N(EF) alone does not explain Tc, not that pairing lies outside BCS.

### E-10: Magnetic origin

**Claim (verbatim).** "This discrepancy suggests that additional contributions – likely of magnetic origin – play a significant role" (Sec. 5, p.18)

**Internal evidence.** Headline set to no: the abstract claims only an additional contribution (E-09), and the magnetic origin is a hedged rider in the conclusions. Spin fluctuations that enhance pairing would ordinarily show as a 1/T1T rising on cooling or a Korringa ratio far from 1. Fig. 10 shows neither for 1/T1T at 0.40-2.17 GPa, and the ratio is not evaluated.

**Alternatives.** Phononic changes (E-09). Fluctuations invisible at Te because of form factors cannot be excluded.

**Strongest reading.** No NMR evidence for magnetic fluctuations is presented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Would settle it:** Korringa ratio under pressure, or a probe of Mo moments.
- **Summary:** Nothing shows magnetic fluctuations: 1/T1T above 0.4 GPa is flat from 1.4 to about 200 K.

### E-11: Phase named in Fig. 10

**Claim (verbatim).** "Temperature dependence of 1/TT measured at the Te site in the Td phase up to 2.17 GPa." (Fig. 10 caption)

**Check.** Above about 1 GPa the paper itself places the sample in the 1T′ phase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 4.3, p.12; Fig. 12
- **Would settle it:** Correct the caption.
- **Summary:** Above about 1 GPa the paper itself places the sample in the 1T′ phase.

### E-12: Normalisation of the BCS curve

**Claim (verbatim).** "The latter is normalized to match the measured Tc at ambient pressure." (Fig. 12 caption)

**Internal evidence.** ln Tc of the eight squares from 0.24 to 2.17 GPa against 1 - N0/N (N ratios from Fig. 11(b)) is fitted by a = 11.0, Tc(0) = 0.017 K; the four high-pressure points are reproduced to 2%. The introduction gives about 0.1 K. Forcing Tc(0) = 0.1 K gives a = 6.3 and a curve of 0.40 K at 0.24 GPa (plotted 0.15) and 1.4 K at 0.68 GPa (plotted 1.86). The ambient squares sit near zero on this axis, so the figure does not show the mismatch directly.

**Strongest reading.** The curve is a fit of two constants to the low-pressure points.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 12; Sec. 1
- **Would settle it:** State a and Tc(0) and how they were chosen.
- **Summary:** The plotted curve implies Tc(0) of about 0.02 K, not the 0.1 K quoted for ambient pressure.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-12
- Registry changes made in this phase: none
