# Phase 3, group E: context and significance

### E-01: Prior systems about 1 Hz or lower

**Check.** For the systems in Fig. 1: [2] cycle periods of 57 s and 25 s [C-002]; [6] 1.6 Hz at 258 °C [C-006]; [8] 1 Hz [C-008]. [5] and [7] could not be checked for frequency. "Approximately 1 Hz" covers these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Checked points are at or near 1 Hz or below.

### E-02: Passive systems need tens of K

**Check.** [5] quotes 3 µW at 79.5 K [C-005]; [6] 258 K [C-006]. Both abstracts. Fig. 1 places [5] near 48 K, which the abstract does not show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Abstracts of the cited passive devices report large ΔT.

### E-03: High-frequency operation not yet demonstrated

**Check.** Searches in this run found models and concepts (including [4]) but no experiment with a steady source at high cycling frequency; the search was not exhaustive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No counter-example found in a limited search.

### E-04: Fig. 1 places this work at 5 K and ~110 Hz

**Claim (verbatim).** "Comparison of thermal cycling frequency and temperature difference between the heat source and sink for previously reported pyroelectric energy-harvesting systems [2], [5]–[8] and this work." (Fig. 1 caption)

**Internal evidence.** The "This work" star sits at ΔT ≈ 5 K and f ≈ 110 Hz. The 5 K data are at 5 Hz (Fig. 4b) and the 110 Hz data at 30 K (Fig. 4c). No measurement at 5 K and 110 Hz is reported.

**Literature.** Prior points checked where possible: [2], [6], [8] [C-002, C-006, C-008].

**Alternatives.** Not applicable.

**Standard practice.** Plot only measured operating points (P-9).

**Strongest reading.** Separate points at (5 K, 5 Hz) and (30 K, up to the frequency C-01 supports), both still favourable in ΔT and f against the plotted systems.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1, Fig. 4b, 4c
- **Would settle it:** Replot measured points, or measure at 5 K and 110 Hz.
- **Summary:** The plotted operating point combines two separate conditions.

### E-05: Demonstrates pyroelectric energy harvesting

**Claim (verbatim).** "This study demonstrates pyroelectric energy harvesting from a steady heat source using active piezoelectric thermal switching" (Abstract)

**Internal evidence.** Only current amplitudes are reported. No load, voltage, power, energy per cycle or drive consumption is given.

**Literature.** Sebald et al. compare pyroelectric with thermoelectric harvesting by efficiency and output power [C-014, abstract]. That a harvesting demonstration should show power is this review's judgement.

**Alternatives.** Not applicable.

**Standard practice.** Power into a stated load and drive power (P-13). Estimate (speculative inputs): with I = 30 nA at 10 Hz and an assumed source capacitance of 9 nF, the matched-resistor average I²/(4ωC) is about 0.4 nW; dielectric loss in an assumed 40 nF drive capacitor at 15 V amplitude and tanδ 0.02, πfCV²tanδ, is about 6 µW.

**Strongest reading.** Pyroelectric current generation from a steady source by active contact switching.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-014
- **Would settle it:** Measure power into a matched load and the electrical power drawn by the drive.
- **Summary:** Current generation is shown; harvested power or energy is not.

### E-06: Thermoelectric power scales as ΔT²

**Check.** Matched-load power is (SΔT)²/4R; [1] reports power per square of temperature difference [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard result, consistent with [1].

### E-07: Power rises with frequency at fixed energy per cycle

**Check.** P = W·f by definition. The premise of fixed energy per cycle does not hold for this device above a few hertz, which the sentence does not claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the definition of average power.

### E-08: New route and design guideline

**Claim (verbatim).** "These results open a new route for recovering low-grade heat using actively controlled pyroelectric MEMS and provide a design guideline for further increasing the operating frequency and output power." (Conclusions)

**Internal evidence.** The guideline is qualitative: improve the contact. Output power is not measured.

**Literature.** [4] describes a "resonantly driven" pyroelectric bimorph cantilever for rapid temperature cycling, with modelling and fabrication [C-004, abstract]. The abstract does not say what drives it, and the paper cites [4] among passive approaches. Piezoelectric drive by the converting film is the distinct element.

**Alternatives.** Not applicable.

**Standard practice.** The difference from [4] is worth stating.

**Strongest reading.** An actively driven cantilever variant of an earlier concept, with a qualitative guideline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusions; C-004
- **Would settle it:** State the difference from [4] and give a quantitative guideline.
- **Summary:** Guideline is qualitative and rests on D-04; output power is unmeasured; an earlier cantilever concept exists.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
