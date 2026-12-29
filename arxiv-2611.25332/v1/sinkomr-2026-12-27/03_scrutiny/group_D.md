# Group D: Fitted quantities

### D-01: A and C_g at +0.4 V

**Claim (verbatim).** "Fitting the data using Eq. (4) yields A = 0.96 ± 0.15 and Cg = (658 ± 108) fF, where the uncertainties represent standard deviations." (p. 3)

**Internal evidence.** The ten points read from Fig. 3(c) give means of 0.964 and 659 fF and population standard deviations of 0.15 and 108 fF, so the numbers match. Refitting the Fig. 3(b) points reproduces the plotted values (2 T: 1.125 and 666 fF; 5 T: 0.79 and 420 fF).

**Literature.** Not applicable.

**Alternatives.** The quoted spread is the scatter across fields, not an uncertainty of C_g: it excludes the normalisation (C-04), propagation error (C-01) and the fit range. At 5 T the single pole misses the data systematically, and fitting only below 20, 30 and 47 MHz gives τ = 17, 15 and 11 ns.

**Standard practice.** State the fit range and weighting; add systematic terms (P-2, P-5).

**Strongest reading.** As outputs of the stated fit, the values are correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fit outputs reproduce; the quoted spread is field-to-field scatter only.

### D-02: fitted capacitance agrees with the device structure

**Claim (verbatim).** "In addition, we confirm that the effective capacitance obtained from the fitting of the model with the experimental data is consistent with the capacitance calculated from the device structure." (abstract)

**Internal evidence.** ε_rε_0 S/d = 12.4 × 8.854×10⁻¹² F/m × (1.0×10⁻⁹ m²)/(1.5×10⁻⁷ m) = 732 fF, within one quoted standard deviation of 658 fF. The arithmetic holds.

**Literature.** The estimate takes the whole 20 µm × 50 µm gate. Ref 20 writes the gate-channel capacitance per unit length as εa/d with a the width of the edge channel [C-001], and ref 9 finds that in a gated sample edge plasmons are confined by the innermost incompressible strip, with a width that depends on filling factor [C-002]. Putting 732 fF on a 20 µm edge means a = 50 µm and a velocity L/τ = 20 µm / 8.5 ns ≈ 2 km/s. That is below the drift velocity of order 10⁴ m/s that ref 20 gives as the strong-screening limit, and far below the hundreds of km/s ref 8 measures on a gate-defined edge of weaker screening [C-003].

**The authors' best reply.** The low-frequency slope of T_r fixes A C_g without using the saturation: the products of the Fig. 3(c) points are 630–760 fF at 0.5–4 T (330 and 450 fF at the two highest fields). With A near 1 this is near 732 fF, and far above the roughly 15 fF of a 1 µm edge strip. So a large coupled capacitance is measured.

**Alternatives.** (i) The split into A and C_g depends on the normalisation: an unscreened ohmic reference gives C_g ≈ 1160 fF and A = 0.64 at 2 T, with the same product (C-04). (ii) The bulk under the gate may take part, for example between plateaus; C_g in Fig. 3(c) shows no clear dependence on filling factor, which neither confirms nor explains this. (iii) A itself rests on the assumed equality of the input lines (C-02).

**Standard practice.** Justify the area that enters a geometric estimate and check the implied velocity (P-10).

**Strongest reading.** The low-frequency coupling A C_g is of the order of the full-area parallel-plate value, and with the paper's normalisation the fitted C_g is close to it. That this confirms the circuit model or the value of C_g is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: pp. 3–4; C-001; C-002
- **Would settle it:** capacitance from gate length or width variation, or a measured delay through the gated section, compared with the fit.
- **Summary:** A large coupling is measured, but the fitted C_g depends on the normalisation and how the gated interior charges is not shown.

### D-03: linear T_r fits the small-ωτ limit

**Check.** Fig. 3(d) data are linear at all five fields, and with τ ≈ 0.8 ns at 2 T, ωτ ≈ 0.25 at 50 MHz. Consistency is all that is claimed; a linear rise is the low-frequency limit of any capacitive coupling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The data are linear, as the limit requires.

### D-04: slope follows the Hall resistance

**Check.** In Fig. 3(e), AC_gR_xy rises with B and flattens near 2–3 T and above 4 T. ν = nh/(eB) with n = 1.057×10¹⁵ m⁻² gives ν = 2 at 2.19 T and ν = 1 at 4.37 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 3(e) and the filling factors from the stated density.

### D-05: AC_g at −0.4 V

**Check.** The ten AC_g points read from Fig. 3(e) average 55.8 fF with population standard deviation 5.9 fF. The product is what the data fix, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from Fig. 3(e).

### D-06: C_g ≈ 58 fF, an order of magnitude smaller

**Claim (verbatim).** "Assuming that A is the same as that at Voff = +0.4 V, the effective capacitance is estimated to be Cg ≈ 58.1 fF, about an order of magnitude smaller than that at Voff = +0.4 V." (p. 4)

**Internal evidence.** 55.8/0.96 = 58.1 fF and 658/58.1 = 11. The data fix only A C_g below pinch-off, which the paper states.

**Literature.** A smaller coupling to an edge that runs around a depleted region is expected qualitatively [C-001].

**The authors' best reply.** A compares the two excitation routes, whose wiring is taken as equal (p. 3), and came out as 0.96 ± 0.15; the gate's geometry is carried by C_g. For the whole factor of 11 to sit in A it would have to fall to about 0.09, so a smaller C_g below pinch-off follows under any modest change of A.

**Alternatives.** A is still not measured below pinch-off. The product A C_g falls by 0.96 × 658 / 55.8 = 11; the data alone do not say how that splits.

**Standard practice.** Carry the unknown A as an uncertainty (P-2) and repeat the assumption where the conclusions state different capacitances.

**Strongest reading.** The product A C_g is about eleven times smaller below pinch-off.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 4
- **Would settle it:** an independent determination of A below pinch-off, for example from data to frequencies where ωτ approaches 1.
- **Summary:** Only A times C_g is measured below pinch-off; the stated assumption on A is plausible but should travel with the conclusion.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
