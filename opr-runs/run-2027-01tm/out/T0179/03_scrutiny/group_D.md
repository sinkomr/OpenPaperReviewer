# Phase 3: Group D, Hyperbolic response

### D-01: NIR Type-II window measured

**Claim (verbatim).** "Experimentally, Type-II hyperbolic regions are identified between ≈ 0.8 − 1.4 eV" (Introduction, p. 2)

**Internal evidence.** Table 1 gives Re εc = 0 at 0.780 and 1.435 eV. The lower 95 % band of Re εc is above zero only from ≈0.95 to ≈1.34 eV (Fig. 3A). Re εab is negative with a narrow band there.

**Literature.** DFT (B-05) predicts 0.81–1.13 eV, a partial overlap.

**Alternatives.** Fits with no Type-II window match the data about as well as Table 1, though worse than the best fits by about a fifth (C-01).

**Standard practice.** Model-independent sensitivity to εc (P-19).

**Strongest reading.** The authors' fit, and a second optimum found by the reviewer, give Type-II behaviour near 1.0–1.4 eV, and DFT predicts it near 0.8–1.1 eV. It is a model inference, not yet a demonstration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3A, SI S4
- **Would settle it:** As for C-01.
- **Summary:** A fit-dependent window; the 95 % band fixes the sign of εc only at about 0.95–1.34 eV, and εc is weakly constrained.

### D-02: Visible Type-II window measured

**Claim (verbatim).** "and 1.9 − 2.6 eV, spanning the near-infrared and visible spectral ranges" (Introduction, p. 2)

**Internal evidence.** In Table 1, Re εc is at most +1.4 in this range and Re εab −0.9 to −3.1. Fig. 3A bands there run from about −6 to +1.5 (ab) and −2 to +4 (c), each spanning zero over most or all of the window. The paper itself says the second εc sign change is 'less certain' (p. 5), yet the title, abstract and conclusions keep the visible range.

**Literature.** DFT gives Re εab > 0 and Re εc > 0 throughout 1.9–2.6 eV (Fig. 3B).

**Alternatives.** Reviewer refits that match the data better than Table 1 have Re εab > 0 and Re εc < 0 near 2.0 eV, the reverse pattern.

**Standard practice.** P-4, P-10.

**Strongest reading.** None in the visible: the sign of neither component is established. Without this window the measured range of hyperbolicity is near-infrared only (above 870 nm).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Figs. 3A, 3B
- **Would settle it:** Data and an analysis that fix both signs at 1.9–2.6 eV.
- **Summary:** Both signs are within the paper's own 95 % bands of zero; DFT and other fits give no window there.

### D-03: Validated picture of bulk hyperbolicity

**Claim (verbatim).** "we establish a consistent and experimentally validated picture of bulk hyperbolicity in this material" (Abstract)

**Internal evidence.** Neither reflectance measurement agrees quantitatively (C-08, C-09), both are normal incidence and insensitive to εc, and experiment and DFT differ (C-03). One flake was measured by ellipsometry (P-17).

**Literature.** Ref. [10] shows what direct support looks like: polariton imaging in ZrSiSe [C-005].

**Alternatives.** As C-01.

**Standard practice.** Independent line of evidence for εc (P-11).

**Strongest reading.** Ellipsometry fits and DFT both allow Type-II behaviour near 1 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. S5C, S7, 3
- **Would settle it:** Independent measurement sensitive to εc, such as near-field imaging of polaritons.
- **Summary:** The reflectance checks disagree with the model and do not probe εc; one 59 nm flake was fitted.

### D-04: Intrinsic origin

**Claim (verbatim).** "which arises intrinsically from its spin-orbit-coupled electronic structure and layered crystal symmetry" (Abstract)

**Internal evidence.** DFT with SOC gives a window that SOC creates (Fig. S6: without SOC the εab zero is below the εc zero). The experimental windows differ from DFT, most at 1.9–2.6 eV. Only one flake, so extrinsic effects (surface oxide, strain, thickness) are not tested.

**Literature.** No other experiment on PbTaSe2 optics was found.

