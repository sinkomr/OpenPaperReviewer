# Group B: Resistivity and Hall transport

### B-01: Metallic resistivity and RRR

**Claim (verbatim).** "We find that all samples exhibit metallic behavior, with resistivity increasing monotonically with temperature, with the residual resistivity ratio, RRR = ρxx (300 K)/ρxx (T→ 0), of 1.4, 1.25 and 1.1 for the 100o, 150o and 200o C films, respectively." (pp. 5 to 6)

**Internal evidence.** Fig. 2(a), read from the 300 dpi crop: 100 °C 3.55 to 5.3 (x 10^-4 Ohm cm) gives RRR 1.49 ± 0.05; 150 °C 10.35 to 13.1 gives 1.27 ± 0.04; 200 °C 12.95 to 14.5 gives 1.12 ± 0.03. The 150 and 200 °C values agree with the text; the 100 °C value differs by 0.09, more than the reading uncertainty. "Monotonically" is not what the 200 °C film does: the paper itself reports a minimum near 125 K and a shallow dip near 8 K for that film (Fig. 2b, p. 6).

**Strongest reading.** All three films are metallic overall with small RRR (1.1 to 1.5); the 200 °C film's resistivity is not monotonic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), 2(b), p. 6
- **Would settle it:** the plotted data for the 100 °C film
- **Summary:** RRR 1.49 against 1.4 for 100 °C, and the 200 °C film is not monotonic

### B-02: Linear, hole-dominated Hall effect (200 °C film)

**Check.** Fig. 2(d): ρxy is linear to 9 T at all temperatures with a positive slope. Recomputed: ρxy of 20 µOhm cm at 9 T gives R_H = 0.022 cm3/C and n = 2.8 x 10^20 cm-3, which agrees (within about 7 %) with the 3.0 x 10^20 of Fig. 2(e). The 150 and 100 °C data are in Fig. S3, not supplied, but the claim as quoted concerns the 200 °C film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2(d) is linear and positive; recomputed density agrees with Fig. 2(e)

### B-03: Effective single-carrier model

**Claim (verbatim).** "We therefore analyze the data within an effective single-carrier model" (p. 6)

