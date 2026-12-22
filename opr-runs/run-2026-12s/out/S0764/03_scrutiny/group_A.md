# Scrutiny, group A: Samples and structure

### A-01: Films are epitaxial on GSO and LSAT

**Check.** Both maps show a film (103)-type reflection near the substrate reflection, and Fig. S3 shows only (00l) film peaks. Together these establish an oriented, epitaxial perovskite-type film (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d,e)
- **Summary:** Reciprocal space maps show an asymmetric film reflection locked in azimuth to the substrate.

### A-02: The films are the new oxide EuTaO3

**Claim (verbatim).** "We fabricated epitaxial thin films of EuTaO3, which is a new 5d transition metal oxide" (Abstract, p. 1)

**Internal evidence.** XRD shows an epitaxial perovskite-type phase containing, by XPS, Eu and Ta. No Eu:Ta ratio and no oxygen content is reported anywhere. The target is a three-phase mixture (Fig. S1) of nominal EuTaO4 composition, and films are grown in vacuum at high fluence, so the formula EuTaO3 is inferred from the structure type.

**Literature.** Cubic Eu2+ perovskite oxynitrides EuTaO3-xNx are known, with lattice constants near 0.402 nm and Eu/Ta ratios measured by EDX [C-010]. Targeted searches in this run found no earlier report of the oxide EuTaO3 itself; the search was not exhaustive.

**Alternatives.** A cation-deficient or cation-rich perovskite (Eu1-xTaO3-d, or Eu on the B site) would give similar XRD. PLD stoichiometry commonly depends on fluence. Nitrogen uptake is unlikely in the stated vacuum but is not measured. Nothing in the paper excludes the cation alternatives.

**Standard practice.** A first report of a compound normally gives the cation ratio (RBS, ICP, EPMA or calibrated EDS) and some check of the oxygen content (P-8).

**Strongest reading.** Epitaxial perovskite-type Eu-Ta oxide films were grown. That they are stoichiometric EuTaO3 is plausible but not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 3, Fig. S1, Fig. 1; C-010
- **Would settle it:** RBS or ICP measurement of Eu:Ta on the films used for transport and magnetization.
- **Summary:** A perovskite-type Eu-Ta oxide is shown; the 1:1:3 composition is never measured.

### A-03: The structure is cubic perovskite

**Claim (verbatim).** "with a cubic perovskite structure." (Abstract, p. 1)

**Internal evidence.** The quoted in-plane and out-of-plane constants differ for both films (0.403/0.400 and 0.399/0.402 nm).

**Literature.** Not needed.

**Alternatives.** Strain-induced tetragonality of a cubic parent is the likely reading; octahedral tilts or a lower-symmetry parent are not excluded, since no half-order reflections or azimuthal scans are shown.

**Standard practice.** Symmetry assignment normally uses several reflections or electron diffraction (P-9).

**Strongest reading.** A perovskite-type film with pseudocubic parameters near 0.40 nm, tetragonally distorted on these substrates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 lattice constants
- **Would settle it:** Several asymmetric reflections, or electron diffraction, on a relaxed film.
- **Summary:** The paper's own lattice constants are tetragonal; no bulk or relaxed cubic cell is shown.

### A-04: GSO-film lattice constants

**Claim (verbatim).** "The in-plane and out-of-plane lattice constants extracted from RSM were 0.403 and 0.400 nm for EuTaO3/GSO" (p. 4; Fig. 1(d))

**Internal evidence.** In Fig. 1(d) the film and GSO reflections sit at the same Qx (both 2.485 ± 0.002 nm^-1, read at 450 dpi). A coherent film has the substrate's in-plane spacing, a = 0.3967 nm as the paper states on p. 3. The quoted 0.403 nm equals 1/2.485 nm^-1, that is, the value read from the plotted axis. The plotted GSO peak should itself fall at Qx = 1/0.3967 = 2.521 nm^-1 and appears at 2.485, so the Qx axis is offset by about -1.4 %. The LSAT map has no such offset (LSAT at 2.59, expected 2.585).

**Literature.** Not needed.

**Alternatives.** A relaxed film with a = 0.403 nm would not share the substrate's Qx. No alternative keeps both statements.

