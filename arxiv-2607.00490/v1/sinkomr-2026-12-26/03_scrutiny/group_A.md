# Phase 3: Group A, Model formulation

### A-01: printed equations need correction to reproduce the results

**Claim (verbatim).** "Closed-form expressions for the transmission coefficient S21 in two-port measurements are derived, enabling accurate determination of resonator frequency and coupling Q-factors." (Sec. V, p. 12)

**Internal evidence.** Eqs. (26)-(29) follow from the four-port relations. The inputs do not: Eq. (2) has one electrical length (A-02), Eq. (16) lacks (ε_r - 1) (A-03), Eq. (23) lacks a factor 2 (A-04) and the port labels do not match (A-05). I re-implemented Eqs. (2)-(31): with those four corrections the Table II Q_c values are reproduced to within 3% and Fig. 7(b) is reproduced; non-pad f_r agree within 20 MHz, pad f_r within 46 MHz. Extraction of f_r and Q_c is by numerical fitting of S'21, which the paper states, so the closed form is for S'21 only.

**Literature.** Göppl et al. give the CPW normalisation that shows the factor 2 [C-004]; Besedin and Menushenkov restrict their coupled-line treatment to equal phase velocities [C-002].

**Alternatives.** The authors' code is probably correct and only the typesetting or description is incomplete; the reproduction with corrections supports this. It does not help a reader who uses the printed equations.

**Standard practice.** A model paper should allow an independent implementation to give the same numbers (P-2). No code is offered (P-1).

**Strongest reading.** With the corrections listed, the formulation reproduces the paper's model values. As printed it does not. The best reply, that Eqs. (17)-(18) already give each mode its own ε_eff and the errors are typographical, does not reach the reader of Eq. (2), which states θ = βl_c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-02, A-03, A-04
- **Basis:** paper: Eqs. (2), (16), (23), Table II
- **Would settle it:** Publish corrected Eqs. (2), (16), (23), the port convention and reference code that regenerates Table II.
- **Summary:** The network reduction is right, but the printed inputs (Eqs. 2, 16, 23) do not reproduce the paper's own results until corrected.

### A-02: one electrical length for two modes

**Claim (verbatim).** "The entries of the impedance matrix in (1) can be determined through even- and odd-mode analysis [17]:" (Sec. II-A, Eqs. (1)-(2), p. 3)

**Internal evidence.** Eq. (2) uses one θ = βl_c for both modes, while Eq. (17) computes separate ε_eff,e and ε_eff,o (I get 5.01 and 5.47 at d = 5 µm). Recomputation with all other equations (corrected as in A-03 to A-05): with one θ (mean of the modes), Res. 1, 2 and 7 give Q_c = 9.0, 15.8, 25.0 ×10³ against 17.1, 30.7, 54.1 in Table II, and the Fig. 7 sweep gives 18.1-19.6 ×10³ against 44 to 10.5 ×10³. With θ_e = ω√ε_eff,e l_c/c and θ_o likewise: 17.0, 30.6, 52.6 and 43.7, 36.6, 20.9, 11.8, 10.6 ×10³ (l_s = 0, 500, 1500, 3000, 3800 µm), matching the paper. A single θ built from the isolated line's ε_eff gives the same flat behaviour.

**Literature.** The equal-velocity assumption under which one θ is valid is stated as a restriction by Besedin and Menushenkov [C-002]. [17] could not be opened [C-010].

**Alternatives.** The computed figures were presumably made with two electrical lengths; the agreement above indicates this. The alternative that my implementation is wrong is made unlikely by its matching Fig. 6(c), Table II Q_c and Fig. 7(b).

**Standard practice.** Coupled lines in an inhomogeneous dielectric need cot θ_e and cot θ_o separately (P-13).

**Strongest reading.** Eq. (2) holds only for equal mode velocities; the general form is needed here and is what reproduces the results.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Eqs. (17)-(18), Fig. 7(b), Table II; C-002
- **Would settle it:** Replace Z0,m cot θ by Z0,m cot θ_m (and csc likewise) with θ_m from ε_eff,m.
- **Summary:** A single electrical length for both modes gives Q_c about half the Table II values and almost no position dependence.

### A-03: Eq. (16) omits (ε_r - 1)

**Claim (verbatim).** "Similarly the partial capacitance Cd,m are computed by the following equations:" (Sec. II-A, Eq. (16), p. 5)

**Internal evidence.** C_d is the dielectric-region contribution added to the two air capacitances (Eq. 3). Eq. (16) prints C_d = ε0 C_p. Fig. 4 labels the region ε_r - 1 and Eq. (22) carries (ε_r - 1). Recomputed at d = 5 µm: as printed ε_eff = 1.38, Z0e = 103 Ω; with (ε_r - 1) = 10.45, ε_eff = 5.01, Z0e = 54.3 Ω, matching Fig. 6(c).

