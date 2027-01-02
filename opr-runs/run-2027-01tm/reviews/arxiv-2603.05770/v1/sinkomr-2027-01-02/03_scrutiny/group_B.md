# Group B: Fixed-bias transport

### B-01: Control films are FM with PMA

**Check.** Fig. 3(a,b) show hysteretic loops saturating near ±250 and ±50 Ω. The measurement temperature is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,b)
- **Summary:** Both films show hysteretic anomalous Hall loops in perpendicular field.

### B-02: AHE vanishes below 12 nm

**Check.** The thinnest InMnAs control in Table 1 and Fig. 3 is 12 nm, which shows an AHE. The decrease from 25 to 12 nm is shown; disappearance below 12 nm is not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 3(b)
- **Would settle it:** Hall data of an InMnAs film thinner than 12 nm.
- **Summary:** No control film thinner than 12 nm is shown or listed.

### B-03: Carrier types

**Check.** S3: slope about -3.2 Ω/T gives n = 1/(3.2 x 1.6e-19) = 2.0e18 m^-2 = 2.0e14 cm^-2, matching 1.86e14. S2: about +10 Ω/T gives 6e13 cm^-2. For S1 the ordinary slope (about 4 Ω/T expected) is invisible on a ±250 Ω scale, so its value carries an unstated uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); paper: Table 1
- **Summary:** The S3 slope reproduces the electron density; hole-film slopes have the stated sign.

### B-04: Order of magnitude above optimized films

**Check.** S3 has 1.86e14 cm^-2. The paper's own benchmark is about 1e12 cm^-2 (p. 3), and [30] reports as-grown 0.65-2.4e12 cm^-2 [C-006]. Ratio: 80 to 290. The paper's use of the high density is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; paper: p. 3; C-006
- **Would settle it:** A corrected ratio or a matched benchmark.
- **Summary:** The ratio is about two orders of magnitude, not one.

### B-05: Current flows in Cd3As2

**Claim (verbatim).** "In these heterostructures, the magnitude of ρxx is on the order of that found in S3, supporting the assumption that the current preferentially flows through the Cd3 As2 layer." (p. 8)

**Internal evidence.** Zero-field ρxx: S1 4900, S2 2050, S3 572, S4 576, S5 342, S6 140 Ω. Parallel S3 and S2 would give 1/(1/572 + 1/2050) = 447 Ω, three times the S6 value.

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** An extra conducting channel: the 125 nm GaSb buffer (no buffer-only control is shown), interfacial charge transfer, or different Cd3As2 growth on InMnAs.

**Standard practice.** A buffer-only control or multi-carrier analysis.

**Strongest reading.** The InMnAs layer alone carries a small share of the current; which layer or interface carries the rest is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c,f)
- **Would settle it:** Transport on the bare GaSb/GaAs buffer.
- **Summary:** InMnAs shunting is small, but S6 conducts far better than its two layers in parallel.

### B-06: AHE falls with InMnAs thickness

**Check.** The three panels show the stated trend. The device made from S6 behaves differently (C-03, C-04): S6-F shows the largest AHE of any gated device, about 20 Ω half-amplitude at -6 V, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d-f)
- **Summary:** S4, S5 and S6 show roughly 27, 6 and 0 Ω anomalous Hall signals.

### B-07: Hall conductance more than doubles

**Claim (verbatim).** "we find that the AHE amplitude in the heterostructures is more than twice as large compared to the sum of corresponding σxy in the Cd3 As2 and In1−x Mnx As epilayers" (p. 8)

**Internal evidence.** Estimate σxy ≈ ρxy/ρxx² (valid for ρxy much smaller than ρxx). S1: 250/4900² = 1.0e-5 S. S2: 47/2050² = 1.1e-5 S. S4: 27/576² = 8.1e-5 S, about 8 times S1 (S3 has no AHE). S5: 6/342² = 5.1e-5 S, about 5 times S2, used as a proxy because no 17 nm control exists. S6: no AHE visible.

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** The InMnAs grown under Cd3As2 may differ from the control films (hole density after charge transfer, interdiffusion, anneal during overgrowth); a proximity AHE in Cd3As2 is another. Neither is tested.

**Standard practice.** A matched-thickness control for each heterostructure and σxy with uncertainties.

**Strongest reading.** S4 and probably S5 show a larger anomalous Hall conductance than the separate films; S6 does not. The paper says on the same page that the AHE "eventually disappears in S6" (p. 8), so the sentence is about S4 and S5; what is left is a missing matched control and analysis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** The SI analysis with a 17 nm InMnAs control.
- **Summary:** Holds for S4 and roughly S5 from Fig. 3; S6 shows no AHE, as the paper says, and the analysis itself is missing.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07
- Registry changes made in this phase: none
