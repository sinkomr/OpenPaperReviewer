# Phase 3: Group F, Abstract, conclusions and framing

### F-01: Testing under AM0-equivalent illumination

**Claim (verbatim).** "thermal cycling stability of triple cation-based perovskite solar cells under simultaneous simulated low Earth orbit (LEO) stressors, including extreme temperatures (-150 °C to +150 °C), AM0-equivalent illumination, and vacuum" (Abstract)

**Internal evidence.** Temperature range, illumination and vacuum (1e-3 to 1e-4 mbar) are stated. The efficiencies of Table 2 are normalised to 85 mW/cm², not the AM0 137 mW/cm² (C-05), and the source spectrum is in Fig. S1, not supplied. The temperature axis of Fig. 4 has no sensor description.

**Literature.** AM0 irradiance [C-004].

**Alternatives.** Source shape AM0-like but intensity low.

**Standard practice.** Calibrated irradiance and device temperature (P-10).

**Strongest reading.** Devices were cycled nominally between -150 and +150 °C in rough vacuum under an AM0-like lamp whose stated efficiencies imply about 0.62 of AM0 power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; C-004
- **Would settle it:** Spectral irradiance at the sample plane.
- **Summary:** The implied irradiance is about 62 % of AM0, so 'AM0-equivalent' is not shown.

### F-02: Temperature coefficient cut to -0.06 %/°C

**Claim (verbatim).** "drastic reduction of temperature coefficient of efficiency (-0.4%/°C to -0.06%/°C)" (Abstract)

**Internal evidence.** -0.062 is the ethanol RV scan alone (FW: -0.135; control -0.37 to -0.39). Both are two-point slopes from one trace each that skip a 36 % dip (D-06).

**Alternatives.** Transient changes unrelated to temperature.

**Strongest reading.** In one trace each, PCE at the 150 °C point fell to 0.83-0.92 of its start for ethanol and 0.49-0.52 for control.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: p. 13; paper: Fig. 4a, b
- **Would settle it:** Reversible-range coefficients on several devices.
- **Summary:** Best scan of one trace; a two-point slope over a non-monotonic trace.

### F-03: Interface engineering improves in-situ resilience

**Claim (verbatim).** "selective solvent facilitated interface engineering is effective in enhancing in-situ thermal cycling resilience" (Abstract)

**Internal evidence.** Fig. 4a-c shows the ethanol and DMF devices losing less than the control during the cycle. One trace per group is shown, the device number is not stated, and the ethanol trace has an unexplained 36 % first-point dip.

**Alternatives.** Device-to-device variation, which in Fig. 3 spans several percent PCE absolute.

**Standard practice.** Several devices per group with spread (P-9).

**Strongest reading.** The washed devices shown held more of their initial PCE during one cycle than the control device shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c
- **Would settle it:** At least 5 devices per group cycled in one run, with spread.
- **Summary:** Seen in one trace per group; no replication is reported.

### F-04: Better recovery of about 85 %

**Claim (verbatim).** "better performance recovery (~85%)" (Abstract)

**Internal evidence.** After 48 h: control 83.9/82.0, ethanol 90.7/87.3, DMF 87.1/87.1 %. So '~85 %' matches no treated value well and the control is already 83 %. The advantage is 3-7 points, smaller than the 12-17 point scan and measurement discrepancies of D-02. One value per group and scan, with no device number.

**Alternatives.** Measurement scatter.

**Strongest reading.** In the values plotted, washed devices recovered to 87-91 %, the control to 82-84 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; p. 12
- **Would settle it:** Replicated retention with spread.
- **Summary:** A few points' advantage with no replicates, smaller than the paper's own discrepancies.

### F-05: Energetic alignment is a reason

**Claim (verbatim).** "unravelled the reasons as favourable energetic alignment" (Abstract)

**Internal evidence.** No measurement connects the level shifts of Fig. 1e to cycling behaviour. The levels are of bare SAMs; with perovskite on top the onsets coincide (Fig. 2c). VOC, which alignment would most affect, is unchanged before cycling, and the paper itself says the treatment does not shift alignment enough to affect VOC (p. 9). Its argument that alignment acts through extraction (p. 13) is not tested during cycling.

