# Group B: Crystal structure and symmetry

Re-read for this group: Sec. III.B (pp. 6–9), Table I, Figs. 2(a), 3, 4, 5, 6 (Fig. 6 rendered at 220 dpi), footnotes [98], [99], [101].

### B-01: Tetragonal space group excluded

**Check.** In Bbem the superstructure reflections (2,1,l) require l even and (1,2,l) require l odd; Fig. 4(c) shows (2,1,0), (2,1,4), (1,2,3), (1,2,5) at distinct angles, so the two families are resolved by index, not by the tiny a–b splitting, and the pattern is that of one orthorhombic setting. SCX twin fractions of 0.938/0.062 (Table I) would be impossible for a tetragonal cell. Both lines of evidence agree (P-32, P-51).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Bbem, not Pbam

**Claim (verbatim).** "Therefore, we conclude that Bbem correctly describes the crystal structure of Sr4 Ru3 O10 similar to the finding on the material with 4 % Ir substitution [52]." (p. 8)

**Internal evidence.** Pbam permits reflections of type (even,even,odd) and (odd,odd,even) that are forbidden in both twin domains of Bbem. Fig. 5 shows SCX reciprocal-space maps and scans along (2,2,l) and (4,2,l) on a logarithmic scale spanning four decades: no intensity at the Pbam-only positions is visible above the ~10^1–10^2 count background, while allowed reflections reach 10^4–10^5. The paper argues that the Sr displacements in Pbam would give sizeable X-ray intensity there. PND shows no such reflections either. A Pbam refinement of the full SCX data is said not to be significantly better, but no agreement factors or parameter counts are given (P-56). Footnote [99] states that the Pbam model of [47] differs from Bbem by no more than two error bars.

**Literature.** [47] (abstract read, C-003) confirms the Pbam assignment with two inequivalent triple layers; its abstract rotation angles (5.6° outer, 11.0° inner) match the paper's SCX 250 K values (5.67°, 11.06°). [52] (abstract, C-004) does not state a space group, so the analogy with Ir-doped material could not be checked.

**Alternatives.** (i) A Pbam distortion too weak to give detectable extra reflections: the claim is then "Bbem within the sensitivity", which is what the data show. (ii) Multiple diffraction producing or masking weak reflections: the paper chose a very small crystal to suppress it. (iii) Twinning: both domains forbid these reflections, so twinning cannot hide them.

**Standard practice.** Searching for symmetry-specific reflections with a large dynamic range is the decisive test and was done (P-25, P-32). Agreement factors for the Pbam alternative would be good to have (optional).

**Strongest reading.** Within a dynamic range of about 10^-3 to 10^-4 of the strongest reflections, the SCX and PND data show none of the reflections that distinguish Pbam from Bbem; Bbem describes the structure at the precision of these data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; Sec. III.B p. 8; C-003

### B-03: No doubling of c

**Check.** All superstructure reflections in Fig. 4(c) index with integer l in the 28.6 Å cell, which excludes a doubled c.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: No enhanced ADPs

**Check.** SCX ADPs (Table I) are small and fall from 250 to 90 K as expected (e.g. Ru1 Uiso 0.00376 → 0.00237 Å^2). Two features of Table I do not affect the claim but are worth noting: SCN ADPs are an order of magnitude larger than SCX ADPs at a similar temperature (Ru Uiso 0.032 vs 0.0024 Å^2), and the PND Sr2 Uiso values (0.0020(41), 0.00038(38)) are compatible with zero; U11 = U22 is imposed for every oxygen site without being stated (P-57).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Room-temperature lattice parameters

**Claim (verbatim).** "the refined lattice parameters of a = 5.50198(8)Å, b = 5.50763(8)Å and c = 28.53017(27)Å agree well with previous reports [47]." (p. 5)

**Internal evidence.** These values disagree with the paper's own other data near room temperature. Fig. 6(a) and (c) plot c ≈ 28.56 Å and (a+b)/2 ≈ 5.513–5.514 Å at 300 K (XRD and PND), against 28.530 and 5.5048 Å from the quoted values: differences of ~0.1% and ~0.16%, more than 100 times the quoted uncertainties. Table I gives, at 250 K (SCX), a = 5.51341, b = 5.51284, c = 28.58078 Å, i.e. V = 868.70 Å^3, while the quoted room-temperature values give V = 864.55 Å^3, smaller than the PND volume at 1.5 K (865.20 Å^3) although the paper reports positive volume expansion above T*. The quoted values also give b − a = +0.0057 Å, whereas PND and SCX give a − b of +0.0002 to +0.0006 Å, and the text says the orthorhombic splitting is "tiny" and unreliable from X-ray peak widths (p. 8).

**Literature.** The abstract of [47] (C-003) gives no lattice parameters; the agreement could not be checked.

**Alternatives.** A zero-shift or specimen-displacement error in the Bragg-Brentano measurement would shift all three parameters; the text does not say how the angular scale was calibrated for this pattern (P-31).

**Standard practice.** Lattice parameters from laboratory Bragg-Brentano data are normally calibrated with an internal standard, or displacement is refined (P-31).

**Strongest reading.** The SCX and PND lattice parameters (Table I, Fig. 6) form a consistent set; the room-temperature PXRD values quoted in the text do not agree with them.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A p. 5; Fig. 6(a), (c), (e); Table I
- **Would settle it:** the room-temperature PXRD refinement repeated with an internal standard (or refined displacement), compared with the 300 K points of Fig. 6.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (all structural refinements in Groups C and E)
- Registry changes made in this phase: none
