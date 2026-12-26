# Group A: Specimens, context and cited inputs

### A-01: Filtered 4D acquisition

**Check.** Fig. 1A, the photograph, Table 1 (six filtered and more scans, 512 × 512, 33.3 µs) and the count ratios show the acquisition. The deposited record holds two filtered raw scans [C-005].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1, Table 1; C-005
- **Summary:** Methods, ray diagram and ten scans show filtered 4D acquisition at 33.3 µs per pattern.

### A-02: Film thickness

**Check.** Recomputed from Table 1: 11.0/16.6 = 0.663 and 10.4/16.0 = 0.650, so t/λ = 0.41–0.43. With λ = 113.0 ± 5.9 nm for polystyrene at 200 keV [C-001], t = 46–49 nm. The paper states at least 20% uncertainty and the sign of each bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; C-001
- **Summary:** −ln(2/3)×113 nm ≈ 46 nm, with a stated ≥20% uncertainty.

### A-03: With λ = 100 nm the lost fraction runs from 33% to 63%, not

**Claim (verbatim).** "The inelastic mean free path of a polymer at typical TEM operating voltages is about 100 nm (Chou & Libera, 2003), so a third to a half of the electrons transmitted by a film of 40–100 nm have lost energy" (Introduction, p. 2)

**Internal evidence.** The fraction that lost energy is 1 − exp(−t/λ). With λ = 100 nm: t = 40 nm gives 0.33; t = 100 nm gives 0.63. With λ = 113 nm: 0.30 to 0.59. The upper end is about two thirds, not a half, for the paper's own λ.

**Literature.** The mean free path matches the source abstract: 78.1 nm (120 keV) and 113.0 nm (200 keV) for polystyrene [C-001].

**Alternatives.** None: this is arithmetic.

**Standard practice.** P-2: a derived number should follow from its inputs.

**Strongest reading.** A third to about two thirds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction, p. 2; C-001
- **Would settle it:** Correct the range.
- **Summary:** With λ = 100 nm the lost fraction runs from 33% to 63%, not to a half.

### A-04: Critical dose

**Check.** Cited work [C-002]: P3HT π–π and lamellar reflections vanish between about 5 and 15 e⁻ Å⁻², and (100) ordering is noted as more beam sensitive than π–π. Its supplementary table was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** The source gives 5–15 e⁻ Å⁻² and notes that (100) order is more beam sensitive than π–π.

### A-05: The source abstract reports analytical and simulated

**Claim (verbatim).** "Zero-loss filtering removes them and has improved low-dose cryogenic 4D-STEM of thick biological crystals (Houben et al., 2025)" (Introduction, p. 2)

**Internal evidence.** Only the citation supports it.

**Literature.** The abstract of [C-004] describes an analytical treatment and numerical, low-dose simulations, and states that energy-filtered recording significantly reduces the fluence needed for thicker samples. No experiment is mentioned. The publisher refused the full text (HTTP 403), so an experimental part cannot be excluded.

**Alternatives.** The full text may contain measurements.

**Standard practice.** The wording should match what the source did: predicted, or measured.

**Strongest reading.** Filtering is predicted to lower the fluence needed for thick cryogenic specimens.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** The source's full text.
- **Summary:** The source abstract reports analytical and simulated detection limits, which predict a gain from filtering; it mentions no experimental demonstration.

### A-06: Novelty of the quantification

**Check.** Asserted without a literature survey.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 2
- **Summary:** One web search found no prior filtered-versus-unfiltered 4D-STEM quantification on organic semiconductors.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
