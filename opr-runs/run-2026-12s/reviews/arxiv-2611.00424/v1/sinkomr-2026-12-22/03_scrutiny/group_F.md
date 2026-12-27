# Phase 3: Group F, Significance and imported statements

### F-01: compatible low-budget route

**Claim (verbatim).** "Because RTA is a relatively low thermal budget and is a semiconductor fabrication compatible process, it offers a practical route to improve the quality of ALD-grown TiN" (Abstract)

**Analysis.** RTA is a standard front-end tool, and a 30 s anneal directly after TiN deposition can be used before temperature-sensitive layers. Back-end processing is usually held below about 450 °C [C-009]. At 400 °C the paper's gains are Tc +0.06 K (of +0.56), Rs -4 % (of -29 %), no RRR gain. The introduction (Sec. 1, p. 3) limits the use to 'immediately after TiN deposition or at thermally compatible intermediate stages', and Sec. 4 says 'after deposition'. With that condition, which the paper states, the claim holds; the temperature limit itself is not named, and for back-end interconnects the available gain would be small. No Si/TiN interface or stress check after 900 °C is reported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c; C-009
- **Summary:** A 30 s anneal right after deposition is a practical route, as the introduction qualifies; below about 450 °C the gains are small.

### F-02: applications

**Claim (verbatim).** "The short RTA treatment therefore offers a practical route for tailoring ALD-grown TiN after deposition for superconducting resonators, detectors, interconnects, and quantum circuits." (Sec. 4, p. 9)

**Analysis.** Tc and Rs are tuned. Microwave loss, which governs resonators and qubits, is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** RTA tunes Tc and sheet resistance, which such devices use; no device performance is claimed as measured.

### F-03: record Tc elsewhere

**Check.** Confirmed from the abstract [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The abstract of [14] states exactly this.

### F-04: Xue et al.

**Claim (verbatim).** "the incorporation of oxygen during growth results in elevated resistivity and a reduced T c of 2.53 K" (Sec. 1, p. 2)

**Analysis.** The abstract of [21] [C-005] reports Tc = 2.53 K and says oxygen-related bonding 'likely contributes' to higher resistivity and reduced Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Restore the hedge.
- **Summary:** The source suggests oxygen is a likely contributor; the paper states it as demonstrated.

### F-05: TiN Tc range

**Claim (verbatim).** "TiN can be easily characterized in standard sub-kelvin cryostats, having a transition temperature between 1 and 4 K" (Sec. 1, p. 2)

**Analysis.** The range suits many thin or off-stoichiometric films, not TiN in general; [14] [C-004] reports 5.3-5.7 K and [10] [C-010] 4.6 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1, p. 2; C-004
- **Would settle it:** Say 'thin ALD films typically'.
- **Summary:** The paper's own next paragraph cites a TiN Tc of 5.7 K.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