**Alternatives.** Wetting, coverage, residual solvent or device-to-device variation.

**Standard practice.** A series that varies alignment independently, or interface measurements on cycled stacks.

**Strongest reading.** Washing changes the measured SAM levels.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, 2c, 3d
- **Would settle it:** Correlate levels with cycling loss over many devices or SAMs.
- **Summary:** Level shifts are never linked to thermal-cycling behaviour.

### F-06: Strain relaxation is a reason

**Claim (verbatim).** "unravelled the reasons as favourable energetic alignment, conduciveness for residual strain relaxation" (Abstract (strain part))

**Internal evidence.** The XRD shifts offered as relaxation are rigid offsets, equal for all reflections and the substrate peak (B-02, E-02), and the sign argument is reversed for a symmetric scan. No other strain measurement exists.

**Literature.** [C-002, C-006].

**Alternatives.** Sample-height or zero offset.

**Standard practice.** sin²ψ or referenced XRD (P-11).

**Strongest reading.** No strain difference is shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02, E-02
- **Basis:** paper: Fig. 2a, 5a; C-002
- **Would settle it:** sin²ψ strain measurement before and after cycling.
- **Summary:** The paper's own diffraction patterns show offsets, not strain.

### F-07: Leakage suppressed by intact interface

**Claim (verbatim).** "suppression of leakage or shunt paths due to intact robust 2PACz/perovskite interface after the solvent wash" (Abstract)

**Internal evidence.** Immediately after cycling the ethanol device leaks about 10^4 times less than the control at -0.15 V (Fig. 6). After 48 h the two are within a factor of 2. The interface was not examined after cycling, so 'intact' is inferred from the current alone.

**Alternatives.** Top-contact or pinhole damage; differing devices.

**Standard practice.** Cross-section or depth profiling of cycled devices.

**Strongest reading.** The ethanol device showed less leakage than the others immediately after cycling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-c
- **Would settle it:** Replicated dark J-V plus interface imaging.
- **Summary:** Lower leakage holds at Post only; an intact interface was not observed.

### F-08: About 65 % after ten accelerated cycles

**Claim (verbatim).** "sustain an accelerated thermal stressing (temperature ramp rate of 30°C/min) of 10 cycles, still retaining ~65% of original PCE" (Introduction, p. 4; also p. 14 and Conclusion)

**Internal evidence.** The only evidence is Fig. S6, not supplied. Only ethanol devices were tested (p. 13), so even with the figure this test could not show that the washing is responsible.

**Standard practice.** Control devices in the same run (P-3).

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** Fig. S6 data with control devices alongside.
- **Summary:** Data not supplied, and no control was cycled.

### F-09: First study of this kind

**Claim (verbatim).** "this is the first study to investigate the thermal cycling stability of triple-cation perovskite solar cells across such an extended temperature range while simultaneously subjecting the devices to LEO-relevant environmental stressors" (p. 3)

**Internal evidence.** One web search found no prior study combining triple-cation devices, ±150 °C, vacuum and illumination. Cited studies cover narrower ranges or FAPbI3 [C-007, C-008, C-009]. A search cannot establish priority.

**Strongest reading.** No counterexample was found among the sources read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007; C-008; C-009
- **Would settle it:** A systematic literature search.
- **Summary:** Priority cannot be established from the material read.

### F-10: Thermal-expansion effects as cited

**Check.** The general statement is established [C-002]. The two cited works are about ion migration under light and bias [C-010, C-011], not thermal expansion, so the citations are misplaced.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-010; C-011
- **Summary:** Statement is sound; the citations attached to it do not address it.

### F-11: Data are accessible

**Claim (verbatim).** "The research data underpinning this publication can be accessed at [REF]" (Data accessibility, p. 20)

**Internal evidence.** The DOI returned HTTP 404 from doi.org on 2026-12-26, and the text still carries the placeholder '[REF]'. The record may be embargoed or not yet released. No methods section is given either.

**Strongest reading.** A repository identifier is printed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Data accessibility
- **Would settle it:** A resolving record holding J-V, XRD and cycling data.
- **Summary:** The data DOI did not resolve on the review date.

## Group F summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
