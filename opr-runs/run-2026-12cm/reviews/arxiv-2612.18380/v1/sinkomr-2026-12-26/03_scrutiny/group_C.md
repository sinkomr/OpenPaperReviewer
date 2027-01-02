# Phase 3: Group C: Compressibility and equations of state

### C-01: Most compressible axis of β′

**Claim (verbatim).** "The b-axis is the most compressible, whereas the a-axis is the least compressible." (p. 21)

**Internal evidence.** From 0.3 to 2.7 GPa (Table S2): a 10.1098→10.0608 (0.48 %), b 8.2735→8.2142 (0.72 %), c 9.6393→9.5379 (1.05 %). So c > b > a. In Fig. 5 the labels b and c of β′ are swapped (the curve marked b sits at 9.6 Å, which is c). The later statement that theory also finds b most compressible inherits the swap.

**Alternatives.** None; a relabelling.

**Strongest reading.** β′ is anisotropic with c softest and a stiffest (mean linear compressibilities 4.4, 3.0, 2.0 ×10⁻³ GPa⁻¹).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2; Fig. 5
- **Would settle it:** Correct the text and the Fig. 5 labels.
- **Summary:** Table S2 shows c, not b, is the most compressible axis of β′.

### C-02: γ′ a and b behave alike

**Claim (verbatim).** "the a and b lattice parameters are nearly equal and display a similar pressure dependence" (p. 21)

**Internal evidence.** 3.3→7.4 GPa: a 4.9286→4.8666 (1.26 %), b 4.9604→4.9283 (0.65 %), c 10.359→10.115 (2.36 %).

**Strongest reading.** a ≈ b in length; c is softest; a is about twice as compressible as b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3
- **Would settle it:** Quote axial compressibilities.
- **Summary:** a and b are similar in length but a contracts twice as much as b.

### C-03: All γ′ angles change strongly

**Claim (verbatim).** "all three angles, α, β, and γ, exhibit pronounced pressure-induced changes" (p. 21)

**Internal evidence.** α 101.99→100.84, γ 98.37→99.16, β 97.96→97.74° (±0.01).

**Strongest reading.** α and γ change markedly; β barely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3; Fig. 6
- **Would settle it:** Restrict the wording to α and γ.
- **Summary:** α and γ change by about 1°, β by 0.2°.

### C-04: Shear accommodation in γ″

**Claim (verbatim).** "the structure accommodates the applied strain through pressure-induced shear distortion, as evidenced by the pressure dependence of the α, β, and γ angles" (p. 21)

**Internal evidence.** 8.4→12.6 GPa (Table S4): α 97.147→97.199, β 99.406→99.533, γ 100.995→100.910°, i.e. at most 0.13° (2×10⁻³ rad). Over the same range a, b, c shorten 0.87, 0.94, 1.17 %, summing to about the 3.0 % volume change. Fig. 6 shows flat γ″ angles.

**Alternatives.** The angle changes exceed their errors, so some shear is present, but it is about a fifth of the axial strain or less.

**Strongest reading.** γ″ compresses mainly along its axes. The principal strains from 8.4 to 12.6 GPa, computed from the Table S4 cells, are −1.23, −0.97 and −0.79 %, a modest anisotropy, against −2.70, −1.33 and +0.10 % across γ′. Shear of the cell angles is not how the strain is taken up. The paper's conclusion on distinct compression mechanisms (p. 29) rests on the lattice-parameter compressibilities, and p. 21 itself says the three γ″ axes compress alike, so only this sentence needs correcting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S4; Fig. 6; p. 21; p. 29
- **Would settle it:** A strain-tensor decomposition from the Table S4 cells.
- **Summary:** γ″ angles change by at most 0.13° while the axes shorten 0.9–1.2 %; only this sentence needs correcting.

### C-05: DFT follows the lattice data

**Check.** Read from Figs. 5 and 6: largest offsets are for β (b low by about 0.12 Å, angle low by about 0.9°), within the stated few percent. Trends match.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6
- **Summary:** Lengths agree to about 1.5 % and angles to about 1°.

### C-06: Share of volume loss from transitions

**Claim (verbatim).** "There is a total volume reduction of 25% from ambient pressure to 12.6 GPa. Approximately 16% of the volume reduction arises from the structural transformations" (p. 23)

**Internal evidence.** V/Z 146.47 → 110.91 Å³ = 24.3 %. Steps 9.0 + about 6.5 + about 1 = about 16.5 percentage points, about 70 % of the reduction, not 16 % of it.

**Strongest reading.** Total about 24 %, of which about 16 points are transition jumps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S1–S4; Fig. 8
- **Would settle it:** Reword as percentage points.
- **Summary:** The jumps are about 16 percentage points of a 24 % reduction, so about two thirds of it.

### C-07: β-phase bulk modulus

**Claim (verbatim).** "The bulk modulus determined from our experiments is 53.9 GPa" (p. 26, Table 3, Abstract)

