# Group E: FeFETs

### E-01: variability grows as area shrinks

**Check.** Refs 2 and 3 (abstracts) support it [C-006] [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established, with cited support.

### E-02: discrete switching in narrow RTA FeFET

**Claim (verbatim).** "A narrow channel containing only a few relatively randomly oriented grains exhibits stochastic switching, seen as discrete, intermediate conductance states" (p. 7)

**Internal evidence.** Fig. 4h shows one intermediate level between two states in the narrow RTA device, with step voltages that move between sweeps.

**Literature.** Ref 22 (abstract) reports discrete switching in narrow, short-channel HZO FeFETs [C-005].

**Alternatives.** Charge trapping could also give steps; not tested.

**Standard practice.** P-10: one device.

**Strongest reading.** The narrow RTA device shown switches in discrete steps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h; C-005
- **Summary:** Shown and consistent with prior work.

### E-03: abrupt switching in EFC FeFETs

**Claim (verbatim).** "FeFETs made with highly textured EFC HZO show an abrupt increase in source-to-drain current at a well-defined applied field" (p. 7)

**Internal evidence.** Wide EFC devices rise from 10% to 90% over roughly 0.5 V against roughly 1.4 V for the wide RTA device (read from Fig. 4g,i). Narrow EFC devices: one single step (device 4), two with plateaus (devices 5, 6). All three wide devices in ED Fig. 4a-c rise steeply. The comparison has two further gaps: the Methods describe no RTA FeFET process, and the fixed 0.5 V read sits far above turn-on for RTA (Fig. 4d; on/off of 1.1-1.3 in Fig. 4g,h) but near it for EFC (Fig. 4e; 5-8).

**Literature.** Not cited.

**Alternatives.** Read point: if current depends exponentially on threshold shift, a transition looks sharper. For an 8-fold current range, mapping 10-90% of current onto switched fraction f with I = I0·8^f gives f from 0.26 to 0.96 (0.70 wide) against 0.80 for a linear map, so this cannot explain a threefold difference. Different RTA channel processing is not excluded.

**Standard practice.** P-10, P-15.

**Strongest reading.** The wide EFC devices switch over a much narrower set-voltage range than the one wide RTA device; some narrow EFC devices switch in one step.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g-j; ED Fig. 4
- **Would settle it:** RTA FeFET process stated, devices read at matched threshold offset, and switching widths for a population.
- **Summary:** Holds for wide devices and one narrow one; not for all narrow devices, and the RTA control is incompletely specified.

### E-04: first-sweep shift

**Claim (verbatim).** "The slightly higher coercive voltage during the initial sweep compared with subsequent sweeps can be attributed to initial-cycle conditioning" (p. 7)

**Internal evidence.** The first sweep is shifted; no measurement identifies defects or trapped charge.

**Literature.** Not cited.

**Alternatives.** Residual wake-up, imprint from the EFC field and measurement history.

**Standard practice.** P-4.

**Strongest reading.** A first-cycle shift is observed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 4i,j
- **Would settle it:** Repeat after rest and with opposite pre-poling.
- **Summary:** An attribution offered without a test.

### E-05: abrupt, suppressed intermediates at 100 nm

**Claim (verbatim).** "this abrupt switching behavior is largely reproduced at 100 nm channel width (Fig. 4j), with a strong suppression of the intermediate conductance states relative to RTA devices." (p. 7)

**Internal evidence.** Of three narrow EFC devices in ED Fig. 4, device 4 (also Fig. 4j) switches in one step. Device 5 has a plateau near 3 µA in both directions and another near 1 µA on the way down; device 6 has plateaus near 10.5 µA (set) and 6 µA (reset). These are at least as marked as the single intermediate level of the one RTA narrow device (Fig. 4h). The device shown in the main figure is the cleanest of the three. Marked not headline: the abstract sentence on nanoscale switching is carried by E-03; this is the body's stronger comparison with RTA.

**Literature.** Ref 22: discrete steps are the signature of few-domain switching [C-005].

**Alternatives.** Contact or channel defects could give steps in devices 5 and 6; the paper does not test this and attributes the same signature to domains in RTA.

**Standard practice.** P-9, P-10, P-15, P-16.

**Strongest reading.** One of three narrow EFC devices switches without intermediate states.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 4e,f; Fig. 4h,j
- **Would settle it:** Switching-step statistics for many narrow EFC and RTA devices.
- **Summary:** The paper's own narrow devices show intermediate states in two cases of three.

### E-06: all devices abrupt at similar amplitude

**Claim (verbatim).** "All size devices show an abrupt increase in IDS at a similar set-pulse amplitude." (ED Fig. 4 caption)

**Internal evidence.** The midpoints of the set transitions are all near 1.7-2.0 V. Devices 5 and 6 are not abrupt: their transitions are staged over roughly 0.5-1 V.

**Literature.** Not cited.

**Alternatives.** Not applicable.

**Standard practice.** P-10.

**Strongest reading.** All six switch in a similar set-amplitude window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 4
- **Would settle it:** The same population data as for E-05.
- **Summary:** Similar amplitude holds; abruptness does not for every device.

### E-07: variability reduced near the grain size

**Claim (verbatim).** "demonstrating that crystallographic texture control suppresses stochastic switching and reduces variability as device dimensions approach the size of individual grains." (p. 7)

**Internal evidence.** No device-to-device data for RTA is shown (one device per width), so no reduction can be measured. Within EFC narrow devices the high-state current is about 10, 7 and 14 µA, a factor of two, and switching shapes differ. A 100 nm × 80 nm channel holds of order 80 grains of 10 nm, so these devices are not yet at the single-grain size.

**Literature.** Ref 2 (abstract) treats variation as a statistical, domain-number effect [C-006]; ref 22 estimates domains of about 40 nm [C-005].

**Alternatives.** Device selection.

**Standard practice.** P-16.

**Strongest reading.** Some narrow EFC devices switch cleanly and reproducibly from sweep to sweep.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4g-j; ED Fig. 4
- **Would settle it:** Threshold and window distributions for tens of RTA and EFC devices at each width.
- **Summary:** A variability comparison with no RTA population.

### E-08: oxide thickness

**Claim (verbatim).** "The FeFET gate stack was fabricated on a Si substrate with a thermally-grown 100-nm-thick oxide." (Methods, p. 16)

**Internal evidence.** Methods give 100 nm thermal oxide; Fig. 4a shows 110 nm SiO2.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-8.

**Strongest reading.** One of the two numbers is a slip.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Methods p. 16; Fig. 4a
- **Would settle it:** Correct one of them.
- **Summary:** Two thicknesses for the same layer.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-07
- Registry changes made in this phase: added E-08
