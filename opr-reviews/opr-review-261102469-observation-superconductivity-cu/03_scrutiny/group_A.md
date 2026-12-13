# Group A: Samples and composition

### A-01: Nominal composition

**Claim (verbatim).** "were weighed in nominal proportions of Cu ≈ 80 wt%, Zn ≈ 20 wt%, Sn ≈ 4 wt%, Ag ≈ 8 wt%, and Au ≈ 2 wt%." (Sec. 2, p. 3; repeated Sec. 4, p. 9)

**Internal evidence.** The five weight fractions sum to 80 + 20 + 4 + 8 + 2 = 114 wt%. A set of weight percentages describing one mixture must sum to 100; the "≈" signs cannot absorb 14 wt%. The same numbers are repeated in the Conclusion, so this is not a single typing slip in one place. If the numbers are read as mass ratios (80:20:4:8:2), the normalized composition is Cu 70.2, Zn 17.5, Sn 3.5, Ag 7.0, Au 1.8 wt%, i.e. Cu 74.8, Zn 18.2, Sn 2.0, Ag 4.4, Au 0.6 at% (atomic masses 63.55, 65.38, 118.71, 107.87, 196.97). No measured composition (EDX quantification, ICP, EPMA) is given to show which reading is meant or what the ingot actually contains; Zn is volatile and losses on melting are not discussed.

**Literature.** Not needed: this is arithmetic.

**Alternatives.** The author may have meant mass ratios, or "Cu ≈ 80 wt%" may refer to a Cu–Zn base with the other elements added on top; neither is stated.

**Standard practice.** A synthesis paper states the nominal composition so that it can be reproduced and states the measured composition (P-32, P-34). Neither is achieved here.

**Strongest reading.** A Cu-rich mixture with Zn as the main solute and smaller Ag, Sn, Au additions was prepared; the exact proportions cannot be recovered from the paper.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 3; Sec. 4, p. 9
- **Would settle it:** The actual masses weighed and a quantitative measured composition of the ingot (EDX with standards, ICP-OES or EPMA).

### A-02: Synthesis route

**Check.** A vacuum-sealed melt followed by water quench is an ordinary route and nothing in the paper conflicts with it. As a statement of what was done it stands; melting temperature, dwell time, crucible reaction with quartz, and mass loss are not given (P-32, P-33), which limits reproducibility but does not make the statement false.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: "High-Entropy Alloy" (title)

**Claim (verbatim).** "Observation of Superconductivity in a Cu-Rich High-Entropy Alloy" (title)

**Internal evidence.** The paper's own definition (Intro, p. 2) is that HEAs have "several principal elements… combined in nearly equiatomic or significant proportions". Its own nominal composition (A-01, taken as mass ratios) gives Cu 74.8 at%, Zn 18.2, Ag 4.4, Sn 2.0, Au 0.6 at%. Only two elements are above 5 at%; Cu exceeds 35 at%. The ideal configurational entropy is ΔS/R = −Σ xᵢ ln xᵢ = 0.774 (computed from those fractions). The body of the paper itself mostly says "Cu-rich multielement alloy", not HEA.

**Literature.** Sun and Cava's review, which the paper cites as [2] among its HEA definitions, gives the two standard classifications: "HEAs are alloys that simply have between 5-35% of each of 5 or more elements", and by entropy "high entropy alloys have idealized entropies of mixing with magnitudes of -1.60R or larger", with medium-entropy alloys between 0.69R and 1.59R [C-001]. The alloy fails the first (three of five elements below 5 at%, one above 35 at%) and, at 0.77R, falls in the medium band of the second, close to its lower edge, and far below 1.60R. See `04_references/ref_2.md`.

**Alternatives.** If the composition were very different from nominal the conclusion could change, but EDX (Fig. 2) shows a Cu-dominated spectrum, and no measured composition is offered that would put the alloy near equiatomic.

**Standard practice.** Classification as an HEA normally states the composition in at% and the mixing entropy (P-44). Not done.

**Strongest reading.** A Cu-rich, Cu–Zn-based alloy with minor Ag, Sn and Au additions (a "multielement" or, by the entropy criterion, a low-end medium-entropy alloy).

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 3; Intro p. 2; C-001
- **Would settle it:** A measured composition in at% with the configurational entropy computed from it.

Severity note: the HEA label is itself a headline claim (it is in the title) and, as written, it does not stand, so it is Critical under the rubric's headline rule. (Phase 3 first recorded Major, reasoning from its consequence for the superconductivity headline; corrected in Phase 7, see `07_verification.md`.) The superconductivity claims do not depend on the label: a retitled "Cu-rich multielement alloy" would remove this finding without affecting E-02.

### A-04: Cu-rich alloy containing Zn, Sn, Ag, Au

**Check.** The EDX spectrum in Fig. 2 is dominated by the Cu L line near 0.9 keV with a Cu K line near 8 keV and several small peaks between 2 and 4.5 keV in the range of Au M, Ag L and Sn L lines; the maps (labels truncated) show signal for five elements. Combined with the nominal mixture, the statement that the alloy is Cu-rich and contains the four other elements stands, though no quantitative composition is given (P-40).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (B-03, F-02), A-03 (F-02)
- Registry changes made in this phase: none
