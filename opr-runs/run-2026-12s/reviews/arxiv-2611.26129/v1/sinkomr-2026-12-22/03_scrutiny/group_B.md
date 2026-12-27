# Group B: Raman thermometry

### B-01: Temperature calibration slopes

**Check.** Fig. 2c, read at +/-0.001 cm-1/K: WS2 0.018, MoS2 0.022, WSe2 0.009, MoSe2 0.013. The raw temperature series is in S5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.2, p. 9
- **Summary:** Fig. 2c shows 0.018 and 0.022 versus 0.009 and 0.013 cm-1/K with small error bars.

### B-02: Power slopes and heating

**Claim (verbatim).** "This figure shows a higher ωP slope for the sulphur-based samples. This trend indicates a lower heating in the Se-based samples." (Sec. 2.2, p. 9; Fig. 2b,d)

**Internal evidence.** Using Fig. 2c,d (read values), omega_P/omega_T = 16.8/0.0182 = 920 K/mW (WS2), 6.8/0.0225 = 302 (MoS2), 1.15/0.0091 = 126 (WSe2), 1.75/0.0126 = 139 (MoSe2). The selenides heat less per absorbed mW. The text's inference from omega_P alone is incomplete, since omega_T differs too, but the ratio gives the same ordering.

**Literature.** No outside source is needed.

**Alternatives.** Unequal spot sizes or a non-thermal part of the shift (strain, doping) would change the apparent ratio; the paper raises the latter for MoS2.

**Standard practice.** Normalising by omega_T is the needed step (P-5) and Eq. 1 provides it.

**Strongest reading.** The apparent temperature rise per absorbed power is 2 to 7 times smaller in the selenides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d; Eq. 1
- **Summary:** The temperature rise per absorbed power, omega_P/omega_T, is several times smaller for the selenides.

### B-03: Model insensitive to in-plane conductivity

**Check.** Plausible for a supported monolayer: the lateral healing length sqrt(k t/G) with assumed k = 50 W/m/K, t = 0.65 nm, G = 4 MW/m2/K is about 90 nm. The inputs and the laser spot radius needed to check it are not given in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, p. 9-10
- **Would settle it:** S7: inputs, spot radius and a sensitivity sweep of k.
- **Summary:** No sensitivity calculation or input values are shown in the main text.

### B-04: Raman TBC values

**Claim (verbatim).** "The Raman results present a larger variation in the results from around 1 MW m-2 K-1 up to 15 MW m-2 K-1." (Sec. 3, p. 13; Fig. 5; Conclusions)

**Internal evidence.** Fig. 5 (log axis, +/-2%): WS2 1.1 (+/-0.4), MoS2 3.7 (+/-0.4), WSe2 15.2 (+/-4.2), MoSe2 13.5 (+/-7). The main text gives no spot radius, absorptance value or its uncertainty; Fig. 2f shows four positions for MoS2 although p. 9 says five. Fig. 2f values 3.10, 3.63, 3.99, 4.17 average 3.72, matching 3.7. Cross-check: G scaled from MoS2 by omega_T/omega_P would be 1.2 (WS2), 8.9 (WSe2), 8.0 (MoSe2). The reported WSe2 and MoSe2 values are 1.7 and 1.6 times these. This is not a demonstrated inconsistency: the WSe2 omega_P bar in Fig. 2d is about a third of its value, so the scaled and reported values overlap within errors. A simplified sheet-on-sapphire model (reviewer estimate, in-plane k 0 to 60 W/m/K) gives 9 to 11 for spot radii up to 1 um and reproduces the reported values near 3.5 um; the radius is not given.

**Literature.** Yalon et al. measure the temperature-dependent absorption of MoS2 and call it necessary for correct Raman thermometry [C-005]; they report about 15 MW/m2/K for CVD MoS2 on SiO2 and AlN.

**Alternatives.** Non-equilibrium between optical and acoustic phonons, strain from expansion mismatch, and photocarrier effects would each bias G; the paper names them and excludes none.

