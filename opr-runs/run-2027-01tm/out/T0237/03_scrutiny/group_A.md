# Scrutiny, group A: Crystal structure

### A-01: Structural transition

**Claim (verbatim).** "X-ray diffraction reveals a structural phase transition above ∼20 GPa" (Abstract; Sec. II, Fig. 1a)

**Internal evidence.** Fig. 1a shows an abrupt change of the pattern at about 22.5 GPa: peaks broaden, merge and shift together. The change is plain in the data. It is one powder loading.

**Literature.** Giefers and Nicol report that Fe3Sn2 "undergoes two transitions to 25 GPa" in nitrogen (abstract only) [C-001]. A later single-crystal study in helium reports no structural transition to about 28 GPa and smooth lattice parameters [C-002, preprint], and reads the earlier powder work as showing none up to at least 20 GPa. The sources disagree.

**Alternatives.** Non-hydrostatic stress: 4:1 methanol-ethanol solidifies near 10.6 GPa at room temperature [C-007], and the observed transition lies well above that. Powder grinding or a stress-induced stacking change would also give a transition absent in helium. Nothing in the paper excludes these.

**Standard practice.** A second loading in helium or neon, peak widths against pressure, and both up and down strokes (P-12). None is reported.

**Strongest reading.** This powder, compressed in 4:1 methanol-ethanol at 300 K, changes structure near 22 GPa. That it is a transition of Fe3Sn2 under hydrostatic pressure is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; C-002; C-001; C-007
- **Would settle it:** XRD of Fe3Sn2 in helium or neon to above 30 GPa, powder and single crystal, compression and decompression.
- **Summary:** Transition seen for this powder in 4:1 methanol-ethanol; a helium single-crystal study sees none to 28 GPa.

### A-02: Agreement with earlier XRD

**Claim (verbatim).** "we observe a structural transition around 22 GPa confirming what was observed in a previous publication" (Sec. II)

**Internal evidence.** One abrupt change is seen (Fig. 1a).

**Literature.** The cited abstract reports two transitions to 25 GPa [C-001]; its pressures and phases could not be read.

**Alternatives.** The two studies may see different events.

**Standard practice.** The earlier transition pressures and structures would normally be quoted.

**Strongest reading.** An earlier study also reported structural change in this range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-001
- **Would settle it:** Quote the earlier transition pressures and structures beside the present ones.
- **Summary:** The cited study reports two transitions up to 25 GPa; the paper shows one and gives no comparison of pressures or phases.

### A-03: Bulk modulus

**Claim (verbatim).** "The results are similar to the one obtained previously, with K0 = 79 ± 5 GPa and K0′ 7±1" (Sec. II, Fig. 1c)

**Internal evidence.** V = (√3/2)a²c from Fig. 1b reproduces Fig. 1c (490 Å3 at 0 GPa). The figure prints B0 = 80 ± 3 GPa, the text 79 ± 5.

**Literature.** The abstract of the earlier study calls Fe3Sn2 an exception to the bulk-modulus trend and gives no value [C-001].

**Alternatives.** B0 and B0′ are correlated; no covariance or fit range is given.

**Standard practice.** One value throughout and the comparison value quoted.

**Strongest reading.** B0 ≈ 80 GPa with B0′ ≈ 7 for the rhombohedral phase in this run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; paper: Fig. 1c
- **Would settle it:** State one value and the earlier one.
- **Summary:** Fit is reasonable, but the text says 79 ± 5 GPa and the figure 80 ± 3 GPa, and the previous values are not quoted.

### A-04: Pnma candidate

**Claim (verbatim).** "we identified a low-enthalpy structure with orthorhombic symmetry, belonging to the P nma space group" (Sec. III)

**Internal evidence.** Only a = 6.6283, b = 4.8723, c = 7.6609 Å are given. The search was in variable-composition mode, yet no composition is stated, nor the enthalpy relative to R-3m or to other candidates. "Low-enthalpy" is not "lowest". Spin polarisation of the search is not stated. The paper itself says the predicted positions do not fully reproduce the pattern (end of Sec. III), and neither the abstract nor Sec. VII names Pnma, so no conclusion depends on this structure.

**Literature.** None needed.

**Alternatives.** Another composition or a decomposition could have lower enthalpy.

**Standard practice.** Structure file, convex hull or enthalpy-pressure curves (P-9).

**Strongest reading.** The search produced an orthorhombic cell.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Publish the structure file and enthalpies against pressure for the candidates and R-3m.
- **Summary:** Composition, atomic positions and enthalpy of the structure are not given, so it cannot be checked.

### A-05: Quality of Pnma Le Bail fit

**Claim (verbatim).** "yielding excellent agreement with the measured XRD spectrum" (Sec. III, Fig. 1d)

**Internal evidence.** The difference curve reaches about ±100 on peaks of 400–640 near 9–11°. The red curve has a peak at 4.3° that the points lack. No R factors or goodness of fit are given. The text does not say whether cell parameters were refined; it quotes the DFT values for 45 GPa against data at 35.1 GPa.

**Literature.** A lower fit index alone does not validate a model [C-011, abstract].

**Alternatives.** A large low-symmetry cell has many reflections and Le Bail intensities are free, so many cells would fit comparably.

**Standard practice.** R factors, refined cell and comparison with other cells (P-9).

**Strongest reading.** The cell indexes the main features approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-011
- **Would settle it:** Report R factors, the refined cell and fits with competing cells.
- **Summary:** Main peak positions are reproduced, but large residuals remain and a calculated peak at 4.3° is not in the data.

### A-06: Pnma as the high-pressure symmetry

**Claim (verbatim).** "The high-pressure P nma phase represents a clear departure from the ambient-pressure R3̄m phase, which fails to reproduce key features of the observed diffraction pattern" (Sec. III)

**Internal evidence.** No R-3m fit at 35.1 GPa appears. The paper itself states that the predicted atomic positions do not reproduce the pattern, so only a unit cell and space group are being tested. The 247 Å3 cell cannot be checked for density without its composition. The conclusions claim only a lower-symmetry phase, which rests on the new peaks of Fig. 1a.

**Literature.** The helium single-crystal study indexes R-3m to about 28 GPa [C-002].

**Alternatives.** Strained or mixed rhombohedral phase, a monoclinic distortion, or decomposition.

**Standard practice.** Side-by-side fits of candidate cells and a Rietveld test of positions (P-9).

**Strongest reading.** Pnma is one candidate cell.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; paper: Sec. III
- **Would settle it:** Fits of R-3m, its subgroups and Pnma to the same high-pressure pattern, with R factors.
- **Summary:** The R-3m fit that is said to fail is not shown, and no other cell is compared.

## Group A summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
