# Phase 3: Group D, Hall and anomalous Hall effect

### D-01: hole density of Co3SnInS2

**Check.** R0 = 4.3 µΩ cm / 9 T = 4.8 × 10^-9 m³/C, so n = 1/(R0 e) = 1.3 × 10^21 cm^-3 in a one-band reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c
- **Summary:** The slope in Fig. 3b reproduces 1.3 × 10^21 cm^-3.

### D-02: carrier density versus end members

**Claim (verbatim).** "This carrier concentration is similar to that of Co₃Sn₂S₂ (~10²¹ cm⁻³, hole-doped) but about one order of magnitude smaller than in Co₃In₂S₂" (Sec. 4A, p. 8)

**Internal evidence.** The Co3In2S2 part follows from Fig. S6: 9 T / (e × 3.5 × 10^-9 Ω m) = 1.6 × 10^22 cm^-3. No n for the paper's Co3Sn2S2 is derived, and Fig. S5 shows curved, two-band-like ρxy at 2 K.

**Literature.** Liu et al. give n_h ≈ 9.3 × 10^19 cm^-3, compensated by electrons [C-006]; Zhou et al. give p = 9.8 × 10^19 cm^-3 [C-001].

**Alternatives.** The authors' Co3Sn2S2 pellet could differ, but no value from it is shown.

**Standard practice.** P-11.

**Strongest reading.** n is about one order below Co3In2S2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-006; paper: Fig. S6
- **Would settle it:** Two-band analysis of Fig. S5 at 2 K.
- **Summary:** Published Co3Sn2S2 values are about 10^20 cm^-3, some 13 times below this sample.

### D-03: AHE observed

**Check.** Fig. 3a shows the step and hysteresis before any subtraction. Whether it comes from the Co3SnInS2 phase or from magnetic inclusions is not separated (B-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3d, 3e
- **Summary:** A hysteretic step in ρxy is visible in the raw curves.

### D-04: AHE much smaller than Co3Sn2S2

**Check.** Liu et al. report 1130 Ω^-1 cm^-1 and an angle up to 20 % [C-006]; Zhou et al. find the AHE vanishes at x > 0.8 [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-006; C-001
- **Summary:** 0.03-0.05 against about 1130 Ω^-1 cm^-1 in single crystals.

### D-05: Co3Sn2S2 ρA at 2 K

**Claim (verbatim).** "much smaller than in Co₃Sn₂S₂ (~16 μΩꞏcm at 2K, see supplementary Fig. S5)" (Sec. 4A, p. 8)

**Internal evidence.** In Fig. S5 the 2 K and 10 K curves (green) are smooth, with |ρxy| about 5 µΩ cm at 9 T. The 16 µΩ cm scale matches 130-170 K.

**Literature.** Not needed.

**Alternatives.** Legend colours swapped; then the legend, not the text, is wrong. The 50 K curve cannot be identified.

**Standard practice.** P-14.

**Strongest reading.** The Co3Sn2S2 pellet has ρxy of order 16-20 µΩ cm at 130-170 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** Corrected Fig. S5 with ρA extracted at 2 K.
- **Summary:** At 2 K Fig. S5 reaches only about 5 µΩ cm at 9 T; steps of 16-20 µΩ cm appear at 130-170 K.

### D-06: no AHE in Co3In2S2

**Check.** The inset is linear through zero. Because Co3In2S2 also shows a saturating 0.45-0.5 µB/f.u. moment, this is a useful but coarse control: that moment produces no visible AHE.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6 inset
- **Summary:** ρxy is linear within the resolution of the sparse points.

### D-07: impurity scattering from EuTiO3 comparison

**Claim (verbatim).** "These values are comparable to those reported for EuTiO₃ (𝜎         0.1 Ω⁻¹ꞏcm⁻¹; 𝜎       250Ω⁻¹ꞏcm⁻¹ [26]), suggesting that 𝜎 is primarily induced due to impurity scattering in the sample." (Sec. 4A, p. 9)

**Internal evidence.** One pair of magnitudes is compared; no σxy-σxx scaling is done, although Fig. 4 gives five temperatures.

**Literature.** Takahashi et al. attribute their AHE to Weyl nodes and find it follows the disorder-suppressed Berry-phase scaling; they do not assign it to impurity scattering [C-004]. The quoted 0.1 and 250 Ω^-1 cm^-1 were not found in the text read. Nagaosa et al. place skew scattering at σxx > 10^6 (Ω cm)^-1 and a bad-metal regime below 10^4, where σxy falls faster than linearly with σxx [C-005]; this sample is at 190.

**Alternatives.** The authors could say that EuTiO3's disorder-suppressed regime supports a disorder-dominated reading; that is a possibility, not a demonstration, and the source does not contradict it for this sample. In the bad-metal regime a strongly damped intrinsic term, hopping transport, or AHE of magnetic inclusions can all give a small σxy.

**Standard practice.** Scaling analysis with the regime boundaries of the review literature (P-21).

**Strongest reading.** σxy is very small and σxx places the pellet in the bad-metal regime; the mechanism is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4A; C-004; C-005
- **Would settle it:** A σxy(σxx) scaling over samples of varying disorder, after excluding impurity-phase contributions.
- **Summary:** Matching two magnitudes does not identify impurity scattering; the cited EuTiO3 study explains its effect through Weyl nodes, with data in a disorder-suppressed Berry-phase regime.

### D-08: anomalous Hall angle

**Check.** 0.029/190 = 0.0153 %; 0.050/188 = 0.027 %. Liu et al.'s 20 % is the maximum near 120 K (5.6 % at 2 K) [C-006]; the contrast holds either way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-006
- **Summary:** Recomputed from ρxx and ρA: 0.015 % and 0.026 %.

### D-09: topological contribution removed

**Check.** The collapse of σxy by more than four orders, the calculated gap and Zhou et al.'s vanishing AHE for x > 0.8 [C-001] support this. Polycrystallinity alone could not produce a reduction of that size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 5; C-001
- **Summary:** A tiny AHC, the gapped DFT result and single-crystal work agree that no large intrinsic term remains.

### D-10: mechanism from Hall angle

**Claim (verbatim).** "the anomalous Hall angle is significantly reduced compared to the parent compound, pointing to enhanced impurity scattering and weak spin–orbit coupling." (Conclusions, p. 11)

**Internal evidence.** The Co sublattice and its atomic spin-orbit coupling are unchanged by Sn to In; In and Sn are neighbouring elements of similar atomic spin-orbit strength. No calculation or measurement of a changed coupling is given.

**Literature.** A small AHC also follows when no Berry-curvature hot spot lies near E_F [C-005].

**Alternatives.** Loss of magnetization and of near-E_F Berry curvature explains the reduction without either stated cause.

**Standard practice.** P-21.

**Strongest reading.** The Hall angle is far smaller than in Co3Sn2S2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4A, Sec. 5; C-005
- **Would settle it:** Scaling analysis and a Berry-curvature calculation.
- **Summary:** Nothing measures spin-orbit coupling, and a small Hall angle does not identify impurity scattering.

## Group D summary

- Verdicts: 6 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
