# Group C: Topological character

### C-01: Berry phase π around DNL1

**Claim (verbatim).** "We found that the Berry phase is quantized to π for the DNL1, which supports the nontrivial topological origin of the S2 band." (p.5, Fig. 2(a))

**Internal evidence.** Fig. 2(a) labels DNL1–3 with π; no path, method or convergence is given in the main text. Spin-orbit coupling is not stated for this calculation (neglected in Fig. 1h).

**Literature.** A π Berry phase around a Dirac nodal line without spin-orbit coupling is the expected result [C-001].

**Alternatives.** With spin-orbit coupling the line generally gaps; the paper defers this to SM Section 7.

**Standard practice.** State the loop, code and SOC treatment (P-2).

**Strongest reading.** Without SOC, the calculated DNL1 carries a π Berry phase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); C-001
- **Summary:** A standard result for a nodal line without SOC.

### C-02: Zak phase π outside DNL1 and not inside

**Claim (verbatim).** "Our calculations [Fig. 2(b)] reveal that the Zak phase is π in the k region outside the DNL1, but not inside" (p.5, Fig. 2(b))

**Internal evidence.** Fig. 2(b), read at 600 dpi, shows θ = π for |kx| ≲ 0.13 π/a and 0.33 ≲ |kx| ≲ 0.80, and θ = 0 for 0.14–0.33 and for |kx| ≳ 0.80. DNL1 sits at |kx| = 0.33. So θ = π also at points inside DNL1 (around Γ) and θ = 0 at points outside it (around X). The paper's bracketed note (p.5) says that θ also jumps at about 0.15 and 0.85 π/a because of DNL2 and DNL3, which answers the apparent conflict: the rule describes the step at DNL1, not the whole axis.

**Literature.** The correspondence used is between a π phase and drumhead states in the region bounded by projected lines [C-001].

**Alternatives.** A different choice of unit-cell origin shifts θ by π; the paper does not state the origin or match it to a termination.

**Standard practice.** Report θ over the full region with the origin tied to the surface studied (P-18).

**Strongest reading.** Crossing DNL1 outward, θ changes from 0 to π; θ = π for 0.33–0.80 π/a and also for |kx| ≲ 0.13 π/a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a),(b), p.14; p.5 text and bracketed note
- **Would settle it:** Wording that limits the rule to the neighbourhood of DNL1, and the unit-cell origin used for θ.
- **Summary:** The inside/outside rule holds only near DNL1; elsewhere the other nodal lines change θ, as the paper's note says.

### C-03: S2 location agrees with the Zak phase

**Claim (verbatim).** "This result is consistent with our experimental observation that the S2 band emerges at a large-k region away from the DNL1, corroborating the TSS nature of the S2 state." (p.6, Figs. 1(h), 2)

**Internal evidence.** S2 is traced from |kx| ≈ 0.5 to 1.0 (Fig. 1h). θ = π covers 0.33–0.80; at 0.80–1.0, including X where S2 is flattest and brightest, θ = 0 (Fig. 2b). The paper's note on DNL3 (p.5) explains the step at 0.80 but does not say what it means for S2. The portion next to DNL1, where the drumhead argument applies, does lie in θ = π.

**Literature.** For a drumhead state the π region should be the region where the state is required [C-001]; that a surface state can persist into a θ = 0 region, unprotected, is the reviewer's inference.

**Alternatives.** S2 near X may be an ordinary continuation of the surface band, or the unit-cell origin used for θ may not match the termination.

**Standard practice.** Map θ against the measured k range of the state (P-18).

**Strongest reading.** The part of S2 between about 0.5 and 0.8 π/a lies where θ = π; the part from 0.8 to 1.0 does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(h), Fig. 2(b)
- **Would settle it:** θ(kx, ky) with a termination-matched origin over the whole surface zone, overlaid on the S2 data.
- **Summary:** Near X the measured S2 lies where the calculated Zak phase is zero.

### C-04: S2 connects to the bulk nodal line as a drumhead

**Claim (verbatim).** "Crucially, the S2 band is connected to this bulk DNL, and forms a drumhead-like dispersion. This connectivity is an essential characteristic of TSSs in Dirac semimetals and strongly supports the nontrivial topological origin" (p.5, Fig. 1(h),(i))

**Internal evidence.** Figs. 1(h),(i) and 3(e) agree with each other and end S2 at a point at E_B 0.65 eV, kx ≈ 0.37 π/a, described as on the DNL. Fig. 2(a) puts DNL1 at 0.52 eV, kx ≈ 0.33 π/a, and no crossing at 0.65 eV. The 0.13 eV difference exceeds the ±0.02 eV reading uncertainty; the paper does not say whether the calculations or kz differ. The experimental peaks stop short of the point. Only a single kx line is shown, not a two-dimensional region.

**Literature.** Drumhead states are bounded by the projected nodal line [C-001].

**Alternatives.** The state may merge with bulk bands before the line; the calculations behind Figs. 1 and 2 may differ.

**Standard practice.** Show the state over (kx, ky) with the projected line, from one consistent calculation (P-4, P-18).

**Strongest reading.** In the slab calculation an S2-like band runs into the bulk continuum near a band-touching point, and the measured S2 follows it part of the way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(h),(i), Fig. 2(a)
- **Would settle it:** One calculation giving both the node and the slab spectrum, plus a measured constant-energy map compared with the projected line.
- **Summary:** The connection is calculated, and the two figures give different node energies.

### C-05: TSSs from bulk Dirac nodal lines directly observed

**Claim (verbatim).** "We provide this evidence by directly observing TSSs that stem from bulk Dirac nodal lines using high-resolution angle-resolved photoemission spectroscopy." (Abstract)

**Internal evidence.** Surface states S1, S2 are observed (B-03). Their link to a nodal line and topological character come from calculations (C-01 to C-04), with the inconsistencies noted there. S1 is never shown to be topological. No spin-orbit-coupled topology is shown in the main text.

**Literature.** Drumhead states follow from nodal lines [C-001]; ARPES observes the state, not the invariant.

**Alternatives.** Trivial surface states or surface resonances near a nodal line look the same in one cut.

**Standard practice.** Two-dimensional drumhead mapping bounded by the projected line is the stronger test (P-9).

**Strongest reading.** Surface states are observed whose dispersion matches a slab calculation in which one of them is associated with a bulk nodal line.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Figs. 1, 2
- **Would settle it:** A Fermi- or constant-energy map showing S2 filling the region bounded by the projected DNL, with consistent DFT.
- **Summary:** Surface states are seen; that they are topological rests on calculation.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
