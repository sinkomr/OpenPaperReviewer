# Group C: Virtual-crystal (VCA) model

The model in Eqs. 1-4 and the velocity expressions was re-implemented in this review from the printed equations and parameters (Debye-Callaway integral at 300 K, Matthiessen sum of Umklapp, bulk-defect and Klemens terms, effective velocity from the inverse-square average) and checked against the paper's curve. It gives 23.7 W m⁻¹ K⁻¹ at x = 0 and 8.4 at x = 0.206, against about 24.5 and 8.5 read from the curve in Fig. 4b (reading uncertainty ± 0.5), so the paper's curve is reproduced. The variants below change one assumption at a time. All values are in W m⁻¹ K⁻¹ at 300 K and are this review's calculation, not the paper's.

| x | Printed model | Constant v (x = 0 value) | Γ per unit cell with V = 104.4 Å3 (self-consistent) | Cation Γ with V per cation (26.1 Å3) | Measured, Fig. 4a (95% one-sided bounds) |
|---|---|---|---|---|---|
| 0.011 | 19.3 | 19.7 | 22.3 | 21.8 | ≈ 27 (≥ 10) |
| 0.035 | 15.0 | 15.3 | 19.9 | 19.0 | ≈ 21 (≥ 11) |
| 0.137 | 9.7 | 9.3 | 14.9 | 13.7 | ≈ 11 (8 to 14) |
| 0.206 | 8.4 | 7.8 | 13.2 | 12.0 | ≈ 6.5 (4.7 to 8.2) |

### C-01: Fitted Umklapp and bulk-defect parameters

**Check.** The parameters (B_U = 2.214 × 10⁻¹⁸ s K⁻¹, C_U = 560.1 K, A_bulk = 1.084 × 10⁻⁴² s³) were fitted to the temperature-dependent (010) κ of ref [39], whose abstract was read (C-008): 27.0 ± 2.0 W m⁻¹ K⁻¹ at room temperature, 80-495 K, TDTR. With these parameters the model gives 23.7 at 300 K, about 12% below the 27.0 that data set reports, and the fit quality is not shown (P-2, P-8). Using the 22 ± 2 of the substrate (B-01) the model is within 8%. A fit to a Sn-doped or a differently prepared crystal is a reasonable baseline; the offset is small beside the errors on the measured films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-008
- **Would settle it:** The fit overlaid on the data from [39], with residuals.
- **Summary:** Parameters are plausible; the fit is not shown and the model is about 12% below the source data at 300 K.

### C-02: Scatterer volume equal to the primitive-cell volume

**Claim (verbatim).** "We apply an effective scatterer volume of V = 104.425 Å" (p. 8); the sentence continues "3, corresponding to the primitive-cell volume of β-Ga2O3 [25]."

**Internal evidence.** In Eq. 3 the scattering rate is P Γ_M ω⁴ with P = V/(4π v³), and Γ_M of Eq. 4 is built from the two cation masses only: Γ_M = x(1-x)(ΔM/M̄_c)², M̄_c the mean cation mass. That Γ is a per-cation quantity. The volume used is that of the primitive cell, which holds 10 atoms (4 cations and 6 oxygen; the 104.4 Å3 corresponds to two formula units: with a molar mass of 187.44 g/mol for Ga2O3 that cell has a density of 5.96 g cm⁻³, consistent with the known density of β-Ga2O3 of about 5.9-6.0 g cm⁻³, which is recollection, not an opened source).
**Literature.** Gurunathan et al. (C-006, full text opened, Sec. 2.3): "the relevant scatterer volume for the primitive unit cell formalism is the volume of the primitive unit cell (V_uc) not the volume per atom (V_0)"; the unit-cell Γ, Γ_uc = Σ P_c ((M_c - M̄)/M̄)², is a different quantity from the per-atom Γ, and using V_uc with a per-atom Γ "leads to an over-prediction of the lattice thermal conductivity reduction ... proportional to the number of atoms in the unit cell", though the authors add that a cancellation of errors "typically" keeps the general conclusions right.
**Calculation.** For a 4-cation, 6-oxygen cell, the cell mass is binomially distributed, so Γ_uc = 4x(1-x)ΔM²/M̄_uc² with M̄_uc = 4M̄_c + 6 × 15.999 u. The ratio to the printed Γ_M is Γ_uc/Γ_M = 4M̄_c²/M̄_uc². At x = 0.206, M̄_c = 60.9 u and M̄_uc = 339.7 u, so the ratio is 4 × 3711/115 400 = 0.129: the printed Γ combined with V_uc is about 7.8 times the self-consistent unit-cell value. Table above: the self-consistent model gives 13.2 at x = 0.206 and 14.9 at x = 0.137, and the cation Γ with a per-cation volume 12.0 and 13.7. The measured 6.5 (4.7-8.2) and 11 (8-14) lie below all three at x = 0.206, by a factor of about 2, and within or just above the interval (8 to 14) at x = 0.137.
**Alternatives.** The authors may have chosen V to describe the sum of mass, strain and force-constant scattering; that would be a fit parameter, and the paper does not describe it as one. Klemens-type strain and force-constant contributions are real and would reduce the gap (ref [44] Fig. 1 lists them).
**Strongest reading.** The printed V is not the volume that goes with the printed Γ in the formalism the paper cites; the printed curve is therefore an upper estimate of mass-disorder-only scattering. Whether the agreement at x = 0.206 is a physical result or a result of this pairing depends on the omitted terms.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3, 4, p. 8; C-006; calculation in this block
- **Would settle it:** Rerunning the model with Γ and V in one formalism, adding strain and force-constant terms from first-principles values, and showing the result against the data.
- **Summary:** V (primitive cell) and the cation-only Γ mix two formalisms; with them kept consistent the model gives κ about 2 times the measured value at x = 0.206.

