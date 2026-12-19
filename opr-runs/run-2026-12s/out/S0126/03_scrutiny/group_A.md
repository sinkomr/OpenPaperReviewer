# Group A: Samples and structure

### A-01: Hexagonal structure and 8.8 Å layer spacing

**Check.** Fig. 1(a,b) shows Rietveld fits of the room-temperature XRD patterns with small residuals; Table I gives a = b ≈ 9.43 Å, c ≈ 17.65 (Dy) and 17.62 Å (Ho). Recomputed: c/2 = 17.6483/2 = 8.824 Å (Dy) and 8.808 Å (Ho), against l_inter = 8.825(2) and 8.808(2) Å (the Dy difference, 0.001 Å, is within the quoted uncertainty). Established structure type for the family: Cox et al. (record only, C-012). The label "P 63 mc" inside the quotation is judged in A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hexagonal cell and c/2 ≈ 8.8 Å follow from the refined lattice parameters in Table I.

### A-02: Space group in the abstract

**Check.** The abstract says "P 63 mc". The Introduction says "P 63 cm" and Table I lists "P63cm" with "SG no.: 185". The paper's own table therefore disagrees with the abstract on the space-group symbol, and the Rietveld model drawn in Fig. 1(c,d) is a single structure. The conclusions do not depend on which symbol is correct, but the abstract's label cannot be right if Table I is.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract vs Table I and Sec. I (p. 1, p. 3)
- **Would settle it:** the authors stating which symbol the refinement used, and correcting the other.
- **Summary:** The abstract's P63mc conflicts with P63cm (no. 185) in Table I and Sec. I.

### A-03: Single-phase samples

**Internal evidence.** Fig. 1(a,b) shows small residuals; Rp/Rwp/χ² are 4.23/5.84/3.31 (Dy) and 6.07/7.97/3.68 (Ho), reasonable for lab data. The same paragraph reports an extra peak at 2θ = 29.1° (starred) assigned to RE2O3, so "all observed diffraction peaks matching" is not literally true; the claim stands as "single phase to the sensitivity of lab XRD, with a minor RE2O3 trace". No atomic coordinates, occupancies or displacement parameters are tabulated, so the quality of the structural model cannot be judged beyond the residual. The XPS survey (Fig. S2a) shows a C 1s peak and the Raman data (Fig. S3) are not discussed, so a surface or minor carbonate residue (BaCO3 is a reagent) is not excluded by the data shown.

**Alternatives.** An RE2O3 or BaCO3 trace and amorphous boron-containing phases would be invisible or weak in XRD.

**Strongest reading.** The samples are predominantly the hexagonal Ba3RE(BO3)3 phase with a minor RE2O3 trace that the paper estimates at ≤ 3% without stating the basis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a,b), star at 29.1° (p. 3); Table I; Fig. S2(a)
- **Would settle it:** refinement with RE2O3 as a second phase, reporting phase fraction by mass, and tabulated atomic parameters.
- **Summary:** Main phase established; "single-phase" is qualified by the paper's own RE2O3 peak.

### A-04: Secondary phase negligible

**Check.** No evidence is given for "≤ 3%" (mass or mole; refined or estimated by eye). A calculation shows why the basis matters: 3 g of RE2O3 (M = 373.0 g/mol for Dy2O3, two RE per formula unit) in 100 g of sample holds 2 × 3/373.0 = 0.0161 mol RE, while 97 g of Ba3Dy(BO3)3 (M = 750.9 g/mol) holds 97/750.9 = 0.129 mol RE. If 3% is by mass, the impurity carries 0.0161/(0.0161 + 0.129) = 11% of all RE ions. Per-mass quantities (M, ΔSm, RCP) and μ_eff could shift by up to about that fraction; if 3% is by mole of formula units it is about 6%. An RE2O3 impurity is expected to add a paramagnetic contribution (not measured here). The effect on the conclusions is bounded (it does not change any qualitative result) but is of the size of the discrepancies discussed in B-03 and D-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A (p. 3), "≤ 3%"; recomputation above
- **Would settle it:** phase fraction with its basis and a magnetization measurement of the impurity phase.
- **Summary:** A ≤ 3% impurity may carry up to about 11% of the RE moments if that is a mass fraction.

### A-05: Large interlayer distance implies 2D magnetic exchange

**Check.** The distances l_inter = 8.8 Å and l_intra = 5.4 Å come from Table I and are correct. That a long interlayer distance is "ideal for having 2D-like magnetic exchange" is an inference from geometry alone. No measurement probes dimensionality (no low-T heat capacity, no diffuse or inelastic scattering, no analysis of interlayer coupling). The inference is plausible, since superexchange across an 8.8 Å Ba-O-B spacer is expected to be small, and the Er analogue was shown to have two sublattice exchanges in neutron data (C-001), but dipolar coupling between large moments (10 μB) acts at these distances and the layered stacking contains two inequivalent RE sites (2a and 2b), which the paper notes but does not use. "Enhanced 2D magnetic excitations" is not shown. Stated as a motivation, not as a measured result, so Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A (p. 3), Table I
- **Would settle it:** low-T heat capacity or diffuse neutron scattering on these compounds.
- **Summary:** Geometry suggests 2D character, but no measurement here tests it.

### A-06: XPS confirms Ho3+

**Check.** Fig. S2(c) shows one broad Ho 4d envelope with a maximum at 161.1 eV; Fig. S2(b) shows a Dy 4d envelope with no value stated. Trivalent RE is overwhelmingly the expected state for these oxides, and the effective moments (B-03) are in the trivalent range, so the conclusion is likely right, but a single broad 4d multiplet maximum, without a reference spectrum, charge-referencing statement or comparison with Ho2O3, does not by itself discriminate oxidation states. XPS is surface-sensitive and the survey shows a C 1s peak. The claim is a minor supporting statement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b,c) (SI p. 3)
- **Would settle it:** reference spectra of Ho2O3/Dy2O3 recorded on the same instrument with stated charge referencing.
- **Summary:** Trivalent state is plausible, but one broad 4d maximum does not confirm it.

### A-07: Lattice parameters similar to earlier reports

**Check.** The statement points to [16] and [21]. Neither full text could be opened in this run (publisher pages refused access; records confirmed only, C-005, C-013). The refined values in Table I cannot be compared with the cited values, and no value from the cited works is quoted in the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III.A, Table I; C-005
- **Would settle it:** the lattice parameters of [16] and [21] set beside Table I.
- **Summary:** The cited lattice parameters could not be opened to compare.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