**Standard practice.** An absolute Raman value needs spot radius, absorptance at temperature, and their propagated uncertainties (P-2, P-3).

**Authors' reply.** The absorbed power is measured in the Raman setup and the spot size by the knife-edge method (Sec. 2.2, p. 9), with model details in S7. The values of neither are in the main text, and no propagated uncertainty is described.

**Strongest reading.** Apparent Raman-derived G ranges over more than a factor of ten between these flakes, and the selenides heat less than the sulphides.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 5, Sec. 3.1; C-005
- **Would settle it:** Spot radius, measured absorptance and an uncertainty budget, then recompute the four G values.
- **Summary:** Apparent Raman values span 1.1 to 15.2; spot size, absorptance and their uncertainties are missing, so the absolute TBC is not established.

### B-05: Trend reproduced on a second sample set

**Check.** No figure, table or cited supplementary section shows the second set.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, p. 14
- **Would settle it:** Raman slopes and G values for the second set.
- **Summary:** The second set of samples has no data anywhere in the paper.

### B-06: Raman and FDTR agree for selenides

**Claim (verbatim).** "The results for MoSe2 and WSe2 obtained by Raman align well with the values obtained with FDTR." (Sec. 3, p. 13)

**Internal evidence.** Raman 15.2 +/- 4.2 and 13.5 +/- 7 against FDTR 11.5 +/- 1.3 and 9.8 +/- 1.3 differ by less than the combined error bars.

**Literature.** None.

**Alternatives.** With error bars of 28 to 52%, many values would agree. Geff is a series combination, so TMD/sapphire G alone should exceed Geff by an amount set by the unknown Au/TMD conductance.

**Standard practice.** P-11 requires the same quantity to be compared.

**Strongest reading.** The selenide Raman and FDTR numbers are consistent within errors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Eq. 6
- **Would settle it:** Independent Au/TMD conductance.
- **Summary:** Values agree within large Raman errors, but FDTR Geff is a two-interface series quantity, so agreement does not show the same G.

### B-07: Sign of the radiative-recombination effect

**Claim (verbatim).** "Due to their higher PL yield, the effective heating power would be lower and a higher ωP would be observed." (Sec. 3.1, p. 14)

**Internal evidence.** Fig. 2d shows omega_P of 1.15 and 1.75 for the selenides against 6.8 and 16.8 for the sulphides. If part of the absorbed power leaves as light, the temperature rise and the shift per absorbed mW fall.

**Literature.** This is elementary energy balance; Hunter et al. treat radiative loss as reducing heating [C-004].

**Alternatives.** A misprint for 'lower' is the likely reading; with 'lower' the sentence is consistent with the next argument.

**Standard practice.** Not applicable.

**Strongest reading.** The preceding sentences correctly say heating power would be overestimated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1, p. 14; Fig. 2d
- **Would settle it:** Correct 'higher' to 'lower'.
- **Summary:** Less heat deposited gives a smaller Raman shift per absorbed power, not a larger one; Fig. 2d shows low omega_P for selenides.

### B-08: Radiative recombination explains high selenide TBC

**Claim (verbatim).** "The recombination efficiency of this process typically correlates with the PL yield. This would explain the higher TBC in MoSe2 and WSe2 as compared to MoS2." (Sec. 3.1, p. 14)

**Internal evidence.** No PL yield or radiative efficiency is measured or quoted for these samples. To account for a factor of about 4 in G between MoSe2 and MoS2 by this effect alone, most of the absorbed power (about 75%) would have to be radiated.

**Literature.** Hunter et al. report radiative recombination efficiencies of 36 to 65% for WSe2 on fused silica [C-004]; that is another substrate and preparation, and monolayer quantum yields depend strongly on both.

**Alternatives.** Real differences in G, spot-size or strain effects.

**Standard practice.** PL quantum yield on the measured flakes, or a transient Raman method that separates it.

