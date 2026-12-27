# Group E: RF rectification

### E-01: conversion of microwaves to a DC voltage

**Claim (verbatim).** "we demonstrate a nickelate superconducting rectenna that converts microwave excitation into a measurable DC voltage" (abstract)

**Internal evidence.** At 2.05 GHz and 0 dBm, a DC voltage up to 36 µV follows B and T and vanishes above about 12 K (Fig. 4b, c). Switching the source moves the voltage from about 1.5 to 17.5 µV (Fig. 4e) and, at higher frequencies, by about 0.5–1.6 µV (Fig. 5b). Fig. 4b, c are antisymmetrized, so their oddness is imposed; Fig. 4e, 5b show the on/off effect directly. The antenna is not designed or identified, and "rectenna" here means film plus its leads.

**Literature.** The same scheme was used for NbSe2 [C-006].

**Alternatives.** Heating-driven thermoelectric voltage would also give DC under RF; it bears on the mechanism (E-02) and not on the existence of the conversion.

**Standard practice.** Unprocessed field sweeps with RF off and on (P-5).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, c, e, 5b; C-006
- **Summary:** Switched and temperature-dependent DC voltage under RF is shown.

### E-02: DC response resembles the second harmonic

**Claim (verbatim).** "The field- and temperature-dependent DC responses exhibit similar characteristics to those of the second-harmonic resistance (Figures 2c and e)" (§2.3)

**Internal evidence.** Peak positions in B and T and the vanishing above 12 K match qualitatively. Three limits. First, the DC data are antisymmetrized, so the shared oddness is not a test. Second, the amplitude ratios differ: 9 T to 1 T is about 36/10 = 3.6 for V_DC and 128/22 = 5.8 for R^2ω (different conditions, no model given). Third, the sign convention disagrees: Fig. 4b has V_DC > 0 for B > 0, while in Fig. 4c the curves coloured as negative B are the positive ones.

**Literature.** The expansion used is that of [C-006].

**Alternatives.** RF heating produces a field-odd vortex Nernst voltage with a similar T and B dependence (see B-02); a match between V_DC and R^2ω does not separate the two. No zero-field or reference-resistor data are shown under RF beyond B = 0 in Fig. 4b.

**Standard practice.** Raw data before antisymmetrization; consistent labels (P-5, P-7).

**Strongest reading.** The antisymmetrized DC voltage and R^2ω share their broad B and T dependence; the sign of one of Fig. 4b or 4c is mislabelled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 4b, 4c, §2.3
- **Would settle it:** raw V_DC(B) and V_DC(T) for both field signs with the lead assignment stated, on the same axes as R^2ω(I).
- **Summary:** Qualitative likeness holds; Fig. 4c contradicts Fig. 4b in sign and oddness is imposed by processing.

### E-03: the expansion giving a common factor

**Check.** With R = R0(1 + γBI) and I = √2 I0 sin ωt, V = √2 R0 I0 sin ωt + γBR0 I0² (1 − cos 2ωt), which is the printed equation (recomputed). It assumes the low-frequency γ applies at GHz frequencies, which is not argued and not part of this sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §2.3; C-006
- **Summary:** The algebra is correct.

### E-04: the switched signal modulates the DC response

**Check.** Fig. 4e shows ten on/off cycles with a step of about 16 µV (P-3). Frequency, T and B are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** The modulation is directly visible.

### E-05: load power peaks when the load matches the sample

**Claim (verbatim).** "The maximum output power occurs when the load resistance is comparable to the sample resistance, around 350 Ω." (§2.3)

**Internal evidence.** The peak is near 0.4 kΩ. Fig. 4f was taken at 4 K and 9 T, where Figs. 2b and 2d give R^ω ≈ 75 ± 3 Ω. 350 Ω is close to the normal-state resistance (330 Ω), not the resistance in the operating state. A source of internal resistance R_s delivers most power at R_L = R_s, so a 75 Ω sample alone would peak near 75 Ω.

**Literature.** Not needed.

**Alternatives.** Series resistance of about 300 Ω from bonds, contacts or wiring in the load loop (the load measurement is effectively two-terminal for the source); strong heating of the sample by the RF drive; conditions other than those labelled. Power and frequency for Fig. 4f are not stated.

**Standard practice.** Measure the source resistance in the load configuration (P-7).

**Strongest reading.** The load power peaks near 400 Ω, which implies a source resistance near 400 Ω; it is not the sample's resistance at 4 K and 9 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f against Figs. 2b, 2d
- **Would settle it:** the two-terminal resistance of the load loop and the RF conditions of Fig. 4f.
- **Summary:** The sample resistance at 4 K, 9 T is about 75 Ω, not the 350 Ω quoted.

### E-06: load curve fits theory

**Claim (verbatim).** "The evolution of the output power under different load resistances fits the theoretical rectification power drawn in sage green." (§2.3)

**Internal evidence.** Shape and peak agree. At 50 Ω the data are about 2.35 pW against about 1.25 for the band; near 5–10 kΩ the data are about 1.5–2 times the band (reading ± 0.2 pW). The band is called a simulation in the legend and a guide in the caption; its model is not given. An ideal source with R_s = 400 Ω and 5.8 pW maximum gives 2.3, 1.6 and 0.86 pW at 50 Ω, 5 kΩ and 10 kΩ (calculation), closer to the data except at 100 Ω.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Strongest reading.** The data have the single-peaked shape of a source driving a load.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** the equation and parameters of the plotted band.
- **Summary:** Peak agrees but the wings differ by up to about a factor of two from an unspecified model.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
