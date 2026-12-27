# Group B: Surface structure

Method of the re-measurement used below (mine, not the paper's): the embedded Fig. 2 bitmap was extracted from the PDF. Peak radii |g| were read from the printed FFTs (5 nm⁻¹ bars) and, independently, from FFTs I computed of the real-space panels (c) and (d) (5 nm and 2 nm bars). Convention: |g| = 1/d, no 2π. Reading uncertainty about ±0.1 nm⁻¹ (±3 %).

| Peak set | |g| (nm⁻¹) | Directions (image frame, ±3°) |
|---|---|---|
| NbS2 sixfold, panels (d),(f) | 2.93–3.13, mean 3.05 | 60° apart |
| SnS square, panels (c),(e) | 3.00–3.14, mean 3.07 | 157°, 69° |
| Sixfold set seen on SnS | 3.04–3.13 | 157° (shared), 98°, 39° |
| Second square set on SnS | 2.12–2.22 | 112°, 24° (45° from first square) |

A topograph from a different measurement, Fig. 4(a), also has a peak at |g| ≈ 3.0 nm⁻¹ (69°) by the same procedure.

### B-01: Two terminations

**Claim (verbatim).** "STM resolves large SnS- and NbS2-terminated terraces" (Abstract)

**Internal evidence.** Fig. 2(a) shows two levels with a step of about 0.6 nm, about half the 1.17 nm period. The lower one has sixfold Bragg peaks only (Fig. 2f); the upper one has a square set plus a weak sixfold set (Fig. 2e).

**Literature.** Square rocksalt and hexagonal dichalcogenide terminations with a similar step are reported for the sister compounds [C-002].

**Alternatives.** A step between two NbS2 or two SnS surfaces is excluded by the differing symmetry.

**Standard practice.** Number of cleaves and areas is not stated (P-9); optional for this claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-002
- **Summary:** Symmetry and half-period step support the two terminations.

### B-02: Adsorbates as sulfur

**Claim (verbatim).** "we speculate that these adsorbate-like features are mobile sulfur atoms due to their chemical activeness." (p. 3)

**Internal evidence.** No spectroscopy, bias dependence or manipulation identifies the species.

**Literature.** None cited.

**Alternatives.** Sn or SnS fragments left from the removed layer, or residual gas adsorbed after cleaving at 77 K; nothing in the paper excludes them.

**Standard practice.** Species identification needs site-resolved spectroscopy or simulation. The paper words it as speculation.

**Strongest reading.** The lower terrace carries many adsorbate-like features of unidentified species.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Site-resolved STS or cleaving-temperature dependence of the features.
- **Summary:** Offered as speculation with no identifying measurement.

### B-03: NbS2 lattice parameter

**Claim (verbatim).** "a well-defined sixfold-symmetric set of Bragg peaks, with a lattice parameter of approximately 0.33 nm." (p. 3)

**Internal evidence.** The sixfold symmetry is clear. The radius is not consistent with 0.33 nm. For a hexagonal lattice the first-order radius is |g| = 2/(√3 a). With |g| = 3.05 nm⁻¹: a = 2/(1.732 × 3.05 nm⁻¹) = 0.379 nm. An a of 0.332 nm requires |g| = 3.48 nm⁻¹. The printed FFT and my FFT of the real-space panel agree with each other, so the two scale bars are mutually consistent. 0.33 nm equals 1/|g|, which is the row spacing d = (√3/2)a, not the lattice parameter.

**Literature.** a(NbS2 subcell) = 0.3321 nm [C-001]; a surface 14 % larger would be far outside it.

**Alternatives.** (i) The 2/√3 factor was omitted and the STM lateral scale reads about 14 % long (3.48/3.05 = 1.14). This reconciles every peak with the bulk cell (B-06). (ii) The lattice really is 0.38 nm; then it is not the NbS2 sublayer of this compound. No scanner calibration is reported (P-6).

**Standard practice.** State the FFT convention and calibrate the scanner on a known lattice (P-6, P-17).

**Strongest reading.** A sixfold lattice whose figure-scale constant is 0.38 nm; identification with NbS2 rests on symmetry, and needs a scale correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d),(f); C-001
- **Would settle it:** The authors' peak coordinates and a scanner calibration on a reference lattice.
- **Summary:** The paper's own FFT radius gives 0.38 nm for a hexagonal lattice, not 0.33 nm.

### B-04: 0.33 nm square unit commensurate with NbS2

**Claim (verbatim).** "the smallest structural unit, marked by the blue square in Fig. 2(b) with a periodicity of 0.33 nm, is commensurate with the lattice constant of the underlying NbS 2 layer." (p. 4)

**Internal evidence.** The points below do not depend on STM calibration. (1) The square-set and sixfold-set radii are equal (3.07/3.05 = 1.01; within the printed Fig. 2(e) itself, square-only peak 3.05 against sixfold-only 3.07 and 2.99; uncertainty about ±0.05), and one peak pair is shared (Fig. 2e). A square period is d_sq = 1/|g|, a hexagonal lattice constant is a = 2/(√3|g|), so d_sq/a = √3/2 = 0.866, not 1. The square period is not the NbS2 lattice constant. The paper's own model, Fig. 2(b), draws the NbS2 lattice constant equal to the blue-square side, which would put the sixfold peaks at 1.155 times the square-peak radius; Fig. 2(e) does not show that. (2) The FFT of Fig. 2(c) has a second set at |g| = 2.12–2.22 nm⁻¹, rotated 45°, with ratio 2.17/3.07 = 0.71 ≈ 1/√2; these peaks also show as dots in the printed Fig. 2(e). They give a repeating cell of twice the blue square's area. The alternating Sn and S corners of Fig. 2(b) imply the same repeat, but the text does not index these peaks or mention it. Signal to local median in my FFT is about 6–9 for these, against 19–30 for the square first-order peaks.

