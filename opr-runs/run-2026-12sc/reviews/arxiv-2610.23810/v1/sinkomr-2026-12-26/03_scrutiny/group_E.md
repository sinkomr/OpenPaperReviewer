# Phase 3: Group E, Conclusions and implications

### E-01: No loss of gain-bandwidth

**Claim (verbatim).** "This provides a practical means of separating the signal from the idler and pump without sacrificing the original gain-bandwidth performance of TWPAs." (Sec. 5)

**Internal evidence.** Gain: 19.0 dB balanced against 17.4-18.3 dB single (retuned). Band: 1.4 GHz against 1.7 GHz, 82%. Sec. 3.2 states the hybrid limit; the conclusion drops it. The gain-bandwidth statement has no further consequence, hence Minor.

**Strongest reading.** No gain penalty in the band the hybrids cover.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2; paper: Figs. 2, 4, 7
- **Would settle it:** Use hybrids covering the full TWPA band.
- **Summary:** Gain is kept, but the usable band shrinks from 1.5-3.2 to 1.8-3.2 GHz with these hybrids.

### E-02: Practical approach

**Claim (verbatim).** "These results establish balanced TWPAs as a practical approach to broadband parametric amplification" (Abstract; Sec. 5)

**Internal evidence.** Gain and leakage are measured for one pair in one assembly (P-10). No noise temperature, saturation power, stability or repeat cooldown is reported.

**Literature.** Single-device KI-TWPA work that argues for usefulness measured noise as well as gain [C-005]; ref [16] listed experimental demonstration as future work [C-004].

**Alternatives.** Hybrid loss ahead of the TWPAs and noise entering the pump port could make the balanced device less useful than gain alone suggests.

**Strongest reading.** The layout works as a proof of concept for separating outputs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 3-5; C-004; C-005
- **Would settle it:** Measure added noise and 1 dB compression of the balanced assembly against a single TWPA.
- **Summary:** A proof of port separation in one device pair is shown; noise, compression, stability and repeatability are not measured.

### E-03: Low-noise amplification

**Claim (verbatim).** "These results establish the balanced TWPA as a practical route towards broadband, low-noise parametric amplification" (Sec. 5)

**Internal evidence.** No figure, number or calculation of added noise appears.

**Literature.** Low noise has been measured for single KI-TWPAs (for example 3.4 photons at 9.4 GHz in ref [4]) [C-005]; that does not carry over to a new passive network.

**Alternatives.** Insertion loss of the first hybrid adds noise before gain. In the ideal model the sum output also contains the idler-frequency field entering the Δ (pump) port, amplified by about G − 1, so noise on the pump line in 1.55-2.95 GHz must be filtered or cold-attenuated (derived here from Eqs. 8 and 39).

**Reply from the paper.** "Route towards" states a prospect. The sentence still says "these results" establish it, and no result bears on noise.

**Strongest reading.** The architecture is compatible in principle with low-noise operation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: whole paper, no noise measurement; C-005
- **Would settle it:** A Y-factor or shot-noise-thermometer noise measurement of the assembly.
- **Summary:** No noise quantity is measured or modelled for the balanced device.

### E-04: No complex filtering needed

**Claim (verbatim).** "enabling improved contamination free bandwidth and eliminating the need for complex filtering" (Abstract)

**Internal evidence.** -21 dB leaves about 0.8% of the pump; -14 dB leaves 4% of an image, -4 dB leaves 40%. Whether filtering can be dropped depends on the downstream budget, which is not analysed.

**Alternatives.** A spectral line 14 dB below a strong one would be indistinguishable from its image, so contamination is reduced, not eliminated.

**Strongest reading.** The layout reduces pump and image levels at the signal port and may ease filtering.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** State a downstream pump and image budget and show the assembly meets it without filters.
- **Summary:** Filtering demands are relaxed, but with pump at -21 dB and image near -14 dB (worst about -4 dB) neither is removed.

### E-05: Rejection over a 2:1 band

**Claim (verbatim).** "maintaining good pump and idler rejection levels across an approximately 2:1 bandwidth" (Sec. 4)

**Internal evidence.** 3.2/1.8 = 1.78. The pump is a single 4.75 GHz tone outside the signal band.

**Strongest reading.** Idler rejection over 1.8-3.2 GHz, pump rejection at the pump frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** Reword.
- **Summary:** The band is 1.78:1, and pump rejection was measured at one frequency only.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
