# Group C: Transport and doping

### C-01: 860 °C/3 h gives the highest Tc

**Check.** Table 1: 69 K, next 66 (4 h) and 63 (870 °C); S12, S13 give at most 66 K for 60 and 210 nm. One film per condition and no Tc definition or uncertainty (P-14, P-15), so the 3 K lead over 4 h is within unknown scatter; the statement is limited to the samples studied and holds for them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Highest Tc in every table and figure of the paper.

### C-02: narrowest transition

**Claim (verbatim).** "an optimal annealing condition of 860°C for 3 h, which yields ... the narrowest transition among the investigated samples." (Abstract)

**Internal evidence.** Table 1: ΔTc = 6.554 K at 3 h and 6.148 K at 4 h (Fig. S14 f: 6.15 K). D-devices are not narrower. So the 3 h film is narrowest only in the temperature series.

**Literature.** None needed.

**Alternatives.** The 0.4 K difference may be within film-to-film scatter, which is not measured.

**Standard practice.** Replicates (P-14).

**Strongest reading.** 860 °C gives the narrowest transition among the 3 h films.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Figs. 4d, S14
- **Would settle it:** Replicate films at 3 and 4 h.
- **Summary:** The 4 h film is narrower; the claim holds only across the temperature series.

### C-03: insulator to superconductor

**Check.** Fig. 4(a,c) shows upturning R(T) at 830, 840 °C and 0.5 h, and zero resistance at 860-880 °C.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly.

### C-04: lowest resistance, optimal carriers, minimal disorder

**Check.** Fig. 4(a) plots R/R(200 K), which carries no information on the size of the normal-state resistance. Carrier density and disorder are not measured (P-6, P-13).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Resistivity with geometry, and Hall data.
- **Summary:** A normalized curve cannot show lowest resistance.

### C-05: cause of suppression at high temperature

**Check.** Tc falls 69, 63, 49 K. At the same conditions 2212 fraction collapses at 880 °C (Table S1) and XPS does not measure oxygen content (B-02), so oxygen loss is not separated from phase change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Table S1
- **Would settle it:** Recover Tc by a low-temperature O2 anneal of the 880 °C film.
- **Summary:** Degradation is indicated; oxygen loss is not shown.

### C-06: Tc falls and ΔTc rises above 860 °C

**Check.** Table 1: 69/63/49 K and 6.55/7.17/9.59 K at 860/870/880 °C, matching Fig. 4(b) and S14.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct data, three films.

### C-07: duration optimum and its causes

**Check.** Tc is 0, 48, 53, 69, 66, 58 K for 0.5-5 h, so the optimum is shown. 'Insufficient crystallization' at short times conflicts with A-11, and disorder and instability at long times are not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d, Table S2
- **Would settle it:** Composition and connectivity against time.
- **Summary:** The Tc optimum holds; the assigned causes do not follow.

### C-08: optimum only for 110 nm

**Check.** Fig. S12: 60 nm films reach 65 K at 860 °C/2 h against 51 K at 3 h, so the optimum differs at 60 nm. Fig. S13: for 210 nm, 860 °C/3 h gives the highest Tc (66 K) of the conditions shown, so 'only for 110 nm' is wrong for 210 nm (P-11).

**Defence pass (Phase 7).** The sentence can also be read as 'these conditions give their best result at 110 nm', which Fig. 4(e) and S12-S13 bear out, and it adds that other thicknesses can differ. The narrower statement holds (the optimum differs at 60 nm), so the verdict is Partially Supported, not Contradicted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S12, S13
- **Would settle it:** Replicated thickness series.
- **Summary:** Holds for 60 nm; 210 nm films also have their highest Tc at 860 °C/3 h, by 1 K.

### C-09: dome-like dependence on hole concentration

**Claim (verbatim).** "Fig. 4(f) demonstrates that the extracted Tc follows the universal dome-like dependence [see SI for calculations] on hole concentration" (p. 8)

