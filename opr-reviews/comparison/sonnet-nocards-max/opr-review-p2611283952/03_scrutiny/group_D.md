# Phase 3, Group D: Structural response from powder diffraction

Passages re-read before judging: Sec. IV.B and IV.B.1 (pp. 5-6), Sec. IV.B.2 (p. 6), Fig. 2(c, d), Fig. 3(a, b, c) and insets (re-viewed as images), SM Table I and SM Fig. 5. Benchmark opened: [18] (C-003), neutron structure at 4 K: Ir-O in plane 1.981 A, apical 2.055 A, rotation 11.8(1) degrees. All structural numbers below that are not printed in the paper are "my recomputation under stated assumptions" (geometry from SM Table I positions; the paper does not define its angles).

### D-01: a and c evolve continuously from 375 to 15 K

**Check.** Fig. 2(c, d) and SM Table I show smooth monotonic a(T) (5.4815 to 5.5004 Angstrom) and c(T) (25.818 to 25.8036 Angstrom) with no step on the 5 K grid, and no feature of either at the TN line. "Continuously" holds; error bars are drawn on c (about 0.0005-0.001 Angstrom) but not on a.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: c-axis anomaly at 200-240 K coincides with TN

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (Sec. IV.B.1, p. 5; Fig. 2(d), Fig. 3(c) inset)

**Internal evidence.** Fig. 2(d) shows a shoulder in c(T): a plateau near 25.8095 Angstrom between about 190 and 220 K, about 0.001 Angstrom high, comparable to the error bars (0.0005-0.001), and no visible break at TN. From SM Table I I compute mean |dc/dT| of 5.0e-5 (300-375 K), 2.2e-5 (200-300 K), 5.4e-5 (100-200 K) and 3.7e-5 Angstrom per K (15-100 K): the slope is reduced between 200 and 300 K, consistent with a weak anomaly. The SM Fig. 5 caption calls c/a and the volume "smooth, conventional" across the transition.

**Literature.** [38] (a 2026 paper) and [39] (a 1994 structural study) could not be opened.

**Alternatives.** An ordinary change of thermal expansion with temperature, or correlation between c and the oxygen z parameter in the refinement.

**Standard practice.** Refinement uncertainties on every point and a repeat on a second powder (P-3, P-14, P-16, P-21).

**Strongest reading.** c(T) has a weak plateau and a reduced slope across 200-300 K; it is not shown to be tied to TN.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.1, p. 5; Fig. 2(d); SM Fig. 5; SM Table I
- **Would settle it:** c(T) with refinement uncertainties on a fine grid and a repeat refinement on a second powder batch.

### D-03: bond angle and basal bond length change below about 250 K

**Claim (verbatim).** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset). Concurrently, the basal bond length increases abruptly below ∼ 250 K before plateauing below ∼ 200 K (Fig. 3(b))." (Sec. IV.B.1, p. 5; Fig. 3(a) inset, Fig. 3(b))

**Internal evidence.** Fig. 3(a) inset: the Ir-O-Ir angle falls from about 164 to 162 degrees on cooling, mostly between 245 and 215 K; the plot starts at 160 K, not 150 K. Fig. 3(b): the bond lengthens by about 0.002 Angstrom (1.9625 to 1.9645) between 255 and 200 K, with point-to-point scatter of 0.0003-0.0005. No uncertainties are given for any structural quantity. SM Table I gives 158.5-161.2 degrees and 1.9692-1.9742 Angstrom for the same quantities by my recomputation, about 3 degrees and about 0.01 Angstrom away from Fig. 3, and the neutron bond is 1.981 (C-003). Table I thermal parameters are unphysical: O Uiso is 0.010-0.013 at 15-100 K but 0.002-0.004 at 200-375 K, Sr Uiso is negative at 15 K, the two oxygens share one Uiso from 100 K, and the goodness of fit is 61-66.

**Literature.** None cited for these two trends.

**Alternatives.** Correlation between oxygen positions and thermal parameters in a heavy-atom X-ray refinement can produce trends of this size.

**Standard practice.** Refinement uncertainties, stated angle definitions, an independent neutron check (P-3, P-13, P-14, P-15, P-21, P-27, P-28).

**Strongest reading.** The refined angle and bond show small monotonic changes below about 250 K; their size is not secured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.1, p. 5; Fig. 3(a) inset; Fig. 3(b); SM Table I
- **Would settle it:** Refinement uncertainties for the oxygen positions at every temperature, the angle definitions, and a neutron or single-crystal check of the trends.

### D-04: alpha(Ir-O1) minimum precisely at TN = 240 K

**Claim (verbatim).** "The extracted αIr−O1 (see Fig. 3(b)-inset) exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K." (Sec. IV.B.1, p. 5; Fig. 3(b) inset)

**Internal evidence.** In the Fig. 3(b) inset the derivative has a V-shaped minimum of about -6.7e-5 per K at 240 K flanked by -4.5e-5 at 235 K and 245 K, against point-to-point scatter of about 1.5e-5 elsewhere; the dip spans three points of a 5 K grid. The paper's own TN values are 240-244 K (Tables I and II), so "precisely" has a resolution of 5 K and an uncertainty of 2 K at best. The same paper links this derivative to the magnetic specific heat through the Ehrenfest argument, which ties the structural response to an energy-like quantity (see E-06).

