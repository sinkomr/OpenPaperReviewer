# Group C: Entropy analysis

Central finding of this group, derived only from the paper's own figures and Supplement. The number of configurations in every panel I could check equals Σ_t C(P,t)·w(t), where P is the number of boundary segments (candidate terminals) and N the maximum terminal count (10 panels reproduced exactly, including 18,754,218 and 3,978,450). So the configuration count reveals P: in Fig. 4(a–c) the "similar dimension" grids are Corbino 4 × 4 (4,228 configurations at N = 4: P = 8), triangular L-4 (27,522: P = 12) and rectangular 4 × 4 (97,960: P = 16); in Fig. 4(d–f) they are Corbino 7 × 6 (2,772 at N = 3: P = 12), L-7 (16,380: P = 21) and rectangular 7 × 7 (40,068: P = 28). Entropy ordering in Fig. 4 is therefore the ordering of P. The Supplement contains panels at matched P:

| P | N | Rectangular (unique; S) | Corbino (unique; S) | Triangular (unique; S) |
|---|---|---|---|---|
| 12 | 3 | 2×4: 11; 2.14 · 3×3: 28; 2.81 | 2×6: 24; 2.79 · 3×6: 36; 3.23 | L=4: 53; 3.39 |
| 12 | 4 | 2×4: 36; 2.70 · 3×3: 114; 3.63 | 3×6: 188; 4.35 · 4×6: 196; 4.41 | L=4: 236; 4.39 |
| 16 | 3 | 4×4: 72; 3.59 · 3×5: 180; 4.37 | 2×8: 35; 3.12 · 3×8: 66; 3.75 · 4×8: 64; 3.69 | n/a |
| 16 | 4 | 2×6: 105; 3.59 · 4×4: 471; 4.72 · 3×5: 1131; 5.61 | 2×8: 207; 4.29 · 3×8: 475; 5.07 · 4×8: 461; 5.03 · 5×8: 486; 5.08 · 6×8: 480; 5.07 · 7×8: 476; 5.06 | n/a |
| 16 | 5 | 2×6: 308; 4.29 · 4×4: 2000; 5.72 · 3×5: 4734; 6.67 | 3×8: 2172; 6.22 | n/a |

(Supplementary PDF pages 93, 94, 21, 25, 145, 109, 110, 49, 53, 151, 96, 22, 26, 30, 98, 112, 117, 114, 46, 50, 54, 58, 62, 66, 127, 129, 132, 74. Rows for 3×5 at N = 3 and N = 5 (pp. 98, 129), 2×6 at N = 5 (p. 132), 2×8 at N = 4 (p. 46) and 4×8 and 7×8 at N = 4 (pp. 54, 66) were added in Phase 7 after the panels were re-read; they change the reading of the matched-P comparison, as set out in C-04.)

### C-01: Entropy as a measure of "topological complexity"

**Claim (verbatim).** "The Shannon entropy in Eq. 4 serves as a statistical measure of topological complexity and diversity of states." (p. 10)

**Internal evidence.** Eq. 4 is a Shannon entropy over the degeneracy distribution of q with uniform weight on "valid configurations". Two points. (i) Unit: Eq. 4 uses log base 2, but the Supplement's 2 × 2 Corbino panel (N = 3, p. 19; 300 dpi crop) shows two fractions with bar heights 32 and 28 (total 60) and S = 0.69. In bits that split gives 0.997; in nats 0.691. Only natural logarithms reproduce 0.69 (and two outcomes cannot exceed 1 bit, so 0.69 in bits would need a split near 18/82). The reported values therefore appear to be in nats; if the whole of Fig. 4 uses that convention, the bit values are 1.44 times larger (e.g. 2.49 → 3.59). Orderings do not change. (ii) What is measured: the entropy of the CER distribution depends on how many configurations (P, N) are enumerated, which is a property of the contact count, not the layout alone; for equal P it varies strongly with grid shape in the same topology (P = 16, N = 4 rectangular: 3.59, 4.72, 5.61 for 2×6, 4×4, 3×5).

**Strongest reading.** H is a valid diversity measure for a given enumeration (K ≤ number of configurations). It measures "topological complexity" only when contact count and enumeration are matched.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4, p. 9; Supplement p. 19; p. 112, 114, 117
- **Would settle it:** state the log base used in the code and report H at matched P.
- **Summary:** H is a fine diversity measure, but its log base disagrees with Eq. 4 and it tracks contact count.

