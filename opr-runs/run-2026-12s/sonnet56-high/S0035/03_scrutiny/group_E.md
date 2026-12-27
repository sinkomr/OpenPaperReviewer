# Group E: Temperature dependence

### E-01: VBO rises with temperature at CG = 0

**Check.** Fig. 1g shows a monotonic rise from about 29 to 71 V between 21 and 120 C on one device. No device statistics at CG = 0 versus temperature exist, and this device's room-temperature value is below the whole Fig. 2d range (45-86 V).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g
- **Summary:** The trend is visible for the one device shown.

### E-02: VBO falls with temperature at CG > 0 through leakage

**Claim (verbatim).** See registry: "with CG> 0V, VBO decreases as the thermally induced anode leakage current increases" (p. 8).

**Internal evidence.** The fall is shown across about ten points per temperature: medians from about 57 V at 21 C to 10.5 V at 160 C at CG = +2 V (Fig. 3e). Leakage current is not measured: the anode current is the sourced quantity. The on-state branches of Fig. 3a repeat those of Figs. 2a and 2f (group D), and Fig. 3b and Fig. 3c put the breakover current at about 25 nA and 2.4 nA respectively for the same voltages (61 and 53.5 V).

**Literature.** Not needed for the trend.

**Alternatives.** Trap emptying, contact-barrier lowering, parallel substrate or surface leakage, irreversible change on heating in ambient.

**Standard practice.** Off-state leakage under voltage bias against temperature, and cooling curves.

**Strongest reading.** At CG = +2 V the breakover voltage is lower at higher temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; Fig. 3b; Fig. 3c
- **Would settle it:** voltage-biased leakage against temperature, with cooling runs.
- **Summary:** The fall is shown; the leakage explanation is not measured.

### E-03: linear VBO and space-charge-limited conduction

**Claim (verbatim).** "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction" (p. 8)

**Internal evidence.** Fig. 3c shows straight lines of current against "anode-blocking voltage" at 21 and 40 C. A linear relation is not what identifies space-charge-limited current. The fitted lines also miss the origin (about 0.2 and 0.6 nA at zero voltage). The plot's currents (to 2.4 nA) are ten times below those of Fig. 3a-b for the same voltages.

**Literature.** Space-charge-limited conduction in MoS2 transistors appears as a power law with exponent near 2 or higher, after an ohmic regime with exponent 1 [C-007]. The cited reference 38 concerns field-controlled silicon thyristors, and its abstract says nothing about this mechanism; the full text was not read [C-002].

**Alternatives.** An ohmic leakage path with an offset or parallel conduction gives a straight line. A velocity-saturated space-charge current can also be linear (recollection, not checked), but the paper does not argue for or show that regime.

**Standard practice.** Log-log plot with fitted exponent and its dependence on length and temperature.

**Strongest reading.** Current is linear in voltage over part of the blocking branch at low temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-007
- **Would settle it:** a log-log analysis of the blocking branch.
- **Summary:** The data are linear; space-charge-limited current is normally superlinear, as in the opened MoS2 study.

### E-04: ON voltage and VBO fall with temperature

**Check.** Fig. 3d (ON voltage 26 to 10.6 V) and Fig. 3e (VBO medians 57 to 10.5 V) show monotonic falls across devices. The current at which ON voltage is read is not given; Fig. 3a has about 1 V at 160 C. The error bars of Fig. 3d are undefined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. 3e
- **Summary:** Device statistics show both quantities falling with temperature.

### E-05: stable operation to 160 C

**Claim (verbatim).** "The 2D thyristor continues to operate stably up to 160 °C, highlighting thermal resilience and electrical robustness." (conclusion)

**Internal evidence.** Snapback curves are shown at 160 C (Fig. 3a, 3e), so switching still occurs, with VBO reduced to about a fifth of its room-temperature median. No repeated cycling, hold time, return to room temperature or leakage is shown, so "stably", "resilience" and "robustness" are untested.

**Literature.** None.

**Alternatives.** Irreversible changes during heating in ambient.

**Standard practice.** Cycling and recovery tests (P-17).

**Strongest reading.** Snapback is observed up to 160 C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 3e
- **Would settle it:** heating-cooling cycles with repeated sweeps.
- **Summary:** Switching at 160 C is shown; stability is not tested.

### E-06: precise temperature tuning

**Check.** Fig. 3e shows device-to-device spreads of about 25 V at 21 C and 12 V at 160 C, comparable to or larger than the step between neighbouring temperatures above 100 C, and the example curves at 160 C differ between panels (about 17 V in Fig. 3a, 15 V in Fig. 3b). Repeatability on one device is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; Fig. 3a
- **Would settle it:** repeated single-device temperature sweeps.
- **Summary:** The trend is monotonic on average but precision is not shown.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
