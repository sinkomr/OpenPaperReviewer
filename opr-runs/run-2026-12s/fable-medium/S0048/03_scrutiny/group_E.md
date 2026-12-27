# Group E: CrPS4/In2Se3 heterostructure

Values are read from Figs. 7 and 8 cropped at 300 dpi and calibrated on the axis ticks; reading uncertainty is about 0.02 cm⁻¹ for the frequencies and 0.03-0.05 cm⁻¹ for the widths, smaller than the plotted error bars. The full lists are in `00_extraction.md`.

### E-01: Peak positions differ between isolated In2Se3 and the heterostructure

**Check.** The text gives 26.7 against 26.4 cm⁻¹ and 103.9 against 103.6 cm⁻¹ at room temperature (p. 12). The 290 K points of Fig. 7 agree: 26.71 against 26.43 and 103.90 against 103.63 cm⁻¹. The observation is one spectrum at each of two spots of one flake (Fig. 6a), without uncertainties or a statement of the spectrometer's reproducibility (P-3, P-19); the same figure shows that the difference is not constant with temperature (27.71-27.79 against 27.72-27.77 cm⁻¹ below 40 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The quoted room-temperature positions agree with the 290 K points of Fig. 7; they come from one spot of each kind.

### E-02: The shift establishes interlayer coupling

**Claim (verbatim).** "This establishes the coupling between the two layers in the heterostructure." (Sec. 4A, p. 12)

**Internal evidence.** The evidence is the 0.3 cm⁻¹ difference of E-01. The two spots differ in more than the presence of CrPS4: the isolated In2Se3 lies on SiO2 and the other on a 42 nm CrPS4 flake (Fig. 6), so strain from the transfer, thermal contact, optical interference and laser heating all differ, and the In2Se3 thickness at the two spots is not shown to be the same. At 10-40 K the difference in the 27 and 104 cm⁻¹ modes is between −0.07 and +0.09 cm⁻¹, with both signs (Fig. 7a, d, c, f).

**Literature.** None opened.

**Alternatives.** Substrate-dependent strain; different local heating at 532 nm, which CrPS4 absorbs; spot-to-spot variation of a 96 nm flake. A difference that disappears on cooling is what differential heating or thermal-expansion mismatch would give. None is tested (P-6, P-28).

**Standard practice.** Several spots of each kind, a map of the peak position, and a control underlayer.

**Strongest reading.** At room temperature two In2Se3 modes are 0.3 cm⁻¹ higher on CrPS4 than on SiO2 at the spots measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Fig. 7a, c, d, f; p. 12
- **Would settle it:** Peak-position maps over the whole flake with their spread, and the same In2Se3 flake on a non-magnetic layered underlayer.
- **Summary:** A 0.3 cm⁻¹ difference between two spots on different substrates, which vanishes at low temperature, does not establish interlayer coupling.

### E-03: Isolated In2Se3 follows the anharmonic model

**Claim (verbatim).** "In Figures (a)-(c), no phonon anomaly was observed in the peak position of the isolated In2Se3, and the behaviour is well represented by the anharmonic model." (Sec. 4B, p. 12)

**Internal evidence.** In Fig. 7a-c the lines pass through the points from 10 to 250 K; the 290 K points lie below them (89.55 against about 89.9 cm⁻¹; 103.63 against about 103.71 cm⁻¹). The lines are straight down to 10 K. For the 104 cm⁻¹ mode Eq. 1 with ω = 104 cm⁻¹ has a thermal factor of 0.36 at 40 K and 6.8 at 290 K, so only about 5% of the total shift, about 0.09 cm⁻¹, should occur below 40 K; the drawn line falls by about 0.17 cm⁻¹ between 10 and 40 K. The isolated-flake baseline is therefore, like those of group B, not Eq. 1 with the mode frequency. The points themselves flatten at the lowest temperatures (27.75, 27.77, 27.72 cm⁻¹ at 10, 20, 30 K; 93.43, 93.46 cm⁻¹ at 10, 20 K).

**Literature.** None opened.

