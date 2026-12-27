# Phase 3: Group D: Comparison with minimum-conductivity models

Passages and figures re-read before this group: Conclusions p. 11; Sec. 2.4 p. 8 ('much smaller than κmin'; 'still lies below κdiff'); Introduction p. 4; Sec. 2.4, p. 8; Sec. 2.4, p. 8; SI S5; Sec. 2.4, p. 8; Supplementary Table S2; Sec. 2.4, p. 8; refs. 11, 24.

### D-01: κmin = 0.94 W m−1 K−1

**Claim (verbatim).** "With these inputs, we obtain κmin = 0.94 W m−1 K−1." (Sec. 2.4, p. 8; SI S5)

**Internal evidence.** Recomputed with the paper's formula and n = 0.75 × the crystal density 5.13 g cm−3 (n ≈6.31 × 10^28 m−3): κmin = 0.94 W m−1 K−1 at 300 K requires amorphous velocities of vL ≈5.2–5.8 and vT ≈3.2–3.4 km s−1 (vT/vL 0.55–0.65), i.e. crystal values of ≈7.4–8.2 and ≈4.5–4.8 km s−1 before the 0.7 factor. The same inputs give κdiff ≈0.59 (D-04), so the pair of numbers is internally consistent. The crystal velocities themselves (ref. 25, SI S5) could not be checked.