### C-02: Corbino 4×4 numbers

**Check.** Fig. 4(a) inset: 4,228 configurations, 21 unique fractions, S = 2.49; the Supplement panel (p. 52) agrees. The values are as plotted; the entropy is in nats while Eq. 4 specifies bits (C-01), and the "4×4" Corbino has 4 sectors, P = 8, which is the smallest contact count in Fig. 4 (see the header).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), p. 9; Supplement p. 52, p. 19
- **Would settle it:** state the log base.
- **Summary:** The numbers match the panels; entropy units differ from Eq. 4.

### C-03: Rectangular 4×4 numbers

**Check.** Fig. 4(b) inset: 97,960 configurations, 471 unique fractions, S = 4.72; the Supplement panel (p. 112) agrees. Same units note as C-02. The rectangular 4 × 4 has P = 16.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), p. 9; Supplement p. 112
- **Would settle it:** state the log base.
- **Summary:** The numbers match the panels; entropy units differ from Eq. 4.

### C-04: Rectangular maximises, Corbino is constrained (headline)

**Claim (verbatim).** "it is found that rectangular checkerboards maximize topological complexity and tunable outputs, whereas Corbino geometries exhibit highly constrained resistance availabilities" (Abstract)

**Internal evidence.** The hierarchy rectangular > triangular > Corbino holds in Fig. 4 for the grids chosen, but those grids differ in boundary contacts: P = 8, 12, 16 (a–c) and 12, 21, 28 (d–f). The entropy ordering equals the P ordering. Controlling for P with the Supplement (table above): at P = 12, N = 3 and 4, the triangular L = 4 (236; 4.39 at N = 4) and Corbino 3×6/4×6 (188–196; 4.35–4.41) are above the rectangular 3×3 (114; 3.63) and 2×4 (36; 2.70). At P = 16, Corbino with 3 or more rings (N = 4: 461–486 fractions, S = 5.03–5.08) is above the rectangular 4×4 (471; 4.72) and 2×6 (105; 3.59) but below the rectangular 3×5 (1131; 5.61); the same order holds at N = 3 (Corbino 3.69–3.75; 4×4 3.59; 3×5 4.37) and N = 5 (Corbino 3×8 6.22; 4×4 5.72; 2×6 4.29; 3×5 6.67). Corbino is "highly constrained" only with 2 rings (2×8: 207 fractions, S = 4.29) or few contacts. Rectangular entropy at P = 16, N = 4 spans 3.59 to 5.61 with aspect ratio, a wider spread than between topologies, so the order at equal P depends on the rectangle chosen.

Authors' likely replies: (i) a ring has fewer contacts for a given footprint (not argued in the paper); (ii) rectangles can take the entropy-maximising aspect ratio, and at P = 16 that rectangle (3×5) is above every Corbino panel. Reply (ii) is true and limits what the matched-P comparison shows. But Fig. 4 compares a square 4×4 rectangle with a 4×4 Corbino and an L-4 triangle ("similar dimensions", caption), not best-aspect rectangles, and at P = 12 no rectangle in the Supplement reaches the values of the Corbino 3×6/4×6 or triangular L-4 grids.

**Literature.** None bears on this.

**Alternatives.** (1) Contact count P (above). (2) Grid aspect ratio. (3) Uniform weighting over configurations, which lets trivial degenerate cases dominate (q = 1 alone is about 2% of 18.75 M). The paper tests none.

**Standard practice.** Compare at matched P, or normalise (e.g. by log of the number of configurations) (P-28, P-22, P-8).

**Strongest reading.** For the specific grids of Fig. 4, which differ in contact count, the rectangular layouts have the most unique fractions and the highest entropy. At matched contact number the picture is mixed: at P = 12 Corbino (3 or more rings) and triangular grids are above the rectangles shown; at P = 16 Corbino with 3 or more rings is above the 4×4 and 2×6 rectangles and below the 3×5 rectangle. A topology-intrinsic hierarchy does not stand; the narrower statement that Fig. 4's grids are ordered by contact count does, as does the statement that the best rectangle at P = 16 is richer than any Corbino ring tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 9; Supplement pp. 22, 26, 30, 46, 50, 54, 58, 62, 66, 74, 98, 109–112, 114, 129, 132, 151
- **Would settle it:** Fig. 4 redone at matched P (and N) for several aspect ratios of each topology.
- **Summary:** Fig. 4's ordering follows contact count; at matched P the order depends on aspect ratio and P.