### C-03: Transverse sound speeds from the trend of ref [45]

**Internal evidence.** v_T1 rises from 4100 to 6200 m/s (+51%) and v_T2 from 3000 to 5500 m/s (+83%) between x = 0 and 0.2, with v_L fixed at 7800 m/s; the effective velocity rises from 4005 to 6363 m/s (+59%). The values are printed as inputs and are then used in both the VCA and the DMM (E-02).
**Literature.** Ref [45] (C-007): an abstract read; it states that effective phonon dispersions were calculated for 18.75% and 37.5% Al and that sound velocities were derived. The abstract has no numbers, so the paper's values cannot be compared with it, and the endpoint x = 0.2 is not one of the two compositions it names.
**Plausibility estimate (speculative, recollection, not opened).** At 20% Al the mass density falls by about 6-9% (the cation mass is replaced by a lighter one). A 51% rise in v_T1 would need the shear modulus to rise by about 2.4 times; linear mixing with a stiff corundum end member (whose shear modulus I recall as several times that of β-Ga2O3) would give a smaller increase over this composition range. This depends on recalled moduli, so confidence is low.
**Sensitivity.** Setting v to its x = 0 value changes the printed model by -8% at x = 0.206 and the self-consistent model by +24% (table). The DMM sensitivity cannot be computed from the paper (its Al dispersion and the film cutoff are not given).
**Strongest reading.** The inputs come from a calculation that was not available at the point of use; what they are is not checkable from the reading.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** The velocity table of [45] at x = 18.75%, and an interpolation of it.
- **Summary:** The paper's velocity inputs cannot be checked against the cited source's abstract; the stiffening looks large.

### C-04: VCA "agreement" shows the decline is driven by mass differences

**Claim (verbatim).** "Despite the simplicity of the model, we find reasonable agreement with the experimentally obtained thermal conductivity, indicating that the thermal conductivity changes of our (010) oriented (AlxGa1-x)2O3 are driven by phonon scattering due to the mass differences between the Ga and Al." (p. 9; abstract sentence 6)

**Internal evidence.** Fig. 4b: the printed curve passes through the interval at x = 0.137 (9.7 against 8 to 14), is at the upper bound at x = 0.206 (8.4 against 4.7 to 8.2) and is unconstrained at x = 0.011 and 0.035 (the data there are lower bounds that the curve satisfies, 19.3 ≥ 10 and 15.0 ≥ 11). Two points constrain the comparison. The model has no fitted alloy parameter, which is a strength; it also has an unfitted choice (V, C-02) that sets the strength. No other mechanism is calculated for comparison, so the figure cannot distinguish mass disorder from any other scattering that grows with x (strain and force-constant disorder, extended defects, boundary scattering in the thinnest film).
**Literature.** Ref [44] (C-006) shows that the mass-only term is one of three Klemens contributions and that the volume pairing matters. Refs [41] and [42] are the SiGe applications of the approach; the abstract of [42] (C-017) describes a calculation of SiGe nanowire κ in "satisfactory quantitative agreement with experimental results" and was not read further.
**Alternatives.** (i) Other defect scattering, (ii) size effects with the film thickness changing with x (A-02: 82-130 nm), (iii) uncertainty in the transducer or substrate fits. None is tested; see D-01.
**Standard practice.** A model comparison where the model's inputs are fixed from independent sources and plotted with their sensitivity (P-28, P-29).
**Strongest reading.** The measured fall of κ at x = 0.137 and 0.206 (to about 45% and 27% of the x = 0 value, 24.5) is of a size that point-defect scattering of the printed strength would give. The data do not show that the cause is the mass difference alone: with Γ and V used consistently the same model predicts 14.9 and 13.2, which are 1.4 and 2.0 times the measured nominal values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Eqs. 1-4, pp. 8-9; C-006; calculation in the table above
- **Would settle it:** A model with all point-defect terms and consistent volume, with sound speeds from a verified source, against κ at four or more resolved compositions in films of one thickness.
- **Summary:** The curve matches the data at two constrained points; mass-only attribution depends on a volume choice that ref [44] describes as an over-prediction.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