**Alternatives.** Not applicable to a control.

**Standard practice.** The control and the test sample should be fitted with the same function and window (P-22, P-28).

**Strongest reading.** The isolated-flake frequencies fall smoothly and almost linearly with temperature, with no feature at 40 or 120 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a-c; Eq. 1
- **Would settle it:** The fit parameters for Fig. 7a-c and d-f, with the same model and range applied to both.
- **Summary:** No feature is seen in the isolated flake, but its baseline is a straight line to 10 K, not Eq. 1 with the mode frequency.

### E-04: Heterostructure frequencies deviate at TN

**Claim (verbatim).** "However, in the heterostructure, the T-dependence of Raman mode frequencies of In2Se3 deviates from the anharmonic fit at TN ~ 40 K of CrPS4." (Sec. 4B, p. 12)

**Internal evidence.** In Fig. 7d-f the points below about 30-40 K lie below the drawn curves: by up to 0.15 cm⁻¹ for the 27 cm⁻¹ mode (27.71 at 10 K against a curve at 27.86), 0.2 cm⁻¹ for the 90 cm⁻¹ mode (93.78 against 94.0) and 0.13 cm⁻¹ for the 104 cm⁻¹ mode (105.21 against 105.34). Error bars are 0.03-0.08 cm⁻¹. So relative to the curves a deviation exists. Compared with the control it mostly does not: at 10-40 K the 27 cm⁻¹ mode is at 27.71-27.79 in the heterostructure and 27.68-27.77 in the isolated flake, and the 104 cm⁻¹ mode at 105.21-105.32 and 105.14-105.28. For the 27 and 90 cm⁻¹ modes both data sets flatten below about 30 K in the same way. For the 104 cm⁻¹ mode they do not quite: the isolated flake keeps hardening from 40 to 10 K (105.14 to 105.28) while the heterostructure is flat with a maximum at 25 K (105.23, 105.32 and 105.21 at 40, 25 and 10 K), so the difference between the two goes from +0.09 to −0.07 cm⁻¹, against error bars of about 0.03 cm⁻¹. That is one mode in one run, and of the size of the scatter between neighbouring points. The main difference is the baseline: the heterostructure curves are saturating curves that follow the points above about 40 K and are extrapolated below it, while the isolated-flake lines are drawn through all the points down to 10 K. The heterostructure modes in fact shift less between 290 and 10 K (1.00 against 1.32 cm⁻¹ for the 27 cm⁻¹ mode). For the 90 cm⁻¹ mode the heterostructure sits 0.3-0.6 cm⁻¹ above the isolated flake at all temperatures, and its points lie below the curve over the whole range 40-110 K, not only below TN.

**Literature.** None opened.

**Alternatives.** The low-temperature flattening of the 27 and 90 cm⁻¹ modes is common to both samples, so it does not come from CrPS4; the apparent deviation is produced mainly by the baseline. Different strain relaxation of In2Se3 on CrPS4 and on SiO2 on cooling changes the slope without any magnetic effect (P-28).

**Standard practice.** Identical baseline treatment for control and test (P-10, P-22); the difference of the two data sets plotted directly.

**Strongest reading.** Below about 30 K the heterostructure points lie 0.1-0.2 cm⁻¹ below curves fitted at higher temperature. The isolated flake shows the same flattening in two of the three modes; in the third (104 cm⁻¹) the two samples differ in trend by about 0.15 cm⁻¹ below 30 K, in a single run. A change specific to the heterostructure at TN is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a-f
- **Would settle it:** The difference ω(heterostructure) − ω(isolated) against temperature for each mode, with error bars, from several spots.
- **Summary:** Points fall 0.1-0.2 cm⁻¹ below the drawn curves under 30 K, but the isolated flake has the same low-temperature frequencies within about 0.1 cm⁻¹; the deviation comes mainly from the baselines, with a marginal residual in one mode.

### E-05: Linewidths deviate from T* only in the heterostructure

**Claim (verbatim).** "As expected, no Anomaly in the phonon linewidth is observed in isolated In2Se3, whereas in the heterostructure, deviations from anharmonicity were observed from T*." (Sec. 4B, p. 12)