### C-05: The progression in Fig. 4(g)

**Claim (verbatim).** "This clear progression from low, to intermediate, to high entropy is similarly maintained at larger grid scales, as demonstrated by Fig. 4 (g)." (p. 10)

**Internal evidence.** Fig. 4(g), read at 300 dpi (±0.2): the Corbino curves are lowest within each family, for N = 2–6 (4×4: 0.95 to 3.3; 7×6: 1.9 to 5.9). Rectangular above triangular holds clearly for the 7-grids (N = 4: ≈ 7.7 against 6.7) and only marginally for the 4-grids at low N (N = 2: about 2.1 against 2.0; N = 3: 3.55 against 3.4), where the gap is within the reading uncertainty; "intermediate" for the triangular layout is thin there (4.39 vs 4.72 at N = 4). The comparison inherits the P confound of C-04 within each family.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g), p. 9
- **Would settle it:** the plotted H values in a table, with P.
- **Summary:** Corbino is lowest in each family; rectangular vs triangular is marginal at small grids.

### C-06: Symmetry and azimuthal boundary conditions as the cause

**Claim (verbatim).** "This constrained parameter space is a consequence of the continuous azimuthal boundary conditions and high rotational symmetry inherent to the Corbino geometry, which forces significant path degeneracy." (p. 10)

**Internal evidence.** Asserted, with no test (no calculation separating symmetry from contact count). The Supplement undercuts it: with 8 sectors the Corbino grid is as diverse as the 4×4 rectangle (C-04), although a 3×5 rectangle is richer. The comparison given for the cause, the 4×4 Corbino, has the smallest contact count.

**Alternatives.** Contact count is an untested alternative that matches the ordering in Fig. 4: P = 8 for the 4×4 Corbino grid, and its configuration count is 23 times smaller than the rectangular 4×4 (4,228 against 97,960 at N = 4). Configurations related by a rotation of the ring do share q, so symmetry can add some degeneracy, as the authors would reply; the paper does not separate this from contact count, and the 8-sector Corbino 3×8 (475 unique fractions) matches the rectangular 4×4 (471) at equal P and N = 4 despite its eight-fold symmetry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p. 10; Supplement pp. 50, 54, 112
- **Would settle it:** Corbino and rectangular grids at matched P, with rotational symmetry broken (e.g. non-uniform sector sizes).
- **Summary:** A symmetry cause is asserted without a test; contact count is an equally good untested explanation.

### C-07: Open boundaries "minimize degeneracy"

**Claim (verbatim).** "This maximized entropy confirms that the open boundaries of the checkerboard minimize degeneracy and produce the richest spectrum of fractional quantized resistances." (p. 10)

**Internal evidence.** Asserted. The Supplement shows rectangular grids at equal P differing widely (105 to 1131 fractions at P = 16, N = 4) and Corbino 3×8 at 475, so open boundaries do not themselves yield "the richest spectrum"; it depends on grid shape and contacts (the 3×5 rectangle, 1131, is the richest of the P = 16 panels; the 2×6 and 4×4 rectangles are not). Heavy degeneracy is also visible in the rectangular panels (q = 1 and 2 dominate).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p. 10; Supplement pp. 114, 117, 112, 50
- **Would settle it:** a controlled comparison as for C-06.
- **Summary:** The open-boundary explanation is untested; equal-P panels show richness depends on aspect ratio.

### C-08: Resistances never exceed an order of magnitude of R_H

**Claim (verbatim).** "Although individual pnJ devices are bounded within an order of magnitude of" (p. 10; continues "R_H")

**Internal evidence.** In every enumerated panel I looked at, q ≤ 7.2 (triangular L = 7, 1411/196 at both N = 3 and N = 5; rectangular 7 × 7 reaches only ≈ 3.7). q does grow with grid size for the triangular family (≈ 5.3 for L = 4, 7.2 for L = 7). Nothing in the paper bounds q for larger grids or more terminals, so "never" and the general statement "bounded" are supported for the tested sizes only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(f), p. 9; Supplement p. 160, p. 141
- **Would settle it:** the maximum q against grid size, or a proof of the bound.
- **Summary:** True for all grids computed (max 7.2); no bound shown for larger ones.

## Group C summary

- Verdicts: 0 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