**Literature.** [16], [27], [30], [34] are cited for the argument; none was opened.

**Standard practice.** Uncertainties on a finer grid, shown with C_mag or d(chi)/dT (P-3, P-4, P-14, P-21, P-27).

**Strongest reading.** The derivative has a minimum near 240 K, within the grid and TN uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.1, p. 5; Fig. 3(b) inset
- **Would settle it:** alpha with uncertainties on a finer grid, shown with the magnetic specific heat or dchi/dT on the same axis.

### D-05: structural leveling matches the crossover to 3D order

**Claim (verbatim).** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1, p. 6; Fig. 3(b) inset)

**Internal evidence.** The "second dip" at 210 K is a single point of about -3.6e-5 per K between neighbours near -0.4e-5, about twice the scatter of the series. The crossover temperature it is said to match is itself unmeasured (C-10), the Fig. 3 caption calls 210 K "T3D" while the text puts 3D order at 225-227 K, and "leveling" (the plateau of the bond length below about 200 K) is at a different temperature again.

**Literature.** None cited.

**Standard practice.** A test of the feature against the derivative's scatter, with the crossover measured independently (P-7, P-21).

**Strongest reading.** A one-point dip appears near 210 K in the derivative.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.1, p. 6; Fig. 3(b) inset; Table I
- **Would settle it:** A statistical test of the 210 K feature against the scatter of the derivative, with the crossover temperature measured independently.

### D-06: rotation angle constant, then abrupt expansion below about 245 K

**Claim (verbatim).** "As shown in Fig. 3(a), θoct remains nearly constant upon cooling until it undergoes an abrupt, continuous expansion below ∼ 245 K." (Sec. IV.B.2, p. 6; Fig. 3(a))

**Internal evidence.** Fig. 3(a) shows 8.27-8.31 degrees at 250-270 K, 8.35 at 245 K, 8.53 at 240 K and 9.24 at 150 K, with scatter near 0.05 degrees; the rise is clear. No refinement uncertainty and no definition of the angle are given. SM Table I gives, by my recomputation, 9.38 degrees at 300 K, 9.63 at 375 K (not a plateau), 10.57 at 200 K and 10.78 at 15 K, so Fig. 3(a) differs by 1.1-1.6 degrees in absolute value and by a factor of about 1.8 in the rise between 300 and 200 K (taking the 8.3-degree plateau for 300 K); neutron work gives 11.8 degrees at 4 K (C-003).

**Literature.** [18] (C-003) gives the neutron rotation at 4 K but no temperature trend through TN.

**Standard practice.** Uncertainties, a stated angle definition, a check on neutron or single-crystal data, and a fine grid through 230-260 K (P-3, P-13, P-14, P-15, P-21, P-27, P-28).

**Strongest reading.** A refined rotation parameter rises by about 0.9 degrees on cooling below 245 K; its amplitude and the plateau above are not secured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; Fig. 3(a); SM Table I; C-003
- **Would settle it:** Octahedral rotation with refinement uncertainties and a stated definition, ideally from neutron or single-crystal data, on a fine grid through 230-260 K.

### D-07: out-of-plane strain from an extrapolated linear baseline

**Claim (verbatim).** "we extracted the anomalous out-of-plane lattice strain (∆cmag ) by subtracting the extrapolated high-temperature (T > 340 K) nonmagnetic linear baseline from the measured c-axis parameter (Fig. 3(c), inset) [37]." (Sec. IV.B.2, p. 6; Fig. 3(c) and inset)

**Internal evidence.** In the Fig. 3(c) inset the straight line fitted above 340 K leaves the data near 335-340 K, about 100 K above TN, and the gap grows smoothly through TN: about 0.004 Angstrom at 250 K and 0.006 at 200 K (my reading of the figure). In the same inset the measured c(340) minus c(200) is about -0.0035 Angstrom against -0.0094 expected from the fitted line's slope of about -6.7e-5 Angstrom per K (my reading of the figure); SM Table I gives -0.0022 between 300 and 200 K and -0.0059 between 375 and 200 K. The deviation therefore looks like smooth curvature, not a break at TN. The ordinate of Fig. 3(c) is labelled as a derivative in Angstrom per K but runs from 0.84 to 1.33 around a baseline of 1.0, so it is a normalised slope ratio, not a strain; its normalisation is not given. Points at 285-295 K scatter down to 0.84-0.93, about half as far below 1 as the low-temperature signal (1.3) is above it.

**Literature.** [37] is cited for the method; it concerns a nickelate and was not opened.

**Alternatives.** Ordinary anharmonic thermal expansion; a Gruneisen-Debye baseline would curve and saturate on cooling.

**Standard practice.** A physically motivated baseline fitted over a wide range or an isostructural nonmagnetic reference, with uncertainties (P-4, P-8, P-10, P-16).

**Strongest reading.** c(T) falls below the extrapolation of its high-temperature line from about 335 K; that this is magnetic strain is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2, p. 6; Fig. 3(c) and inset; SM Fig. 5
- **Would settle it:** A nonmagnetic baseline from a Grueneisen-Debye fit over a wide range or an isostructural nonmagnetic reference, with the strain shown in Angstrom and with uncertainties.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none

