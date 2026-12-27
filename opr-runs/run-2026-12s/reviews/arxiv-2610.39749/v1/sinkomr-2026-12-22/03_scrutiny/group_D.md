### D-01: Corrected values positive

**Claim (verbatim).** "After applying a correction method, the extracted torque efficiency remains positive for all Pt thicknesses investigated" (p. 3; Fig. 3a)

**Internal evidence.** Fig. 3a AHE-AMR: 0.064 to 0.090 at seven thicknesses; the four AHE-PHE points are 0.098 to 0.142. The review reproduces the AHE-AMR values at 5 and 15 nm from Fig. 2 (C-04). The sign is robust to the unstated geometry ratio: for L/W from 0.5 to 4 the same root gives 0.08 to 0.11 (5 nm) and 0.07 to 0.13 (15 nm). It does depend on which quadratic root is taken: the other root gives −0.08 (5 nm) and −0.39 (15 nm).

**Literature.** Karimeddiny et al. reject the root that flips the sign of the damping-like efficiency as unphysical [C-001]. So a positive sign from this method alone partly rests on that choice.

**Alternatives.** The root choice has independent support from the DC linewidth data (E-02), which does not use Eq. 7.

**Standard practice.** State the root rule and uncertainties from the correction (P-2, P-13).

**Strongest reading.** The claim as written, for the AHE-AMR correction with the physical root.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3a, 4c; C-001
- **Summary:** Positive at all thicknesses on the physical root; DC data agree in sign.

### D-02: AMR and PHE agree

**Claim (verbatim).** "Both the AHE-AMR (orange in Figure 3(a)) and AHE-PHE (green in Figure 3(a)) correction methods yield similar efficiencies, supporting the consistency of the extraction procedure" (p. 10)

**Internal evidence.** Fig. 3a, AHE-PHE against AHE-AMR: 7 nm 0.142 vs 0.084; 9 nm 0.098 vs 0.064; 13 nm 0.103 vs 0.067; 18 nm 0.130 vs 0.070. Ratios 1.5 to 1.9, differences 3.6 to 5.7 times the error bars added in quadrature. There are no PHE points at 3, 5 or 15 nm, although Hall data for 5 and 15 nm are in Fig. 2, and the paper does not say why. From those data Eq. 7 (PHE) has no real solution at 5 nm and gives 0.29 or 0.48 at 15 nm.

**Literature.** The method source requires the two routes to give consistent results as its check [C-001]. A later application to ZrTe3/Py reports that they did agree within uncertainty [C-002].

**Alternatives.** Both are positive, so "similar" could mean sign only; that does not test the magnitude the procedure is meant to extract. Small, noisy S_PHE in CoFeB may explain the gap.

**Standard practice.** Agreement within uncertainty, all points shown (P-9, P-13).

**Strongest reading.** Both routes give positive values where the PHE route is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3a; C-001; C-002
- **Would settle it:** PHE-route values for all seven thicknesses with roots and uncertainties.
- **Summary:** The two routes differ by 1.5 to 1.9 times and three PHE points are missing.

### D-03: Artifact ratio grows

**Check.** Fig. 3b rises from 0.09 (3 nm) to 0.40 (18 nm), with one dip at 9 nm; "generally increases" describes it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted ratio rises with thickness.

### D-04: Ratio supports interpretation

**Claim (verbatim).** "This trend supports the interpretation that additional voltage contributions increasingly affect the conventional ST-FMR signal in samples with thicker Pt layers" (p. 10)

**Internal evidence.** Eq. 7 gives η = S/A + Vnt/A, so Fig. 3b is the gap between the corrected and conventional values in Fig. 3a divided by the Eq. 2 prefactor. The review finds (ξ_corr − ξ_conv) / (Fig. 3b × t_Pt) = 0.0332 to 0.0344 nm⁻¹ at all seven thicknesses, a constant within reading error.

**Literature.** Not needed.

**Alternatives.** Not applicable: it is an algebraic identity.

**Standard practice.** Independent support should be a separate observable, such as power or frequency dependence (P-7).

**Strongest reading.** Within the model, the artifact fraction grows with thickness. Fig. 3b adds no evidence beyond Fig. 3a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3b, Eqs. 2, 7
- **Would settle it:** An independent measure of the artifact, such as frequency or FM-thickness dependence.
- **Summary:** Fig. 3b restates the correction rather than testing it.

### D-05: Pumping or thermal origin

**Check.** Hedged ("may arise"). Both mechanisms are established artifact sources [C-001, C-002]. No measurement or estimate here separates them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** Hedged and consistent with the method sources.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
