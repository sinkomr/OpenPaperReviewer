# Phase 3: Group F, Wafer B results

### F-01: Wafer A inhomogeneity not caused by polishing

**Check.** Wafer B, polished the same way with another resist, shows no inner/outer separation in Figs. 17-18, and deposited RN values of 4.2 µm junctions from four chips agree to about 2% [C-004]. With Fig. 8 this locates the split in lithography. It rests on one wafer of each kind.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** With the same polishing and another resist the region split disappears.

### F-02: Linear scaling on wafer B

**Check.** Figs. 17-18 show tight proportionality. The quoted ±4 A/cm² and ±2 Ω µm² again omit the Δw uncertainty (±43 and ±28 nm, which is several percent in area at small sizes). Deposited RN agrees with Fig. 18 only if a sense resistor near 100 Ω, not the stated 1094 Ω, is used for about 30 of 38 wafer B files [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Points lie on the fitted lines from 1 to 4.2 µm.

### F-03: Width corrections of wafer B

**Check.** Fig. 17 and 18 area positions imply junctions larger than design by about 0.27-0.30 µm, consistent with the text. Wafer A corrections are negative, so the sign should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figure x positions match +0.27 and +0.30 µm; the positive sign is not said.

### F-04: Resistance ratio of wafer B

**Claim (verbatim).** "we notice a slight decrease in the resistance ratio (Rsg /RN = 31.2 ± 0.8)" (4.4, p.11)

**Internal evidence.** Fig. 19 holds 32 junctions; bins give about 11 below 30, a mean near 29.4 and a standard deviation near 3. The Gaussian covers only the peak and ±0.8 is its width. My analysis of deposited curves [C-004] (35 with a defined ratio) gives mean 28.6, median 30.8, 12 below 29, with the low values mostly on 1-2.4 µm junctions of several chips.

**Literature.** No citation needed.

**Alternatives.** A low-ratio population may indicate edge or local leakage.

**Standard practice.** P-11: quote median and spread, show the ratio against size and position.

**Strongest reading.** Most wafer B junctions have ratios near 31; a substantial minority are at 19-27.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 19; C-004
- **Would settle it:** Ratio versus width and chip.
- **Summary:** 31.2 is the peak of the main mode; about a third of junctions lie below 30, down to 22.

### F-05: Gap voltage of wafer B

**Check.** Fig. 20 is narrow and unimodal. Deposited curves give 2.752 ± 0.013 mV with a midpoint-of-step definition and 2.814 for wafer A, the same 0.04-0.06 mV decrease; the paper's definition is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Narrow distribution, reproduced up to the gap definition.

### F-06: Reasons for lower wafer B quality

**Check.** No Nb film stress, roughness or Tc for the wafer B run is shown, and oxidation time, resist and run date changed together. The paper says it assumes these reasons. Surface roughness does affect subgap leakage [C-012].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Trilayers oxidised 15 and 65 min in the same target state.
- **Summary:** Target ageing and thinner barrier are offered as assumptions with no film or control data.

### F-07: Vc 1.47 mV shows barrier consistency down to 1 µm²

**Claim (verbatim).** "an area-independent characteristic voltage value of Vc = 1.47 ± 0.02 mV, showing the consistency of the quality of the tunnel barrier down to junction areas of 1 µm2" (4.4, p.11)

**Internal evidence.** Vc = κ·Igap·RN is area-independent by construction (C-04). Deposited curves show lower Rsg/RN on several 1 µm junctions (about 20-30) that Vc does not register.

**Literature.** IcRN = 1.7 mV in the CMP-free baseline [C-001].

**Alternatives.** As for D-07.

**Standard practice.** P-16.

**Strongest reading.** κ·Igap·RN is 1.47 mV across sizes on wafer B.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p.11; C-004
- **Would settle it:** Independent Ic per size.
- **Summary:** Same built-in constancy as wafer A; also inconsistent with the Fig. 19 size-dependent leakage tail.

## Group F summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
