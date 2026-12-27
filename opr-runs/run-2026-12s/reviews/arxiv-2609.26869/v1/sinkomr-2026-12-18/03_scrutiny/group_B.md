# Group B: Polarised neutron results

### B-01: σy ≈ σz at Y shows in-plane isotropy without data manipulation

**Claim (verbatim).** "since σySF ≈ σzSF at Q = (0, 0.577, 0), spin fluctuations within the ac plane are isotropic without the need for any data manipulation" (p. 5)

**Internal evidence.** Fig. 3d–f, l = 0, read at 400 dpi (±0.05): σy = 5.20, 5.25, 5.58 and σz = 5.18, 5.00, 5.75 at 1.0, 1.6, 2.8 meV, so σy − σz = +0.02, +0.25, −0.17 (error bars ≈ ±0.15 each, so ±0.2 on the difference). In the ideal case σy^SF = M_z = M_a and σz^SF = M_y = M_c (Sec. 3, p. 5), where the magnetic parts are ≈ 0.9–1.5 (Fig. 3g–i). The statement therefore holds to ≈ ±20–25 % of the signal at 1σ.

**Literature.** Liu et al. [C-004] allow different backgrounds in the three polarisation channels and correct them with SF and NSF data. The statement here is made from raw SF values.

**Alternatives.** An unequal SF background in y and z (flipping-ratio differences, nuclear incoherent scattering) would mimic anisotropy or hide it; see A-03 for its size.

**Standard practice.** Per-channel polarisation correction (P-23); not shown, NSF channels in the missing supplement.

**Strongest reading.** M_a and M_c are equal within ≈ 25 % (1σ), provided the backgrounds in the y and z SF channels agree to better than ≈ 0.2 in the plotted units.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3d–f; C-004
- **Would settle it:** the NSF data and y, z flipping ratios, and the SF+NSF corrected M_y and M_z at l = 0.
- **Summary:** Isotropy holds to roughly ±25 % without correction, not "without the need for any data manipulation" exactly.

### B-02: Spin fluctuations at Y are highly isotropic within the ac-plane

**Claim (verbatim).** "antiferromagnetic (AFM) spin fluctuations at the Y point are highly isotropic within the ac-plane" (Abstract)

**Internal evidence.** Fig. 3g–i give M_y (= M_c at l = 0) and M_z (= M_a): 0.90 ± 0.22 and 0.88 ± 0.22 (1.0 meV), 1.35 ± 0.38 and 1.52 ± 0.37 (1.6 meV), 1.18 ± 0.25 and 1.07 ± 0.25 (2.8 meV), a.u., read at 400 dpi (±0.03). Ratios M_c/M_a: 1.02 ± 0.36, 0.89 ± 0.33, 1.10 ± 0.35; combined (inverse-variance weights, Poisson errors as plotted) 1.00 ± 0.20. This is my calculation from values read off the plot. Fig. 3c (M_a ≈ M_c at all three energies) agrees. The result is also consistent with the l = 0 raw differences of B-01. Errors are counting statistics only; energy points are separate counts of the same scan.

**Literature.** The earlier unpolarised analyses [C-001, C-002, C-008, C-009] inferred an a-axis polarisation from the Q dependence of unpolarised intensity; none used polarised neutrons. The polarised result is the first direct test the review found among the sources it opened.

**Alternatives.** (i) A channel-dependent background (A-03): too large a shift is needed to mimic Ising. (ii) An energy-dependent a:c ratio outside 1–2.8 meV or above 70 mK: not tested. (iii) Resolution mixing of a Q-dependent anisotropy across the sampled volume: not excluded, but the l = 0 point is at a symmetric position.

**Standard practice.** Polarised analysis at several l and energies with SF and NSF; the main text gives raw SF only.

**Strongest reading.** M_c/M_a = 1.0 ± 0.2 (1σ) at the Y point for 1–2.8 meV at 70 mK; "highly" is justified at the ±20–25 % level, and an Ising ratio M_c/M_a ≈ 0 is excluded at about 5σ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, g–i, p. 5
- **Summary:** M_c/M_a = 1.0 ± 0.2 (my combination of values read off Fig. 3g–i); Ising is excluded, equality only to ≈ 20 %.

### B-03: No observable magnitude along the b-axis

**Claim (verbatim).** "have no observable magnitude along the b-axis" (Abstract)

**Internal evidence.** The b component is isolated at l = 3, where the angle between ŷ and b̂ is θ = 23.7° (Q = (0, 0.592, 1.351) Å⁻¹ with b = 6.12 Å and c = 13.95 Å as given in [C-002]), so M_y(3) = F²(3)(0.84 M_b + 0.16 M_c). Fig. 3g–i: M_y(3) = 0.05 ± 0.13, 0.00 ± 0.12, −0.02 ± 0.12 against F²(3) = 0.52, 0.68, 0.55 and M_y(0) = 0.90, 1.35, 1.18. The raw differences give the same: σx − σy at l = 3 is +0.03, −0.03, −0.03 (A-03). Solving for M_b/M_c gives −0.06 ± 0.33, −0.19 ± 0.16, −0.23 ± 0.22 at the three energies, combined −0.19 ± 0.12 (my calculation, values read off the plot, Poisson errors of M_y(3) and M_y(0) propagated; Phase 7 recomputation). Read from Fig. 3c instead (M_b/M_c = −0.08 ± 0.32, −0.20 ± 0.33, −0.24 ± 0.28) the combination is −0.18 ± 0.18. The 2σ upper limits (best fit + 2σ) are about 0.6 (1.0 meV), 0.12 (1.6 meV) and 0.21 (2.8 meV) of M_c. The best-fit values are negative, which an intensity cannot be; this points to over-subtraction or a form-factor mismatch of order the error bars. Fig. 3c shows M_b ≈ −0.07, −0.27, −0.28 with bars ≈ ±0.28, ±0.44, ±0.33 against M_a ≈ 0.9–1.5. The paper gives no upper limit.

