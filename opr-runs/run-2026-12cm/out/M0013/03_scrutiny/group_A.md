# Group A: Platform, electrostatics and contacts

### A-01: Dual-gate soft stack

**Check.** Fig. 2A and the device data show that a dual-gated CNT transistor was made. The process is described only as a list of materials; no thicknesses, recipes or patterning steps are given. The CET value is judged under A-02. (P-1)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2A
- **Would settle it:** A Methods section with the process flow and layer thicknesses.
- **Summary:** Dual-gate devices are evidenced; the process cannot be reproduced from the text.

### A-02: CET of 18.3 nm

**Claim (verbatim).** "We determine CET directly from C-V measurements, which capture all capacitive contributions ... This design achieves CET of 18.3 nm" (p. 4)

**Internal evidence.** No C–V curve, capacitor area, frequency or uncertainty appears anywhere. The value enters the mobility and the intrinsic-delay benchmarks. 'CET < 18.3 nm' (p. 3) and 'CET of 18.3 nm' (p. 4) differ in wording.

**Literature.** None needed.

**Alternatives.** Parasitic overlap capacitance or frequency dispersion in an elastomer dielectric could change the value; nothing shown excludes either.

**Standard practice.** A C–V plot with frequency dependence is normal when CET is a benchmarked quantity. (P-1, P-2)

**Strongest reading.** A CET near 18 nm is plausible (areal capacitance 3.9ε0/18.3 nm = 0.19 µF/cm²) but not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** C–V data for single- and dual-gate capacitors over frequency.
- **Summary:** The C–V measurement said to give CET is not shown.

### A-03: No earlier EOT below 60 nm

**Claim (verbatim).** "None of the previously reported dielectric stacks achieved EOT values < 60 nm." (p. 4)

**Internal evidence.** Asserted; the 60 nm figure is an estimate for ~300 nm NBR.

**Literature.** The abstract of [21] [C-002] reports a high-permittivity trilayer dielectric with a low subthreshold swing and low operating voltage, but gives no thickness or capacitance, so it neither confirms nor refutes the statement.

**Alternatives.** 'None' covers all stretchable dielectrics; an ion-gel or thinner stack would be a counterexample.

**Standard practice.** A table of prior capacitances would support it. (P-5)

**Strongest reading.** The NBR stacks cited are stated to be near 60 nm EOT.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4; C-002
- **Would settle it:** Areal capacitance of each prior stretchable dielectric, including [21].
- **Summary:** The full text needed to check the universal statement was not read.

### A-04: Channel-resistance-dominated down to submicron

**Claim (verbatim).** "thereby fully unlocking the power of submicron scaling ... our transistors are shifted from a contact-resistance-dominated to a channel-resistance-dominated regime, fully unlocking the channel scaling power down to submicron" (p. 2; Abstract)

**Internal evidence.** Fig. 2E (Vov −3 V) covers Lch 2–20 µm only. With dual gating, 2RcW ≈ 0.07 MΩ·µm and RchW ≈ 0.21 MΩ·µm at 2 µm, so contacts are about 25 % of the total there. The slope of RchW between 2 and 20 µm is (1.79 − 0.21)/18 = 0.088 MΩ·µm per µm. At 0.7 µm this gives RchW ≈ 0.06 MΩ·µm if proportional to length, or ≈0.10 MΩ·µm if extrapolated linearly from the 2 µm point, against 2RcW ≈ 0.07 MΩ·µm: the contact share is roughly 40–55 %. The devices that carry the RF claim are 0.7 µm long. 'Fully unlocking' also fails on the paper's mobility, which drops from ≈19 at 2 µm to 13.4 cm²/V·s at 1 µm (Fig. 2I).

**Literature.** Reporting guidelines ask that TLM lengths range from contact-resistance-dominated to channel-resistance-dominated devices [C-006]; with dual gating no measured length is contact-dominated.

**Alternatives.** On-current rising with 1/L (Fig. 2G) happens with contacts at half the total too.

**Standard practice.** No TLM point at or below 1 µm (P-10). (P-6, P-10)

**Strongest reading.** Dual gating lowers Rc strongly and channel resistance dominates for Lch ≥ 2 µm; at 0.7 µm contacts and channel are comparable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E, Fig. 2I
- **Would settle it:** TLM including 0.5–1 µm channels at the RF bias.
- **Summary:** Shown for Lch ≥ 2 µm; at 0.7 µm contacts are about 40–55 % of the resistance.

