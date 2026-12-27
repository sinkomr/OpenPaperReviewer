# Group A: Structure and lattice (powder diffraction)

Passages re-read before judging: Sec. II, Sec. IV.B and IV.B.1-2, Figs. 1(f), 2(c, d), 3(a, b), SM Table I, SM Fig. 5.

### A-01: Powder pattern "confirming the I41/acd space group"

**Claim (verbatim).** "Room-temperature powder X-ray diffraction pattern confirming the I41/acd space group." (Fig. 1 caption (f))

**Internal evidence.** Fig. 1(f) shows a 300 K pattern with a good visual fit and Bragg ticks for one phase; SM Table I gives Rwp = 15.05 % and GOF = 65.2 at 300 K. A good fit to I41/acd shows the pattern is consistent with it. The figure does not show whether weak reflections that distinguish I41/acd from a lower-symmetry subgroup are present or absent, and a GOF of ~65 means the model does not describe the data to counting statistics. **Literature.** [18] Ye et al. (C-006, abstract read) report that "forbidden nuclear reflections of space group I41/acd are also observed in a wide temperature range from 4 K to 600 K, which suggests a reduced crystal structure symmetry"; the paper cites [18] elsewhere in the same section. **Alternatives.** A lower-symmetry subgroup with small deviations would give nearly the same powder pattern; nothing in Fig. 1(f) excludes it. **Standard practice.** P-32: refinement quality and an explicit comparison of space-group candidates. **Strongest reading.** The powder pattern is consistent with I41/acd to the resolution of the refinement; it does not confirm that this is the true space group.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f); SM Table I; C-006
- **Would settle it:** refinement of the same data in I41/a and I41/acd, with the weak superlattice reflections inspected.

### A-02: "Single crystals" and "total scattering"

**Claim (verbatim).** "Using complementary resonant X-ray diffraction and high-energy total scattering measurements on single crystals of Sr2IrO4" (Abstract)

**Internal evidence.** Sec. II: the RXD and XPCS data come from a single crystal; the 75 keV measurements are on "finely ground Sr2IrO4 powder (particle size < 20 µm)". Sec. IV.B and the figures use only Rietveld-refined quantities (lattice parameters, bond length, angle). No pair-distribution function or other total-scattering quantity is shown. **Alternatives / standard practice.** Grinding can introduce strain and change defect populations; the powder and the crystal are different specimens with possibly different TN, and nothing (such as the same-batch TN from magnetometry) links them beyond "the same sample batch" (P-20). The conclusions on "local structural distortions" (E-09) would need the PDF. **Strongest reading.** RXD on a single crystal and high-energy powder diffraction on ground crystals from the same batch; the powder data were analysed as Bragg diffraction only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; Sec. IV.B
- **Would settle it:** the PDF analysis, or a statement that no total-scattering analysis was done.

### A-03: Lattice parameters evolve continuously

**Check.** Fig. 2(c, d) and SM Table I (a = 5.48148 to 5.5004 Å; c = 25.81804 to 25.8036 Å from 15 to 375 K) show monotonic, smooth curves; SM Fig. 5 calls the c/a and volume curves "smooth, conventional thermal contraction". The claim concerns continuity (no jump), which the data show.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: c-axis anomaly at TN

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (Sec. IV.B.1, p. 5)

**Internal evidence.** Fig. 2(d) shows a flattening of c(T) between ~200 and ~245 K (c changes by ~0.001 Å over that span) on a background of a smooth rise of ~0.014 Å from 375 to 15 K; the error bars drawn on every few points are ~0.0007 to 0.001 Å. Fig. 3(c) inset shows data lying below a linear extrapolation from above 340 K, with the departure beginning near 340 K, well above TN. No quantification of the "anomalous response" beyond the plot is given. **Literature.** [38] could not be found (Phase 1) and [39] could not be resolved in Crossref; neither was opened (unverified). **Alternatives.** An ordinary non-linear thermal expansion also produces a curvature change; a feature of ~0.001 Å is comparable with the error bars. **Strongest reading.** A small change in the slope of c(T) is visible in the 200-245 K range; its size relative to the refinement uncertainty is not established, and the cited support was not reached.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); Fig. 3(c) inset
- **Would settle it:** c(T) with refinement uncertainties on all points, fitted with a phonon-based expansion model with and without a magnetic term.