**Literature.** Not needed.

**Alternatives.** A typographical omission; Fig. 6 was computed with the factor.

**Standard practice.** P-12: limit check.

**Strongest reading.** The computed results include the factor; the printed equation does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (16), Eq. (22), Fig. 4
- **Would settle it:** Restore (ε_r - 1) in Eq. (16).
- **Summary:** Eq. (16) omits the factor (ε_r - 1); as printed it gives ε_eff ≈ 1.4 and Z0 ≈ 100 Ω.

### A-04: Eq. (23) lacks a factor 1/2

**Claim (verbatim).** "The effective dielectric constant, εeff,r, and characteristic impedance, Zr, for the top-grounded CPW line can be calculated using conformal mapping techniques" (Sec. II-B, Eqs. (22)-(23), p. 5)

**Internal evidence.** With Table I values Eq. (22) gives ε_eff = 5.26 and Eq. (23) as printed gives Z = 101.6 Ω. With 1/(2cε0√ε_eff ΣK/K') it gives 50.8 Ω and L = Z√ε_eff/c = 388.8 nH/m, which is the 388 nH/m quoted on p. 11.

**Literature.** For a planar CPW, Göppl et al. give L = (μ0/4)K(k0')/K(k0) and C = 4ε0 ε_eff K(k0)/K(k0') [C-004], that is Z = K'/(4cε0√ε_eff K); Eq. (23) with its two equal terms gives twice this. [21] not opened.

**Alternatives.** Typographical; the paper's own 388 nH/m implies the correct factor was used.

**Standard practice.** P-12.

**Strongest reading.** ε_eff is consistent with standard results; Z_r needs the factor 1/2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (23), Table I, p. 11 (L = 388 nH/m); C-004
- **Would settle it:** Restore the factor 2 in the denominator of Eq. (23); check Eqs. (34)-(35) the same way.
- **Summary:** Eq. (23) lacks a factor 1/2: it gives 101.6 Ω for the Table I line, not about 50 Ω.

### A-05: port labels conflict with Eq. (2)

**Claim (verbatim).** "an example that the feedline is connected to port 1 and port 2 of the coupler, while the short-end and open-end sections of the λ/4 resonator are connected to port 3 and port 4" (Sec. II-B, p. 5)

**Internal evidence.** Eq. (2) has Z12 proportional to (Z0e - Z0o) cot θ and Z14 to (Z0e + Z0o) csc θ, so ports 1 and 4 are the two ends of one line and ports 1 and 2 are the same end of two lines. Computed with feed line on ports 1-2: |S'21| = 0.007-0.02 from 3 to 6.5 GHz. With feed line on ports 1 and 4 (short on 2, open on 3): |S'21| = 1 off resonance with a notch at resonance.

**Literature.** Not needed.

**Alternatives.** A relabelling between Eq. (2) and Fig. 1(d).

**Standard practice.** P-2.

**Strongest reading.** The method works once ports are relabelled consistently.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2)
- **Would settle it:** State one port convention and apply it to Eq. (2) and Eqs. (24)-(29).
- **Summary:** In Eq. (2) ports 1 and 2 lie on different conductors, so this assignment gives |S'21| ≈ 0.02 away from resonance.

### A-06: port elimination

**Check.** The port elimination is algebraically correct. Evidence: Eqs. (24)-(29).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (24)-(29)
- **Summary:** The port elimination is algebraically correct.

### A-07: lumped-stub pad model

**Claim (verbatim).** "This ending pad can be modeled as two microwave open-circuited stubs in parallel" (Sec. II-C, p. 6)

**Internal evidence.** Table II: for Res. 6-10, f_r is within 0.8% of HFSS and Q_c within 1.7-25%. Only one pad geometry is used. My implementation of Eqs. (30)-(31) gives f_r 28-46 MHz above the Table II model values; the cause is not determined (the role of g0 = 55 µm is not stated). The intro's wording is 'accurately capturing its effects'.

**Literature.** Li et al. use fitted end corrections for a circular structure [C-001].

**Alternatives.** Agreement at one geometry does not show accuracy for other pads.

**Standard practice.** A pad-size sweep against FEM would be usual.

**Strongest reading.** Adequate for this pad at the 1% (f_r) and 25% (Q_c) level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Would settle it:** Sweep pad length and width against HFSS.
- **Summary:** The lumped stubs reproduce the FEM shift within 1% in f_r and 25% in Q_c, for one pad geometry.

### A-08: interconnects and spurious modes

**Check.** No simulation or measurement with and without the interconnects is shown. Evidence: asserted without evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II-D
- **Would settle it:** The missing test or number, shown in the paper.
- **Summary:** No simulation or measurement with and without the interconnects is shown.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
