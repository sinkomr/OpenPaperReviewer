# Group B: Ambient structure

### B-01: Structure differs from published

**Claim (verbatim).** "Single-crystal x-ray diffraction measurements at 300 K and 15 K repeated on 3 different samples, reveal systematically a crystal structure different than that previously reported [23]." (pp. 2-3)

**Internal evidence.** Fig. 1 (300 K) and Fig. S1 (15 K) show sharp reflections at l = n+1/2 at odd k; Fig. S3 shows the same family in the other setting at both temperatures. These are visible by eye. Only one crystal is shown of the three said to repeat it, and no indexing statistics are given.

**Literature.** Li et al. refine P21/m from laboratory Mo-Kalpha data on a small crystal and show (0kl) and (h0l) planes obeying P21/m [C-001].

**Alternatives.** Lambda/2 contamination would not respect the odd-k selection. An intergrowth or polytype with a doubled period (the 1313 stacking has nearly the same c, about 20.2 Å [C-009]) or oxygen ordering could also give such reflections; STEM by Li et al. on their crystals saw bilayer stacking only [C-001], but no such check exists for these crystals.

**Standard practice.** P-5, P-11: no exclusion of a second phase or twin is reported. Not needed for the observation that the diffraction pattern differs.

**Strongest reading.** Reflections doubling c are present in these crystals.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, S1, S3; C-001
- **Summary:** Extra reflections are visibly present at 300 K and 15 K, absent from the published description.

### B-02: c doubling

**Check.** Half-integer l in the simple cell means a doubled period along c; Fig. S3 shows the corresponding odd-h reflections of the P21/n setting at both temperatures. Whether the period belongs to the bulk majority phase rather than coherent domains rests on the refinement (Table S1), which fits it as one phase.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, S1, S3
- **Summary:** The reflections index on a doubled cell.

### B-03: Superlattice intensity

**Check.** No integrated intensities or ratios are given; the principal reflections in Figs. 1 and S3 are saturated, so the ratio cannot be read from the images. The wording "10−2 order of magnitude less" presumably means a factor of about 100.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** A table of integrated intensities of superlattice and principal reflections.
- **Summary:** An intensity ratio is stated without any measured values.

### B-04: c glide

**Check.** Fig. S2 (h0l, 300 K) shows rows only at even l in the doubled cell, as a c glide requires. A single image at one temperature; no list of violations or their intensities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Summary:** The pattern shown obeys l = 2n.

### B-05: Pseudo-orthorhombic setting

**Check.** Recomputed: the c glide of P21/c with glide c_d/2 = c_m equals (b_PO + c_PO)/2 for c_PO = 2c + a, i.e. an n glide perpendicular to a_PO. |c_PO| = sqrt(4c² − a²) = 20.27 Å from the Li cell, matching Table S2 (20.2557 Å). The translation that the doubled cell loses is the A-centring of Amam.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4; Tables S1, S2
- **Summary:** The cell transformation is correct.

### B-06: Refinement residuals

**Check.** The values appear in Tables S1 and S2. No reflection counts, Rint, weighted R, goodness of fit, parameter count, twin treatment or R for the superlattice class are given (P-11), and no CIF, so fit quality, above all for the weak reflections that carry the new model, cannot be judged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables S1, S2
- **Summary:** The residuals are reported values; what they say about the superstructure is limited.

### B-07: Metals do not contribute

**Claim (verbatim).** "does not arise from the La/Sm and Ni atomic displacements or occupancies rates because these atoms are located on the n glide mirror" (p. 3)

**Internal evidence.** Atoms related by the lost translation stay equivalent only if they sit at x = 1/4 or 3/4 in the P21/n setting. A glide plane is not a special position, and the refined x values deviate from it. At 15 K the offsets are small: La and Ni 0.006-0.010 Å (3-6 standard uncertainties). At 300 K they are larger: Ni1 0.058 Å (11 sigma), Ni2 0.032 Å (6 sigma), La2 0.021 Å (7 sigma) (Tables S1, S2). The Ni1 value equals the 0.06 Å in-plane shift quoted for O4.

**Literature.** No outside source bears on the refined coordinates.

**Alternatives.** The offsets may be refinement artefacts of correlated pseudo-symmetric parameters (the 15 K and 300 K Ni1 values differ by 0.07 Å), in which case the small-metal-shift reading holds; the paper does not test this with a constrained refinement.

