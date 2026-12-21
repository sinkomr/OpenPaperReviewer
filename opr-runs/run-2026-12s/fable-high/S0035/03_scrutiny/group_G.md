# Group G: Identification, comparison, novelty and significance

### G-01: The device is an atomically thin thyristor

**Claim (verbatim).** "Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy." (Title; Abstract 2)

**Internal evidence.** What is established: a multi-band lateral flake grown by the cited route (A-01); a three-terminal device on it that shows a blocking branch and snapback to a conducting branch, many times over (B-01); breakover voltages that the gate (D-01), temperature (C-06, E-01), sweep rate (D-10) and light (F-01) shift, with statistics for most; a threshold current the gate does not change and that is too small for self-heating (D-04). These are the outward features of a gated four-layer switch.

What identifies a thyristor is not shown. (1) Latching: the pulsed-gate traces with and without a pulse coincide (D-06), and the latching and holding currents are marks on one sweep (D-07). (2) Regeneration: no three-layer segment, single junction or single band was measured the same way, although the device has a fourth electrode (C-08, G-02). (3) The on-state: a latched four-layer device conducts at about one junction drop, while most panels hold 17 to 32 V on a vertical branch (C-09). (4) The p-n-p-n polarity rests on transistor data not in the main text (A-07). In addition, the conducting branches of three main panels coincide under different labels (D-03).

**Literature.** The growth route is that of reference 33 [C-002]. Thyristor-like voltage-current characteristics "as a bulk phenomenon", with no junctions, are reported in a source the paper itself cites [C-004], so the curve shape alone does not identify the structure responsible.

**Alternatives.** Avalanche snapback of one reverse-biased junction or three-layer segment with a sustaining voltage of many volts; a trap-controlled S-shaped characteristic, which the seconds-scale sweep-rate dependence (D-12) would fit. Neither is excluded.

**Standard practice.** For a first device of a kind (tier 3): control devices, a time-domain latching test at fixed bias, and an on-state consistent with the mechanism (P-12, P-25, P-26, P-27).

**Strongest reading.** A lateral MoSe2-WSe2 multijunction device with thyristor-like, gate-, heat- and light-tunable current-controlled snapback. That it works as a thyristor, by regeneration and with latching, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 2a, 2c, 2d, 2h; C-004; C-002
- **Would settle it:** The same sweeps on the three-layer segments and a single junction of the same flake, with a time-domain latching test at fixed bias.
- **Summary:** Tunable thyristor-like snapback in a lateral multijunction device is shown; latching, regeneration, a junction-limited on-state and control devices are not.

### G-02: Unlike single-junction diodes

**Claim (verbatim).** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, …" (Abstract 3; p. 3)

**Internal evidence.** No single-junction device is shown under any conditions, and in particular not under the current-sourced sweep to tens of volts that produces the snapback. The junction rectification mentioned on p. 3 has no figure (A-09); its data are in the supplementary files, which were not available, and as the text describes them they are a rectification measurement, not a current-sourced sweep into breakdown. In the material available the contrast is therefore asserted.

**Literature.** Reference 33 reports diode-like junctions in monolayers at low bias [C-002]; that does not say what one junction does when driven by a current source into breakdown. Thyristor-like curves occur without any four-layer structure [C-004].

**Alternatives.** A single reverse-biased junction, or the n-p-n segment alone, may snap back in the same measurement. Only the control can tell.

**Standard practice.** A control in which the effect should be absent, shown to be absent (P-6, P-26).

**Strongest reading.** The multijunction device snaps back; nothing is shown about devices with fewer junctions.

The claim is treated as not headline: the contrast is made in passing with no measurement reported, and the headline it serves is G-01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract 3, p. 3; C-004
- **Would settle it:** A single junction and a three-layer segment of the same flake, swept with the same current source to the same voltages.
- **Summary:** No single-junction or three-layer control is shown under the conditions that produce the snapback.

### G-03: Thyristors are unexplored on atomically thin platforms

**Check.** The paper gives no survey. Three searches in this run for earlier four-layer thyristors made from two-dimensional semiconductors returned no specific earlier report. The search was not exhaustive, and related current-controlled switching in 2D devices exists under other names, so this is a flag for an expert and not a confirmation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No earlier 2D four-layer thyristor was found in a limited search; the paper itself offers no survey.