**Internal evidence.** The Hall resistivity of the 200 °C film is linear (Fig. 2d). A linear Hall resistivity does not exclude two carrier types of similar mobility, nor parallel layers. The sample is a stack: the film sits on a 10 nm evaporated Bi2Te3 buffer, a material that is degenerately n-type when grown on sapphire (Taskin et al., C-004: n of 4 x 10^19 cm-3, mobility about 400 cm2/Vs at 1.5 K). Taking those MBE values only as an illustration (the evaporated buffer's properties are not given in the paper), 10 nm would have a sheet resistance of about 390 Ohm, against SnTe sheet resistances of 71, 207 and 259 Ohm (100, 150, 200 °C, from Fig. 2a at 50 nm), i.e. the buffer would carry about 15, 35 and 40 % of the parallel conductance. An n-type layer in parallel lowers the net Hall voltage, so the apparent hole density would be biased high and the mobility altered; the density and mobility quoted are effective values of the whole stack, using 50 nm as the thickness.

**Alternatives.** Buffer conduction; hole-band non-parabolicity; the Hall data of the other two films (Fig. S3) are not available.

**Standard practice.** Parallel layers are bounded by measuring the buffer on its own (P-25, P-6).

**Strongest reading.** Effective density and mobility of the stack, with the nominal 50 nm as the thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 6; C-004
- **Would settle it:** Hall and resistance of a bare Bi2Te3 buffer on sapphire made in the same way, and a two-band fit
- **Summary:** valid as an effective description of the stack, not as a single SnTe band

### B-04: Carrier density and mobility values

**Check.** Fig. 2(e), (f) read from 300 dpi crops: 100 °C n = 5.5 to 5.07 x 10^20 cm-3 and mobility 31.5 to 23.1 cm2/Vs; 150 °C 3.6 to 3.3 and 16.7 to 14.4; 200 °C 3.0 to 2.5 and 16.0 to 17.1. The text values agree. Recomputed: mobility = 1/(n e ρxx) from the plotted n and ρxx (Fig. 2a) gives 32.0 and 23.2 (100 °C), 16.8 and 14.4 (150 °C), 16.1 and 17.2 (200 °C): within 3 % of Fig. 2(f), so the three panels are mutually consistent. All depend on the nominal 50 nm thickness, which is not measured (Topic 1 of 05_methods.md).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** text agrees with Fig. 2(e), (f) and the panels recompute consistently; thickness is nominal

### B-05: Carrier densities against the literature

**Check.** The ranges quoted are 2 x 10^17 to 10^21 cm-3 for MBE and 5.5 x 10^20 to 3.4 x 10^21 for sputtered films. For [19] the opened text gives 8 x 10^18 to 10^21 cm-3 (C-001). The values here (2.5 to 5.5 x 10^20) lie inside both ranges. The agreement is weak evidence: the MBE range spans four decades. [22] and [49] could not be opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** values lie inside the quoted ranges, which are very wide; [22] not opened

### B-06: Mobilities against the literature

**Check.** For [19] the opened text gives "Hall mobility increasing ... from 60 to 720 cm2/Vs" (C-001), which matches the quoted 60 to 720. The present 15 to 31 cm2/Vs are below it, as stated. The sputtered-film range (7 to 13) comes from [22], which could not be opened, so that half of the comparison is unverified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [19] range confirmed; [22] range not opened

### B-07: Resistivity minimum near 125 K and a dip near 8 K

**Check.** Fig. 2(b), 300 dpi and 600 dpi crops: the 200 °C film has a minimum at 120 ± 5 K (12.6 x 10^-4 Ohm cm), a hump near 30 K (about 12.98), and a shallow dip at about 8 to 10 K (about 0.2 to 0.5 % deep), followed in the 6 to 60 K inset by a rise on cooling that grows with field. The description in the text matches the figure. The features are tiny (a fraction of a percent on 13 x 10^-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** both features are in Fig. 2(b), at about a percent or less of the resistivity

### B-08: Granular-metal interpretation of the minimum

**Claim (verbatim).** "this behavior is well described by ... with p~2.5 reflecting competition between a metallic temperature dependent contribution and an interaction-induced logarithmic correction" (pp. 7 to 8)

**Internal evidence.** Fig. 2(c) shows fits of a − b ln T + γ T^p with four free parameters over 90 to 170 K, where ρxx changes by about 1 %; a smooth minimum that small is fitted by many forms. The "gray dots = data" of the caption are not visible under the fit lines, so the data cannot be judged in the figure. The same film in Fig. 2(a) and 2(b) has ρxx of about 12.6 x 10^-4 Ohm cm at 120 K, whereas Fig. 2(c) places its minimum at 14.70 x 10^-4 (a 17 % offset, not explained; different cooldown or sample). The paper gives neither b nor the intergrain conductance, and no grain size or image. The test against other models is in Note S1 and Fig. S3(a), not supplied. The exponent 2.5 is not tied to a mechanism.

**Literature.** Granular-metal theory [51] to [53] predicts a logarithmic term set by the intergrain conductance; not opened.

**Alternatives.** Electron-electron interaction in a disordered film (also logarithmic), weak localization, a magnetic or Kondo term, or a mixture of the two layers of the stack.

**Strongest reading.** A four-parameter form fits a 1 % minimum of one film. That the film is granular, or that the log term is a Coulomb correction, is not established in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2(a), 2(b), 2(c), p. 7; reference [42] (Note S1, Fig. S3a not supplied)
- **Would settle it:** Note S1, a micrograph and grain size, and the extracted b with the intergrain conductance
- **Summary:** supporting comparison is in the missing supplement; main text shows no granular evidence and Fig. 2(c) is offset from Fig. 2(a, b)

### B-09: Magnetoresistance at low temperature

**Check.** Fig. 2(b) inset at the lowest plotted temperature (about 6 K) gives about 1.1 % (calibration uncertainty about 0.15 %) between 9 T and 0.02 T, consistent with the quoted 0.9 % at 2 K within that reading uncertainty (2 K is not plotted). Fig. 5(a): 0.34 % at 20 K and 0.27 % at 50 K, consistent with about 0.3 % near 60 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** consistent with Fig. 2(b) inset and Fig. 5(a) within reading uncertainty

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