**Internal evidence.** SI S12 computes p from each Tc with Tc/Tc,max = 1 − 82.6(p − 0.16)² and picks the lower root. Fig. 4(f) then plots Tc against that p, with the same parabola. Recomputation reproduces the p values (e.g. 63 K gives 0.128). The points must lie on the curve. SI S12 says the plot 'should not be regarded as an independent experimental demonstration'; abstract and p. 8 present it as one.

**Literature.** Refs 11 [C-001] and 14 [C-002] vary doping independently, which is what a dome demonstration needs.

**Alternatives.** The 'dome' is the assumed formula.

**Standard practice.** p from an independent measurement (P-20).

**Strongest reading.** The films' Tc values can be converted to nominal p if one assumes the dome.

**Defence pass (Phase 7).** SI S12 states that the Tc-p plot is not an independent demonstration of the dome. The abstract ('produces the characteristic dome-like dependence') and p. 8 ('demonstrates') ignore that statement, so the severity is not capped. Critical kept.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI S12, Fig. 4f; C-002
- **Would settle it:** Hall or ARPES doping, with data on both sides of the optimum.
- **Summary:** The dome is built into how p is calculated.

### C-10: p = 0.16 for the best film

**Claim (verbatim).** "B44c 860 3 69 6.554 0.2398 0.16" (p. 8, Table 1 (the p of the optimal film))

**Internal evidence.** p = 0.16 follows only from setting Tc,max equal to this film's own 69 K. The cited studies' Bi-2212 crystals have Tc = 89 K [C-001, C-002]. With Tc,max = 89 K, 69 K gives p = 0.16 − sqrt((1 − 69/89)/82.6) = 0.108 (0.102 for 95 K), on the underdoped side. The paper's own S12 places the 860 °C sample in the underdoped region, which is at odds with p = 0.16.

**Literature.** Wang et al. take Tc(popt) as the maximum of a device swept through doping [C-002].

**Alternatives.** A lower intrinsic Tc,max from disorder or 2201 intergrowth is possible; then the formula's Z = 82.6 and popt are not established for these films either.

**Standard practice.** Material-appropriate Tc,max or independent p (P-10, P-20).

**Strongest reading.** p cannot be fixed from these data; if Bi-2212's usual maximum applies, the best film is underdoped near p ≈ 0.11.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002; paper: Table 1, SI S12
- **Would settle it:** Hall number on the 860 °C/3 h film.
- **Summary:** Optimal doping is assigned by definition, against an 89 K reference maximum.

### C-11: samples are underdoped

**Check.** Fig. S10 shows downward departure from linear R(T) at 860-880 °C, consistent with underdoping. Fit windows and exponents m are not reported, and the transition itself bounds any fit; porous multiphase films can also depart from linearity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10
- **Would settle it:** Report fit windows, m and T*.
- **Summary:** Consistent with underdoping, not a confirmation.

### C-12: oxygen governs carriers, disorder and coherence

**Claim (verbatim).** "these results establish that annealing-controlled oxygen stoichiometry governs carrier density and disorder, which in turn dictate superconducting phase coherence and transport properties." (p. 8)

**Internal evidence.** No carrier, oxygen or disorder measurement independent of Tc (B-08, C-09). p. 9 itself says annealing also controls phase formation, Bi loss and interdiffusion and that intrinsic doping dependence is not established.

**Literature.** Refs 56, 57 are, by their titles, general cuprate relations (not opened).

**Alternatives.** Phase mixture and connectivity alone can give the transport trends.

**Standard practice.** Separate the variables (P-6).

**Strongest reading.** Annealing conditions control transport in these films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-08, C-09
- **Basis:** paper: p. 8-9
- **Would settle it:** One-variable post-anneals with Hall data.
- **Summary:** The causal chain is not measured, and the paper's own caveats undercut it.

### C-13: transport is that of an inhomogeneous network

**Check.** Phase mixtures in Tables S1, S2 and SEM morphology support the caution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A fair limitation the paper states.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-09
- Registry changes made in this phase: none