**Alternatives.** Fit artefact (C-01); flake-specific effects.

**Standard practice.** Replicates (P-17) and a control (P-6).

**Strongest reading.** Band-structure theory predicts a near-infrared window that depends on SOC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3B, S6
- **Would settle it:** Measurements on several flakes and thicknesses, with εc independently fixed.
- **Summary:** Shown within DFT for 0.8–1.1 eV; not for the measured windows, and the orbital argument is not established.

### D-05: Plasmonic origin

**Check.** Where Type-II is claimed below 1.4 eV the negative component is εab, which is dominated by the Drude term in the fit (−22/0.8² ≈ −35 at 0.8 eV) and by intraband response in DFT. This says what kind of response the negative sign comes from; whether the window exists is D-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Negative εab is free-carrier dominated.

### D-06: No Type-I regime

**Claim (verbatim).** "No Type-I hyperbolic regime is observed within the experimental energy range." (Results, p. 5)

**Internal evidence.** Table 1 has no Type-I interval. In Fig. 3A the Re εab band is positive at its top from ≈1.45 eV while Re εc is negative to ≈1.9 eV.

**Literature.** None.

**Alternatives.** Fit non-uniqueness (C-01).

**Standard practice.** P-4.

**Strongest reading.** The published fit shows none.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A
- **Would settle it:** As for C-01.
- **Summary:** True of the Table 1 fit; the bands and other fits allow Type-I between about 1.5 and 2.3 eV.

### D-07: Agreement supports intrinsic window

**Claim (verbatim).** "the qualitative agreement between experiment and theory supports the identification of the experimentally observed Type-II hyperbolic regime as an intrinsic property" (Results, p. 5)

**Internal evidence.** Overlap of fit (0.78–1.43) and DFT (0.81–1.13) is the only agreement; DFT has no 1.9–2.6 eV window. The sentence speaks of 'the ... regime', singular.

**Literature.** None.

**Alternatives.** Coincidence of two uncertain sign changes.

**Standard practice.** P-12.

**Strongest reading.** Both give opposite signs near 1 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** As for C-01.
- **Summary:** Holds only for the overlap near 0.81–1.13 eV, and as support rather than proof.

### D-08: Sensitivity reported in Bi2Se3

**Claim (verbatim).** "Similar discrepancies between experimentally extracted and first-principles hyperbolic responses have also been reported in materials such as Bi2 Se3" (Results, p. 5)

**Internal evidence.** No internal evidence applies.

**Literature.** [26], read in full as arXiv:2010.07601, makes no such comparison [C-006]; the abstracts of [24] and [25] do not mention one [C-007, C-008]; [27] could not be opened [C-009].

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** Bi2Se3 is reported as hyperbolic.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** Point to the passage in the sources that compares experiment and theory.
- **Summary:** One of four sources was read in full and makes no such comparison; the other three were not.

### D-09: Hyperbolic polaritons with subwavelength confinement

**Claim (verbatim).** "suggests that thin PbTaSe2 layers can support hyperbolic plasmon–polaritons with subwavelength confinement in the visible–NIR regime" (Results, p. 6)

**Internal evidence.** From Table 1, Q = |Re εab|/Im εab is 2.8 at 0.78 eV, 1.5 at 1.0 eV, 0.59 at 1.25 eV and 0.1–0.35 from 1.9 to 2.6 eV. Im εc is 2–15 as well. The paper's own definition calls small Q overdamped. No isofrequency surface or mode is computed with loss.

**Literature.** Polariton observation in a nodal metal needed imaging [C-005].

**Alternatives.** Overdamped, unobservable modes.

**Standard practice.** Mode calculation (P-12).

**Strongest reading.** If the fitted signs are right, modes near 0.8–1.0 eV with modest Q.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Figs. 3A, Eq. (3), Table 1
- **Would settle it:** Mode dispersion and propagation-length calculation with loss, then near-field imaging.
- **Summary:** At most a near-infrared possibility; in the visible window Q ≤ 0.35 and the signs are unresolved.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
