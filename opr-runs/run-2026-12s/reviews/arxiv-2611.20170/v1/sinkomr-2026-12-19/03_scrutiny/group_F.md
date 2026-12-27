# Group F: Comparisons, empirical rule and cited statements

### F-01: Tc does not cross 2P

**Claim (verbatim).** "it is still not possible to cross the line max Tc [in K] = 2P [in GPa]" (Discussion, p. 10)

**Internal evidence.** Fig. 5c plots La–Th–H (this work), LaH10, La–Ce–H, CeH9, H3S, CaH6, LaBeH8, Mg2RhH6 and (La,Ce)4H23. Tc/P for the present data is 1.73 (134 GPa), 1.86 (102 GPa), 1.30 (173 GPa) (calc/checks.py), so several points are within 10% of the line (190 K at 102 GPa against 204 K). The line is drawn through compounds chosen by the authors; the figure has few points below 70 GPa. Pressure scales differ by 15–20 GPa between studies [C-002, C-005]; on a 2 K/GPa line that is 30–40 K, as large as the margin by which the best points fall below it.

**Strongest reading.** For the compounds plotted, Tc ≤ 2P holds, to within the pressure-scale uncertainty. A sharp bound is not defined at that accuracy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; C-002; C-005
- **Summary:** true for the plotted set; the margin is within the pressure-scale uncertainty.

### F-02: no superhydride with Tc well above 140 K below 70 GPa

**Claim (verbatim).** "from the experimental data it follows that superhydrides cannot be stabilized at pressures below 70 GPa while maintaining a critical temperature well above 140 K" (Discussion, p. 11)

**Internal evidence.** This follows from Tc ≤ 2P with b = 0 (Eq. 3): at 70 GPa Tc ≤ 140 K. The paper's text gives b = 40 K from MgB2 ("the highest critical temperature at ambient pressure gives b = 40 K") and then says the main conclusion "can be made even by setting b = 0" (p. 11); that is the authors' reply, and it rests on the Tc ≤ 2P envelope of F-01, not on a derivation. With b = 40 K the bound at 70 GPa is 2×70 + 40 = 180 K, which allows "well above 140 K" (calculation). The paper does not say why b = 0 rather than 40 K applies to hydrides, and its own Eq. 3 has no term that sets b. The experimental data in Fig. 5c cover about 30–220 GPa with few points below 70 GPa; the rule is an observed envelope and is extrapolated to a region with almost no data, the cited DFT predictions of Tc ≈ 100 K below 50 GPa [66] being theoretical. The pressure-scale offsets in F-01 apply.

**Alternatives.** A compound with a Tc/P ratio above 2 at low pressure (none known to the paper, none excluded by a mechanism).

**Standard practice.** A bound claimed for a class of materials needs either a mechanism, or a survey stated to be complete, with the pressure-scale uncertainty.

**Strongest reading.** In the data compiled by the authors no hydride exceeds Tc = 2P; that no hydride can do so below 70 GPa is an extrapolation that, with the paper's own offset b = 40 K, would not exclude 140–180 K at 70 GPa.

- **Headline:** no (it is in the Discussion; neither the title, abstract nor conclusions depend on it)
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11 (b = 40 K, Eq. 3), Fig. 5c
- **Would settle it:** any hydride with Tc > 140 K below 70 GPa on a stated pressure scale, or a mechanism that bounds Tc/P.
- **Summary:** an extrapolation of an observed envelope to a region with almost no data; the paper's own offset b = 40 K would loosen the bound.

### F-03: "the physical sense of the empirical rule is simple"

**Claim (verbatim).** "The physical sense of the empirical rule max Tc ≈ 2P is simple." (Discussion, p. 11)

**Internal evidence.** Eq. 3 assumes Tc ∝ θD and expands to first order in P, which the text says holds for P ≪ B0 = 50–150 GPa. With the paper's own Eq. 4 and typical values (B0 = 100 GPa, B0' = 5, γ = 1.5, d = γ/B0' = 0.3) Tc grows by (13.5/4.5)^0.3 = 1.39 between 70 and 250 GPa, while Tc ∝ P implies 3.6 (calculation). Taking the growth from 70 GPa, the linear form overestimates the power law by about 77% at 150 GPa and 157% at 250 GPa (calculation). The slope a = 2 K/GPa is an input from the data, so the argument illustrates rather than derives the rule; Tc ∝ θD ignores that λ and μ* change under pressure.

**Strongest reading.** A dimensional argument for Tc increasing with pressure; it does not derive a linear rule or the coefficient 2 K/GPa for the pressures where it is used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 3–4, p. 11; calculation above
- **Summary:** the linearisation is stated valid for P ≪ B0, and the data used are at P ≳ B0.

### F-04: what [14] predicts

**Check.** Reference [14] (arXiv version read) predicts Tc ≈ 210 K for La3ThH40 at 200 GPa with λ = 2.46 and states nothing like "an additional 20–30 K"; the paper puts it at "around 1 Mbar". The published title carries 242 K, which I did not open (see ref_14).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** a 210 K prediction at 200 GPa, not 1 Mbar, and no 20–30 K increment in the version read.

### F-05: what [8, 9] report

**Check.** [9] reports stable hcp (La,Ce)H9-10 at 95–130 GPa and Tc of 175–200 K (190 K at 120 GPa, 200 K at 130 GPa) [C-005]; [8] reports up to 178 K for (La,Ce)H9 at 97–172 GPa (abstract) [C-004]. "Maximum Tc of 180–190 K" is close to the values found, 200 K being the top.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the range and the Tc agree with [9]; [8] was read at abstract level.

### F-06: what [5] reports

**Check.** [5] (arXiv version) reports Tc = 146 K for ThH9 and 159–161 K for ThH10 at 170–175 GPa [C-003]; the paper quotes 143 K for ThH9. The published version was not compared.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** ThH10 as cited; ThH9 is 146 K in the version read, 143 K in the paper.

### F-07: rough DFT estimate for LaThH20

**Check.** Fig. S29a gives, for tetragonal LaThH20 at 180 GPa, λ = 2.17, ωlog = 985 K and Tc(AD) = 185 K (μ* = 0.1), as stated; the SI says the grids are coarse and that finer grids on ThH9 raise Tc substantially, so the 185 K is described by the authors as a rough estimate. It is 40 K below the measured onset of 225 K at 173 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the number is in Fig. S29a and is stated to be a rough estimate.

### F-08: "among the best high-temperature superconductors"

**Check.** Statement of context in the abstract. The abstract of [8] says (La,Ce)H9 has the "highest Tc at sub-megabar pressure among the known superhydrides" [C-004], and Fig. 5c shows La–Ce–H and La–Th–H among the highest points at 100–135 GPa. "Among the best" is loose but consistent with this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** consistent with the cited work; loosely worded.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
