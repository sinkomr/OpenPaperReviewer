# Group A: setup and tunability

### A-01: Instrument

**Check.** SM I gives the STM, materials and gaps; the instrument is described in Ref. [27] [C-003], opened, and in [26], not opened and not relied on. No data here test the energy-resolution wording beyond [27].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine instrument description, given in the paper's SM I and in Ref. [27].

### A-02: Conductance range

**Check.** Figs. 1, 2 and 3(b) show data from about 0.007 to 28.5 G0 (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The figures show data over the stated range.

### A-03: Continuous tuning of E_J/E_C

**Claim (verbatim).** "we use the tunable tunnel junction of a scanning tunneling microscope at millikelvin temperature to vary their ratio continuously over many orders of magnitude." (Abstract)

**Internal evidence.** G_N runs from 0.007 to 28.5 G0, a factor of about 4000 (3.6 orders). E_J follows I_C, linear in G_N (Fig. 2). Fig. 4(b) gives E_J/E_C from about 4e-3 to 16 with C_J = 1 fF. Recomputed: E_C = 2e^2/C_J = 320 ueV; E_J(G0) = 181 ueV; E_J/E_C = 0.57 at G0 and 1 at 1.8 G0.

**Literature.** STM tuning of the tunnel coupling is established [C-006].

**Alternatives.** A change of C_J as the tip approaches and touches the sample would change E_C. It would need a factor of order 1000 to undo the trend.

**Standard practice.** C_J is assumed, not measured here (P-3). This affects the value of the ratio, not that it is swept.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 4(b)
- **Summary:** E_J follows G_N over a factor of 4000, so the ratio is swept over several orders.

### A-04: E_C and environment unchanged

**Claim (verbatim).** "while EC and the electromagnetic environment remain essentially unchanged, as shown in the inset of Fig. 1(a)" (p. 1)

**Internal evidence.** The inset of Fig. 1(a) shows I/G_N^2 with environmental features that line up at low G_N. At high G_N the curve shape changes and the features vanish, so the inset cannot show constancy there. Above 10 G0 the paper says tip and sample are in contact, where the geometry and C_J may differ.

**Literature.** [C-006] found the same P(E) scaled by E_J^2 up to 0.27 G0.

**Alternatives.** C_J could change at short range; nothing measures it. In the reimplementation of Eq. S43, I_S changes by under 10 % for C_J from 0.1 to 10 fF (05_methods, Topic 1).

**Standard practice.** An environment fit at more than one conductance would show it (P-3, P-4).

**Strongest reading.** The environment is unchanged in the low-conductance range where its resonances are visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a) inset; p. 2; C-006
- **Would settle it:** C_J and resonance fits reported at low, intermediate and contact setpoints.
- **Summary:** Shown only at low conductance; C_J is assumed, though results depend weakly on it.

### A-05: "Fixed at fabrication"

**Claim (verbatim).** "the Josephson and charging energies are fixed at fabrication." (Abstract)

**Internal evidence.** Asserted. The introduction says the ratio is "routinely fixed by design".

**Literature.** A junction in SQUID geometry has E_J tuned by magnetic flux; [C-005], a paper the authors cite, states that E_J/E_C can be tuned in situ, and [C-004] tuned one junction from E_J > E_C to E_J < E_C.

**Alternatives.** Read narrowly, about a single planar tunnel junction without a SQUID loop, it is correct.

**Standard practice.** A premise of this kind names the class of device it covers (P-9).

**Strongest reading.** Conventional single planar junctions have fixed E_J and E_C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Restrict the sentence to single fixed junctions and mention flux-tunable devices.
- **Summary:** Holds for conventional single tunnel junctions, not for Josephson devices generally: flux-tunable junctions change E_J, and E_J/E_C, in situ.

### A-06: Bridging both regimes remained elusive

**Claim (verbatim).** "Bridging both regimes in one device remained elusive" (Abstract)

**Internal evidence.** Asserted, with STM references [20]-[24].

**Literature.** [C-004] tuned one SQUID junction across E_J = E_C in a high-impedance environment, where the strong-coupling side is Coulomb blockade, not a dissipationless supercurrent. [C-006], from a V-V STM, followed one junction from 0.0052 to 1.35 G0 and reported that P(E) theory fails from 0.59 G0; it did not reach the dissipationless regime. [C-007] applied a quantum phase-diffusion formula from 0.05 to 0.3 G0. No source opened in this review bridges P(E)-type pair tunnelling and a dissipationless supercurrent in one device.

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement says what earlier sweeps reached (P-9).

**Strongest reading.** As written: no earlier work read here goes from one end regime to the other in one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-006; C-007
- **Summary:** Earlier single-device work reached the onset of the crossover or another environment regime; none read here spans both end regimes. Cite it as precursor.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