### A-05: Dual gating lowers both resistances

**Check.** Fig. 2E shows, at every length, lower RchW and 2RcW for dual gating than for either single gate (at 2 µm, 2RcW 0.07 against 0.49 and 0.33 MΩ·µm). No uncertainties or device numbers are given for the fits, but the differences are large. Rc falls more than Rch, as the text says. (P-3, P-10)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2E
- **Summary:** The effect is large and visible in the TLM data.

### A-06: Effective contact resistance below 36 kΩ·µm

**Claim (verbatim).** "the effective contact resistance is substantially reduced for the dual-gate structure to below 36 kΩ·µm at an overdrive voltage of 4 V" (p. 4)

**Internal evidence.** Fig. 2E is labelled Vov = −3 V, not 4 V. There 2RcW ≈ 0.07 MΩ·µm, i.e. RcW ≈ 35 ± 10 kΩ·µm, consistent with the quoted number. The 4 V data are not shown and no fit uncertainty is given.

**Literature.** None needed.

**Alternatives.** A TLM intercept that is small compared with the long-channel resistance is poorly constrained.

**Standard practice.** An intercept with uncertainty is expected. (P-2, P-10)

**Strongest reading.** Rc of a few tens of kΩ·µm at Vov 3–4 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E
- **Would settle it:** The 4 V TLM fit with its uncertainty.
- **Summary:** The figure is at 3 V while the text quotes 4 V; no uncertainty.

### A-07: Contact resistance ten times better than [15]

**Claim (verbatim).** "representing more than an order-of-magnitude improvement over prior report on bottom-gate structure (15)" (p. 4)

**Internal evidence.** No value for [15] is quoted.

**Literature.** Only the abstract of [15] was read [C-001]; it gives no contact resistance. The record carries an Author Correction [C-005] whose content was not read.

**Alternatives.** The comparison may be between different overdrive voltages.

**Standard practice.** Quote both values with their bias. (P-6)

**Strongest reading.** The paper's own bottom-gate RcW at 2 µm (≈245 kΩ·µm) is about 7 times its dual-gate value.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4; C-001
- **Would settle it:** The Rc and overdrive reported in [15].
- **Summary:** The comparison value is not given and the source text was not accessible.

### A-08: Mechanism: electrostatic contact doping

**Claim (verbatim).** "We attribute it to a reduced parasitic resistance due to better electrostatic control by dual-gate allowing fringe field extending more into contact regions." (p. 4; also p. 3 (electrostatic contact doping, reduced Schottky barriers))

**Internal evidence.** No simulation, temperature dependence, overlap-length series or spacer variation is shown. The text gives two descriptions (fringe-field parasitic resistance; Schottky-barrier reduction).

**Literature.** None needed.

**Alternatives.** With a top gate over the contacts, more gated charge in the CNT network under the electrodes, a change of current-transfer length, or a threshold shift between configurations (so that equal Vov is not equal charge) would also lower the intercept.

**Standard practice.** A field simulation or an overlap series would test it. (P-3)

**Strongest reading.** The dual-gate configuration lowers the TLM intercept; the cause is a plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2E
- **Would settle it:** Electrostatic simulation plus devices with varied top-gate/contact overlap.
- **Summary:** The mechanism is proposed, not tested.

### A-09: 700,000 transistors per cm²

**Claim (verbatim).** "supports sub-micrometer channel lengths, enabling high-performance, high-density (700,000 transistors cm-2) intrinsically stretchable ICs" (p. 3)

**Internal evidence.** No layout, array or circuit at this density is shown. 700,000 cm⁻² is 143 µm² per transistor, while the quoted 3,600 µm² four-transistor inverter is 900 µm² per transistor (≈110,000 cm⁻²). The RO of Fig. 3J is visibly larger still (scale bar 200 µm). The 4-inch wafer with 'more than 3 million devices' corresponds to about 4×10⁴ cm⁻² averaged over 81 cm².

**Literature.** [15] reports 100,000 cm⁻² including interconnects [C-001].

**Alternatives.** A single-transistor tiling without interconnects could reach the number.

**Standard practice.** State what layout defines the density and show it. (P-6)

**Strongest reading.** Sub-micrometre channels are made; this density is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 6, Fig. 3J; C-001
- **Would settle it:** An image and layout of an array at that density with working devices.
- **Summary:** Nothing shown reaches the stated density.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
