### C-01: parallel polarization along ΓM

**Check.** Fig. 3a camera image shows H6–H9 only in the parallel channel; Fig. S5 agrees and the mirror symmetry requires it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 3a and required by symmetry.

### C-02: contrast measures surface strength

**Claim (verbatim).** see registry (p. 8).

**Internal evidence.** A centrosymmetric source gives zero contrast by symmetry, which is sound. The converse does not follow: contrast depends on the relative phase and amplitude of THz-induced and intrinsic terms, alternates in sign with order, and can vanish with surface emission present.

**Literature.** Field-induced plus intrinsic second-order interference is also the model proposed for thickness-dependent SHG in Bi2Se3 films, with photo-induced fields [C-005].

**Alternatives.** Any polar source along y gives contrast: interface field, trivial two-dimensional states, twin imbalance.

**Standard practice.** A quantitative surface fraction needs a model relating contrast to amplitudes (P-8).

**Strongest reading.** Non-zero contrast shows an inversion-broken contribution along the field axis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 5c
- **Would settle it:** Contrast against THz field strength with an amplitude-and-phase fit.
- **Summary:** Detects polar asymmetry; does not measure its share or origin.

### C-03: orientation differences by thickness

**Check.** Fig. 5b,c: 6 nm contrasts −0.35 (H6) and 0.60 (H7), recomputed from 5b as −0.39 and 0.64; 50 nm at most about 0.03. The H5 null in the same 6 nm film is a good internal control (P-7).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large at 6 nm, near zero at 50 nm, with a built-in null.

### C-04: H5 bulk-dominated

**Check.** H5 contrast 0.01 while H6–H10 are large; Fig. S3a shows overlapping delay traces and S3b a nearly six-fold pattern. The TSS simulation would give +0.63 (Fig. S7b), so a large TSS share is unlikely; a surface share with small interference cannot be excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Null contrast and near six-fold pattern agree.

### C-05: disentangling bulk and surface with THz

**Claim (verbatim).** "By applying a quasi-static terahertz perturbing field, we disentangle the bulk and surface responses" (abstract)

**Internal evidence.** The orientation-odd part of the yield isolates a polar, inversion-breaking contribution (Fig. 5), with a clean null at 50 nm and in H5. It does not return separate bulk and surface spectra or fractions. One feature is unexplained: at −1.5 ps the 6 nm H6 yields are 1.0 and 0.43 (contrast 0.4, as large as at −0.25 ps) although the plotted THz field is about 5% of its peak there. Its sign is opposite to that at −0.25 ps, as the field's is. The size is more than a contrast proportional to a weak field would give, but the perturbative expression on p. 8 allows a non-linear dependence, so this is an open point, not a shown inconsistency. The paper does not discuss it; the waveform was measured in air, separately.

**Literature.** THz-induced symmetry breaking is an established perturbation; no source was needed for the symmetry argument.

**Alternatives.** The contrast arises equally from interface fields or trivial surface states; twin imbalance sets its size. The field inside the film may differ from the waveform shown.

**Standard practice.** A separation method is normally validated on a sample with known answer, such as a trivial film (P-17), and shows the field dependence of the contrast (P-9).

**Strongest reading.** The THz orientation contrast detects whether a harmonic order has a sizeable polar, inversion-broken component.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Fig. 5c
- **Would settle it:** Contrast against THz amplitude at −1.5 ps and −0.25 ps, electro-optic waveform at the sample position, and a trivial control film.
- **Summary:** It flags inversion-broken emission but does not isolate topological surface states or quantify bulk and surface parts.

### C-06: "unambiguous" and valid for all orders

**Claim (verbatim).** see registry (p. 4).

**Internal evidence.** Odd and even orders both respond (H7 contrast 0.60, H9 0.26), so applicability to both parities is shown. "Unambiguous" is not: see C-02 and C-05.

**Literature.** No further source.

**Alternatives.** Interface and twin effects as in C-05.

**Standard practice.** No error analysis or control sample.

**Strongest reading.** A qualitative test for inversion-broken emission that works for odd and even orders.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. 6
- **Would settle it:** As C-05.
- **Summary:** Applies to both parities; not unambiguous about origin.

### C-07: reason for bulk-dominated H5

**Check.** Offered with "likely"; no excitation density, photon-energy dependence or measured gap. With the Fermi level the model assumes (0.25 eV above the Dirac point) band filling could block the lowest transitions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** HHG at a photon energy below the gap.
- **Summary:** Untested conjecture.

### C-08: simulations reproduce low-order contrasts

**Claim (verbatim).** see registry (p. 8).

**Internal evidence.** Fig. S7b against Fig. 5c: H6 −0.7 vs −0.35, H7 +0.65 vs +0.60 agree in sign and roughly in size; H8 −0.1 vs −0.32, H9 about 0 vs +0.26, H5 +0.63 vs 0.01. So agreement is for H6 and H7; the simulated contrast is already near zero at H9, not only above it.

**Literature.** No outside source.

**Alternatives.** The H5 mismatch is explained by bulk emission, which the model omits.

**Standard practice.** Parameter sensitivity (T2, Fermi level) is not shown for contrast, although SI §4.1 says interference depends on it (P-2).

**Strongest reading.** The TSS model reproduces the sign pattern at H6–H8 and the size at H7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7b; Fig. 5c
- **Would settle it:** Contrast for a range of T2 and Fermi levels.
- **Summary:** Good for H6–H7 only.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05
- Registry changes made in this phase: splits or merges, or none: none
