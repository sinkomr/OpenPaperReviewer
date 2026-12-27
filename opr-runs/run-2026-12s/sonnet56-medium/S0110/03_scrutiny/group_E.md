# Phase 3: Group E

### E-01: CCR cooling capacity

**Claim (verbatim).** "the CCR (Oxford Instruments RDK-101D) provides a nominal cooling capacity of approximately 1-1.5 W at 4.2 K." (§3.2.4)

**Internal evidence.** No source or datasheet is given.

**Literature.** Recollection and web-search result summaries indicate that the RDK-101D is a Sumitomo (SHI) cold head rated at roughly 0.1–0.2 W at 4.2 K, but the specification pages could not be opened in this run [C-007, unverified].

**Alternatives.** Not applicable.

**Standard practice.** Quote the cold-head and system specification (P-10).

**Strongest reading.** No capacity value is established by the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §3.2.4; C-007
- **Would settle it:** The manufacturer's load map for the installed system.
- **Summary:** Unsourced, and likely about ten times too high (unverified).

### E-02: Better thermal coupling in the 14 T system

**Check.** Exchange-gas cooling in a VTI is a reasonable expectation, but no thermometry, gas pressure or thermal-resistance measurement is given, and the electrical data do not isolate it (D-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.2.4, Fig. 5
- **Would settle it:** Measured sample temperature rise against power in both mounts.
- **Summary:** Better coupling is assumed from the schematic, not measured.

### E-03: Faster equilibration with convection

**Check.** Fig. 6 curves show the faster rise with convection within the model as run. Geometry, boundary temperatures and fluid properties are not stated, so it is not reproducible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** The plotted curves show it.

### E-04: Simulations link transport to thermal pathway

**Claim (verbatim).** "The thermal simulations further reproduce the distinct equilibration dynamics of the two cooling configurations, linking the transport response to the thermalization pathway rather than to nominal cooling capacity alone." (Conclusion)

**Internal evidence.** The model uses room-temperature constants, temperatures in °C rising from 0 to about 22 °C, no Joule source, unspecified fluid, and no transport quantity. No experimental equilibration time is reported to "reproduce". The text itself calls it qualitative and says it does not model helium flow. Estimate with the paper's constants: tape resistance d/(kA) = 2×10⁻⁴/(0.12 × 2.4×10⁻⁵) ≈ 69 K/W; copper holder (4 cm × 4 cm × 1 mm) heat capacity 8933 × 385 × 1.6×10⁻⁶ ≈ 5.5 J/K; product ≈ 380 s. The minute scale of Fig. 6 can therefore come from the room-temperature holder; the Si alone (≈ 0.020 J/K) would settle in ≈ 1.4 s. The paper states the model is qualitative, has no Joule source and omits helium flow, but the Conclusion still uses it to link transport to the thermal pathway.

**Literature.** Heat capacity and conductivity of these materials change by large factors between 300 K and 4 K (textbook knowledge, not verified here).

**Alternatives.** Any added heat path speeds equilibration in such a model.

**Standard practice.** Low-temperature properties and a P = IV source (P-18).

**Strongest reading.** Adding a convective path in a room-temperature model speeds equilibration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.2.5, Fig. 6
- **Would settle it:** A model at 4 K with measured dissipation, compared with a measured thermal time constant.
- **Summary:** A room-temperature, source-free model cannot connect to the 4 K transport data.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
