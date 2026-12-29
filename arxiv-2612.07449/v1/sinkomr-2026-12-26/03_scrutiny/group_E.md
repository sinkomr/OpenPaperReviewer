# Group E: significance

### E-01: direct extension to dense devices

**Claim (verbatim).** "Because no additional structures or control lines are required, the approach extends directly to the dense, multiqubit devices already being fabricated in foundries." (Abstract; pp. 2, 7)

**Internal evidence.** One 2×4 device; no two-qubit operation, no simultaneous or neighbour-loaded driving, no crosstalk measurement (B-12). Each site needed its own drive gate (chosen among Bi, Pi, Ci) and occupancy. The gate drive uses a microwave line joined to the gate through an on-board bias tee, so 'no additional control lines' means no extra on-chip structure, not no microwave wiring. The exchange interaction with multielectron dots and at the voltages chosen is not examined.

**Literature.** Multielectron two-qubit control exists with micromagnet EDSR [C-011]; two-qubit unit cells above 99 % exist with ESR [C-012]. Neither tests this scheme in a dense array.

**Alternatives.** Crosstalk, spacing of qubit frequencies, heating and T2* of 3–6 µs could limit scaling.

**Standard practice.** Claims of scalability are worded as prospects until multi-qubit data exist (P-11).

**Strongest reading.** Single-qubit control needs no micromagnet or antenna at four sites, which removes those structures as a requirement; extension to dense devices is a reasonable hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs 2–4, Methods, p. 3
- **Would settle it:** Simultaneous single-qubit and two-qubit operation with neighbours loaded.
- **Summary:** Only single-qubit, one-at-a-time operation on one four-site device is shown.

### E-02: field confinement

**Claim (verbatim).** "unlike microwave magnetic fields, which extend over a wavelength and are difficult to restrict to a single site, AC electric fields decay on the scale of the gate pitch" (p. 7)

**Internal evidence.** Asserted.

**Alternatives.** At 17.4 GHz the free-space wavelength is 17 mm; the near field of an on-chip conductor is set by conductor geometry, micrometres or less, though still broad compared with the dot pitch. Capacitive coupling between gate lines can spread electric drive (B-11).

**Standard practice.** Measure drive strength at neighbouring sites (P-21).

**Strongest reading.** Electric fields from a gate can be more local than antenna magnetic fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Rabi rate at each site for one driven gate.
- **Summary:** On-chip microwave near fields do not extend over a wavelength, and gate confinement is not measured.

### E-03: occupancy as a calibration knob

**Check.** Fig. 3h shows best occupancy differs by site (1, 3 and 5), independent of the RB discrepancy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3h
- **Summary:** Quality factor depends on occupancy differently at each site.

### E-04: simpler process flow

**Check.** A design argument; it does not quantify routing saved, and microwave delivery to gates is still needed (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Summary:** Follows from removing structures, given adequate fidelity and selectivity.

### E-05: path to large-scale processors

**Check.** Steinacker et al. report single- and two-qubit fidelities above 99 % in a 300-mm unit cell [C-012]; refs [21, 22] not opened. The paper claims support for a path only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-012
- **Summary:** Worded as support for a path, not a demonstration.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
