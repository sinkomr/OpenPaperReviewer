# Phase 3: Group A, Background and design expectation

### A-01: Scan-rate frequency scaling

**Claim (verbatim).** "Combined, these effects cause the scan rate to scale with frequency as, dν/dt ∝ ν−14/3" (Sec. I A, p. 1)

**Internal evidence.** Eq. 1 gives dν/dt ∝ V² ν² Q0 / Tsys². With V ∝ ν^-3 (cavity scaled at fixed shape, an assumption) and Q0 ∝ ν^-2/3: -6 + 2 - 2/3 = -14/3 at constant Tsys. The sentence also names a rising quantum-limited noise temperature; Tsys ∝ ν adds -2, giving -20/3.

**Literature.** None needed beyond Eq. 1.

**Alternatives.** -14/3 is right if Tsys is held constant (amplifier far above the quantum limit).

**Standard practice.** Scaling assumptions stated (P-6).

**Strongest reading.** ν^-14/3 at fixed Tsys, fixed C and B.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, p. 1
- **Would settle it:** State the assumed Tsys(ν).
- **Summary:** ν^-14/3 omits the noise-temperature rise the same sentence lists; with Tsys ∝ ν, Eq. 1 gives ν^-20/3.

### A-02: Cause of falling copper Q

**Claim (verbatim).** "The diminished quality factor of copper cavities is due to an increase in the anomalous skin depth of copper" (Sec. I A, p. 1-2)

**Internal evidence.** Eq. 12: δanom,Cu ∝ ν^-1/3, so the depth decreases. R = µ0 ω δ/2 rises as ν^2/3, which is what gives Q0 ∝ ν^-2/3 for a scaled cavity.

**Literature.** Not needed.

**Alternatives.** None: this is a wording error about the mechanism.

**Standard practice.** P-6.

**Strongest reading.** Copper Q falls with frequency because anomalous-regime surface resistance rises.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 12, p. 7
- **Would settle it:** Reword to the rise of surface resistance, R ∝ ν^2/3.
- **Summary:** The paper's Eq. 12 makes the anomalous skin depth fall with frequency; what rises is the surface resistance.

### A-03: SRF versus copper Q

**Check.** Posen et al. [C-005] state that accelerator SRF cavities reach Q0 of order 1e11 and that copper haloscope cavities have 1e4 to 1e5. Ref. 25, a school proceedings, was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Consistent with the Fermilab in-field cavity paper, which quotes about 1e11 in low fields; ref. 25 itself was not opened.

### A-04: Type I materials in haloscopes

**Check.** Elemental type I superconductors have critical fields far below 1 T (recollection). The paper’s own ramp shows the aluminium losing superconductivity immediately (Fig. 9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 (aluminium quenches at once)
- **Summary:** Standard knowledge; elemental type I critical fields are of order 0.1 T or less (recalled, ref. 35 not opened).

### A-05: In-field degradation and high-Hc2 materials

**Check.** Alimenti et al. [C-002] and Posen et al. [C-005] report useful Nb3Sn performance in fields of several tesla.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-005
- **Summary:** Nb3Sn cavities and samples keep low loss in multi-tesla fields in the opened sources.

### A-06: Design expectation for the rod

**Check.** Matches the range 1.2 to 1.9 in Sec. IV A; at 140 degrees Table II gives 1.62 including tabs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV A, p. 7
- **Summary:** Consistent with the 1.2 to 1.9 limit from Eq. 9.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
