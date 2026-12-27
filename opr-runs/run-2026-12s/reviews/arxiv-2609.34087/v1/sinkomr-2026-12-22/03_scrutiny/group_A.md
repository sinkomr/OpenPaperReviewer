# Phase 3: Group A: Device and electrical characterization

### A-01: Interface quality

**Check.** Fig. 2b shows a continuous perovskite lattice with a change of contrast over about one to two unit cells. It covers about 13 nm of interface; the EDX data (Fig. SI2-3) were not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** The image shows a coherent interface over its ~13 nm field of view.

### A-02: Junction survives fabrication

**Claim (verbatim).** "Both devices exhibit pronounced rectifying behavior, confirming the formation of a Schottky barrier at the oxide interface, and validating the successful device integration in the MEMS chip." (Sec. 2.1, p.5; Abstract; Fig. 2c)

**Internal evidence.** Fig. 2c: both devices pass negligible reverse current and turn on near +0.5 V. At -1.5 V the lamella leaks about 0.3 A/cm² against about 12 A/cm² at +1.5 V (ratio about 40).

**Literature.** Rectification in LSMO/Nb:STO is established [C-003], [C-004].

**Alternatives.** A rectifying contact elsewhere in the circuit could mimic this; the EBIC peak at the LSMO/NSTO interface (Fig. 4b) places the collecting field there.

**Standard practice.** J-V of the finished lamella is the normal check; one lamella is shown (P-19).

**Strongest reading.** The lamella is a rectifying junction, as claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c shows rectification in both devices.

### A-03: Bulk junction quality

**Check.** n ≈ 1.1 rests on fits in Figs. SI4-5 and C-V data that were not supplied. Fig. 2c is linear-scale, so n cannot be read from it; the bulk curve is irregular above +1.2 V.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 2c
- **Would settle it:** A semilog J-V with the fitted range and the C-V plot.
- **Summary:** The fit behind n ≈ 1.1 is in supplementary figures that were not supplied.

### A-04: Barrier and width agree with literature

**Claim (verbatim).** "The extracted Schottky barrier height of ≈ 0.91 eV and calculated depletion width of ~63 nm is consistent with values previously reported for LSMO/NSTO Schottky interfaces" (Sec. 2.1, p.6)

**Internal evidence.** Table 1 gives the values without uncertainties.

**Literature.** Ref. 31 reports 0.63 ± 0.02 eV from I-V and 1.2 ± 0.1 eV from photoemission on (001) La0.6Sr0.4MnO3 junctions [C-004]; ref. 32 finds that the barrier depends strongly on interface termination and differs between I-V, C-V and photoemission [C-003]. Neither copy read gives a depletion width to compare with 63 nm; ref. 33 was read as an abstract only [C-015].

**Alternatives.** Different termination or method gives barriers from about 0.6 to 1.2 eV, so agreement is weak support for quality.

**Standard practice.** A comparison should name the reference value and method.

**Strongest reading.** 0.91 eV is within the reported range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; C-004; C-003
- **Would settle it:** The specific reference values, methods and terminations being compared.
- **Summary:** The barrier lies within a wide literature spread; no cited value of W was found.

### A-05: Lamella series resistance

**Claim (verbatim).** "a higher series resistance (Rs ≈ 3.4 MΩ)" (Sec. 2.1, p.6; Table 1)

**Internal evidence.** Read from Fig. 2c (TEM device, right axis): J ≈ 6.2 A/cm² at +1.23 V and 12.2 A/cm² at +1.50 V. With Aeff = 3.2 µm² = 3.2×10⁻⁸ cm² (p.15), ΔI = 6.0 × 3.2×10⁻⁸ = 1.9×10⁻⁷ A over 0.27 V, so dV/dI ≈ 1.4 MΩ (reading uncertainty about ±15%). A diode in series with Rs has dV/dI = r_diode + Rs ≥ Rs, and the 290 MΩ shunt changes this by under 1%. So Rs = 3.4 MΩ cannot describe this curve. Also, I = 3.9×10⁻⁷ A at +1.5 V times 3.4 MΩ is 1.3 V, leaving 0.2 V on a junction that in the same figure conducts almost nothing below 0.4 V.

**Literature.** The Cheung-Cheung method [C-010] is standard; this is a matter of how its output compares with the data.

**Alternatives.** The area used for J may differ from 3.2 µm², the plotted curve may differ from the fitted one (-2.5 to +2.5 V sweep), or the fit range in Fig. SI5 may be far from the plotted range. None can be checked here.

**Standard practice.** Fitted diode parameters are normally overlaid on the measured curve (P-27).

**Effect on conclusions.** Rectification (Fig. 2c) and the potential drop from 4D-STEM (Fig. 6b) do not use Rs; with Rs near 1 MΩ a sizeable series drop remains at forward bias (p.7). The number needs correcting.

**Strongest reading.** The lamella has more series resistance relative to the diode than the bulk device; the value 3.4 MΩ is not consistent with Fig. 2c as plotted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Table 1; Sec. 4.3 (Aeff)
- **Would settle it:** Raw I-V data with the Cheung fit overlaid and the area used.
- **Summary:** The slope of Fig. 2c gives a total differential resistance of about 1.4 MΩ, below the quoted series resistance.

### A-06: Lamella barrier and ideality

**Check.** n ≈ 2.7 and φB ≈ 0.67 eV come from the same Cheung analysis that gives Rs (A-05). Fig. SI5 was not supplied. φB is later used to validate Vbi (D-03).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 2c
- **Would settle it:** The Cheung plots with fit ranges and uncertainties.
- **Summary:** The fit is in Fig. SI5, not supplied, and comes from the same analysis as the inconsistent Rs.

### A-07: Origin of leakage

**Check.** Added sidewall leakage after Ga FIB is the expected explanation and is worded as likely. Rp ≈ 290 MΩ is of the order seen in Fig. 2c (1.5 V over about 1×10⁻⁸ A).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.6; Fig. 2c
- **Summary:** A hedged, ordinary explanation for added leakage.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
