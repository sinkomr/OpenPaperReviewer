# Group D: Sensing performance and significance

### D-01: single-element 2D vector sensor

**Claim (verbatim).** "we showcase a single-element two-dimensional vector sensor with on-demand reprogrammable sensing axis using light and optically switchable materials." (Abstract)

**Internal evidence.** No field vector is measured with the device. There is no Hy data across a pulse, no reprogramming back (C-09), no sensitivity in physical units, noise, detectivity, linear range or cross-axis response. One device, one trace per condition. The paper does call the work a proof of principle with limited sensitivity and signal-to-noise (pp. 1, 6).

**Literature.** Two-component sensing with crossed-ellipse PHE elements, with noise data, is reported [C-011].

**Alternatives.** Not applicable beyond those of C-07.

**Standard practice.** Reconstruct an applied vector and report noise and cross-axis error (P-11).

**Strongest reading.** A proof-of-principle element whose Hx PHE response changes after a single laser pulse.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4; C-011
- **Would settle it:** Recovery of a known in-plane field vector from readings before and after a pulse, with noise.
- **Summary:** A proof-of-principle response change, not a demonstrated vector measurement.

### D-02: local two-component sensing at 500 nm

**Claim (verbatim).** "the device measures both in-plane magnetic field components locally in exactly the same position, with a spatial resolution limited only by the footprint of the center of the CE measuring 500 × 500 nm2" (p. 6)

**Internal evidence.** No spatial measurement is made. By the paper's own account the AMR signal comes mostly from the arms (A-08), which span 8 µm. PHE locality relies on cancellation of the arms in a uniform field (A-07); in a non-uniform field, the case that matters for mapping, the arm terms do not cancel. The two components are read at different times.

**Literature.** [C-011] states sensing of the component perpendicular to the remanent state in the overlap region.

**Alternatives.** Arm signal mistaken for central signal.

**Standard practice.** Line scan of a localised field source.

**Strongest reading.** In the ideal model the first-order PHE response to a uniform field arises in the overlap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.A; Figs. 1a, 2a, 4
- **Would settle it:** Response map to a scanned local field (for example a magnetised tip).
- **Summary:** Resolution of 500 nm is not measured and does not apply to AMR or to non-uniform fields.

### D-03: better resolution than other vector sensors

**Claim (verbatim).** "Compared to other vector sensors2,11,12 , our device has a better spatial resolution." (p. 6)

**Internal evidence.** The comparison uses the 500 nm centre, not measured (D-02); the element is 8 µm long.

**Literature.** Ref. 2 has a 1.1 mm pixel pitch with 400 µm cubes [C-006]; ref. 12 a 10 µm channel [C-005]. The size of the ref. 11 device was not visible in the abstract read [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Compare like footprints with numbers.

**Strongest reading.** The element is smaller than the devices of refs. 2 and 12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005, C-006, C-007
- **Would settle it:** Active dimensions of each compared device in one table.
- **Summary:** Smaller footprint than refs. 2 and 12; ref. 11 unchecked and resolution not measured.

### D-04: hitherto unexplored path

**Claim (verbatim).** "our results provide a hitherto unexplored path towards multiaxial sensitivity in a single sensing element." (p. 6)

**Internal evidence.** The paper cites crossed-ellipse devices [24, 25] in passing.

**Literature.** Crossed-ellipse PHE sensors already measure two components with one element by selecting the remanent state [C-011], with field-free spin-orbit-torque switching between states [C-004]; a single spin-orbit-torque device senses three components [C-007]. A web search found no earlier optically reprogrammed version; it was not exhaustive.

**Alternatives.** Not applicable.

**Standard practice.** State what is new relative to the closest work.

**Strongest reading.** Optical reprogramming of the axis appears new; single-element multiaxial sensing does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004, C-007, C-011
- **Would settle it:** An explicit comparison with refs. 24, 25 and 11.
- **Summary:** The optical route appears new, the single-element multiaxial idea is prior work.

### D-05: milestone

**Claim (verbatim).** "Our results form a milestone towards optically reprogrammable integrated magnetic vector sensors." (Abstract)

**Internal evidence.** An initial demonstration (C-04, C-07); no integrated source, repeats or sensing figures of merit.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** "Milestone" is not testable as worded.

**Strongest reading.** A first step towards such sensors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Repeatable switching with vector readout.
- **Summary:** Supports an early step; "milestone" goes beyond what is shown.

### D-06: existing designs

**Check.** Refs. 2 and 12 and the abstract of ref. 11 show discrete orthogonal sensors and schemes that separate components electrically [C-005, C-006, C-007]. "Often" is a fair summary; single-element exceptions exist (D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A fair description of the cited designs.

### D-07: sub-micron and picotesla

**Claim (verbatim).** "MR sensors excel in terms of spatial footprint and sensitivity at room temperature, reaching sub-micron diameters and down to picotesla detectivities9 ." (p. 1)

**Internal evidence.** Citation only.

**Literature.** Ref. 9 reports 2 pT/Hz^0.5 at 500 kHz (97 pT/Hz^0.5 at 10 Hz) with pillars up to 2000 µm² and flux guides [C-001]. It supports picotesla noise, not sub-micron size, and not both in one device.

**Alternatives.** Not applicable.

**Standard practice.** Separate citations for the two numbers.

**Strongest reading.** MR sensors reach picotesla levels (in large devices).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** A citation for sub-micron elements, stating their noise.
- **Summary:** Ref. 9 supports picotesla levels in large devices only.

### D-08: compatibility with tunnel junctions

**Check.** Ref. 24 realises a magnetic tunnel junction with a two-crossing-ellipse free structure [C-004]. Compatibility of this particular stack with a junction is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. 24 shows the geometry in a tunnel junction.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
