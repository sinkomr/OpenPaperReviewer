# Group E: Magnetization and plateaus

### E-01: Shift as magnetization

**Claim (verbatim).** "Note that ∆f (H)∝M (H), where M (H) is the bulk magnetization of the material." (VI, p.5)

**Internal evidence.** Delta f is the "average frequency" of the spectra; the averaging is undefined and no bulk magnetization is shown.

**Literature.** The bilayer selenite study subtracts a Van Vleck term before reading fractions [C-001].

**Alternatives.** Van Vleck shift adds a linear-in-H part; site-dependent hyperfine couplings and intensity weighting bias the average.

**Standard practice.** Compare with measured M(H) on the same powder. (P-2, P-4, P-22)

**Strongest reading.** Delta f tracks M approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: VI; C-001
- **Would settle it:** Bulk M(H) on the same batch and a K-chi plot.
- **Summary:** Reasonable for the spin part, but no K-versus-M check, powder averaging rule or Van Vleck treatment is given.

### E-02: Slope changes at 10, 15.5, 18 T

**Claim (verbatim).** "The field derivative of the low-temperature Knight shift Kn reveals changes in slope at approximately 10 T, 15.5 T, and 18 T." (Abstract; VI; Fig. 8)

**Internal evidence.** Slopes from the points (per T): 0.078 (8-10), 0.062 (11.5-13.5), 0.039 (13.5-15.5), 0.034 (15.5-18), 0.075 (18-20). With ±0.04 on each point the last two differ by only about one standard error (taking bars as independent 1-sigma). The body calls the derivative a guide to the eye; the abstract drops that.

**Literature.** Not needed.

**Alternatives.** Interpolation choice creates or moves shallow extrema.

**Standard practice.** Show robustness to interpolation and more field points at 13-22 T. (P-8, P-10, P-21)

**Strongest reading.** A steepest rise near 10 T and a possible weaker slope between 13.5 and 18 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; VI
- **Would settle it:** Field points every 0.5-1 T from 13 to 22 T.
- **Summary:** The 10 T maximum is clear; the 15.5 and 18 T features are about one error bar deep in a smoothed curve.

### E-03: Fraction values at 10 and 15.5 T

**Claim (verbatim).** "The first two features correspond to bulk magnetizations of 1/3 and 2/3 of the fully saturated moment, respectively" (Abstract; VI)

**Internal evidence.** Points: 0.38 ± 0.04 at 10 T (1/3 is reached near 9.5 T), 0.68 ± 0.04 at 15.5 T.

**Literature.** Van Vleck subtraction is used before assigning fractions [C-001].

**Alternatives.** A linear background changes the ratios; any smooth curve crosses 1/3 and 2/3 somewhere.

**Standard practice.** Fractions should be referred to the spin saturation moment. (P-4, P-22)

**Strongest reading.** The shift passes about one third near 10 T and two thirds near 15.5 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Subtract K_vv and report M/Ms with uncertainty.
- **Summary:** Ratios to the 26 T shift are near 0.38 and 0.68, but the Van Vleck part is not removed and the 26 T value is assumed saturated.

### E-04: One-third plateau

**Claim (verbatim).** "Quantitatively, the magnetization reaches approximately 1/3 MS around 10 T, where a pronounced peak in dM/dH is also observed, indicating a field-induced stabilization of a fractional magnetization state." (VI, p.5-6; I; Fig. 9 caption)

**Internal evidence.** Fig. 8 has its global derivative maximum at about 10.2 T and no flat segment in the points (0.23, 0.38, 0.48 at 8, 10, 11.5 T). The intro states plateaus "at approximately 1/3 and 2/3" and Fig. 9 labels AFM2 the 1/3-plateau phase.

**Literature.** Plateaus are defined by dips in dM/dH, with peaks marking transitions between them [C-001].

**Authors' reply.** VI calls the derivative qualitative and asks for magnetization data. That does not turn a slope maximum into a plateau, and I and the Fig. 9 caption assert the 1/3 phase.

**Alternatives.** Ordinary polarization of an antiferromagnet with a broad susceptibility maximum.

**Standard practice.** dM/dH minimum on measured M(H), ideally on single crystals. (P-22, P-11)

**Strongest reading.** No 1/3 plateau is visible in this powder at 1.6 K.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 8; C-001
- **Would settle it:** Single-crystal M(H) below 1 K along and across c.
- **Summary:** A maximum of dM/dH at 10 T is the steepest rise, the opposite of a plateau.

### E-05: Two-thirds plateau

**Claim (verbatim).** "∆f (H) shows another flat region around 15.5 T, corresponding to approximately 2/3 MS . These two characteristic features strongly suggest the emergence of the 1/3 and 2/3 magnetization plateau phases." (VI, p.5-6; I)

**Internal evidence.** Slope near 15.5 T is about 0.035 per T against 0.06-0.08 on either side; see E-02. VI says plateaus "may be realized" and need high-field magnetization (Fig. 9 caption: "may exist"), but the introduction states that the magnetization "reveals plateaus", ignoring that caveat.

**Literature.** Plateaus in the related bilayer selenites are seen in single-crystal M(H) [C-001, C-013].

**Alternatives.** Powder-averaged kink, smoothing artefact, Van Vleck slope.

**Standard practice.** Direct magnetization with a resolved derivative minimum. (P-22, P-21, P-11)

**Strongest reading.** A possible weak reduction of slope between 13.5 and 18 T.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** High-field magnetization at low T.
- **Summary:** The region is not flat (slope about half that on either side) and the reduction is not resolved from the error bars.

### E-06: Rarity of 2/3 plateau and bilayer origin

**Claim (verbatim).** "note that the 2/3-plateau phase may be caused by strong bilayer coupling, as such a plateau phase is rarely seen in single-layered triangular lattice antiferromagnet15,42 ." (VI, p.6; I)

**Internal evidence.** No model of this compound.

**Literature.** Ref. 42 is a multiple-spin-exchange model with a 1/2 plateau [C-005]. Ref. 15 reports a susceptibility anomaly in YbMgGaO4 and mentions 1/3 and higher-fraction states elsewhere [C-006].

**Alternatives.** Further-neighbour or multi-spin exchange also gives fractional plateaus.

**Standard practice.** Cite a review or theory on plateau fractions, and model the bilayer. (P-7)

**Strongest reading.** Bilayer coupling is a possible source of extra plateaus, as studied in related selenites [C-013].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** C-005; C-006
- **Would settle it:** Correct citations; model with measured couplings.
- **Summary:** Neither cited work makes a statement that 2/3 plateaus are rare in single layers.

### E-07: No spin-gapped dimer phase

**Check.** The 1/T1 peaks at 0.5-2 T and the non-activated rate at 1-2 T are not what a dimer-singlet ground state would give. A finite low-temperature shift agrees, though a Van Vleck part could mimic it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3
- **Summary:** Order and non-activated low-field relaxation argue against a singlet ground state.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
