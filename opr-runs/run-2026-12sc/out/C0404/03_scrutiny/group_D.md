# Phase 3: Group D, Interpretation and mechanism

### D-01: DFT hole doping

**Claim (verbatim).** "These calculations suggest an effective doping of nH ≈ 0.52, resulting in highly overdoped samples" (IV, p. 6, Fig. 6)

**Internal evidence.** No PDOS, integration window or formula is shown. Calculation with Eq. 2: Tc/Tc,max reaches zero at nH = 0.27; nH = 0.35 (15 GPa) gives −2.0 and nH = 0.52 gives about −9.7, yet Tc ≈ 120-140 K is measured. The paper reads the departure from Eq. 2 as a sign of extra mechanisms at high doping (p. 6), but nH = 0.35 is reached at 15 GPa, below the second rise, where Tc is still on the ordinary first dome. So the values are hard to read as the doping of Eq. 2.

**Literature.** The paper itself calls DFT-PBE inadequate near the Fermi level.

**Alternatives.** An artefact of orbital projection of charge.

**Standard practice.** Sensitivity to projection scheme and functional should be shown. (P-4, P-12, P-16)

**Strongest reading.** DFT on these structures indicates a shift of planar charge with pressure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5 Eq. 2, Fig. 6
- **Would settle it:** The charge-integration definition, PDOS, structures and convergence, or a Hall-coefficient measurement under pressure.
- **Summary:** A trend of charge redistribution is computed; the number is not established as the doping that governs Tc.

### D-02: Additional mechanisms at high doping

**Claim (verbatim).** "The deviation from the parabolic trend of Eq. 2 under hydrostatic pressure suggests that additional mechanisms influence superconductivity in these materials at high nH." (IV, p. 6)

**Internal evidence.** The AC data up to 39 GPa (B-01) show Tc rising to 141 K above 25 GPa.

**Literature.** Chen (C-009) and Deng et al. (C-014) report the same second rise in Bi cuprates.

**Alternatives.** Inner-plane doping imbalance, named in the paper.

**Standard practice.** Not applicable. (P-12)

**Strongest reading.** A second rise that one dome does not describe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 5; C-009; C-014
- **Summary:** The second rise of Tc up to 39 GPa, seen here and earlier, departs from a single parabola.

### D-03: Ba2CuO3+δ doping value

**Claim (verbatim).** "Ba2CuO3+δ with a Tc,max = 70 K at nH ≈ 0.9 [45]" (IV, p. 5)

**Internal evidence.** Calculation: Ba2CuO3+δ with δ = 0.2 has Cu valence 2(3.2) − 4 = 2.4, so p = 0.4.

**Literature.** Jin et al. (C-004, theory) give Tc = 70 K at δ ≈ 0.2 and no nH of 0.9. Li et al. (C-003), the experiment, mentions p ~ 0.9 only for a DFT estimate of a CuO2 monolayer on Bi-2212.

**Alternatives.** None.

**Standard practice.** Cite the experiment. (P-4)

**Strongest reading.** 70 K in a heavily overdoped compound with p of about 0.4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-003
- **Would settle it:** Cite the experimental report and its doping.
- **Summary:** The sources give δ ≈ 0.2 (formal hole doping about 0.4); 0.9 is quoted elsewhere for a monolayer CuO2 system.

### D-04: Second dome and Lifshitz transition

**Claim (verbatim).** "Our results suggest that pressure induced doping drives a Lifshitz transition and results in a second superconducting - nH dome at high hole dopings, similar to that proposed in Sr2CuO4−δ [17]." (IV, p. 6; Abstract; Conclusions)

**Internal evidence.** Fig. 5 rises monotonically above 25 GPa, so no dome is traced. Fig. 6 Fermi surfaces are schematics from other work. The rise above about 40 GPa rests on C-02 and C-03. nH comes from DFT that conflicts with Eq. 2 (D-01).

**Literature.** Maier et al. (C-006) calculate pairing in a Ba2CuO3+δ model, not Bi-2223 or a measured transition. Deng et al. (C-014) propose a Lifshitz transition for Bi-2201/2212 as a possibility.

**Alternatives.** Inner/outer plane doping balance or competing order (both named in the paper).

**Standard practice.** A direct electronic probe is needed. (P-8, P-12)