**Literature.** The geometry is the one of Liu et al. [C-004] (M_y = M_110 sin²θ + M_001 cos²θ).

**Alternatives.** (i) A b component at ≲ 25 % of the in-plane one is not excluded. (ii) The assumed dimer form factor F²(l) multiplies M_y(0); a different decay would change M_b. (iii) Background at l = 3 (A-03): the raw difference σx − σy is independent of it.

**Standard practice.** An explicit upper limit on M_b/M_a with its confidence level, and a check of F²(l) at l = 2 where the form factor is zero (Fig. 3g shows M_y(2) = −0.10 ± 0.15).

**Strongest reading.** M_b is consistent with zero and, at the two higher energies, below about a fifth of the in-plane component (2σ, ≈ 0.12 and 0.21); at 1.0 meV the limit is looser (about 0.6). "No observable magnitude" is true in that sense; "negligible" (Conclusion) requires the limit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, c, g–i, p. 5; C-002 (lattice parameters)
- **Summary:** M_b/M_c = −0.19 ± 0.12 combined (my calculation), consistent with zero; no upper limit is stated in the paper.

### B-04: The conclusion is robust for all measured energies

**Check.** Three energies (1.0, 1.6, 2.8 meV) show the same pattern: σx > σy ≈ σz at l = 0 and σx ≈ σy > σz at l = 3 (Fig. 3d–f). Only the 1.0 meV scan has l = 1 and l = 2 points; the others have l = 0 and 3 only. "Robust" is right for the range 1.0–2.8 meV, which is also the range stated. The energy label of the middle scan is inconsistent (1.8 meV in the text, 1.6 meV in the caption and panel e; Fig. 3c puts the point near 1.6), a Cosmetic matter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The same pattern appears at all three energies; the range is only 1–2.8 meV.

### B-05: Isotropy holds below and above Tc

**Claim (verbatim).** "is true below and above Tc (See supplementary information)" (p. 5)

**Internal evidence.** Fig. 3 is for T = 70 mK only, below Tc. The above-Tc evidence is in "supplementary information", not supplied; the text on p. 18 repeats it ("The INS data strongly support this above and below Tc"). The only above-Tc data in the main text is the unpolarised Fig. 2g at 2.35 K, which is the a+c form-factor comparison, not a polarised result.

**Literature.** Raymond et al. [C-008] report that the "a-axis polarization of the fluctuations … are essentially maintained below Tsc" from unpolarised data, which would not agree with a change at Tc but does not test the polarised ratio.

**Alternatives.** Not applicable; the evidence is not available.

**Strongest reading.** Below Tc (70 mK) the claim is shown (B-02, B-03). Above Tc it cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, p. 18; supplementary material not supplied
- **Would settle it:** the polarised data (σx, σy, σz at l = 0 and 3) above Tc, e.g. at 2.5–3 K.
- **Summary:** The above-Tc statement rests on supplementary data that were not supplied; the 70 mK result stands.

### B-06: Text says M_z goes to zero and M_y follows the form factor

**Claim (verbatim).** "As l goes from 0 to 3, My changes with the magnetic form factor, but Mz gradually diminishes to 0" (p. 6)

**Check.** Fig. 3g–i: M_z (cyan) follows F²(l) (0.88, 0.82, −0.08, 0.50 at 1.0 meV; F² = 1.1, ≈ 0.45, 0, 0.52), and M_y (yellow) falls to 0.05, 0.00, −0.02 at l = 3 where F² = 0.52–0.68. The text on p. 5 also says it is σz^SF, which measures M_y (σz^SF = M_y), that "decreases to 0". The two sentences are inconsistent with each other; the figure and the projection rule show that it is M_y that vanishes. The error is in the wording and does not affect any conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3g–i; p. 5 text on σz^SF = M_y
- **Would settle it:** swap M_y and M_z in the sentence.
- **Summary:** The text swaps M_y and M_z relative to the paper's own Fig. 3g–i and its projection rule.

### B-07: The b-axis is a hard axis for magnetic fluctuations

**Check.** Follows from B-03 (M_b consistent with zero, upper limit ≈ 0.12–0.6 of M_c) and agrees with the model's quenched b susceptibility (Fig. 4g; Eq. 4 with D_b < 0). The statement is stronger than "small", but no stated limit contradicts it. It is an interpretation at the level the data allow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the small M_b; no upper limit is quoted.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03 (C-06, E-01, F-01)
- Registry changes made in this phase: none
