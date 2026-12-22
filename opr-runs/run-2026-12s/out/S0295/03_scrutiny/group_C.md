# Group C: model and theory

### C-01: finite-slip solution

**Claim (verbatim).** "We therefore extend the Stokes–Ohm crossover solution to finite-slip boundary conditions, following the boundary formulation introduced for current-penetrable contacts in Ref. [2]." (Sec. III, p. 5; Eqs. (1)-(6))

**Internal evidence.** Eq. (3) solves Eq. (S2); Eqs. (5)/(S8) follow from the stated boundary conditions; numerical evaluation reproduces Eq. (S17) with the Gcorb of Eqs. (S19)-(S22) to 1e-5 at b = 0.01. Rows of Eq. (5) use 1/x terms as required.

**Literature.** The no-slip limit matches Levchenko and Schmalian Eqs. (3.24)-(3.32) [C-003].

**Alternatives.** The Navier condition is written with dj/dr, without the -j/r curvature term of the shear strain; repeating the calculation with that term changes Phi by about 2 percent or less at ls = 4 um, so it does not matter here.

**Standard practice.** Limits checked analytically and numerically.

**Strongest reading.** As a solution of the stated equations, as written. Its range of physical validity is a separate matter (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (3)-(6), S5-S22; C-003
- **Summary:** The solution was re-derived and evaluated here; it satisfies its boundary conditions and limits. The reference number is wrong (C-03).

### C-02: slip shifts the crossover

**Claim (verbatim).** "Finite ls increases the penetration of the azimuthal flow into the contact region and therefore quantitatively shifts the crossover between the viscous and Ohmic regimes." (Sec. III, p. 6; Abstract)

**Internal evidence.** Recomputed Phi with Table I values: at 10 K, ls = 0 gives 0.22, 0.28, 0.53 and ls = 4 um gives 0.60, 0.63, 0.76 for Rb = 11, 12, 18 um. The effect is large, not a small correction.

**Literature.** Consistent with the no-slip function of [C-003].

**Alternatives.** None for a model statement.

**Standard practice.** Fig. S1 shows the dependence.

**Strongest reading.** As written; the shift is large enough that ls must be known to extract lG.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (6), Fig. S1
- **Summary:** Recomputed: slip raises Phi at fixed b, and strongly so (0.22 to 0.60 for Rb = 11 um at 10 K).

### C-03: misnumbered references

**Claim (verbatim).** "For ls = 0, Eq. (6) reduces to the no-slip Stokes–Ohm crossover of Ref. [1]." (Sec. III, p. 6)

**Internal evidence.** The supplement's [1] is Levchenko and Schmalian (main-text [40]); its [2] is Raichev (main [42]); its [3] is Levin et al. 2023 (main [32]). The main text uses [1], [2], [3] in those senses (Gcorb, slip and potential jump 'Ref. [2]'; Hall-bar stars 'Ref. [3]'; 'our previous work [3, 6, 18]'), but main [1] is Narozhny, [2] is Hui and Skinner and [3] is Gurzhi 1963. [40] and [42] are cited only through the Supplemental Material entry [41].

**Literature.** The no-slip result is Levchenko and Schmalian's [C-003]. The full text of Hui and Skinner [C-007] has no finite-slip Corbino factor.

**Strongest reading.** The ls = 0 limit agrees with the Levchenko-Schmalian crossover.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: reference list, SM reference list; C-003; C-007
- **Would settle it:** Renumber the references; replace the 'link.aps.org' placeholder in [41].
- **Summary:** The reduction holds, but main-text Ref. [1] is a different review; several reference numbers point to the wrong works.

### C-04: Stokes limit

**Check.** Substituting Eq. (9) into Eq. (1) gives B^2 (Rb^2 - Ra^2) Gcorb / (16 pi m* ns nu); checked, units ohm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (9)-(10)
- **Summary:** The algebra reproduces Eq. (10).

### C-05: neglect of field dependence

**Claim (verbatim).** "The slip length itself can depend on magnetic field [2]. This does not affect the extraction of the quadratic low-field coefficient to leading order." (SM Sec. III, p. S4)

**Internal evidence.** With Table I, omega_c = 5.2e11 rad/s at 0.2 T and 2 omega_c tau2 = 4.1, 3.1, 2.2, 1.6 at 10-40 K (11 um); the model uses the zero-field viscosity throughout. Fig. 2's low-T traces curve upward in B^2: at 10 K the local slope rises from 5.4 to 6.9 kohm/T^2 (11 um), so alpha fitted to 0.2 T (6.6) is not the low-field coefficient (B-02).

**Literature.** The dissipative viscosity is eta/(1+(2 omega_c tau2)^2) [C-001]. The Corbino theory cited as [35] neglects this only where lee is below the cyclotron radius [C-002]; here lee is about 14, 3.4, 1.5, 0.85 um at 10-40 K against 0.7 um at 0.2 T. The abstract of the boundary-condition source reports considerably different results when the two are comparable [C-004].

**Alternatives.** With eta(B) and Table I, Phi(11 um, 10 K) rises from 0.60 to 0.96 at 0.2 T and the local slope by about 30 percent, like the data, but the predicted full-range alpha (about 11 kohm/T^2) is 1.7 times the measured one, so the parameters would have to change. Inverting the low-field slopes instead gives lG = 3.3, 3.2, 3.1 um at 10 K, not 2.6, 2.6, 2.9.

**Standard practice.** Fit restricted to 2 omega_c tau2 << 1, or the field-dependent coefficients included.

**Strongest reading.** The B^2 coefficient at B -> 0 is unaffected by the field dependence of ls; the coefficient fitted up to 0.2 T differs from it at low T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S29, Table I, Fig. 2; C-001; C-002; C-004
- **Would settle it:** Refit alpha in windows of |B| up to 0.05, 0.1 and 0.2 T, and solve the crossover with eta_xx(B) to compare the predicted R(B) with Fig. 2.
- **Summary:** Field dependence of the viscosity is ignored up to 0.2 T, where 2 omega_c tau2 reaches 4; the low-temperature traces curve, and extracted values depend on the fit window.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