### G-04: High current handling and intrinsic ESD protection

**Claim (verbatim).** "The LHS-based 2D thyristor enables controlled avalanche-driven switching with regenerative feedback, exhibits bistability and high current-handling capability, and provides intrinsic ESD protection within a 1.2nm channel." (p. 2)

**Internal evidence.** Current handling: the largest current shown is 100 µA in one device (Fig. 1d); every other panel stops at 0.5 µA or below, with on-state voltages of 5 to 32 V, that is tens of megohms. No maximum current, failure current or current per width is reported, and the channel width is not given; by the scale bar of the Fig. 1d inset it is roughly 10 µm, which would make 100 µA about 10 µA per µm, a figure the paper neither states nor compares with anything. ESD protection: no discharge test of any kind is shown (no pulsed high-current I-V, no stress test, no protected element). The words rest on the snapback curve alone. Avalanche, regeneration and bistability are judged in C-10, C-08 and D-08.

**Literature.** References 17 and 20 are cited in the introduction for ESD protection by silicon devices; they do not bear on this device.

**Alternatives.** Not applicable.

**Standard practice.** An ESD claim needs a pulsed high-current characteristic and a failure level; a current-handling claim needs a maximum current density (P-14).

**Strongest reading.** One device carried 100 µA in its conducting state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 1d, 2a, 3a, 4b
- **Would settle it:** A pulsed high-current I-V curve to failure, with the current normalized to channel width.
- **Summary:** No ESD or maximum-current measurement is reported; one device reached 100 µA and all others are shown at 0.5 µA or less.

### G-05: Route to latching, ultralow standby power and adaptive logic

**Claim (verbatim).** "The 2D lateral heterostructure, beyond diode or transistor functionality, enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonics ICs." (Abstract 8)

**Internal evidence.** Nonlinear switching is shown (B-01). Latching is not (D-06) and bistability only as a curve shape (D-08). No standby power is quoted. From the figures, the blocking state dissipates about 1 µW near breakover in the nanoampere devices (54 V × 23 nA) and of order a milliwatt in the device of Fig. 1d (roughly 10 µA at 150 V). No logic function or circuit is shown.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Each named property needs a number or a demonstration (P-14).

**Strongest reading.** The device adds a current-controlled switching characteristic to what lateral heterostructures have shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Abstract 8, Fig. 1d, 2a
- **Would settle it:** A stated off-state power at a stated bias, and one latch or logic demonstration.
- **Summary:** Latching is not shown, no standby power is quoted, and no logic function is demonstrated.

### G-06: Scalable, reproducible growth

**Check.** The Methods describe growth in a 1-inch tube on individual flakes; no wafer-scale coverage, yield or run-to-run data are given. Device-to-device spread is large (VBO 45 to 86 V at CG = 0 V, with one device at 183 V), and the number of devices is not stated. Reference 33 established the route for monolayers [C-002]; scalability and reproducibility for the bilayer devices here are asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 11, Fig. 2d; C-002
- **Would settle it:** Yield and uniformity over a substrate and across growth runs.
- **Summary:** No yield, uniformity or run-to-run data are given, and the device spread is wide.

### G-07: Comparison with other thyristors

**Check.** The comparison of performance metrics is not in the main text as a table or figure, and references 39 to 45, which appear to belong to it, are never cited. "Sub-nm regime" disagrees with the 1.2 nm thickness stated elsewhere (A-04). The comparison cannot be assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, reference list
- **Would settle it:** The comparison table with its sources.
- **Summary:** The benchmark comparison is stated but not shown in the main text.

### G-08: A viable platform for protection and power control

**Check.** This outlook rests on bistability (D-08, shown only as a curve shape), on circuit protection (G-04, no measurement) and on power control, for which the devices are shown at 0.5 µA or less in all panels but one. No circuit is demonstrated. As an outlook it is reasonable to state; as written ("establish a viable platform") it goes beyond the results.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** G-04
- **Basis:** paper: p. 11, Fig. 2a, 3a, 4b
- **Would settle it:** One circuit-level demonstration of protection or power control.
- **Summary:** The platform claim rests on protection and switching functions that the paper does not demonstrate.

## Group G summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: G-01
- Registry changes made in this phase: none
- Changed in Phase 7: confidence of G-02 from High to Medium (the single-junction data are in supplementary files that were not available).
