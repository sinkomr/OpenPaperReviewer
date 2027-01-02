# Group A: sample, geometry and method

### A-01: fabrication

**Check.** Extended Fig. 1 shows the stacking sequence and an optical image with both WSe2 flakes, and the topographs show a moiré lattice. "High-quality" is descriptive; one device is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fabrication sequence and a resulting moiré lattice are shown.

### A-02: twist-angle range

**Claim (verbatim).** "This analysis reveals a continuous θ variation from ~1.19° (left) to ~1.48° (right)." (p. 4, Fig. 2b)

**Internal evidence.** The formula D = a/(2sin(θ/2)) holds for an unstrained lattice with one period. The measured lattice is not that. In autocorrelations of the printed images (about ±0.5 nm), the three periods are 14.2, 16.2, 16.2 nm in Fig. 2c, 14.3, 15.1, 15.6 nm in Fig. 2d and 12.7, 14.3, 14.5 nm in Fig. 2e. The formula turns the three Fig. 2e values into 1.48°, 1.31° and 1.30°. Along Fig. 2b the horizontal period falls from 17.1 to 11.5 nm (five segments), while the other two only fall from about 15.9 to 14.7 nm on average. A single-period formula applied to the horizontal direction gives 1.10° to 1.64°. The area of the cell, which is much less sensitive to small heterostrain than any one period, gives about 1.16° to 1.41° along Fig. 2b and about 1.37° for the Fig. 2e topograph labelled 1.48° (if scan drift is small).

**Literature.** STM work on this kind of sample extracts heterostrain together with the twist angle [C-004].

**Alternatives.** Uniaxial or shear heterostrain, and scan drift or creep, both make the three periods unequal. The paper mentions "residual strain" (p. 4) but does not quantify it, and reports no drift correction.

**Standard practice.** Fit all three moiré periods to a twist angle and a strain tensor, with drift removed (P-8, P-2).

**Strongest reading.** The moiré period changes along the imaged strip, by an amount corresponding to a few tenths of a degree. The end values depend on which direction is used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–e; C-004
- **Would settle it:** a strain-resolved fit of all three moiré vectors on drift-corrected topographs of each spectroscopy region.
- **Summary:** The lattice is strongly anisotropic, so one period does not fix the twist angle.

### A-03: telling MX from XM

**Claim (verbatim).** "continuous twist-angle tunability enables unambiguous delineation of the XM and MX regions within the tWSe2 moiré supercell across the full range of twist angles investigated" (p. 4)

**Internal evidence.** Fig. 2c–e carry MX and XM labels; no criterion is given for them. MX and XM are related by a C2x rotation that swaps the layers, so they look alike unless something breaks the layer symmetry. In Fig. 2c–e the site labelled MX is darker (lower) than XM. In Extended Fig. 2a the height bar is printed with 0 Å white and 2 Å dark, under which MX (dark) is the higher of the two. Either that bar is reversed or the site that is lower differs in the 1.42° region.

**Literature.** For tMoTe2 on graphene/h-BN, the sites were assigned from topographic height compared with relaxation calculations, with MM highest, MX second and XM lowest [C-004]. That is another material and is not a test of these labels, but it shows what a criterion looks like; it would name the lowest site XM.

**The authors' possible reply.** The claim itself names a basis: the continuous strain gradient lets sites be followed from one end to the other (p. 4). That could carry one labelling across regions, but no such tracking is shown, the zoomed regions are not located on Fig. 2b, and continuity does not say which of the two sites is MX to begin with.

**Alternatives.** The labels could be swapped overall, or differ between regions. Nothing shown in the paper excludes either. An overall swap would reverse which site is called brighter; an inconsistent one could create or hide the reported inversion.

**Standard practice.** State the criterion and show it on each region, or follow the lattice continuously from one region to the next (P-9).

**Strongest reading.** Two inequivalent sites besides MM can be seen. Which is which has not been shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2c–e; Extended Fig. 2a; C-004
- **Would settle it:** a stated registry criterion, with a continuous topograph linking the four spectroscopy regions and their sites.
- **Summary:** Continuity is offered for telling MX from XM, but it is not shown and fixes no absolute labels.

### A-04: separating K and Γ states

**Check.** The two modes give features at clearly different bias (about −1.22 V and −1.50 V) with different spatial dependence, as in earlier STS of tWSe2 [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two-mode separation of K and Γ features is established and visible here.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
