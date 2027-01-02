# Group D: Mechanism and significance

### D-01: inverted orbital character

**Check.** Fig. S7 (tight binding for the telluride) shows the exchange of cation and anion character near the gap, as in the k·p description of ref. 26 where the mass-term sign sets the phase [C-001]. It is confined to states near the gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7; C-001
- **Summary:** Orbital inversion near the gap is standard for this family.

### D-02: NI expands, TCI contracts

**Claim (verbatim).** "the NI phase (x ≲ 0.15) exhibits a lattice expansion (up to ∼ 0.4%) upon excitation, whereas the TCI phase (x > 0.15) shows a contraction of up to ∼ 0.1% for moderate excitation densities." (p. 10)

**Internal evidence.** Fig. 5c, sampled against its colour bar, disagrees. The sign boundary is a diagonal, not x = 0.15. At x = 0.11 (NI) the change is negative for δ ≈ 0.035-0.085 (weakly, about −3 to −4×10⁻⁵), and at x = 0.14 about −3 to −7×10⁻⁵, close to the −1.0×10⁻⁴ just across the line at x = 0.163 and δ = 0.085. At x = 0.16 (TCI) it is positive by δ = 0.21. The largest contraction visible is about 0.05%, not 0.1%. For the comparison with experiment: at x = 0.335 and δ = 0.01-0.08 the contraction is about 0.2-2.3×10⁻⁴ (0.01-0.14 pm), and at no δ does it exceed about 4.2×10⁻⁴ (0.25 pm), against the 7.4×10⁻⁴ (0.45 pm) inferred from ARPES. The Methods note that n-type doping lowers the excitation needed for a given change; that moves the position along δ but not the 0.25 pm maximum.

**Literature.** None cited.

**Alternatives.** Numerical noise could set the sign where values are near zero; no convergence test is given.

**Standard practice.** State spin-orbit coupling, convergence and the δ matching the experiment (P-21). None is given. One excitation per absorbed photon gives δ ≈ 0.01-0.06 for d = 20-100 nm and up to 0.08 for d = 15 nm (review estimate).

**Strongest reading.** The authors could answer that "for moderate excitation densities" limits the statement and that the NI values at low δ are tiny beside the 0.4% scale. The qualifier is attached to the TCI contraction, and the sign, which is what the argument turns on, does not change at x = 0.15. The narrower statement that holds: the calculation gives contraction at low δ for x ≳ 0.15, and also for part of x < 0.15.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** cuts of ∆a/a vs δ at fixed x with numerical uncertainty.
- **Summary:** Fig. 5c shows contraction in part of the NI range.

### D-03: origin in band inversion

**Claim (verbatim).** "Total-energy calculations reveal that this behavior originates from the band inversion in the topological regime, which reverses the character of the photoinduced charge transfer and transiently strengthens atomic bonding." (abstract)

**Internal evidence.** The paper's Fig. 5c shows the sign of ∆a changing along a diagonal in (x, δ), with contraction on both sides of x = 0.15 at low δ (D-02). A sign set by inversion would change at the inversion boundary. No band structure from the DFT is shown, spin-orbit coupling is not mentioned, and no charge transfer or bond analysis is computed. The orbital-character figure is from a different method and compound, whose inversion lies at a different x. The calculation relaxes the lattice isotropically, which cannot happen in 1 ps in this geometry (C-03).

**Literature.** No source tests this mechanism.

**Alternatives.** A smooth composition trend in the DFT bonding unrelated to topology; not excluded.

**Standard practice.** Compare cells differing only in inversion, show the bands, analyse charge (P-21).

**Strongest reading.** The authors could answer that the dashed line only guides the eye, that the text already reports a crossover to expansion at high δ, and that the calculation is qualitative. The crossover is not counted against the claim here. But no inversion composition is given for the DFT itself, and on the paper's own labelling contraction occurs on both sides of it (the experimental low-temperature boundary in Fig. 1b, near x = 0.18, lies higher still). What remains is a static constrained-occupation estimate of small isotropic contraction for larger x at low δ, which does not show that inversion is the cause.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04, D-02
- **Basis:** paper: Fig. 5c, Methods pp. 13-14
- **Would settle it:** DFT with spin-orbit coupling showing that switching the inversion at fixed composition switches the sign.
- **Summary:** The paper's own map does not change sign at the inversion boundary.

### D-04: in-plane contraction in a 3D crystal

**Claim (verbatim).** "The observation of an in-plane contraction in the present three-dimensional crystal therefore points to a different underlying mechanism." (p. 9)

**Internal evidence.** No in-plane contraction is observed directly; it is inferred (C-03, C-04).

**Literature.** Lateral strain is clamped on these times [C-003, C-004]. Refs. 30-34 were not opened; the verdict does not depend on them.

**Alternatives.** As C-03.

**Standard practice.** A structural probe (P-17).

**Strongest reading.** The band shifts differ from the out-of-plane effects reported elsewhere.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** C-003; C-004
- **Would settle it:** in-plane diffraction.
- **Summary:** An in-plane change is excluded on these times.

### D-05: general mechanism

**Claim (verbatim).** "These findings identify band inversion as a mechanism that fundamentally alters the nonequilibrium lattice response" (abstract)

**Internal evidence.** Rests on D-03 and C-04; one composition, one fluence, one temperature, no non-inverted control.

**Literature.** None.

**Alternatives.** As D-03.

**Standard practice.** A pumped normal-insulator sample and other band-inverted materials (P-5, P-9).

**Strongest reading.** A hypothesis worth testing.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: pp. 9-11
- **Would settle it:** the same structural measurement on a non-inverted composition.
- **Summary:** Neither the effect nor its link to inversion is established.

### D-06: earlier null result

**Check.** Ref. 28 reports no gap opening in undoped (111) Pb0.79Sn0.21Se films under a pump of about 3 mJ/cm² [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The cited source reports the null result.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
