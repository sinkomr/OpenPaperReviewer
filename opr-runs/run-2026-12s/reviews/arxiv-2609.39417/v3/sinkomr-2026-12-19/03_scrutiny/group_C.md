# Group C: Band structure and interaction scales

### C-01: The lowest conduction miniband is well isolated

**Claim (verbatim).** "indicates that the lowest conduction moiré miniband is well isolated from higher-lying bands under a displacement field D = 0.1 V/nm" (p. 1–2, Fig. 1c)

**Internal evidence.** Fig. 1c (read at 400 dpi, ±1 meV): the lowest blue band runs from −20 meV (Γ) through −9/−7 (M) to +6/+8 (K2). The next band has its minimum at +6/+7 meV (Γ) and rises to +23 at K2. At every k the two bands are separated (smallest direct separation ≈ 16 meV at K2), so they do not cross. In energy, though, the top of the first band (+8) lies at or above the bottom of the second (+6): there is no global gap, so in a density-of-states sense the band is not isolated. Two further red bands at −45 to −60 meV in a shaded strip are not explained in the caption or text; if they are lower conduction bands, "lowest" would not refer to the blue band. The supporting calculation (S1) was not supplied.

**Literature.** [20] reports flat minibands with bandwidth below 10 meV in DFT for 56.85° and describes the band as one of two sets of four-fold bands [C-001]; no direct comparison with this paper's continuum model is possible here.

**Alternatives.** Not applicable (a calculation).

**Standard practice.** An isolated band normally means a gap above and below it in the density of states (P-28).

**Strongest reading.** The lowest blue band does not cross the next band at any k at D = 0.1 V/nm, but the bands overlap in energy by about 2 ± 2 meV, so the band is separated, not gapped.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c (band edges as read), p. 1–2
- **Would settle it:** the Supplemental Sec. S1 band data, with the red bands identified and a calculation at the measured angle.
- **Summary:** The bands do not cross, but Fig. 1c shows the first band's top at or above the second band's bottom, so "well isolated" holds only in the sense of no crossing.

### C-02: Bandwidth W ≈ 15 meV

**Claim (verbatim).** "exhibiting a narrow bandwidth W ≈ 15 meV at the K valley, weakly split by spin-orbit coupling" (p. 2, Fig. 1c)

**Internal evidence.** The band plotted in Fig. 1c is a K-valley calculation along K1–Γ–M–K2. The lowest blue band spans from −20 ± 1 meV (Γ) to +8 ± 1 meV (K2): W = 28 ± 2 meV. The K1–Γ–M segment alone spans −20 to −7 meV (13 meV), so "≈ 15 meV" matches only part of the path; the same band continues to rise from −8 meV at M to +7 meV at K2 (Fig. 1c). The spin-orbit splitting is visible as the two curves per band (≈ 1–3 meV), which agrees with "weakly split". The text does not say how W is defined. [20] quotes "less than 10 meV" for its DFT calculation on a different, commensurate angle [C-001].

**Alternatives.** The definition may be different (e.g. the width of a sub-region), or Supplemental Sec. S1 may use different parameters; neither can be checked.

**Standard practice.** Bandwidth is the full spread of the band over the Brillouin zone (P-3, P-17).

**Strongest reading.** The plotted band has a width of about 28 meV, roughly twice the stated value; 15 meV matches only the K1–Γ–M part.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c (lowest band spans about −20 to +8 meV); C-001
- **Would settle it:** the definition of W and the underlying band data of Supplemental Sec. S1.
- **Summary:** The lowest band in Fig. 1c spans about 28 meV, not 15; 15 meV matches only part of the plotted path.

### C-03: U ≈ 25 meV and U/W ≳ 1

**Claim (verbatim).** "Comparison with the estimated on-site Coulomb interaction U ≈ 25 meV yields a correlation ratio U/W ≳ 1 for the representative model" (p. 2)

**Internal evidence.** U ≈ 25 meV is "estimated" with no method or source in the main text. With W from Fig. 1c, U/W = 25/28 = 0.9 (and 25/15 = 1.7 for the stated W). So the ratio "≳ 1" holds for the stated W and is marginal for the plotted one. The paper adds that a calculation at the measured angle "remains to be provided". [20] reports an activated gap of ≈ 126 meV for the ν = 1 state and bandwidth below 10 meV, which would make U/W ≫ 1 and U well above 25 meV [C-001]; the paper does not reconcile the two scales. An activated gap is not U, so this is a mismatch to explain rather than a contradiction.

**Alternatives.** Not applicable.

**Standard practice.** An interaction scale needs a stated method (P-3, P-28).

**Strongest reading.** Nothing in the main text establishes U; the ratio is above or below 1 depending on a bandwidth the paper's own figure puts at about twice the stated one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 2 (U asserted without method); Fig. 1c; C-001
- **Would settle it:** the derivation of U and a band calculation at the device angle.
- **Summary:** U is asserted without a method, and U/W falls to about 0.9 with the bandwidth Fig. 1c gives.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03 (D-03)
- Registry changes made in this phase: none
