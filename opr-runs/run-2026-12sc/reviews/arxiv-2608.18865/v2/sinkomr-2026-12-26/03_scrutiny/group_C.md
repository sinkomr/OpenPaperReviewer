# Phase 3: Group C: Electrical transport

### C-01: onset temperatures

**Claim (verbatim).** "the onset of resistive transitions were observed at Tc = 245 K and Tc = 247 K in DACs 1 and 2 respectively" (§II.B, p. 6)

**Internal evidence.** Fig. 2 (cooling, 0.5–1 K/min) shows onsets consistent with 245 and 247 K (±1 K). Probe-1 hysteresis is 3.5–4.5 K; the 0.3 K-hysteresis probe 2 on DAC 2 falls on the probe-1 cooling curve (Fig. S7). Table I gives 246.3 and 246.6 K from warming on the other probe, without naming the criterion.

**Literature.** Consistent with 246–250 K for bulk LaH10 [C-001][C-004].

**Alternatives.** Thermal lag is measured and handled.

**Standard practice.** No uncertainty on Tc is quoted; thermometer calibration is not described.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, S7
- **Summary:** Onsets are visible and thermal lag was measured.

### C-02: superconductivity at 247 K

**Claim (verbatim).** "We provide confirmation of high-Tc superconductivity in LaH10±δ with highest Tc of 247 K at 176 GPa evidenced in electrical measurements." (Abstract, p. 1)

**Internal evidence.** DAC 2 drops by more than 10⁴ (≈1.34 Ω to a 74 µΩ noise floor) and stays zero to the lowest temperature in three contact pairs. The transition moves down about 15 K at 14 T in both cells (Figs. 3, S10). The La films before heating stay metallic with no transition (Fig. S6).

**Literature.** Agrees with independent bulk work [C-001][C-004].

**Alternatives.** A contact artefact or current redistribution would not give zero in every configuration together with a smooth field shift. A structural or metal–insulator transition would not.

**Standard practice.** No magnetic measurement; for a reproduction of a known superconductor, zero resistance and field suppression in two cells are the usual demonstration (P-21).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3, S9; C-001
- **Summary:** Zero resistance and field suppression in two cells reproduce the known result.

### C-03: residual resistance in DAC 1

**Check.** Fig. 2: about 1.29 Ω to about 0.045 Ω, a factor near 28. A series path through the surrounding LaH4 region is a reasonable reading of the map; Fig. S8(a) shows the residual depends strongly on contact pair, as expected for a spatial mixture.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S8(a)
- **Summary:** The drop recomputes and the residual varies with geometry.

### C-04: lower transition near 70 K

**Claim (verbatim).** "We therefore tentatively assign this lower transition to the I4/mmm phase, further supported by a recent study reporting a higher Tc for the P 63 /mmc phase, at around 160 K at 140 GPa [27]." (§II.B, p. 6)

**Internal evidence.** Percolation by LaH4, not by the isolated LaH9 regions, is a sound argument. Fig. S8(a) also shows steps near 200–230 K in several contact pairs and zero resistance only below about 50–80 K, depending on the pair; the higher steps are not discussed.

**Literature.** [27] reports about 160 K for a hexagonal La-sublattice phase it calls h-LaH10, at 140–150 GPa [C-009]. Kruglov et al., which the paper cites for other points, predict 87 K at 150 GPa and 67 K at 180 GPa for I4/mmm LaH4 [C-010], a more direct support that is not used.

**Alternatives.** A hydrogen-poor or disordered La–H region could also give a transition near 70 K; Drozdov et al. saw 70 K steps in hydrogen-deficient samples [C-003].

**Standard practice.** Diffraction from the current path fixes which phases connect, not their Tc.

**Strongest reading.** The assignment to I4/mmm LaH4 is plausible and matches a published prediction. The support offered (a higher Tc elsewhere) is indirect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8(a); C-009; C-010
- **Would settle it:** A sample of I4/mmm LaH4 alone, or field dependence and contact-resolved analysis of each step.
- **Summary:** Plausible but tentative; the argument given is indirect and higher steps in other contacts are not discussed.

### C-05: DAC 2 drop and width

**Check.** 1.34 Ω over the 74 µΩ noise is about 2×10⁴. Onset 247 K and zero below 235 K give 12 K, 4.9%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, S9
- **Summary:** Both numbers recompute from the figures.

### C-06: zero resistance in all DAC 2 configurations

**Check.** The three configurations shown reach noise level after both heating cycles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Summary:** Shown directly.

### C-07: noise floor

**Check.** Measured 64.3 and 74.3 µΩ against 60 µΩ (1.8 nV at 30 µA). The S9 caption reports non-Gaussian tails from the environment. The amplifier specification was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S9
- **Summary:** Measured noise is close to the stated instrumental value.

### C-08: copper benchmark

**Check.** R = ρl/wt with l/(wt) = 7.0×10⁵ m⁻¹ and ρ(Cu, 235 K) ≈ 1.3×10⁻⁸ Ω m gives 9.1 mΩ, 120 times 74 µΩ. The geometry of a five-contact film is approximate, but a factor of several would not change the conclusion. The paper states that below 35 K the floor exceeds copper's residual.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §II.B, Fig. S9(c)
- **Summary:** The estimate recomputes and its limit is stated.

### C-09: 125 µΩ offset

**Claim (verbatim).** "We therefore conclude that the finite resistance offset does not originate from the sample, but from imperfect rejection of the common-mode voltage associated with the current leads." (Fig. S10 caption, p. 36)

**Internal evidence.** 125 µΩ × 100 µA = 12.5 nV. At the stated 100 dB rejection this needs 1.25 mV common mode, or 12.5 Ω at 100 µA, below the 20 Ω per lead. The caption calls 12.5 nV the common-mode voltage; it is the differential error. Zero-field data with the resistance bridge at 30 µA show no such offset (Fig. 2).

**Literature.** The amplifier specification was not checked.

**Alternatives.** A real residual resistance is disfavoured by the bridge data, taken on the same contacts.

**Standard practice.** Current reversal through the other lead or a swapped contact pair would test it (P-9).

**Strongest reading.** The offset is of a size common-mode pickup could produce, and other data show zero on the same sample; the mechanism itself is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10 caption, Fig. 2
- **Would settle it:** Repeat with swapped current leads or a known series resistance.
- **Summary:** Order of magnitude is consistent but the mechanism was not tested, and 12.5 nV is mislabelled.

### C-10: agreement of Tc with literature and theory

**Check.** The inset points lie inside the bulk data of [2]; Errea et al. compute Tc for Fm3̄m LaH10 close to the measured values [C-011]. The criterion used for the inset is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset; C-001; C-011
- **Summary:** Values fall within published experiment and theory.

## Group C summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