**Internal evidence.** Only 10⁻⁴ and 0.2(1) GPa are used. B = V ΔP/(−ΔV) = 585.89 × 0.1999 / (585.89 − 583.59) = 50.9 GPa from the tabulated, rounded pressure, against 53.9 (which would follow from an unrounded pressure near 0.21 GPa). The Methods give 0.05 GPa accuracy, the SI ±0.1 GPa. With ΔP = 0.2 ± 0.1 GPa the range is 25–76 GPa; even ±0.05 GPa gives 38–64. Table 3 quotes ±3.0 and calls it a linear fit; a line through two points has no residual to give that error.

**Literature.** The cited finite-difference form is just the definition of B [C-012].

**Alternatives.** Ruby uncertainty at 0.2 GPa dominates the result (P-3, P-13).

**Standard practice.** Several points below the transition, or an ultrasonic or DFT cross-check (P-13, P-16).

**Strongest reading.** β compresses with B of order 50 GPa, uncertain by about ±25 % (±0.05 GPa) to ±50 % (±0.1 GPa). The paper notes that only a few points were available (p. 25–26), but the abstract and conclusion quote 54(3) GPa without that caution, so the narrower statement makes this Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. 9; Table 3
- **Would settle it:** Five or more β-phase volumes between 0 and 0.2 GPa with pressure known to 0.01–0.02 GPa (gas-cell or capillary).
- **Summary:** Two points cannot fix B0 to 3 GPa; with the stated pressure errors the range is about 38–64 or 25–76 GPa.

### C-08: Lower compressibility than the ME study

**Claim (verbatim).** "Compared with previous studies using 4:1 methanol-ethanol, the present experiments reveal a different pressure-induced structural evolution and signiﬁcantly lower compressibility." (Abstract)

**Internal evidence.** Fig. 9: ME gives about 581.9 Å³ at 0.14 GPa (ΔV ≈ 3.9 Å³), He 583.59 Å³ at 0.2(1) GPa (ΔV = 2.3 Å³). The ratio of fitted moduli (53.9 / 21.2) rests on one He interval with about 50 % pressure uncertainty (C-07). No uncertainty is given for 21.2 GPa.

**Literature.** The earlier study also reported strongly anisotropic β compressibility [C-001]; its full data table was not read.

**Alternatives.** Pressure-gauge offsets at very low pressure; sample bridging or stress in the earlier run; He uptake (E-02). The HP phases of the two studies are different structures, so their moduli do not test this.

**Strongest reading.** β appears less compressible in this He run than in the earlier ME run, by a factor that is poorly fixed. The paper's own reply is that only a few points exist and that the earlier compressibility 'might be overestimated' (p. 25–26), and its DFT modulus (64.7 GPa) lies nearer the He value; the abstract's 'significantly' goes further than that.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Table S1; C-001
- **Would settle it:** Both media in the same run or beamline, with many points below 0.2 GPa.
- **Summary:** The raw volumes suggest less compression in He for β, but significance is not shown.

### C-09: β′ bulk modulus

**Claim (verbatim).** "The experimentally determined bulk moduli of 88(6), 94(6), and 103(6) GPa for β′" (Conclusion, p. 29; Table 3)

This claim is the β′ value, 88(6) GPa. It is not marked headline: the abstract quotes only the β and highest-pressure values.

**Internal evidence.** Refit of the six Table S2 points (third-order Birch–Murnaghan, σ_P = 0.1 GPa): with B0′ = 3.7, V0/Z = 133.18 Å³ and B0 = 103 ± 5 GPa; with V0 fixed at 133.2, B0 = 102, B0′ = 4.0; free fit B0 = 107 ± 22. Table 3's own parameters predict pressures low by 0.04 to 0.37 GPa, growing with pressure. Model-free: −ΔP/Δln V between 0.3 and 2.7 GPa = 2.4/ln(796.95/779.28) = 107 GPa at about 1.5 GPa; B0 = 88 would need B0′ ≈ 13. The paper's β′ elastic constants give a Reuss modulus of 111 GPa at 1.8 GPa, matching the data and not 88 + 3.7 × 1.8 = 95.

**Alternatives.** Pressure rounding (±0.05) is too small and not monotonic.

**Strongest reading.** β′ is stiffer than β, with B0 near 105 GPa for B0′ ≈ 4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S2; Table 3; SI elastic constants
- **Would settle it:** Publish the P–V input and fit output; refit.
- **Summary:** The tabulated β′ volumes give about 104 GPa, not 88; 88 underpredicts the pressure by 0.37 GPa at 2.7 GPa.

### C-10: γ′ bulk modulus

**Claim (verbatim).** "94(6), and 103(6) GPa for β′, γ′, and γ″" (Conclusion, p. 29; Table 3)

This claim is the γ′ value, 94(6) GPa. It is not marked headline: the abstract does not quote it.

**Internal evidence.** Refit of Table S3: free BM3 B0 = 84 ± 27, B0′ = 3.2 ± 4.9 (correlation −0.99); B0′ = 4 gives 80 ± 3; B0′ = 3 gives 85; V0 fixed at the quoted 124.7 gives 99 with B0′ = 0.75. Table 3 parameters leave residuals up to +0.26 GPa. Secant modulus 102 GPa at 5.35 GPa.

**Standard practice.** V0–B0–B0′ covariance and what was fixed (P-16).