### A-05: Octahedral rotation onset below ~245 K

**Claim (verbatim).** "θoct remains nearly constant upon cooling until it undergoes an abrupt, continuous expansion below ∼ 245 K." (Sec. IV.B.2, p. 6)

**Internal evidence.** Fig. 3(a): theta_oct is ~8.3 degrees (point-to-point scatter ~0.05 degrees) for T > 245 K and rises to ~9.2 degrees at 160 K; the change is about 0.9 degrees, 18 times a scatter of 0.05 degrees (about 9 times the larger scatter of ~0.1 degrees below 200 K, C-02). The inset (Ir-O1-Ir bond angle, 162-164 degrees) shows a corresponding change. No error bars are drawn; theta_oct is not defined in the text. **Standard practice (P-3, P-4, P-32).** Uncertainties on refined oxygen positions should be shown; SM Table I shows non-physical displacement parameters (a negative Uiso for Sr at 15 K; O1 and O2 Uiso equal at four temperatures; O1 Uiso 0.0128 at 15 K against 0.0036 at 375 K), which indicates that oxygen positions from these refinements carry uncertainty that the paper does not quantify. **Alternatives.** A refinement artefact changing across temperature would need to turn on near TN, which is less likely than a real effect given the smooth, monotonic trend; the step location agrees with the magnetic ordering range. **Strongest reading.** A rise of the refined octahedral rotation by ~0.9 degrees on cooling through ~245 K is visible; its size in terms of uncertainty is not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); SM Table I

### A-06: Minimum of the Ir-O1 "thermal expansion coefficient" at TN

**Claim (verbatim).** "The extracted αIr−O1 (see Fig. 3(b)-inset) exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K." (Sec. IV.B.1, p. 5)

**Internal evidence.** d(Ir-O1) in Fig. 3(b) changes by ~0.002 Å (1.9625 to 1.9645 Å) over 160-270 K. The inset plots its normalised numerical derivative at 5 K spacing (read from an enlarged view): it zigzags from point to point at 160-205 K, drops to a distinct single-point minimum at 210 K, recovers to a shoulder at 215-230 K, then falls through 235 K to its deepest point at 240 K and rises sharply by 250 K. The 240 K point is the lowest of the series and the 210 K point is the second lowest, both clearly below the zigzag level. No uncertainty on the derivative is given, and TN is 240.38, 243.26 or 244 K in different fits, so "precisely at TN = 240 K" depends on which value is meant. **Alternatives.** Each minimum is one point; differencing data with scatter of ~0.0003 Å at a 5 K step can produce single-point extrema. **Standard practice.** P-3, P-23. **Strongest reading.** The plotted derivative has its lowest point at 240 K and a second dip at 210 K, standing out from the point-to-point scatter elsewhere; significance is not quantified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset

### A-07: Second dip "directly matches" the 3D crossover

**Claim (verbatim).** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1, p. 6)

**Internal evidence.** The match is between the dip at 210 K in the Fig. 3(b) inset and T2D-3D = 210 K (Fig. 2b; B-07), both on a 5 K grid and without uncertainty. T2D-3D itself rests on a kink in the Pk2 width with no points between 200 and 210 K (B-07). The 3D ordering temperature is given as 225 or 227 K (Table I), where no dip is marked, and the Fig. 3 caption labels the 210 K feature "T3D", which conflicts with the text. **Alternatives.** Coincidence of two weakly defined features; an unrelated structural crossover. **Strongest reading.** A dip at ~210 K and a magnetic crossover temperature of 210 K agree within the 5 K grid; a direct link, and that the dip marks the 3D crossover rather than a coincidence, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset; Fig. 2(b); Table I
- **Would settle it:** the derivative with uncertainties from the refinement and a magnetic or thermodynamic measurement of the 3D ordering temperature on the same crystal.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (C-04), A-05 (C-02), A-06 and B-07 (A-07)
- Registry changes made in this phase: none