**Internal evidence.** In Fig. 8c, d the heterostructure points lie above the green curves below about 110 K, and in Fig. 8a, b the isolated-flake points lie on the pink curves. The measured widths, however, are the same in the two samples at low temperature:

| T (K) | 104 cm⁻¹ isolated | 104 cm⁻¹ heterostructure | 90 cm⁻¹ isolated | 90 cm⁻¹ heterostructure |
|---|---|---|---|---|
| 10 | 1.12 | 1.18 | 2.07 | 1.92 |
| 20 | 1.18 | 1.17 | 1.98 | 2.07 |
| 30 | 1.17 | 1.10 | 1.94 | 1.80 |
| 40 | 1.20 | 1.23 | 2.05 | 2.46 |
| 50 | 1.08 | 1.27 | 2.17 | 2.19 |
| 70 | 1.31 | 1.35 | 2.33 | 2.21 |
| 90 | 1.33 | 1.36 | 2.42 | 2.74 |
| 110 | 1.41 | 1.48 | 2.71 | 2.69 |

The mean difference (heterostructure minus isolated) over these eight temperatures is +0.04 cm⁻¹ for the 104 cm⁻¹ mode and +0.05 cm⁻¹ for the 90 cm⁻¹ mode, against error bars of 0.05-0.1 and 0.1-0.3 cm⁻¹. The contrast comes from the curves: at 5 K they are at 1.13 and 1.99 cm⁻¹ for the isolated flake and at 0.87 and 1.22 cm⁻¹ for the heterostructure. The isolated-flake curves pass through the low-temperature points; the heterostructure curves do not, because they follow the heterostructure's larger widths at high temperature (90 cm⁻¹ mode: 4.3-6.0 cm⁻¹ at 200-290 K against 3.3-4.3 cm⁻¹). For the 90 cm⁻¹ mode the two samples therefore differ above about 150 K, and the low-temperature "deviation" is the consequence; for the 104 cm⁻¹ mode the widths agree within 0.15 cm⁻¹ at all temperatures (2.50 against 2.59 cm⁻¹ at 290 K) and only the drawn curves differ. None of the four curves is Eq. 2 as printed: Eq. 2 fixes Γ(290 K)/Γ(5 K) at 7.8 for a 104 cm⁻¹ mode, and the drawn curves give 2.3 and 3.1. The T* line in Fig. 8 is at 110 K.

**Literature.** None opened.

**Alternatives.** Stronger heating or a temperature gradient at 532 nm on the absorbing CrPS4 at high temperature, or strain inhomogeneity that changes with temperature, would broaden the heterostructure lines at high temperature and tilt the fitted curve (P-28). Nothing magnetic is needed.

**Standard practice.** Same baseline treatment for both samples; direct comparison of the widths (P-6, P-10, P-18, P-22).

**Strongest reading.** Below 110 K the In2Se3 linewidths on CrPS4 and on SiO2 agree within their error bars; the 90 cm⁻¹ line of the heterostructure is broader above about 150 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a-d; Eq. 2
- **Would settle it:** The heterostructure widths fitted with the isolated-flake curve, or both data sets fitted over the same range with the same function, and the difference plotted.
- **Summary:** Below 110 K the heterostructure and isolated linewidths agree within error bars (mean difference 0.04-0.05 cm⁻¹); only the fitted curves differ, so no anomaly from T* is shown.

### E-06: In2Se3 lattice dynamics modified across the magnetic anomaly

**Claim (verbatim).** "The lattice dynamics of In2Se3 is significantly modified across the magnetic anomaly of CrPS4, and the coupled dynamics is observed at T*." (Abstract, p. 1)

