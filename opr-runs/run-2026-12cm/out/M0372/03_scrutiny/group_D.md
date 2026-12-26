# Group D: Constitutive bound and parameters

### D-01: displacement estimate needs no material constants

**Check.** Eqs. (10)-(11) contain only radii and λe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (10)-(11)
- **Summary:** True by inspection.

### D-02: upper bound on μ/εr

**Claim (verbatim).** "The agreement with the ideal-dielectric description of the disk then yields an upper bound on the ratio of the shear modulus to the relative permittivity, restricting the admissible range of either parameter once the other is known." (Abstract)

**Internal evidence.** Eq. (14) follows from σrr(λe) < σrr(1). The paper argues this from "continuity of radial traction"; what is continuous is force per length, and the disk thins while the annulus thickens. The review checked with that condition: the disk stress still falls, so the inequality holds. It does not need the annulus agreement. The bound is not tight: the same model with the measured λe fixes μ/εr (about 5.8 kPa at 4-7 kV, exact numerics), 25-28% below the bound.

**Literature.** Ideal-dielectric Maxwell stress is standard.

**Alternatives.** Electrode and lead stiffness add resistance, which keeps the inequality. Viscoelasticity makes μ an effective value at an unreported time [C-003].

**Standard practice.** P-2, P-3, P-13: no uncertainty; H0 is nominal (10% in H0 changes the bound by about 20%).

**Strongest reading.** As written, for effective parameters under the test's unreported timing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (13)-(14), Table 1; C-003
- **Summary:** The inequality holds under the stated model; it is loose and carries no uncertainty or time scale.

### D-03: values of the bound

**Check.** Recomputed with λo = 1.77: 13.2, 10.2, 7.98, 7.78, 7.83, 7.99 kPa, agreeing with Table 1 (the 2 kV difference is within rounding of λe). With λo = 80/45 the values are about 1% higher. P-2: no uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Eq. (14)
- **Summary:** Table 1 reproduces from Eq. (14).

### D-04: shear modulus range 30-50 kPa

**Claim (verbatim).** "the acceptable range for the shear modulus, between 30–50 kPa" (Sec. 4)

**Internal evidence.** Eq. (14) and Fig. 7b give only an upper limit, μ ≤ 8εr kPa: the shaded region extends down to the axis floor. For εr = 3 to 7 the upper limit runs from 24 to 56 kPa. Nothing shown sets a lower limit of 30 kPa. With εr = 3, values of 30-50 kPa are excluded.

**Literature.** Not needed.

**Alternatives.** The authors may mean that the limit is 30-50 kPa for typical εr (about 4-6); that is not what the sentence says.

**Standard practice.** P-8, P-9.

**Strongest reading.** μ is at most 24-56 kPa for εr = 3-7. The abstract and conclusions state only the bound, so no conclusion changes after this correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (14), Fig. 7b
- **Would settle it:** Replace with μ ≤ 8εr kPa, or add an independent lower limit.
- **Summary:** The analysis gives only an upper limit (24-56 kPa for εr 3-7), not a 30-50 kPa range.

### D-05: comparison with published moduli

**Claim (verbatim).** "is in agreement with some published values ... but lower than other commonly used ones" (Sec. 4)

**Internal evidence.** The paper gives no numbers for the published values.

**Literature.** Bortot et al. use a long-term shear modulus of 27.46 kPa with a viscoelastic branch (β = 1.47), so the instantaneous value is about 68 kPa [C-003]. The other sources were not opened.

**Alternatives.** Because the paper's result is an upper limit (D-04), "agreement" means only that a published value is not excluded.

**Standard practice.** P-13: compare moduli at matched time scales.

**Strongest reading.** At least one published long-term value lies below the upper limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. 7b
- **Would settle it:** Tabulate published values with their loading rates.
- **Summary:** Only compatibility with an upper limit can be shown; published values depend strongly on time scale.

### D-06: dielectric constant range

**Check.** Opened sources give values inside 3-7: 4.5 unstretched and 4.6-6 stretched (abstract) [C-004]; 6.4 and 3.8 at two frequencies [C-003]. 3M, Cohen 2017 and Cooley 2026 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Summary:** Opened sources fall within the stated range.

### D-07: parameters depend on stretch and field

**Claim (verbatim).** "both constitutive parameters, µ and εr, depend on the stretch level and the intensity of the electric field" (Sec. 4)

**Internal evidence.** The paper's own analysis uses a constant μ and εr and tests no dependence.

**Literature.** Stretch: abstracts report a lower dielectric constant in stretched VHB [C-004], [C-005]. Field: one abstract proposes parameters for the permittivity at high fields and reports a field-dependent resistivity [C-006]; nothing opened shows that μ depends on field intensity. Of the two works the paper cites here, McKay was read as an abstract [C-004] and so was Cohen and deBotton, a theory of coupled electromechanical response [C-008].

**Alternatives.** A field dependence of an apparent modulus can arise from electrostriction or field-driven dissipation; neither is shown here.

**Standard practice.** A statement about both parameters and both variables should point to data for each.

**Strongest reading.** The permittivity of VHB depends on stretch, and possibly on field; the effective stiffness depends on stretch in any nonlinear elastic description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-006; C-008
- **Would settle it:** Cite measurements of μ and εr against field intensity, or limit the sentence to stretch.
- **Summary:** Stretch dependence of permittivity is supported; no opened source shows that the shear modulus depends on field intensity.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
