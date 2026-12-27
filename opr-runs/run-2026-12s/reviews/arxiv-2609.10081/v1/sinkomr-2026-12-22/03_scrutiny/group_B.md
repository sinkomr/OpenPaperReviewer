# Group B: Transport

### B-01: Low-T resistivity

**Check.** Fig. 2a shows the fit departing above roughly 60-70 K. No fit window, exponent uncertainty or alternative exponent is given (P-2); nothing later depends on the exponent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2a
- **Summary:** The T^2.5 curve follows the data at low temperature; the mechanism mix is offered only as general attribution.

### B-02: Residual resistivity ratio

**Check.** 43 µΩ cm at 300 K over about 2.4 µΩ cm at low temperature is 18.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 2a
- **Summary:** About 43/2.4 µΩ cm from Fig. 2a gives 18.

### B-03: Value of the anomalous Hall conductivity

**Claim (verbatim).** "At room temperature, Fe3Ge shows a large intrinsic anomalous Hall conductivity of ~ 380 Ω-1 cm-1" (Abstract; p. 5; Figs. S2c, S2e)

**Internal evidence.** Read from Fig. S2a at 300 K: rho_xx = 96 µΩ cm (I ∥ x), rho_zz = 43 µΩ cm. Fig. S2d: rho_A = 1.90 µΩ cm. Then sigma = rho_A/(rho_xx rho_zz) = 1.90e-6 / (96e-6 x 43e-6) = 460 Ω-1 cm-1 (reading uncertainty about ±3 %). Fig. S2e instead plots the 300 K point at rho_zz rho_xx = 4.95e3 µΩ2 cm2, while 96 x 43 = 4.13e3; with 4.95e3 one recovers 384. At 200 K the same check gives 0.60/(23 x 64) = 408 against 340 in Fig. S2c. The panels are therefore mutually inconsistent by a factor near 1.2.

**Literature.** A related study of Fe3Ge (C-001) reports a maximum near 550 at 220 K for this geometry; a polycrystal gives 175 at room temperature (C-008). Values depend on specimen and configuration.

**Alternatives.** Fig. S2a may show different specimens from those used for sigma, or one resistivity curve may be mis-scaled. The paper gives neither.

**Standard practice.** Two specimens (I ∥ x and I ∥ z) enter one conductivity, so their geometric factors need stating (P-2); none is.

**Strongest reading.** Fe3Ge has an anomalous Hall conductivity of several hundred Ω-1 cm-1 at 300 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S2a, S2d, S2e; C-001
- **Would settle it:** A table of rho_xx, rho_zz and rho_A at each temperature on the specimens used, with the geometric-factor uncertainty.
- **Summary:** The plotted resistivities give about 460, not 385, at 300 K; the AHC is large but its value is uncertain by about 20 %.

### B-04: Comparison with kagome magnets

**Check.** Table S4 lists about 125 for Fe3Sn2 at 300 K. The Mn3X values were not checked in this run, so this rests on recollection and is a flag only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Summary:** The loosely worded comparison holds for either value of the conductivity on recollection of the field; the cited sources were not opened.

### B-05: Intrinsic mechanism

**Claim (verbatim).** "both the scaling analysis and the theoretical calculations (Fig. S2) suggest that the AHE in Fe3Ge is dominated by the intrinsic mechanism" (p. 5; Abstract; Conclusion)

**Internal evidence.** Fig. S2e is close to linear in rho_xx rho_zz (slope 392). Yet Fig. S2c shows sigma_A rising from about 230 at 50 K to 390 at 250 K, a 70 % change that a single temperature-independent intrinsic term with no other contribution does not give. The calculated 420 sits on a narrow peak at E_F (Fig. S2f), so agreement is sensitive to the Fermi level. The side-jump estimate is an order-of-magnitude argument.

**Literature.** [36] (C-004) and [37] (C-008) also conclude intrinsic dominance, for other configurations or polycrystals. [27] (C-002), cited by the paper, concludes that both skew-scattering and intrinsic parts contribute, with skew scattering dominant at low temperature.

**Alternatives.** Spin reorientation and magnetization change could make the intrinsic term depend on temperature; skew scattering could also. The paper separates neither.

**Standard practice.** Scaling over temperature with six points on one specimen pair is the common first test (P-4) but not decisive.

**Strongest reading.** A substantial intrinsic contribution is consistent with the data and calculation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S2c, S2e; C-002
- **Would settle it:** A multi-variable scaling analysis (including skew scattering) over a set of crystals with different residual resistivity.
- **Summary:** The scaling is compatible with a large intrinsic part, but sigma_A changes from 230 to 390 with temperature and scaling cannot exclude side jump or a skew term.

### B-06: Transverse magnetoresistance

**Check.** The curves show what the sentence states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 2c
- **Summary:** Fig. 2c shows negative transverse MR at 100-300 K and a low-field minimum with high-field rise at 50 K.

### B-07: MR peak and saturation field

**Check.** Fig. S4 shows the dashed peak positions at or just above magnetization saturation, on samples the paper states have identical geometry. No uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, Figs. 2d, S4
- **Summary:** The MR maxima sit close to the knees of M(H) at all six temperatures.

### B-08: AMR origin of the MR peak

**Check.** With I ∥ H ∥ c and easy-plane moments, rotation toward I raises rho until saturation (B-07). Domain-related contributions are not separately excluded; an angular MR scan would add to this but is not needed for the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Summary:** Moment rotation from the plane to the current direction, ending at saturation, explains sign and field scale.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
