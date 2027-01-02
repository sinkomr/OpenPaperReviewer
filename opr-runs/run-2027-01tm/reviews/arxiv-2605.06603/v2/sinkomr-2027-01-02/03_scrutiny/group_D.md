# Group D: Moiré analysis

### D-01: Moiré spacing formula

**Check.** This is the translational moiré relation, as used for relaxed nanowire shells in [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** Standard relation.

### D-02: Calculated vs observed transverse moiré

**Claim (verbatim).** "Calculated moiré fringes distances perpendicular to the core are comparable in investigated samples and amount to between 5.20 nm and 4.75 nm (± 0.1 nm), which is very similar to the observed distances" (Sec. 3, p. 7)

**Internal evidence.** The text range (5.20–4.75) is not Tab. 2's (5.21–5.33). Tab. 2's inputs give 0.52–0.53 nm; the printed values are in Å. The stated agreement therefore does not follow from the stated calculation. With (10-10) GaAs, 3.451 Å [C-002], and the Tab. 1 shell spacings the expected periods are 4.6 nm (x=0.53), 4.2 nm (x=0.63) and 5.0 nm (PbTe) (review calculation), close to the observed 4.5–4.6 nm. **Alternatives.** Not applicable. **Standard practice.** Show inputs that reproduce the quoted range. **Strongest reading.** Observed transverse periods agree with a largely relaxed shell when the correct planes are used; the paper's calculation does not show it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tab. 2; C-002
- **Would settle it:** A recalculation with the (10-10)/(200) pair and stated uncertainties.
- **Summary:** Stated inputs give one tenth of the quoted calculated periods.

### D-03: Axial moiré tracks dislocations

**Claim (verbatim).** "Measured averaged distances between moiré fringes in axial direction, as marked in Figure 5, match measured averaged distances between misfit dislocations in the core-shell interfaces rather than the calculated, theoretical values." (Sec. 3, p. 7)

**Internal evidence.** Only x=0.53 is shown, with one marker labelled 15.4 nm in each panel; no average, count or table column of measured axial moiré exists. 15.4 nm is nearer the calculated moiré 15.44 nm than the measured dislocation 15.19 nm. The red bars measure about 13.9 nm against the scale bars, and I could not identify a regular axial fringe set in Fig. 5b (FFT). **Alternatives.** The three values differ by under 2%, well below the likely uncertainty. **Standard practice.** Fringe periods from many fringes with uncertainties, per sample. **Strongest reading.** The x=0.53 axial period is roughly 14–15 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Tab. 1
- **Would settle it:** Measured axial moiré periods for all samples, with uncertainties, beside dislocation spacings from the same wire segments.
- **Summary:** No averaged moiré data; shown value cannot discriminate.

### D-04: Moiré as strain estimate

**Claim (verbatim).** "Our results show possibility of using moiré patterns analysis as alternative estimation of strain in the core-shell nanowire structures." (Sec. 4, p. 8; abstract)

**Internal evidence.** Moiré periods are observed (Fig. 5a). No moiré-derived strain value with a method is given, no GPA strain value is shown to compare with, and the calculations that should connect periods to strain are faulty (C-08, D-02). **Literature.** Estimating shell relaxation from moiré spacing is established [C-005]; the general possibility does not depend on this paper. **Alternatives.** Rotational moiré and thickness effects shift periods; not discussed for these wires. **Standard practice.** A validation against an independent strain measurement on the same region (P-10). **Strongest reading.** Moiré periods can be measured on these wires and, with correct plane pairing, are consistent with largely relaxed x=0.53 shells.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-005
- **Would settle it:** Moiré and GPA strain on the same segments, with uncertainties.
- **Summary:** Feasible and known, but not validated here.

### D-05: Transverse shorter than axial

**Check.** About 4.5 nm against about 14–15 nm in the x=0.53 images.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Visible in Fig. 5.

### D-06: Cause of shorter transverse period

**Claim (verbatim).** "This is a direct result of much higher mismatch in the lattice parameters of the shell and the core materials in axial and perpendicular directions, as evidenced in FFT patterns shown in Figure 2 (b) and directly visualised in Figure 5." (Sec. 3, p. 7–8)

**Internal evidence.** Fig. 2 is viewed along the transverse direction (shell [100]), so its FFT compares axial and radial spacings and cannot show the transverse mismatch. Fig. 5a shows the shorter period. **Literature.** Ref. 12 gives a larger transverse mismatch (about 7–8%) than axial (about 2–3%) on this facet [C-001], which explains the ratio; the 60% of Tab. 2 would give a period below 1 nm. **Alternatives.** None needed. **Strongest reading.** Larger transverse mismatch explains the shorter period; Fig. 2b does not evidence it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-001
- **Would settle it:** Electron diffraction or FFT in a zone containing the transverse direction.
- **Summary:** Cause is right; the cited FFT cannot show it.

### D-07: Strain estimated from these features

**Claim (verbatim).** "Misfit dislocations and moiré fringes are observed as a direct result of the lattice mismatch between the core and the shell materials, and used to estimate strain in crystalline topological insulator shells." (Abstract)

**Internal evidence.** This entry judges the second half: use of the features to estimate strain. The text draws qualitative inferences from dislocation spacings (relaxed at x=0.53, strained at x=0.63). The tables list strains to four digits with no formula, and they do not follow from the spacing differences by any relation I found. The axial column is reproduced if strain is (d_shell − d_bulk)/d_bulk with d_bulk ≈ 3.19, 3.18, 3.23 Å, which would use lattice spacings, not dislocations or moiré (review reconstruction, not stated by the paper). A 0.005 Å rounding is already 0.16% strain, comparable with the values. **Literature.** Ref. 12 defines strain from measured interplanar spacings with ±0.05 Å uncertainty [C-001], which is about 1.5% strain. **Alternatives.** Not applicable. **Standard practice.** Definition and uncertainty (P-18). **Strongest reading.** Dislocation spacings give a coarse relaxation estimate for the x=0.53 shell.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tab. 1, Tab. 2; C-001
- **Would settle it:** The formula, inputs and uncertainties for each strain value.
- **Summary:** Only a coarse qualitative estimate is shown; tabulated strains are unexplained.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