**Strongest reading.** The abstract says the results "may be understood in terms of" the proposed regime. The second rise up to 39 GPa (Fig. 2a) stands and is compatible with it, among other mechanisms; a Lifshitz transition and a dome are not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6; C-006
- **Would settle it:** Fermi-surface or Hall measurements through the transition pressure, and Tc traced past a maximum.
- **Summary:** No Fermi surface or carrier density is measured and no dome closes; only a second rise of Tc, compatible with several causes, is shown.

### D-05: Calculated Bi-2223 Fermi surface

**Claim (verbatim).** "Calculations suggest that at high doping levels the Bi-2223 Fermi surface undergoes a reorganization to a state that allows for significantly more pairing strength in both the d-wave and s± channels and, subsequently, higher Tc [55, 60]." (IV, p. 7)

**Internal evidence.** No calculation of pairing in the paper.

**Literature.** [55] read as arXiv:1809.04156 (title differs from the published one): a Ba2CuO3+δ model; Bi-2223 does not appear. [60] is a review of orbital symmetry, not opened.

**Alternatives.** Not applicable.

**Standard practice.** Source should match the material. (P-12)

**Strongest reading.** Such reorganisation has been modelled for Ba2CuO3+δ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** A source that computes pairing for Bi-2223, or restating the sentence for Ba2CuO3+δ.
- **Summary:** The main source computes a two-orbital model of Ba2CuO3+δ, not Bi-2223.

### D-06: Monolayer Bi-2212 and TEM

**Claim (verbatim).** "a nodeless superconducting gap in highly overdoped (nH > 0.3) Bi-2212 monolayers has been observed using transmission electron microscopy (TEM); these results demonstrate a change in Fermi surface topology on samples with large strain induced by the substrate, and an accompanying enhanced Tc" (IV, p. 7)

**Internal evidence.** Not a result of this paper.

**Literature.** Zhong et al. (C-005, preprint) used low-temperature STM/STS on CuO2 monolayer films grown on Bi-2212; no strain effect or enhanced Tc is reported.

**Alternatives.** None.

**Standard practice.** Cite accurately. (P-12)

**Strongest reading.** A nodeless gap was observed by STM on CuO2 monolayers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Correct the technique and remove the enhanced-Tc statement.
- **Summary:** The source used scanning tunnelling microscopy on a CuO2 monolayer and reports no enhanced Tc.

### D-07: Compression mechanism change

**Claim (verbatim).** "We note that a gradual change in compression mechanism in Bi-2223 coincides with this inflection point in the pressure dependence of Tc [8]." (IV, p. 6)

**Internal evidence.** Consistent with the Tc upturn near 25 GPa in Fig. 5.

**Literature.** Mark et al. (C-011, preprint) report a weak c/a and stress-strain kink at 24-30 GPa.

**Alternatives.** Coincidence does not show cause, and the paper claims none.

**Standard practice.** Not applicable. (P-12)

**Strongest reading.** A weak structural anomaly coincides in pressure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-011
- **Summary:** The cited study reports a weak kink for Bi-2223 near 24-30 GPa.

### D-08: Cited discrepancy among Tc data

**Claim (verbatim).** "discrepancies are apparent among previously reported Tc data [5, 9–12]" (I, p. 1)

**Internal evidence.** Figure 5 itself shows the spread.

**Literature.** [10] (abstract, C-008) concerns resistivity of organic crystals; [9] concerns Bi-2212.

**Alternatives.** None.

**Standard practice.** Accurate citation. (P-12)

**Strongest reading.** Reports of Bi-2223 Tc under pressure differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Replace [10] with the intended reference.
- **Summary:** Discrepancies exist, but [10] is a method paper on organic crystals.

### D-09: Consistency with pressure-doping proposals

**Claim (verbatim).** "Our data are consistent with proposals of the primary effect of quasihydrostatic pressure being to increase nH at a constant stoichiometry to access multiple electronic states in unconventional superconductors [56, 65]." (V, p. 8)

**Internal evidence.** No carrier density is measured.

**Literature.** [56] (preprint, C-007) is a single-band Hubbard study of where the overdoped dome ends; it does not propose multiple states. [65] was not opened.

**Alternatives.** Other pressure effects can raise Tc at fixed nH.

**Standard practice.** Hall or spectroscopy data. (P-12)

**Strongest reading.** The second rise does not exclude pressure-induced doping.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-007
- **Would settle it:** A measurement of carrier density under pressure.
- **Summary:** Tc alone does not test whether nH rises, and [56] studies the end of a single dome.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