**Literature.** Refs. 12 and 25 were not opened beyond their records [C-014, C-015]; the formula as printed is the standard one also written out in ref. 21 [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Inputs should be stated in the main text or an available SI (P-37).

**Strongest reading.** κmin = 0.94 W m−1 K−1 follows from the stated formula and density for crystal-like sound velocities scaled by 0.7.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 7–8; C-002

### D-02: Density ratio 0.75 from ab initio and XRR

**Claim (verbatim).** "This ratio corresponds to the optimal density predicted by ab initio models of a-SrTiO3 (0.75ρc)…and lies at the upper end of the ratios obtained from X-ray reflectivity measurements on amorphous SrTiO3 films (3.70–3.85 g cm−3 versus 5.13 g cm−3 for single crystals)" (Sec. 2.4, p. 8; refs. 11, 24)

**Internal evidence.** 3.70/5.13 = 0.72 and 3.85/5.13 = 0.75, so 0.75 is indeed the upper end of the quoted XRR range. The density of the films measured here is not reported (P-26).

**Literature.** Ref. 11's abstract describes 72 models with densities from 5.12 to 3.07 g cm−3 but does not state an optimum [C-006]; ref. 24's abstract does not give densities [C-012]. Neither full text could be opened.

**Alternatives.** Not applicable.

**Standard practice.** Measuring the density of these films by XRR would remove the assumption.

**Strongest reading.** The arithmetic is right; the cited values could not be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006; C-012
- **Would settle it:** The cited results of refs. 11 and 24, or an XRR density of the films measured here.

### D-03: Sound velocity taken as 0.7 of crystal

**Claim (verbatim).** "Because no sound velocity has been reported for a-SrTiO3, we considered it as 0.7 times the c-SrTiO3 value" (Sec. 2.4, p. 8)

**Internal evidence.** No basis for 0.7 is given (no measurement, calculation or analogy). This review's calculation shows the conclusion of D-05 is insensitive to it: κmin scales roughly with velocity, and κmin would fall to 0.26 only if the amorphous velocities were about a quarter of the assumed ones (vL ≈1.3–1.4 km s−1).

**Literature.** None cited for the factor.

**Alternatives.** Not applicable.

**Standard practice.** A stated basis or a sensitivity range (P-37); picosecond acoustics on the same films would measure it.

**Strongest reading.** The factor is an unexplained assumption, though the comparison with κmin does not depend on its exact value.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, p. 8
- **Would settle it:** A measured longitudinal sound velocity of the a-SrTiO3 films (e.g. picosecond acoustics) or a computed value from ref. 11's models.

### D-04: κdiff = 0.59 W m−1 K−1

**Claim (verbatim).** "we obtain κdiff = 0.59 W m−1 K−1 at 300 K." (Sec. 2.4, p. 8; SI S5)

**Internal evidence.** With the velocities that reproduce κmin = 0.94 (D-01), the truncated-Debye diffuson expression with the high-temperature coefficient 0.76 gives κdiff ≈0.59 W m−1 K−1 (this review's calculation; θD ≈470–480 K). The ratio κdiff/κmin ≈0.63 matches the '37% lower' the paper takes from ref. 3. The coefficient 0.76 is this review's recollection of ref. 3 and was not checked.

**Literature.** Ref. 3 could not be opened beyond its record [C-013].

**Alternatives.** Not applicable.

**Standard practice.** As D-01.

**Strongest reading.** κdiff = 0.59 W m−1 K−1 is consistent with κmin = 0.94 and the paper's stated 37% average gap.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 8

### D-05: a-SrTiO3 below κmin and κdiff

**Claim (verbatim).** "amorphous SrTiO3 has an ultralow effective thermal conductivity of 0.26 W m−1 K−1, below both the Cahill–Watson–Pohl minimum thermal conductivity and the diffuson limit of Agne et al.," (Conclusions p. 11; Sec. 2.4 p. 8 ('much smaller than κmin'; 'still lies below κdiff'); Introduction p. 4)

**Internal evidence.** The comparison is arithmetically right for the number in C-05. The paper acknowledges that the value lies below both models (P-13) and offers a mechanism (E-02) but no test aimed at measurement or analysis error. This review's estimate of how far the inputs would have to move: to bring κ(a) up to κdiff the interface resistance would have to differ by ≈4.1 m2 K GW−1 between the 2 and 4 nm films, and to κmin by ≈5.4, i.e. 60–80% of the fitted 1/Gd=0 (≈6.8). Thickness errors alone cannot do it (κmin would need a 7 nm difference instead of 2). Random Geff error cannot either. So the result is robust to random error and thickness, and hinges on whether the two samples' interfaces are the same, which is untested; the c- and a-intercepts themselves differ by ≈7 m2 K GW−1 (C-06), so differences of that size between samples are not implausible.

**Literature.** Values below CWP have been reported, e.g. undercoordinated a-Si at 0.67 W m−1 K−1, 33% below CWP [C-005], so being below κmin is not impossible; a factor of 3.6 is much larger than that precedent. Peng and Wilson's a-Si and a-Ge series show how such claims are normally supported [C-001]. Refs. 3 and 12 were not opened [C-013, C-014].

**Alternatives.** (1) Different interface/interlayer resistance between the two a-films: not excluded. (2) A 2 nm film that is not a continuous amorphous layer: not excluded (A-01). (3) Measurement artefact common to TDTR thin-film analysis: only one technique (P-11).

**Standard practice.** A tier-3 claim needs evidence that excludes ordinary explanations (P-10): several amorphous thicknesses and replicates (P-32, P-40), measured thicknesses, an uncertainty, and ideally a second method. None is present.

**Strongest reading.** The effective value derived from two samples lies below both models; that the conductivity of a-SrTiO3 itself is below them is not established, because the result depends on the two films having identical interfaces.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3a; paper: Sec. 2.4, Conclusions; C-005; C-001
- **Would settle it:** A series of at least four fully amorphous thicknesses with replicates and measured layer and interlayer thicknesses, giving κ(a) with an uncertainty.

### D-06: Other amorphous materials at or above their limits

**Claim (verbatim).** "Several other amorphous materials, such as Si, Ge, SiO2, GeTe, and Sb2Te3, exhibit thermal conductivities higher than or comparable to their respective κmin or κdiff values (Supplementary Table S2)." (Sec. 2.4, p. 8; Supplementary Table S2)

**Internal evidence.** Table S2 was not supplied. For GeTe, ref. 21 states that the amorphous data agree with the minimal-conductivity model [C-002], consistent with the claim for that one material.

**Literature.** See C-002 for GeTe; the other entries cannot be checked.

**Alternatives.** Not applicable.

**Standard practice.** —

**Strongest reading.** Cannot be judged without Table S2 (one entry consistent with ref. 21).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4 (Table S2 not supplied); C-002
- **Would settle it:** Supplementary Table S2 with its sources.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