**Standard practice.** P-9, P-11: a comparison of R factors with metals fixed at x = 1/4 is what would show it.

**Strongest reading.** At 15 K the metal offsets are about an order of magnitude below the largest oxygen shift (0.22-0.24 Å).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables S1, S2
- **Would settle it:** Refinements with metal x fixed at 1/4, compared by R on the superlattice reflections.
- **Summary:** Metals are not on the plane in the refined model; at 15 K their offsets are small, at 300 K not negligible.

### B-08: Only O4 and O5

**Claim (verbatim).** "The cell doubling is only due to the O4 and O5 atoms, out of the n mirror." (p. 3)

**Internal evidence.** The refined apical oxygens are also off the glide plane. At 15 K, O2 is at x = -0.725(3), 0.134 Å from -3/4 (8 sigma), O1 0.113 Å (7 sigma) and O3 0.091 Å (6 sigma); at 300 K O2 is 0.150 Å off (9 sigma). These exceed the 0.06 Å quoted for O4 in the plane. Each apical site is one independent position (as in the simple cell), so these offsets break the c_m translation as O4/O5 do. O5 does carry the largest shift (z difference 0.0117 × 20.2 = 0.24 Å).

**Literature.** No outside source bears on the refined coordinates.

**Alternatives.** Light-atom x coordinates may be poorly determined, with underestimated uncertainties; then the data do not fix any oxygen assignment to the precision claimed.

**Standard practice.** P-9, P-11: a constrained refinement would separate the contributions.

**Strongest reading.** The largest refined distortion is in O5 along c; apical oxygens also move off the plane. The word "only" is contrary to Tables S1 and S2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1, Table S2
- **Would settle it:** The CIF files and a refinement with O1-O3 fixed at x = 1/4.
- **Summary:** Oxygen-driven doubling may hold, but not through O4 and O5 alone: the tables put apical oxygens off the plane too.

### B-09: Sm occupancy vs Li

**Check.** Table S1 gives 11% Sm on La2, the site between the two NiO2 planes of a bilayer, and 42-46% on the outer sites. Li et al. (preprint) report preferential outer-layer occupation [C-001]; the 7% figure is not in the preprint main text and their supplement was not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; C-001
- **Summary:** Both refinements put Sm mainly on the outer sites; the 7% value was not checked.

### B-10: Agreement with DFT

**Check.** Zhao and Botana compute that Sm in the rocksalt slab is 0.554 eV lower than in the inner layer [C-010]. That agrees on the preferred site; they give no partial occupancy, so "perfect agreement" with 11% is more than the calculation can show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-010
- **Would settle it:** A finite-temperature occupancy calculation or a quantitative comparison.
- **Summary:** DFT agrees on site preference only.

### B-11: Ni-Ni contraction

**Claim (verbatim).** "We observe that this distance weakly contracts by 0.4% upon cooling from room temperature to 15 K, decreasing from 3.949(7) Å at 300 K to 3.933 (5) Å at 15 K." (p. 3)

**Internal evidence.** The quoted values differ by 0.016 Å with combined uncertainty sqrt(0.007² + 0.005²) = 0.0086 Å, 1.9 sigma. Recomputing the Ni1-Ni2 distance from the tabulated coordinates and cells gives 3.943 Å at 300 K and 3.938 Å at 15 K, a change of 0.005 Å (0.1%), not 0.016 Å (scripted calculation, this review).

**Literature.** No outside value is needed.

**Alternatives.** Thermal contraction of the c axis alone is 0.2% (20.2557 to 20.2154 Å), a plausible size for the true change.

**Standard practice.** P-3, P-9.

**Strongest reading.** The distance does not change by more than about 0.02 Å between 300 K and 15 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Tables S1, S2
- **Would settle it:** Distances with full covariance from the two CIF files.
- **Summary:** The 0.4% contraction is below two standard uncertainties and the tables give 0.1%.

### B-12: Coupling increases

**Check.** Rests entirely on B-11; no calculation of overlap or coupling is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-11
- **Basis:** paper: p. 3
- **Would settle it:** A resolved distance change and a calculation of the interlayer hopping.
- **Summary:** An electronic consequence drawn from a change that is not resolved.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05, B-08
- Registry changes made in this phase: none
