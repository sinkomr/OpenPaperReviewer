# Phase 3: Group D, Operating haloscope

### D-01: stable QL and coupling

**Check.** Plotted values agree; β reaches about 1.90, slightly above the 1.88 quoted in Methods (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Fig. 3b shows QL 1.47 to 1.55e5 and smooth coupling over the band.

### D-02: run-averaged Q0

**Check.** 1.51 × 10^5 × 2.70 = 4.08 × 10^5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 3; Fig. 3b
- **Summary:** QL(1 + β) with the plotted values gives 4.1e5.

### D-03: cause of Q reduction with rod

**Claim (verbatim).** "This expected reduction from the empty-cavity baseline ... is primarily attributed to electric field concentration interacting with the normal-conducting boundaries of the rod insertion port." (Results, p. 10)

**Internal evidence.** Q0 drops from 5.0 × 10^5 to 4.05 × 10^5, an added 1/Q of 4.7 × 10^-7. No participation calculation or measurement with a modified port is shown.

**Alternatives.** Loss in the antenna or rod holder, leakage through the aperture, rod-surface contamination, cooldown-to-cooldown change.

**Standard practice.** A simulated loss participation for the port would be enough (P-5).

**Strongest reading.** Inserting the tuning assembly lowers Q0 by about 20%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 10; Fig. 3a
- **Would settle it:** An eigenmode loss budget with the port surfaces at their measured resistivity.
- **Summary:** The attribution to the rod port is not tested by simulation or measurement.

### D-04: cold cavity

**Check.** Reported thermometer values; sensor placement and calibration are not described. The causal role of etching is not tested and is not needed for the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 3; Fig. 3c
- **Summary:** Table 3 and Fig. 3c give 43 to 45 mK with the mixing chamber at 21 mK.

### D-05: system noise temperature

**Claim (verbatim).** "we confirmed a stable system noise temperature of Tsys ≈ 175–185 mK across the entire tuning range" (Results, p. 11; Abstract)

**Internal evidence.** Table 3 gives 175, 185 and 175 mK. Eq. (14): 65 mK (cavity at 45 mK, recomputed as 65.6) + 100 mK (JPA) + under 15 mK = up to about 180 mK.

**Literature.** The same receiver class gave 204 ± 16 mK with a warmer cavity (59 mK) [C-001]. The method paper [27] has a published correction whose content was not read.

**Alternatives.** An error in the noise-source temperature or the transmission ηc would shift the value; the Y-factor and spectrum-comparison steps are chained, not independent.

**Standard practice.** An uncertainty belongs on the headline value (P-2, P-3); the 3% in the limit budget is smaller than the 8% of [C-001].

**Strongest reading.** Tsys of about 180 mK, with an unstated uncertainty probably near 10%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 17–18; Table 3; C-001
- **Summary:** The value follows an established two-step method and matches a simple noise budget, though no uncertainty is given.

### D-06: fivefold loaded Q over copper

**Claim (verbatim).** "this system achieved a 180 mK noise temperature and a fivefold loaded-quality factor enhancement over the copper reference" (Abstract)

**Internal evidence.** The loaded ratio is 5.0; the unloaded ratio 4.6.

**Literature.** The copper search used Q0 of 90,000 and 86,000 and notes that its Q had degraded through oxidation [C-001].

**Alternatives.** A fresh copper surface or a matched geometry would give a somewhat smaller ratio. The two cavities differ in volume (1.12 and 1.50 L) and tuner.

**Standard practice.** A same-geometry copper twin would isolate the material (optional for the claim as worded).

**Strongest reading.** The claim as written, a comparison with that reference cavity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 4; Fig. 3b; C-001
- **Summary:** 1.50e5 over 3.0e4 is five, against the cited 2020 copper cavity.

### D-07: sapphire loss subdominant

**Check.** No participation factor is given; with a typical cryogenic sapphire tan δ of 10^-7 or less (recalled, not sourced) and partial filling, the contribution is well below 4.7 × 10^-7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Results p. 10
- **Summary:** Sapphire's cryogenic loss tangent is very small compared with the added 1/Q of order 1e-7.

## Group D summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
