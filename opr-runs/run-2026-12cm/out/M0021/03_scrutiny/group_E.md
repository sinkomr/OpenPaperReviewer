# Phase 3: Group E

### E-01: Ideal Nernstian ~60 mV/pH

**Claim (verbatim).** "The pH-dependent open circuit potential (OCP) measurements showed an ideal Nernstian response of ~60 mV/pH." (Abstract)

**Internal evidence.** Four points give 60.6 mV/pH (recomputed 60.7, intercept 0.186 V). Point by point, pH 1→4→7 give 59 and 58 mV/pH, but pH 0→1 gives 80 mV. The paper's own junction values predict about 59.2 + 3.9 = 63 mV raw for that step, so it is about 17 mV off. Junction potentials for the buffers are unknown and uncorrected. The slope measured against an RHE in the same solution is mainly the RHE's pH response; Ag/AgCl has none.

**Literature.** None needed.

**Alternatives.** A concentration or pH error in one HCl solution, or junction potentials that differ between solutions, would give this pattern.

**Standard practice.** A pH series should use solutions of known pH and junction potential, with residuals reported (P-10).

**Strongest reading.** OCP against RHE rises by roughly 59 mV per pH unit overall, which is consistent with a pH-independent reference; individual residuals reach 10 mV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Table S2
- **Would settle it:** Junction-corrected series with measured pH and several acids, with replicates.
- **Summary:** Overall slope near Nernst, but the pH 0 point is about 17 mV off the others

### E-02: Excellent temporal stability over 24 h

**Check.** At pH 0, 1 and 7 the Fig. 5a traces stay within a few mV. At pH 4 there are saw-tooth excursions of about 40 mV for about 10 h, put down to hydrogen bubbles on the RHE without a test or a marked time of removal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** A repeat with the bubble events logged, or a third electrode.
- **Summary:** Stable in three traces; 40 mV excursions in the fourth

### E-03: Identical to saturated-KCl Ag/AgCl, superior stability

**Claim (verbatim).** "the custom reference electrode functioned identically to standard Ag/AgCl references in saturated KCl solution yet provided superior thermal and environmental stability" (p13)

**Internal evidence.** Fig. 5 contains only the LiCl electrode against RHE. p5 says it was compared with a standard saturated Ag/AgCl electrode, but no such data appear in the paper or SI. A linear pH response cannot show identity with, or superiority to, another electrode.

**Literature.** None.

**Alternatives.** Any pH-independent electrode gives the same linear response against RHE.

**Standard practice.** Side-by-side data under the same conditions (P-4).

**Strongest reading.** The electrode's response against RHE is linear in pH.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p5, p13, Fig. 5
- **Would settle it:** Show the side-by-side OCP and drift data for both electrodes.
- **Summary:** The comparison is asserted and its data are not shown

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
