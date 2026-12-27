# Group G: Scope, performance and significance

### G-01: Multijunction thyristor behaviour unlike a diode

**Claim (verbatim).** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability, and electrical latching." (Abstract)

**Internal evidence.** Forward blocking and snapback are shown in many devices, and bistability in one (D-07). Latching set by a gate pulse is not shown (D-06). The contrast with a single-junction diode is asserted: the main text says the junction rectifies but shows no diode driven to the same current and voltage.

**Literature.** S-type curves have been seen in thicker, vertical WSe2 devices with no junction [C-002], so the contrast needs a measurement.

**Alternatives.** Snapback that any of the junctions or contacts would give alone.

**Standard practice.** A single-junction control from the same flake under the same sweep (P-7).

**Strongest reading.** The four-domain devices show forward blocking, snapback, gate-lowered breakover and, in one device, bistability.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2c; Fig. 2i; C-002
- **Would settle it:** The same current sweep on single-junction and two-junction devices.
- **Summary:** Blocking, snapback and bistability are shown; gate-set latching and the contrast with a single junction are not.

### G-02: No earlier 2D thyristor

**Claim (verbatim).** "essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms" (Abstract)

**Internal evidence.** The paper cites no 2D thyristor.

**Literature.** Two searches in this run for thyristors in 2D materials found only this preprint, with bipolar transistors and other negative-resistance devices as the nearest work. A search that finds nothing is weak evidence.

**Alternatives.** An earlier report under another name.

**Standard practice.** A statement of what was searched is optional.

**Strongest reading.** No earlier 2D thyristor was found.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Abstract
- **Summary:** Searches in this run found no earlier 2D thyristor, which is weak but consistent support.

### G-03: Intrinsic ESD protection

**Claim (verbatim).** "exhibits bistability and high current-handling capability, and provides intrinsic ESD protection within a 1.2nm channel" (p. 2; Conclusion, p. 11)

**Internal evidence.** The highest current shown is 100 µA over a channel about 10 µm wide, or about 10 µA/µm, in one device, for a slow sweep; most devices are shown to 0.5 µA. No transmission-line pulse, human-body-model or failure-current test is reported. With VBO of 45-183 V the device would turn on far above the voltages of sub-3 nm logic.

**Literature.** The paper cites standard ESD texts but applies none of their tests.

**Alternatives.** Not applicable.

**Standard practice.** Pulsed I-V at about 100 ns with a failure current (from general knowledge of the field, not checked in this run).

**Strongest reading.** The devices carried up to 100 µA in slow sweeps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 1d; Methods p. 12
- **Would settle it:** Transmission-line pulse curves with a failure current.
- **Summary:** No ESD or pulsed high-current test is reported, and breakover is at tens of volts.

### G-04: New route to switching, latching, low standby power and logic

**Claim (verbatim).** "enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic" (Abstract)

**Internal evidence.** Nonlinear and bistable switching are shown. No standby power is measured and no logic operation is shown. Just below breakover the 183 V device draws about 15 µA, or 2.7 mW; a typical one at 54 V and 24 nA draws 1.3 µW.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Leakage at a stated operating voltage, and one logic or memory cycle.

**Strongest reading.** A route to nonlinear, bistable switching in a 2D lateral heterostructure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2a; Fig. 2i
- **Would settle it:** Off-state current at an operating voltage, and a demonstrated logic cycle.
- **Summary:** Bistable switching is shown; standby power and logic are neither measured nor demonstrated.

### G-05: Fast switching

**Claim (verbatim).** "Realizing a 2D opto-thyristor offers contactless, electrically isolated, fast switching." (Conclusion, p. 11; also p. 10)

**Internal evidence.** No switching time is measured. The shortest times in the paper are millisecond pulses (Fig. 2c), and the ramps run at 0.001-0.1 µA/s.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Turn-on and turn-off transients.

**Strongest reading.** Light can act on the device without an electrical contact.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 2f; p. 11
- **Would settle it:** A turn-on transient under a light or gate pulse.
- **Summary:** No switching time is measured anywhere; the shortest pulses are milliseconds.

### G-06: Benchmark against other thyristors

**Claim (verbatim).** "A comparison of different material-based thyristor’s performance metrics shows excellent forward blocking voltage with efficient avalanche mechanism at sub-nm regime." (p. 9)

**Internal evidence.** No comparison appears in the main text. References 39-45, on breakdown in other semiconductors, are listed but never cited in the text, so they probably belong to a missing table. The active layer is given as 1.2 nm, which is not sub-nanometre.

**Literature.** Not assessable without the table.

**Alternatives.** Not applicable.

**Standard practice.** A table with thickness, drift length, VBO and source for each entry.

**Strongest reading.** The authors made a comparison.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, no data shown
- **Would settle it:** The comparison table.
- **Summary:** The comparison is not in the material available.

## Group G summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
