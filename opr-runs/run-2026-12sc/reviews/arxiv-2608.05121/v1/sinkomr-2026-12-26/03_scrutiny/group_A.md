# Group A: Module design

### A-01: Absorption of the tiles at 350 GHz

**Claim (verbatim).** "The design and physical properties of these tiles indicate they should maintain adequate absorption properties for the 350 GHz band" (Sec. 2.1, p. 4)

**Internal evidence.** No measurement or simulation of the tiles at 350 GHz is shown.

**Literature.** The cited absorber paper [C-003] reports measurements at 90-170 GHz and says its tiles are designed for 90-270 GHz; its simulations suggest scattering at most at the percent level near 300 GHz. It does not test 350 GHz.

**Alternatives.** Higher-frequency scattering from the injection-moulded pyramids or a change of the material's dielectric function; neither is excluded here.

**Standard practice.** Stray-light materials are normally verified in band or their extrapolation simulated (P-12). Optional for an instrument status paper.

**Strongest reading.** The design gives a reasonable expectation; adequacy at 350 GHz is not shown. The paper's own wording ("should") is hedged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; C-003
- **Would settle it:** A reflectance or scattering measurement of the tiles at 330-375 GHz, or a full-wave simulation there.
- **Summary:** The cited work measures 90-170 GHz and designs for 90-270 GHz; 350 GHz is an extrapolation.

### A-02: Attenuator placement

**Claim (verbatim).** "The input chains also feature 10 dB attenuators mounted at 4 K, 6 dB attenuators at 1 K, and 6 dB attenuators at 100 mK." (Sec. 2.2, p. 5)

**Internal evidence.** Fig. 3 draws the input chain from 300 K (right) to the array (left) with "-6 dB" at the 4 K plate, "-6 dB" at 1 K and "-10 dB" at 100 mK. The sentence gives 10 dB at 4 K and 6 dB at 100 mK. The two cannot both be right.

**Literature.** None needed.

**Alternatives.** A drawing error in Fig. 3 is the likeliest (the larger attenuator is usually placed at the warmer stage, which favours the text), but the paper does not allow this to be decided.

**Standard practice.** Text and schematic should agree (P-3). The values set drive power at the detectors and input-noise filtering.

**Strongest reading.** The chain carries 22 dB of cold attenuation in either version; the placement is undetermined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 4
- **Would settle it:** A statement of the as-built attenuator at each stage, with the figure or the sentence corrected.
- **Summary:** Fig. 3 shows 10 dB at 100 mK and 6 dB at 4 K, the reverse of the text.

### A-03: Array construction

**Check.** Table 2 uses 3448 per array. A companion check of the next sentence: c/(4 × 3.42 × 350 GHz) = 62.6 µm, matching the stated 63 µm quarter-wave backshort.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; Table 2
- **Summary:** Consistent with Table 2 and the stated design; the 63 µm device layer matches a quarter wave in Si.

### A-04: Detector count

**Claim (verbatim).** "a broadband camera that will field more than 10,000 microwave kinetic inductance detectors (KIDs) across three detector arrays" (Abstract; Sec. 1)

**Internal evidence.** 3 × 3448 = 10,344 designed. Table 2: 9942 physically present before trimming and 9907 after. So "more than 10,000" holds for the design, not for the hardware as measured. The introduction's "approximately 10,000" is accurate. Not marked headline: no conclusion rests on the count exceeding 10,000.

**Literature.** None needed.

**Alternatives.** "Field" may mean designed channels.

**Standard practice.** State designed and functional counts separately.

**Strongest reading.** About 10,000 detectors: 10,344 designed, 9907 physically intact.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, p. 5
- **Would settle it:** The as-deployed count of working resonators per array.
- **Summary:** 10,344 are designed, but Table 2 gives 9907 physically present after trimming, below 10,000.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