**Standard practice.** Film parameters are normally calibrated against the substrate peak (P-9).

**Strongest reading.** EuTaO3/GSO is coherently strained: a = 0.397 nm, c about 0.401 nm (c = 3/Qz = 0.400 nm; 2θ = 45.14° gives 0.4014 nm).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); p. 3 substrate parameters
- **Would settle it:** Re-reference the GSO map to the substrate peak and re-extract a.
- **Summary:** Fig. 1(d) shows the film coherently strained to GSO, so its in-plane constant is GSO's 0.3967 nm.

### A-05: LSAT-film lattice constants

**Check.** Film peak at Qx about 2.505 and Qz about 7.48 nm^-1 gives a = 0.399 and c = 0.401 nm; 2θ = 44.90° gives c = 0.403 nm (Cu Kα1). Both agree with the text within about 0.001 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,e)
- **Summary:** Peak positions reproduce the values within the broad-peak reading uncertainty.

### A-06: Lattice mismatches

**Claim (verbatim).** "The lattice mismatches between the EuTaO3 films and the GSO and LSAT substrates are 1.8% and 3.2%, respectively." (p. 4)

**Internal evidence.** LSAT: (0.399 - 0.3868)/0.3868 = 3.15 %. GSO with the quoted in-plane value: (0.403 - 0.3967)/0.3967 = 1.6 %; with the cube root of the quoted cell, (0.403^2 x 0.400)^(1/3) = 0.4020 nm, 1.3 %. The relaxed film constant that mismatch should use cannot be taken from the coherent GSO film (A-04).

**Literature.** Not needed.

**Alternatives.** A different reference constant for the film may have been used; none giving 1.8 % is stated.

**Standard practice.** State the relaxed film parameter and the formula.

**Strongest reading.** The GSO mismatch is smaller than the LSAT mismatch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3-4
- **Would settle it:** State the film constant used for the mismatch.
- **Summary:** 3.2 % reproduces for LSAT; 1.8 % does not follow from the listed values for GSO.

### A-07: Flat surface and interface

**Claim (verbatim).** "These values are relatively small compared to t, indicating the flat surface and interface." (p. 4; Fig. 1(b))

**Internal evidence.** RMS roughness of 0.5-3.9 nm is quoted; the largest is 7 % of its 58 nm thickness. Only two AFM images are shown.

**Literature.** Not needed.

**Alternatives.** A rough or interdiffused interface under a smooth surface is not excluded by AFM.

**Standard practice.** Interfaces are assessed by XRR or cross-sectional TEM; thickness fringes (Fig. 1(c)) give indirect support for the 25 nm film only.

**Strongest reading.** The surfaces are smooth relative to thickness, and the 25 nm GSO film has interfaces coherent enough to give Laue fringes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** X-ray reflectivity or cross-sectional TEM.
- **Summary:** AFM probes the surface only.

### A-08: Narrow rocking curve on GSO

**Check.** Fig. S2 matches the text. The two films differ in thickness (25 and 57 nm), and the 58 nm GSO film used for transport is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** Fig. S2 shows 0.077° (GSO, 25 nm) against 0.932° (LSAT, 57 nm).

### A-09: Origin of Laue fringes

**Check.** Fringes appear for the smoother 25 nm film and not the rougher 58 nm film, consistent with the standard requirement of uniform coherent thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Summary:** Thickness fringes require uniform, coherent thickness.

### A-10: No impurity phases

**Check.** Fig. S3 (10-80°) shows no other reflections. This does not exclude misoriented, amorphous or nanoscale inclusions, which the claim does not assert.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Summary:** Wide-range scans show only substrate and (00l) film peaks.

### A-11: Epitaxy on STO

**Check.** Fig. S4 shows a broad film (103) intensity near STO (103). The breadth indicates much poorer order than on GSO; this is the sample type used for all magnetization data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** A broad film (103) reflection is visible near the STO one.

### A-12: Phases in the target

**Check.** Fig. S1 refines Eu3TaO7, EuTaO4 and Ta2O5. The Methods sentence inverts the formula of the first.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S1 and p. 6
- **Would settle it:** Correct the formula.
- **Summary:** Fig. S1, its caption and p. 6 name Eu3TaO7, not EuTa3O7.

## Group A summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
