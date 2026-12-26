# Group D: micellar length

### D-01: micellar lengths

**Claim (verbatim).** "Table III lists the values of G0 , G′min , G′′min , and τ obtained from dynamic viscoelastic measurements together with the micellar length L calculated using the modified scaling law in Eq. (22)." (Sec. IV A, p. 11; Table III)

**Internal evidence.** I evaluated Eq. 22 with the tabulated G0, G'min, G''min, T = 298 K, m = 18, w = 0.85 nm. The L in Table III then fixes sigma_E. It comes out at about 2800 Pa (II) and 1700 Pa (III), far outside the 105 to 440 Pa of Fig. 6 (II spans 191 to 221 Pa); using delta n0/C for sigma_E gives L = 4.6 and 4.5 um instead of 26.5 and 18.8. Other rows need sigma_E from about 96 (X) to 470 Pa (XVI); with delta n0/C as stress (which matches the mean stresses of Fig. 6 for I to VI), Table III/computed is 5.8 (II), 4.1 (III), 0.52 (XV), 0.62 (VIII), 0.66 (X) and 1.5 (XVI), against quoted uncertainties of 2 to 26%. The stress used for each row is not given. Also G''min > G'min for II, unlike the other rows. Eq. 22 makes an equilibrium length depend as sigma_E^(2/3) on the capillary window, because l_p is taken from C c_V/delta n0.

**Literature.** Tan et al. 2021 support an exponent of 0.82 with an independent entanglement length [C-005]; the prefactor 0.317 was not checked [C-008].

**Alternatives.** An unstated different stress average could explain some rows, not II or III.

**Standard practice.** State sigma_E and l_e per solution; use a persistence length independent of the extensional run (P-15).

**Strongest reading.** Lengths of order micrometres follow from the scaling form; the tabulated values are not reproducible from the stated equation and data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 22, Table III, Fig. 6
- **Would settle it:** A table of sigma_E, l_p and l_e used for each row.
- **Summary:** Eq. 22 with the paper's inputs does not give several Table III lengths.

### D-02: validation against Granek and Cates

**Claim (verbatim).** "These results show that the structural parameters estimated in this study are consistent with the previous findings of Granek and Cates,8 which supports the use of the modified scaling law" (Sec. IV A, p. 12)

**Internal evidence.** With l_e = 3 um and L > 11 um in Eq. 20, G'/G'' = (11/3)^0.8 = 2.83; Eq. 21 then gives L > 43 um, not 59 um. The reported conventional 15.2 um (l_e = 3.05 um) converts through Eqs. 20 and 21 to 59 um, not 114.9 um. The corrected bound (43 um) and the converted conventional length (59 um) still satisfy the inequality, so the arithmetic errors do not reverse the comparison. Exceeding a lower bound is a weak test: any larger length passes.

**Literature.** [8] gives explicit chain-length estimates for CTAC/NaSal/NaCl systems per its abstract [C-007]; the CTAB value of 11 um was not checked in the full text.

**Alternatives.** A different l_e for the two laws is not stated.

**Standard practice.** An independent length measurement, or agreement with a two-sided value.

**Strongest reading.** The measured correlation and entanglement lengths (313 nm, 3.05 um) are close to the quoted 350 nm and 3 um, and L = 15.2 um exceeds the 11 um bound; this does not test the modified law.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 20, 21, p. 12
- **Would settle it:** Show the moduli and arithmetic for this solution.
- **Summary:** Consistency of xi, le and L holds; 59 and 114.9 um do not follow and the modified law is not tested.

### D-03: strain amplitude sensitivity

**Claim (verbatim).** "Substituting these values into Eq. (22) yielded an estimated micellar length of L = 9.8 ± 1.7 µm, comparable to L = 11.7 ± 2.0 µm obtained at a strain amplitude of 0.01" (Sec. IV A, p. 12)

**Internal evidence.** Scaling Table III's VI value by (1.70/4.28)^(-5/9) from l_e and ((1.61/0.32)/(4.46/0.44))^(1/0.82) from the modulus ratio, at the same sigma_E, gives 8.3 um, not 9.8. G0 itself drops from 4.28 to 1.70 Pa, so the response at 300% is strongly nonlinear.

**Literature.** None.

**Alternatives.** A different sigma_E would change it, but the equal relative uncertainties suggest the same one.

**Standard practice.** State all inputs.

**Strongest reading.** The two estimates are of the same order (8 to 12 um).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 22, Table III
- **Would settle it:** Give sigma_E used.
- **Summary:** Recomputation gives 8.3 um; same order only.

### D-04: no length dependence at fixed concentration

**Claim (verbatim).** "Although the stress-optical coefficient showed apparent correlations with micellar length and Kuhn length, neither exhibited a clear systematic relationship at a fixed micellar molar concentration." (Abstract; Sec. IV B)

**Internal evidence.** At 0.030 M, |C| varies only from 3.53 to 3.99e-7 Pa^-1, comparable to its error bars, so no length-like variable can show a strong dependence, whatever its correct value. The L values themselves are in doubt (D-01) and b_K is proportional to c_V/sigma_E by construction (D-05).

**Literature.** Consistent with the usual insensitivity of C to chain length [C-002].

**Alternatives.** A weak dependence below about 10% cannot be excluded.

**Standard practice.** Adequate as a null statement.

**Strongest reading.** The claim as written, as a statement that C is nearly flat at 0.030 M.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II, Figs. 10, 11
- **Summary:** C is flat at 0.030 M, so no clear dependence on L or b_K appears.

### D-05: Kuhn length correlation

**Claim (verbatim).** "Thus, the positive correlations between bK and |∆α| or |C| partly arise from their mathematical relationships and do not necessarily indicate a direct effect of Kuhn length" (Sec. IV B, p. 14)

**Internal evidence.** The relationship is entirely built in, not partly: from Eqs. 13, 14, 17, b_K is a constant times C c_V/delta n0 = c_V/sigma_E. Values run from 12 nm (I) to 114 nm (VII) by my recomputation; a persistence length changing that much with composition is not discussed.

**Literature.** None opened.

**Alternatives.** Not applicable.

**Standard practice.** An independent persistence length (P-8).

**Strongest reading.** b_K here is not an independent structural measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 13, 14, 17, Fig. 11
- **Would settle it:** Independent b_K from scattering.
- **Summary:** b_K is wholly determined by c_V over the mean stress.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