**Strongest reading.** Radiative loss would raise apparent G where PL is strong; its size here is unknown. The paper itself notes it does not explain WS2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, p. 14; C-004
- **Would settle it:** Measured PL quantum yield on the same flakes.
- **Summary:** No PL yield is measured on these sapphire-supported samples and the size of the effect is not estimated.

### B-09: Thermal-expansion mismatch explains low sulphide TBC

**Claim (verbatim).** "On the other hand, monolayer MoS2 (6.7 ppm) and WS2 (6.1 ppm) display lower values and therefore create a bigger thermal expansion coefficient mismatch." (Sec. 3.1, p. 14)

**Internal evidence.** The paper's argument is that WSe2 (9.5 ppm) matches sapphire while MoS2 (6.7) and WS2 (6.1) do not. It gives no sapphire value or orientation. It offers no expansion value for MoSe2.

**Literature.** Ahn et al. call sapphire closely matched to WSe2 and give WSe2 as 9.5 +/- 3.2 ppm [C-001]. Yim and Paff give sapphire 7.3 (perpendicular c) and 8.1 ppm/K (parallel c), mean 20-800 C [C-002]. Differences from sapphire are then 0.6-1.4 (MoS2), 1.2-2.0 (WS2) and 1.4-2.2 ppm/K (WSe2), all inside the WSe2 uncertainty. These sapphire values are means over 20-800 C; room-temperature values were not checked, and lower ones would increase the WSe2 mismatch. Xue et al. obtain the MoS2 and WS2 coefficients from calculation [C-014].

**Alternatives.** Laser-induced gap, strain shift of the mode, spot size, absorptance and PL differences; none is excluded.

**Standard practice.** A mechanism claim needs a measurement of contact or strain (P-13); none is shown.

**Authors' reply.** The explanation is hedged ("could stem", "presumably", Sec. 3.1, p. 14) and Sec. 4 draws no conclusion from it; no reported value changes if it is dropped.

**Strongest reading.** Expansion mismatch is a candidate effect in laser heating. The quoted coefficients do not single out the sulphides.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, p. 14; C-001; C-002
- **Would settle it:** Strain or contact mapping under laser power for all four materials, with the sapphire orientation and coefficient stated.
- **Summary:** Against sapphire at 7.3-8.1 ppm/K the sulphide mismatches are not clearly larger than the WSe2 mismatch.

### B-10: A1g/E2g slopes show non-thermal shift in MoS2

**Check.** The comparison of A1g against E2g under stage and laser heating would test strain or doping, but no plot or supplementary section is cited for it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, p. 14
- **Would settle it:** A1g-E2g correlation plot for stage and laser heating, all materials.
- **Summary:** The A1g-versus-E2g correlation data are not shown.

### B-11: Focus position has small effect

**Check.** The focus series is in S18, which was not supplied. The wording is already hedged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, p. 14
- **Would settle it:** S18.
- **Summary:** Evidence is only in S18.

### B-12: FWHM thermometry gives lower TBC

**Check.** A second Raman thermometer is a useful check, but the values are only in S19.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, p. 15
- **Would settle it:** S19 values with uncertainties.
- **Summary:** Evidence is only in S19.

### B-13: Sulphide Raman results carry large uncertainties

**Claim (verbatim).** "we can conclude that the results of MoS2 and WS2 suffer from significant uncertainties and or strong local modifications of the contact due to the laser excitation" (Sec. 3.1, p. 15)

**Internal evidence.** Fig. 5 relative errors: WS2 36%, MoS2 11%, WSe2 28%, MoSe2 52%. The paper argues strain and overlap of modes for the sulphides.

**Literature.** None.

**Alternatives.** The same error sources (spot, absorptance, focus) apply to all four.

**Standard practice.** P-3 and P-7.

**Strongest reading.** All four Raman values are uncertain; a specific laser-induced contact change is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 3.1
- **Would settle it:** Common uncertainty budget for all four materials.
- **Summary:** Caution is warranted, but Fig. 5 error bars are as large for the selenides, and contact modification is not shown.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: B-04, B-08, B-09
- Registry changes made in this phase: none
