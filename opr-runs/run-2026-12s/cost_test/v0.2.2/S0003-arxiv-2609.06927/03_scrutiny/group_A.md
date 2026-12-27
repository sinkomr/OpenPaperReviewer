# Group A: Background, prior work and twist-angle independence

### A-01: Interlayer excitons have large binding energies and long lifetimes

**Check.** Standard background, cited to [6] and [7]. I opened both: [6] reports interlayer-exciton PL lifetimes of ~1.8 ns at 20 K, long compared with intralayer excitons [C-001]; [7] reports slow components of ~10 ns and ~1 µs [C-004]. Both agree with "long lifetimes". Binding energy is not measured in either source I read, but the statement is textbook-level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established background; lifetimes confirmed in two opened sources.

### A-02: IX oscillator strength reduced by two orders of magnitude

**Check.** The abstract says "two orders of magnitude"; the text (p. 2) cites [8], [9] for "two to three orders of magnitude". The abstract value lies inside the text's range. I could not open [8] or [9] (publisher pages refused access, C-012, C-013), so the numbers are not checked against the sources; the claim is background and the paper rests nothing on its exact value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Consistent with the paper's own stated range; cited sources not opened.

### A-03: High-efficiency IX emission is hard to achieve in TMD/TMD stacks

**Check.** A statement of motivation, with p. 2 citing h-BN encapsulation [11], annealing [13] and twist-angle alignment [12] as the usual requirements. These references were not opened. The paper's own TMD/TMD data (Fig. 2f: 18 of 27 WSe2/MoSe2 devices show no detectable IX, nine show ~0.5% PLQY) are consistent with "challenging" for its unencapsulated, unannealed stacks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Reasonable framing, consistent with the paper's own TMD/TMD statistics; cited work not opened.

### A-04: Prior work showed twist-angle-independent, annealing-free IX emission in 2D perovskite/TMD stacks

**Claim (verbatim).** "Previous studies have demonstrated that robust momentum-indirect IX emission can be achieved in 2D perovskite/monolayer TMD heterostructures regardless of the twist-angle and without requiring a thermal annealing process during the fabrication" (p. 2)

**Internal evidence.** Asserted with one citation, [14] (Chen et al., ACS Nano 14, 10258 (2020)).

**Literature.** The Crossref record of [14] matches (title: "Robust interlayer coupling in two-dimensional perovskite/monolayer transition metal dichalcogenide heterostructures"). The publisher page refused access, so I read only the record [C-007]. The title is consistent with the use, but whether the work tested twist angle and annealing is not something I could check.

**Alternatives.** Not applicable (a statement about prior work).

**Standard practice.** A citation for a specific negative requirement (no annealing, no twist dependence) normally points to the experiment that tested it.

**Strongest reading.** The paper attributes the finding to [14]; no evidence about [14]'s content was reached.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 2; C-007
- **Would settle it:** the full text of [14], to see whether it reports samples at several twist angles and without annealing.
- **Summary:** Sole citation not opened beyond its record; content unchecked.

### A-05: IX emission is stable regardless of twist angle

**Claim (verbatim).** "Regardless of the twist-angle, stable IX emission can be achieved in dry-transferred 2D" (pp. 2–3)

**Internal evidence.** The sentence continues "perovskite/monolayer TMD heterostructures, which is verified by excitation power-dependent photoluminescence (PL), photoluminescence excitation (PLE), time-resolved PL (TRPL), and transient absorption (TA) studies". None of those measurements is resolved by twist angle in the main text, and no figure, table or supplementary item is named for twist angle. The stacking angle of the MoSe2/PEA devices is never stated. The trilayer's WSe2/MoSe2 pair is "long-edge alignment" without stating 0° or 60°. The 34 devices of Fig. 2f are not sorted by angle.

**Literature.** The same statement is attributed to earlier work [14] in A-04 (not opened). That would make it a citation, not a result of this paper.

**Alternatives.** Not applicable: no data are offered to compare.

**Standard practice.** A claim of independence from a continuous parameter needs devices at known, spread angles with a measured PL or PLQY for each (P-22).

**Strongest reading.** The 34 devices all emit (Fig. 2f), which would be consistent with angle independence if the transfer angles were random, but the paper does not say they were, and does not report the angles.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: pp. 2–3, no twist-angle data in Figs. 1–4
- **Would settle it:** the PL (or PLQY) of MoSe2/PEA devices stacked at several measured angles, with the angles stated.
- **Summary:** Stated without any angle-resolved data; may be true as a statement of [14].

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04 (A-05)
- Registry changes made in this phase: none
