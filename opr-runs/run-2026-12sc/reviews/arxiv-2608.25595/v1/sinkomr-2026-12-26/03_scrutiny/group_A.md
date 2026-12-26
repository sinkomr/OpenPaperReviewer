# Group A: Module, sensors and characterization

### A-01: module composition

**Check.** Geometry gives 5 × 5 × 11.5 mm³ × 6.06 g/cm³ = 1.74 g and 6.97 g for four (P-6); Fig. 6 shows four detectors in the holder.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Dimensions, mass and photographs agree.

### A-02: transition-temperature statistics

**Check.** The 15 points of Fig. 3b, read by eye, average 14.50 mK, matching 14.49 ± 0.31 mK (s.d.). TES 1 is stated to have shown no transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Fig. 3b.

### A-03: transition widths and slopes

**Claim (verbatim).** "all TES films selected for the target detectors exhibit narrow transitions with widths below 1 mK and steep slopes comparable to those typically achieved with TESs employed in Cresst detectors" (p. 8)

**Internal evidence.** Widths below 1 mK: the Fig. 3b error bars, stated to be widths, are all below about 0.9 mK. Slopes: only TES 10 (Fig. 4) has a value; no slope is given for the other 11 selected films and no CRESST value is quoted.

**Literature.** Ref. [27] (no DOI) was not opened.

**Alternatives.** None needed for the widths.

**Standard practice.** A table of s50 per film (P-6).

**Strongest reading.** All selected films have widths below 1 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 4
- **Would settle it:** A table of T50, ΔT and s50 for the 12 selected TESs with the CRESST values compared.
- **Summary:** Widths are shown; the slope comparison is not.

### A-04: example transition fit and what it is fitted to

**Claim (verbatim).** "the fit yields a transition temperature of T50 = 14.36 mK, a transition width of ∆T = 0.60 mK, and a slope of s50 = 345 mΩ mK−1" (p. 8)

**Internal evidence.** ΔT = 0.60 mK and T50 = 14.36 mK match the lines in Fig. 4. But the T50 line crosses the curve at ISQ/IB ≈ 0.62, the midpoint between the plateaus of the current ratio (≈ 0.27 and ≈ 0.964), where R = 40 mΩ × r/(1 − r) ≈ 65 mΩ. The resistance plateaus are ≈ 15 mΩ and ≈ 0.9–1.2 Ω, so the resistance midpoint is ≈ 0.45–0.6 Ω. So the sigmoid is fitted to ISQ/IB, not to resistance as Eq. 1 (Rsc, Rnc) says. Check: with δ = 0.60/4.394 = 0.137 mK, dr/dT = 0.694/(4 × 0.137) = 1.27 mK⁻¹ and dR/dr = 40/(1 − 0.617)² = 273 mΩ, giving 347 mΩ/mK, the quoted s50. A sigmoid in R with the same width would have a slope near 2 Ω/mK.

**Literature.** Not applicable.

**Alternatives.** A resistance fit would give T50 about 0.3–0.4 mK higher (the temperature where the fitted ratio curve reaches the resistance midpoint).

**Standard practice.** The text should say which variable is fitted (P-12).

**Strongest reading.** The values are right for a sigmoid fitted to ISQ/IB, with s50 the resistance slope at that point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Eq. 1, Sec. 3 circuit (40 mΩ shunt branch)
- **Would settle it:** A statement of the fitted variable, or a refit in resistance.
- **Summary:** T50 and ΔT are defined on the current ratio, not on resistance as Eq. 1 implies.

### A-05: either heater can set both operating points

**Check.** No measurement with each heater is shown. Ref. [44] states that only one heater was operated in its study [C-002], so it does not supply the comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-002
- **Would settle it:** Operating points of both TESs reached with heater 1 and with heater 2.
- **Summary:** No data for the two-heater comparison.

### A-06: thermal conductance of the copper sheet

**Claim (verbatim).** "The thermal conductance of this copper sheet was measured to be k = (38.4 ± 3.9) µW K−1 at 10 mK, exceeding that of the PCB traces by more than an order of magnitude." (p. 13)

**Internal evidence.** A value with uncertainty is given; the method, the temperature control, the sheet geometry and the PCB conductance it is compared with are not (P-2).

**Literature.** None cited.

**Alternatives.** A two-terminal measurement would include contact resistances; the paper does not say what was included.

**Standard practice.** Describe the measurement and give the PCB value.

**Strongest reading.** The copper sheet was measured at 38.4 ± 3.9 µW/K at 10 mK; the ratio to the PCB is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** The PCB conductance and the measurement method.
- **Summary:** Comparison value and method are not given.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
