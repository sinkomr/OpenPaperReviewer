# Group F: Gate voltage

### F-01: Calculated gate-induced band shift

**Claim (verbatim).** "The band components associated with the 1LG and 2LG constituents exhibit a pronounced relative shift under gate bias, which leads to a splitting of the corresponding vHS features." (p.9, Fig. 5d)

**Internal evidence.** Fig. 5d shows the colour-resolved bands and densities of states shifting at ±40 V.

**Literature.** Field tuning of twisted monolayer-bilayer bands is reported experimentally in [49] (C-008, abstract).

**Alternatives.** The size of the layer potential assigned to each gate voltage sets the shift and is not stated.

**Standard practice.** Screening model and parameters are unavailable.

**Strongest reading.** A relative shift within the stated model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 5d; C-008
- **Summary:** Visible in the calculated bands.

### F-02: Gate modulation

**Claim (verbatim).** "the extracted DoCP evolves from −0.9 to 0.5 as gate voltage is swept from −40 to +40 V" (Abstract; p.9, Fig. 5e-f1)

**Internal evidence.** This entry covers only substantial in situ modulation by the gate; mechanism is F-03 and reversibility F-04. Fig. 5f1 runs smoothly from about −0.9 to +0.5, and the intensity maps of Fig. 5e show the channels exchanging weight.

**Literature.** Not needed.

**Alternatives.** Leakage or drift would not normally give opposite intensity trends in the two channels.

**Standard practice.** One device, one energy (P-7).

**Strongest reading.** Substantial in situ modulation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5e-f1
- **Summary:** DoCP moves from about −0.9 to +0.5 with gate voltage. Judged here: substantial in situ modulation only.

### F-03: Mechanism of gate tuning

**Claim (verbatim).** "gate-induced interlayer potential redistribution enables substantial and reversible in situ modulation" (Abstract; p.9, Fig. 5d-f)

**Internal evidence.** The calculation is at 13.2° and 2.32 eV; the device is at 8.0° and 1.58 eV. The case was chosen for a similar zero-field DoCP, the quantity being compared (Fig. S9 unavailable). The curves share a rise but differ: experiment saturates near +0.5, the calculation peaks near +25 V and falls.

**Literature.** No outside source settles it.

**Alternatives.** A single back gate changes field and carrier density together (about 1e13 cm−2 at 40 V for 90 nm SiO2: n = 3.9 ε0 V/(d e) ≈ 9.6e12 cm−2). Doping can change broadening and resonance energies, and the stated model includes only a static potential.

**Standard practice.** Needs matched parameters and separation of field from density (P-11, P-12).

**Strongest reading.** Gating plausibly acts by shifting the 1LG and 2LG bands; the data do not isolate this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f, p.9
- **Would settle it:** Calculate at 8.0° and 1.58 eV with doping included, or use a dual-gated device to vary field and density independently.
- **Summary:** Calculation uses another angle and energy chosen to match, and doping is not separated from field.

### F-04: Reversibility of gate tuning

**Claim (verbatim).** "electric-field gating provides substantial and reversible in situ modulation" (Conclusion; Abstract)

**Internal evidence.** The text describes one sweep from −40 to +40 V. No hysteresis loop or cycling appears in the main text, and no supplementary item on it is referred to.

**Literature.** Not needed.

**Alternatives.** Graphene devices on SiO2 often show gate hysteresis (recollection, not verified here).

**Standard practice.** A return sweep is the direct test (P-12).

**Strongest reading.** Modulation with gate voltage; reversibility untested. The abstract's headline content is the modulation (F-02), so this qualifier is not marked headline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5e-f1, p.9
- **Would settle it:** Forward and backward sweeps, repeated, showing the DoCP returning.
- **Summary:** No return sweep or cycling is shown.

### F-05: Gate-induced frequency shift

**Claim (verbatim).** "The accompanying small phonon-frequency shift is consistent with gate-modified interlayer coupling through carrier doping.[50]" (p.9)

**Internal evidence.** Fig. 5e shows a shift below about 1 cm−1.

**Literature.** [50] (C-004, abstract) reports doping-enhanced interlayer coupling in 3R-MoS2 with an electric double layer. It is an analogy from another material.

**Alternatives.** Laser heating or strain under gate could also shift the mode.

**Standard practice.** Shift values are not given.

**Strongest reading.** A small shift occurs; its cause is suggested by analogy only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: p.9
- **Would settle it:** Quantify the shift and compare with a graphene estimate.
- **Summary:** Ref. [50] is on 3R-MoS2 with an ionic-liquid-type gate, not graphene.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: gate modulation split into F-02 (modulation), F-03 (mechanism) and F-04 (reversibility)
