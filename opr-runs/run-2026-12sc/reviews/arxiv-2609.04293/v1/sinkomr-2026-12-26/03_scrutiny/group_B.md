# Group B: Measurement method and calibration

### B-01: Heater-budget limit on Bpk

**Check.** Eq. 5 follows from Eq. 3 with ΔPDC = PDC1 and gives Bpk,max ∝ Rs^(-1/2), as FIG 9 shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct algebra from the calorimetric relation.

### B-02: Why the Cu-based sample needs less heater power

**Claim (verbatim).** "the thermal conductivity of the Cu substrate is approximately 10–25 times higher than that of Nb … Therefore, the Nb substrate requires a larger DC heater power than the Cu-based sample" (p. 7)

**Internal evidence.** FIG 9 and FIG 19 show that the P1 assembly needs less heater power than JN1 at a given temperature. The stated cause runs the wrong way. In steady state P = G ΔT, where G is the thermal conductance from heater to bath. Raising the conductivity of the substrate, all else equal, raises G (or leaves it unchanged if another element limits it), so it cannot lower the power needed for the same ΔT. A Cu sample that conducts 10–25 times better than Nb would need more heater power, not less.

**Literature.** The conductivity values are cited to [28, 29], not opened; the argument fails whatever their exact size.

**Alternatives.** The lower conductance of P1 could come from the Ta barrier, film–substrate interfaces, the joint between the sample disc and its support cylinder, the cylinder's material or wall thickness, or mounting. None is examined. The paper itself lists these factors on p. 14 as part of the effective thermal behaviour.

**Standard practice.** A thermal model or a measured conductance for each assembly.

**Strongest reading.** The P1 assembly has a lower effective thermal conductance than the JN1 assembly, for a reason the paper has not identified.

**Defence and severity.** On the same page the paper says the budget depends on the conductance of the whole assembly, "including the substrate material, geometry, interfaces, and mounting conditions" (Sec. III B, p. 7), and FIG 9 and FIG 19 rest on measured heater responses (Eq. 25, p. 13), not on the conductivity argument. The measured field limits and the headline claims stand; the explanation, and the mention of substrate conductivity in Sec. VI, need correcting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7 (stated conductivities) with FIG 9 and FIG 19 (Cu-based sample needs less power)
- **Would settle it:** the construction and materials of both sample cylinders and a thermal conductance estimate or measurement for each.
- **Summary:** Higher substrate conductivity would raise the heater power needed, so it cannot explain the lower power of the Cu-based sample.

### B-03: Agreement of Cernox A and B

**Check.** No trace or number is shown beyond the sentence. No conclusion depends on it beyond sensor cross-checking.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** a plot or table of the A–B difference with and without RF.
- **Summary:** Asserted without data.

### B-04: Coupler adjustment lowers u(Qk)

**Check.** FIG 16 marks mode 2 at about 45% before and 12% after, and mode 4 at about 11%. These are values of Eq. 15 evaluated at measured coupling factors, not repeated calibrations. The τ term, √2β(VSWR−1)/((β+1)(VSWR+1)), equals the rms of the circulator-reflection bias in Holzbauer et al. for a uniformly distributed reflection phase [C-005]. FIG 16 also shows mode 1 going from about 13% to 15%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: FIG 16; C-005
- **Summary:** The calculated values are as stated, on a standard uncertainty model.

### B-05: Loaded Q0 does not enter Rs

**Check.** Eq. 3 uses ΔPDC and Bpk, and Bpk comes from Pk and Qk, so a lower effective Q0 does not enter directly. It does not address parasitic heating of the sample, which is a separate effect [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 2–3
- **Summary:** Follows from the calorimetric definition of Rs.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