**Internal evidence.** The claim rests on E-04 (frequencies at TN) and E-05 (widths from T*). In both, the heterostructure differs from the control in the fitted baseline and not in the low-temperature data: the 27 and 104 cm⁻¹ frequencies agree within about ± 0.1 cm⁻¹ at 10-40 K, and both linewidths agree within or close to their error bars, with no systematic sign, at the eight common temperatures up to 110 K. Two quantities differ between the heterostructure and the isolated flake at or below T* by more than the error bars: the 0.3-0.6 cm⁻¹ offset of the 90 cm⁻¹ mode, which is present at all temperatures and so is not tied to TN or T*, and the trend of the 104 cm⁻¹ frequency below 30 K (E-04), a relative change of about 0.15 cm⁻¹ in one of three modes in a single run, which the other two modes and both linewidths do not share. The paper presents neither as its evidence, and the second is too small and isolated to carry the claim. One heterostructure, one spot of each kind and one temperature run are reported (P-19). The CrPS4 modes of the 42 nm flake are not shown against temperature, so it is not shown that this flake has the T* anomaly it is said to pass on.

**Literature.** None opened; no earlier demonstration of such an effect is cited for comparison.

**Alternatives.** Baseline construction (E-04, E-05); different thermal and elastic boundary conditions on CrPS4 and SiO2; laser heating. A tier-3 claim needs these excluded (P-11), and the standard control is the same flake on a non-magnetic layered underlayer (P-28).

**Standard practice.** P-6, P-12: no second technique and no control that isolates magnetism from "any underlayer".

**Strongest reading.** The In2Se3 modes on CrPS4 have slightly different room-temperature positions and a different high-temperature slope and width from those on SiO2. No narrower statement about TN or T* survives, because the low-temperature data of the two samples coincide within about 0.1 cm⁻¹ in frequency and within the error bars in width.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a-f; Fig. 8a-d (values tabulated under E-05)
- **Would settle it:** The difference of frequencies and widths between the heterostructure and an In2Se3 flake on a non-magnetic underlayer, against temperature, with error bars, on at least two devices.
- **Summary:** The heterostructure and isolated In2Se3 data coincide below 110 K within about 0.1 cm⁻¹ or the error bars; the reported anomalies come from different fitted baselines, so no modification at TN or T* is shown.

### E-07: The CrPS4 anomaly influences the adjacent In2Se3 layer

**Claim (verbatim).** "Furthermore, using a CrPS₄/In₂Se₃ heterostructure, we demonstrate that the anomaly associated with the coupled degrees of freedom in CrPS₄ also influences the adjacent In₂Se₃ layer." (Abstract, p. 1)

**Internal evidence.** This is the causal form of E-06 and has the same evidence, plus E-02. Its premise, that the In2Se3 phonons change at the CrPS4 anomaly, is not shown (E-06). Even if a deviation were present, attributing it to the CrPS4 anomaly would need more than a coincidence in temperature. The In2Se3 flake is 96 nm thick and lies on top of the CrPS4, and a Raman line averages over the illuminated thickness, so most of the probed volume is far from the interface; the paper gives no estimate of how an interfacial effect would reach it. An order-of-magnitude check: a change confined to the first one or two layers (about 1-2 nm of 96 nm) would contribute of order 1-2% of the signal, so a 0.1 cm⁻¹ shift of the whole line would need a shift of several cm⁻¹ in the interfacial layers, and would appear as a shoulder, not as a shift.

**Literature.** None opened.

**Alternatives.** As for E-06. A strain transmitted through the whole flake by a lattice anomaly of CrPS4 would be an elastic effect and could be tested by a thickness series; none is shown.

**Standard practice.** Thickness dependence, a non-magnetic control and a second device (P-11, P-19, P-28).

**Strongest reading.** None narrower than E-06's: the measurements do not show an effect of the CrPS4 anomaly on In2Se3.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 7; Fig. 8; Fig. 6c (thicknesses); Sec. 4B (p. 12)
- **Would settle it:** A thickness series of In2Se3 on CrPS4 and on a non-magnetic underlayer, with the difference from the control plotted against temperature.
- **Summary:** The premise fails (E-06): no In2Se3 change at TN or T* beyond the control is shown, and no control separates a magnetic influence from substrate effects.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07 (F-04)
- Registry changes made in this phase: none
