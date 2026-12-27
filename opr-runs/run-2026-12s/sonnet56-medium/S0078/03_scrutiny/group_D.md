# Group D: plasma and atomistic simulation

### D-01: simulated stoichiometry profile

**Check.** Fig. 7a matches (1.71 to 1.26). It holds for 5 % O2 at one voltage; no measured composition is shown (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Fig. 7a for the one simulated condition; not checked against film analysis.

### D-02: ion flux and energy profile

**Check.** Fig. 7c shows 26-28.5 eV inside 20 mm falling to about 17 eV; the quoted 25-27 eV is slightly low between 10 and 20 mm, with no consequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 7c to within about 1.5 eV.

### D-03: flux ratio near unity

**Claim (verbatim).** "ΓSi was derived from experimentally measured growth rates, placing the experimentally relevant Ar+ -to-Si flux ratio at approximately unity within the parameter space explored by the atomistic plasma-surface simulations described below." (II C, p. 13)

**Internal evidence.** No rate or thickness is given, so the Si flux cannot be recomputed. The plasma model underpredicts deposition about tenfold.

**Literature.** Not needed.

**Alternatives.** Ratio could differ by several times.

**Standard practice.** Report inputs.

**Strongest reading.** The ratio is asserted near one.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II C
- **Would settle it:** Give the growth rate, film density and the resulting Si flux at center and edge.
- **Summary:** The growth rates are not in the paper.

### D-04: MD ion energy from plasma

**Claim (verbatim).** "Ar ions were inserted at random lateral positions with an impact energy of approximately 35 eV, based on the plasma simulations introduced in the preceding section." (V C, p. 28-29)

**Internal evidence.** Fig. 7c: 26-28.5 eV in the center, about 17 eV at the edge. 35 eV is 25-100 % higher.

**Literature.** Not needed.

**Alternatives.** A distribution tail or an added sheath drop is not mentioned.

**Standard practice.** Inputs consistent with their stated source (P-11).

**Strongest reading.** MD used 35 eV, above the simulated mean energies.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c; Fig. 8 caption
- **Would settle it:** State the origin of 35 eV or rerun at 17-28 eV.
- **Summary:** Plasma results give at most about 28.5 eV.

### D-05: electron thermalization times

**Claim (verbatim).** "with thermalization timescales ranging from 1 ps in oxygen-rich SiOx to 10 ps in Si-rich regions" (II C, p. 13)

**Internal evidence.** Fig. S5: at 10 ps a-SiO1.3 is back near ambient while a-SiO2 is still hot. Table S1 gives diffusivity k/(rho c) of about 7.9e-7 (SiO2) and 6.6e-6 m^2/s (SiO).

**Literature.** Not needed.

**Alternatives.** Transposed wording.

**Standard practice.** Text matches figures (P-11).

**Strongest reading.** Heating from single electrons is brief (about 1-10 ps), faster in Si-rich films.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5; Table S1
- **Would settle it:** Correct the sentence.
- **Summary:** The order is reversed: Si-rich cools faster.

### D-06: cross-scale vacancy consistency

**Claim (verbatim).** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency" (II C, p. 14)

**Internal evidence.** MD V_O spans about 0.05-0.8 nm^-3; the class values span 0.03-6 and Fig. 6b 0.1-1.0. Overlap of ranges spanning one to two decades is weak evidence; the MD count uses a geometric criterion whose values move 19 % on further equilibration.

**Literature.** Not needed.

**Alternatives.** Overlap follows from choosing defect counts in a plausible range.

**Standard practice.** Point-by-point comparison (P-19).

**Strongest reading.** MD and reconstruction give vacancy densities of the same order in the 0.1-1 nm^-3 band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6a, 6b, 8a; SI S2.1
- **Would settle it:** Evaluate MD V_O along the simulated (x, flux ratio) radial path and overlay it on Fig. 6b.
- **Summary:** Ranges overlap, but the MD values do not follow the reconstructed radial or class variation.

### D-07: defect density hierarchy

**Claim (verbatim).** "silicon dangling bonds (DBs), non-bridging oxygen defects (NBOs), and oxygen vacancies VO occupy systematically distinct density scales, approximately separated by one order of magnitude each." (II C, p. 13-14)

**Internal evidence.** Read from Fig. 8a: DB about 2-10, NBO 0.7-4, V_O 0.05-0.8 nm^-3; DB/NBO about 3-8, NBO/V_O about 3-13. DB of 6-10 nm^-3 is a third or more of the Si atoms (about 22 nm^-3), which an expert should check against the definition of coordination.

**Literature.** Not checked.

**Alternatives.** Cutoff choice.

**Standard practice.** Sensitivity to cutoffs.

**Strongest reading.** DB > NBO > V_O throughout.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a (read from colors)
- **Would settle it:** Quote the ratios.
- **Summary:** The ordering holds; the factors are about 3-13, not a uniform decade.

### D-08: topological transition at x 1.7

**Claim (verbatim).** "the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes." (II C, p. 14; III)

**Internal evidence.** Contour boundaries read from Fig. 8b: ratio 0.1 at x=1.71, 0.2 at 1.56, 0.3 at 1.46, 0.5 at 1.28, 0.7 at 1.14. This is close to and slightly below (2-x)/x, the random-bond count of Si neighbours per O neighbour (0.18, 0.28, 0.37, 0.56, 0.75), with no kink. The bins of 0.1 make everything above x about 1.7 black.

**Literature.** [C-003] finds bonding units near random in sputtered SiOx; its 1.5 feature is electronic.

**Alternatives.** Smooth stoichiometric bookkeeping from random O removal, which is how the models were built.

**Standard practice.** A transition needs a discontinuity or slope change.

**Strongest reading.** Si-Si bonding becomes noticeable below x about 1.7 and grows smoothly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; C-003
- **Would settle it:** Plot the ratio against x with a random-bonding prediction and show a break in slope or a second order parameter.
- **Summary:** The ratio rises smoothly from zero; 1.7 is where it crosses the first contour level.

### D-09: density matches experiment

**Claim (verbatim).** "mass density becomes increasingly governed by composition itself, consistent with experimentally observed reductions in density and increasing open volume with increasing oxygen deficiency in SiOx [40]" (II C, p. 15)

**Internal evidence.** Fig. 8c: about 2.2-2.3 g/cm^3 at x=2 and 2.35-2.45 at x=1. SI S1.3 also says mass density increases as x falls.

**Literature.** [C-002] reports open volume increasing with oxygen deficiency (PECVD films). The open-volume statement is offered for MD results that densify.

**Alternatives.** Stepwise O removal with 100 ps relaxation may leave a compacted network; hydrogen-containing experimental films differ.

**Standard practice.** Forward model validated against measurement (P-19).

**Strongest reading.** In these MD models density depends mainly on composition and increases toward Si-rich.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8c; SI S1.3; C-002
- **Would settle it:** Explain the sign, or validate the potential against measured SiOx densities.
- **Summary:** MD density rises as oxygen is removed, opposite to the trend cited.

### D-10: density and stress within reported ranges

**Claim (verbatim).** "For SiO2 -like compositions, the simulated mass density (Figure 8 c) and residual stress (between −53.48 MPa and −456.45 MPa; Supplementary Information) remain within experimentally reported ranges for ion-assisted sputtered silica" (II C, p. 15)

**Internal evidence.** -456 MPa exceeds the cited -440 MPa. SI S2.1 reports stress deviations up to 167 % between impact-series and equilibrated structures. Densities of 2.2-2.3 lie within 1.91-2.38.

**Literature.** [C-004] could not be opened beyond its record; its title does not say ion-assisted.

**Alternatives.** Broad ranges accommodate many models.

**Standard practice.** Converged stress.

**Strongest reading.** Densities of SiO2-like models are in a normal range for sputtered silica.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C; SI S2.1; C-004
- **Would settle it:** Compare equilibrated stresses with a source read in full.
- **Summary:** The quoted upper stress exceeds the quoted range, and stresses are not converged.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-08
- Registry changes made in this phase: none
