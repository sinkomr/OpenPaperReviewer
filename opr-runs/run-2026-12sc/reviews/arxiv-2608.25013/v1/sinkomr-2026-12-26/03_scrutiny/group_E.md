# Phase 3: Group E, Differential SSAs

### E-01: 3x2 has the deepest modulation

**Check.** Peaks and troughs in Fig. 5 give 16.1 − 6.2 = 9.9, 15.0 − 8.55 = 6.5 and 15.2 − 7.2 = 8.0 mV. The number of devices measured is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 peak-to-trough values match the legend.

### E-02: Gain–bandwidth trade-off

**Claim (verbatim).** "The 3x2 SSAs (purple) showcase increased gain at the cost of a reduction in bandwidth, while the 2x3 SSAs (red) have increased bandwidth with reduced gain." (Fig. 5 caption, p. 5)

**Internal evidence.** Gain differences are shown; no frequency response. Sec. 2.3 words it as design intent ('are designed with reduced gain to increase the bandwidth').

**Literature.** None cited for it.

**Alternatives.** Bandwidth may follow from a design calculation not shown.

**Standard practice.** Bandwidth is measured or computed (P-11).

**Strongest reading.** The 2x3 design has lower gain and is intended to have higher bandwidth.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, Sec. 2.3
- **Would settle it:** Frequency response of each SSA with its cable and preamplifier.
- **Summary:** Fig. 5 is a static transfer curve and carries no bandwidth information.

### E-03: Gain lowers referred noise

**Claim (verbatim).** "This increase in SSA gain reduces the readout noise contribution referred to the TES input." (Sec. 2.3, p. 6)

**Internal evidence.** None. For voltage noise e_n at the preamplifier, referred current noise is e_n/(M_tot·dV/dI), so more slope lowers that term (derivation).

**Literature.** None cited.

**Alternatives.** SSA intrinsic noise and dynamic resistance also differ between series and parallel arrangements.

**Standard practice.** Noise is measured.

**Strongest reading.** The preamplifier contribution falls roughly as 1/1.3 for 3x2, if other factors are unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** Noise spectra referred to TES current with each SSA.
- **Summary:** Holds for the room-temperature amplifier term at otherwise equal conditions; no noise is measured.

### E-04: First differential SSA operation

**Claim (verbatim).** "Finally, we demonstrate the first operation of fully differential SSAs that will enable improvements in the RF rejection of the readout chain." (Sec. 3, p. 6)

**Internal evidence.** Fig. 5 gives modulation curves. How the differential devices were biased and read out through single-ended electronics is not stated. Sec. 2.3 limits the priority to 'for CMB readout'; the conclusion drops that limit.

**Literature.** Durkin et al. 2025 present measurements with a series array amplifier with differential input coils, for X-IFU and CMB-S4 [C-003, abstract].

**Alternatives.** The claim may mean fully differential at input and output, or these particular modules; neither is said.

**Standard practice.** Priority claims state their scope and cite the nearest earlier work (P-5).

**Strongest reading.** Two differential-SSA designs intended for CMB readout were operated and their transfer curves measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-003
- **Would settle it:** Saying what is first (for example, first test of these modules in a CMB readout chain) and how it differs from the devices in [10]; showing differential readout and common-mode rejection.
- **Summary:** Modulation curves are shown, but priority is not established: reference [10] already reports measurements with differential-input SSA arrays.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