**Literature.** With a(SnS) = 0.567 nm, b = 0.575 nm [C-001], half the b axis is 0.288 nm = (√3/2) × 0.332 nm.

**Alternatives.** The 45° set could be image noise (one unrelated feature near 2.0 nm⁻¹ reaches 6.7). Against that, the two peaks fall where half the sum and half the difference of the measured first-order vectors put them (2.23 nm⁻¹ at 112°, 2.15 at 24°; found 2.22–2.25 and 2.12–2.13), and they recur in each quadrant of Fig. 2(c) taken separately. The authors could reply that "commensurate" means matching along one direction; that holds for the NbS2 row spacing (two square periods equal √3 a), which is the bulk b-axis match and B-05, not equality with the lattice constant.

**Standard practice.** Index every FFT peak before assigning a cell (P-18).

**Strongest reading.** A square set of peaks whose radius equals the NbS2 first-order radius, plus a second set showing the doubled cell.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(c),(e); C-001
- **Would settle it:** Fully indexed, drift-corrected FFTs with calibrated peak coordinates.
- **Summary:** Equal FFT radii make the square period 0.866 of the NbS2 constant, and unindexed peaks show a doubled repeating cell.

### B-05: Shared Bragg pair

**Claim (verbatim).** "One pair of these NbS2-related Bragg peaks is aligned with the 0.33 nm periodicity of the SnS surface lattice, indicating that the two sublattices match along a direction." (p. 4)

**Internal evidence.** The pair at 157° belongs to both sets in Fig. 2(e). The orthogonal square pair (69°) has no sixfold partner.

**Literature.** This is what the bulk structure gives: the subcells share b = 0.575 nm and differ along a [C-001].

**Alternatives.** A sixfold set from tip or double-imaging effects is possible; its radius matching Fig. 2(f) argues for the underlying layer.

**Standard practice.** Adequate, apart from the length value (B-04).

**Strongest reading.** As written: the lattices match along one direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(e); C-001
- **Summary:** One shared peak pair shows registry along one direction, as in bulk.

### B-06: Surface registry differs from bulk

**Claim (verbatim).** "where the surface atomic registry differs from the bulk misfit structure." (Abstract)

**Internal evidence.** The paper's argument (p. 4) is that the surface matches along a 0.33 nm period in "a direction", whereas bulk is commensurate along b with 0.57 nm. The observed FFT is what the unrelaxed bulk subcells predict:

| Quantity | Bulk prediction [C-001] | Observed |
|---|---|---|
| SnS (020) / NbS2 first order, shared along b | (2/0.5751)/(2/(√3×0.3321)) = 3.478/3.477 = 1.00 | 1.01 |
| SnS (200) along a, at 90° | 2/0.5673 = 3.53, ratio to (020) 1.01 | square pair at 88–92°, ratio 1.03 (printed FFT) to 1.05 (my FFT) |
| SnS (110) | √(1/0.5673² + 1/0.5751²) = 2.48, ratio to (020) 0.71 at 45° | 2.17/3.07 = 0.71 at 45° |
| Sixfold partners | 60° from b | 98°, 39° against shared 157° |

The only mismatch is one common scale factor of about 1.14 in |g|, the same for both layers (B-03). On this reading the 0.33 nm square is the bulk b/2 = 0.288 nm on a scale reading about 14 % long, and the 45° set is the SnS (110) reflection (bulk spacing 0.404 nm) of the 0.567 × 0.575 nm cell. Angles and ratios do not depend on the scale.

**Literature.** The bulk paper states the lattices "match along the b and c axes but not along the a axes" [C-001]. A related study describes square MS layers locked to the hexagonal layer along one axis and incommensurate along the other [C-002].

**Alternatives.** A genuine relaxation at the few-percent level, a vertical buckling change or a lateral shift between the layers cannot be excluded from these data; the paper shows none of them. The authors could reply that their scale is right because NbS2 reads 0.33 nm; that uses 1/|g| for a hexagonal lattice (B-03). If the scale were right, both layers would be about 14 % expanded in the same ratio, which relaxation of the exposed SnS sheet would not explain.

**Standard practice.** Compare measured peaks with the calculated bulk surface reciprocal lattice (P-17, P-18). Not done.

**Strongest reading.** The SnS and NbS2 surfaces show, within about 5 % after one scale factor, the bulk in-plane subcells and registry.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)–(f); C-001
- **Would settle it:** Calibrated, drift-corrected large-area topographs with both a and b periods of each layer measured.
- **Summary:** Peak ratios and angles match the bulk misfit subcells; the apparent difference is best explained by length convention and scale.

### B-07: Surface relaxation as cause

**Claim (verbatim).** "We attribute the difference in the surface structure in the SnS termination to surface relaxation" (p. 4)

**Internal evidence.** No measurement of relaxation is given; the difference to be explained is not established (B-06).

**Literature.** Ref. [19] finds bulk rocksalt SnS dynamically unstable and possibly stabilised by a smaller lattice constant [C-004]. Ref. [20] is a DFT study of bulk misfit approximants; its abstract does not address a free surface [C-005]. Neither shows that the exposed SnS sheet of this compound relaxes to a 0.33 nm square.

**Alternatives.** Scale calibration and FFT indexing (B-03, B-04).

**Standard practice.** A slab calculation or a measurement of the surface structure (P-8). Neither is given.

**Strongest reading.** Relaxation of the exposed layer is possible in principle; nothing here shows it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p. 4; C-004; C-005
- **Would settle it:** Calibrated surface lattice constants compared with a relaxed-slab DFT calculation.
- **Summary:** It explains a difference that the data do not show.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06
- Registry changes made in this phase: none
