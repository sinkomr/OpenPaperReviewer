# Group E: Control devices

### E-01: Graphene control

**Claim (verbatim).** "the diode polarity is highly sensitive to fine-tuning of magnetic flux, temperature, and gate voltage, and shows no discernible even-odd sign alternation anywhere in the wide parameter space we explored" (p. 5, Fig. 4a,b, ED Fig. 4)

**Internal evidence.** Fig. 4b (|nv| ≤ 8) shows no alternation. Sampling the colours of the ED Fig. 4d maps above the Dirac point and below it, at all five temperatures, found no gate-voltage column with a fully alternating sign over nv = 1–4. At Vg = 15 V (Fig. 4b) the sign changes little with temperature; at some other gate voltages it does change (the sign boundaries in ED Fig. 4d move with T).

**Alternatives.** None needed for an absence.

**Strongest reading.** As claimed, for this device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, ED Fig. 4d
- **Summary:** No alternation in the graphene device's data.

### E-02: What the graphene control isolates

**Claim (verbatim).** "The absence of the effect in the graphene device highlights the crucial role of the topological 3DTI material itself." (p. 5)

**Internal evidence.** The graphene junction differs in much more than band topology: superconductor (MoRe vs Nb), contact type (edge vs top), length (400 vs 110 nm), size (field period about 0.5 vs 1.3 mT); disorder is not compared. The paper calls the graphene junction high-transparency, and it shows a strong JDE, but that does not match the other variables. It is one device.

**Literature.** If parity alternation in a trivial junction needs particular inhomogeneity phases [C-001], one trivial device lacking them is expected either way.

**Alternatives.** Any of the listed differences, or a different inhomogeneity.

**Strongest reading.** One non-topological Corbino junction does not alternate; the effect is not automatic in Corbino geometry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, Methods; C-001
- **Would settle it:** Trivial Corbino junctions matched in geometry, and several devices of each kind.
- **Summary:** A single control differing in many respects cannot isolate topology.

### E-03: Linear junction

**Check.** The Fig. 4d inset has no dominant peak at the Fraunhofer frequency or half of it. The central region is excluded, with the reason stated. A transform over a few periods is a weak detector, but the traces show no evident alternation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** No dominant periodicity is visible.

### E-04: Necessity of the closed loop

**Claim (verbatim).** "its absence in the linear 3DTI junction demonstrates the necessity of the closed-loop Corbino geometry." (p. 5)

**Internal evidence.** The linear junction has no quantized vortex number; it was swept continuously instead of field-cooled, so the protocol differs along with the geometry, and its edges admit flux continuously. It is one device.

**Best reply.** The linear junction was made concurrently with the ring devices (p. 5), and an integer vortex number is defined only in a closed loop, so theory expects the loop to matter. That supports the expectation, not the word "demonstrates": one null cannot show necessity.

**Alternatives.** Device-specific inhomogeneity; edge effects; different protocol.

**Strongest reading.** This linear 3DTI junction shows no periodic polarity switching. That is consistent with, not a demonstration of, a need for a closed loop.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d, Methods
- **Would settle it:** More linear devices, measured also with field cooling.
- **Summary:** One open device with a different protocol cannot show necessity.

### E-05: Topology plus geometry

**Claim (verbatim).** "These results indicate that the polarity-tunable JDE is intrinsically linked to the unique combination of the proximitized topological superconductivity in the 3DTI surface and the Corbino device’s closed-loop geometry." (Abstract; p. 5)

**Internal evidence.** The effect appears in both 3DTI Corbino devices and in neither control. The controls change several variables at once (E-02, E-04).

**Literature.** [C-001] gives non-topological Corbino models with the same parity dependence.

**Alternatives.** Device-specific inhomogeneity related to the 3DTI fabrication; not excluded.

**Strongest reading.** Parity-dependent polarity was observed in these 3DTI Corbino devices and not in one graphene Corbino and one linear 3DTI device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, E-04
- **Basis:** paper: Figs. 2, 4; C-001
- **Would settle it:** Matched trivial and open-geometry controls, several devices each.
- **Summary:** The observation and the two nulls stand; the necessary combination is not isolated.

### E-06: Absence in controls

**Check.** Follows from E-01 and E-03. Parity is not defined in the linear junction in the same sense, but no corresponding periodic switching appears.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, ED Fig. 4
- **Summary:** Neither control shows the alternation.

### E-07: Node lifting

**Check.** Laubscher and Sau [C-006] show that edge effects can lift nodes without Majorana modes. The claim is cautious and favours the ordinary explanation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006
- **Summary:** Cautious reading supported by [24].

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