**Strongest reading.** B0(γ′) is about 80–100 GPa: 80 ± 3 at B0′ = 4 and 85 ± 3 at B0′ = 3 with V0 free, 99 ± 3 with V0 held at 124.7 Å³ (B0′ then 0.75). Table 3 gives V0/Z = 124.7(2) and B0′ = 3.0(3) beside 94(6) (p. 27), and the conclusion (p. 29) uses the value to say that the high-pressure phases are stiffer than β (54 GPa), which holds across this range. The number needs a wider uncertainty and stated constraints.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3; Table 3
- **Would settle it:** State which parameters were fixed and report the covariance; more points or a measured V0.
- **Summary:** γ′ data allow about 80–100 GPa depending on constraints, so ±6 is too narrow; the comparison with β is unaffected.

### C-11: γ″ bulk modulus

**Claim (verbatim).** "103(6) GPa for β′, γ′, and γ″" (Conclusion, p. 29; Abstract)

This claim is the γ″ value, 103(6) GPa.

**Internal evidence.** Four points from 8.4 to 12.6 GPa. A free BM3 fit is degenerate (B0 26 ± 227 GPa). With V0 held at the Table 3 value, 122.7 Å³, the fit gives B0 = 104 ± 4 GPa and B0′ = 3.6 ± 0.8, reproducing Table 3. With V0 free, B0′ = 4 gives 99 ± 4, B0′ = 3 gives 110 and B0′ = 6 gives 81. V0 is not measured, and the paper does not say what was held (P-16).

**Strongest reading.** 'Approximately 103 GPa' stands for the usual B0′ of 3 to 4 (99–110 GPa). The paper should state how V0 was constrained; a B0′ far from 4 would change the value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S4; Table 3
- **Summary:** The data reproduce about 103 GPa with V0 held at 122.7 Å³ or B0′ near 4; the constraint is not stated.

### C-12: Stiffness rises along the sequence

**Claim (verbatim).** "Accordingly, the bulk modulus increases from 54 GPa for the β phase to approximately 103 GPa for the highest-pressure polymorph." (Abstract; p. 27–28)

**Internal evidence.** At a common B0′ = 4 the refits give β′ 103, γ′ 80, γ″ 99 GPa: not monotonic. Secant moduli are 107 (β′, 1.5 GPa), 102 (γ′, 5.4 GPa), 139 (γ″, 10.5 GPa), so γ′ is no stiffer than β′ even at higher pressure.

**Alternatives.** Other B0′ choices change the order, which is the point: the data do not fix it.

**Strongest reading.** All three high-pressure phases are stiffer (roughly 80–110 GPa) than β (of order 50 GPa), so the rise from β to γ″ holds in that form. The 54 GPa starting value is poorly fixed (C-07), and the "systematic increase" from phase to phase (p. 27–28) is not shown; the conclusion (p. 29) claims only that the high-pressure phases are stiffer than β.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S1–S4; Table 3
- **Would settle it:** Refit all phases with stated, consistent constraints.
- **Summary:** The rise from β to the high-pressure group holds; the 54 GPa value is poorly fixed and a step-by-step rise is not shown.

### C-13: DFT moduli within experimental errors

**Claim (verbatim).** "the calculated bulk moduli reproduce the experimental values within the corresponding experimental uncertainties" (p. 27)

**Internal evidence.** 'For all four polymorphs' precedes the sentence. β: (64.7 − 53.9)/3.0 = 3.6; p. 26 calls this gap small and typical, but the p. 27 sentence says 'within the corresponding experimental uncertainties'. β′: the data give about 104 ± 5 against 87.1. γ′, γ″ agree within the true, wider, uncertainties.

**Strongest reading.** Calculated and measured moduli agree to about 20 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3; Table S2
- **Would settle it:** Refit and compare with realistic errors.
- **Summary:** For β, 64.7 against 53.9(3.0) is 3.6 σ; refit β′ data also disagree with 87.1.

### C-14: V0 decreases

**Check.** (146.5 − 122.7)/146.5 = 16.2 %; refits give V0 of 133.2, 125.4 and 122.9 Å³ (B0′ = 4), same order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 3
- **Summary:** V0 falls 16 % along the sequence.

### C-15: Comparison with α-Cu3V2O8

**Claim (verbatim).** "The current bulk modulus also aligns well with the bulk modulus of α-Cu3V2O8 (B0 = 58(9) GPa)" (p. 26)

**Literature.** The abstract of ref. 5 gives B0 = 52 GPa for α-Cu3V2O8 [C-003]. The number 58(9) GPa appears in the preprint of ref. 4 as the modulus of ambient-pressure Zn2V2O7 [C-002]. Ref. 5's full text was not reached, so 58(9) may also appear there.

**Strongest reading.** The comparison holds with 52 GPa.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-002
- **Would settle it:** Check ref. 5 full text and quote its value.
- **Summary:** The cited paper’s abstract gives 52 GPa; 58(9) is the Zn2V2O7 value in ref. 4.

## Group C summary

- Verdicts: 3 Supported, 7 Partially Supported, 0 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-09, C-13
- Registry changes made in this phase: none
