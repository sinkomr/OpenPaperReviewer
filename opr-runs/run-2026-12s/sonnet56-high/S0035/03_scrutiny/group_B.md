# Group B: Open-gate switching: breakover, drop, field

Recomputation used in this group (values read from the figures, Phase 0): Fig. 1d, VBO = 183 +/- 3 V, ON voltage about 5 to 6.5 V, so delta-V is about 177 to 179 V, consistent with the stated 175 V. Fig. 2d (CG = 0 V): VBO median 68 V, range 45-86 V; delta-V median 46 V, range 19-66 V; VH median 23 V, range 17-28 V.

### B-01: forward blocking and snapback

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** A high-voltage branch at low current followed by a return to lower voltage as the sourced current rises appears in Figs. 1d, 1g, 2a, 2c, 2f, 2h, 3a and 4b, and across devices in Fig. 2d. The observation is shown, not asserted.

**Literature.** Not needed for the observation.

**Alternatives.** Current-controlled negative differential resistance also arises from trap filling, field-dependent contact injection, self-heating, or charging of the measurement capacitance. These bear on the mechanism (C-03), not on whether the curves snap back. "Thyristor-like" is taken as a description of the curve shape.

**Standard practice.** A thyristor I-V also normally includes reverse blocking; no reverse-bias data are shown, and the claim does not assert it.

**Strongest reading.** The devices show S-shaped forward I-V curves under current sourcing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 1g, 2d, 4b
- **Summary:** Forward snapback appears in many traces and across devices.

### B-02: 183 V blocking voltage

**Claim (verbatim).** "The device exhibits a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm" (abstract)

**Internal evidence.** One trace (Fig. 1d) reaches 183 V. It lies far outside every other value in the paper: the maximum of the CG = 0 statistics is 86 V (Fig. 2d), other zero-gate traces give 19 V (Fig. 2c), 29 V (Fig. 1g, room temperature), 54 V (Fig. 2a) and 72 V (Fig. 4b, dark), and the Fig. 4c dark median is 70 V. Page 4 calls 183 V the "(maximum)", but the abstract and conclusion do not. Its breakover current, about 15 uA, is also about 600 to 150,000 times that of the other traces (about 0.1 to 25 nA). The paper does not say whether this device is in Fig. 2d, or why it differs.

"Across an active-material thickness of ~1.2 nm" is misleading: the voltage is applied laterally, between electrodes about 19 um apart (measured on the Fig. 1d inset). The thickness is not the distance over which the voltage drops.

**Literature.** Not applicable.

**Alternatives.** A high voltage in current-source mode can reflect series resistance of channel or contacts, or a device that had already been stressed. No repeat sweep of this device is shown (P-19).

**Standard practice.** A record value is normally given with repeated sweeps, the leakage at breakover, gate current, and its place in the device distribution (P-2, P-9).

**Strongest reading.** One device, in one sweep, reached about 183 V before snapping back; typical devices reach about 70 V (45-86 V) over micrometre-scale lateral distances.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d; p. 4
- **Would settle it:** repeated sweeps of the Fig. 1d device and its identification in the statistics, with channel dimensions.
- **Summary:** A single outlying trace; typical values are about 70 V and the drop is lateral.

### B-03: 1 MV/cm critical field

**Claim (verbatim).** See registry: the critical field of about 1 MV/cm "corresponding to" 183 V (abstract, p. 5).

**Internal evidence.** Page 5 defines E = VBO / W with W about 1 um. With the paper's own numbers, 183 V / 1e-4 cm = 1.8e6 V/cm = 1.8 MV/cm, not 1 MV/cm. With the median VBO of 68 V it is 0.68 MV/cm. Averaged over the roughly 19 um between outer electrodes it is 183 V / 1.9e-3 cm = 0.096 MV/cm. So the value depends almost entirely on W, which is not shown (B-05), and on which trace is used.

**Literature.** None cited.

**Alternatives.** If part of the voltage drops across series resistance or the other junctions, the field at J2 is smaller than VBO / W; if the depletion region narrows or field crowds at the 1D junction, the peak field is larger. Neither is modelled (P-3, P-26).

**Standard practice.** A critical field is normally extracted from breakdown voltage against a set of known depletion or channel lengths, or from a field simulation. VBO / W is an average, not a critical field.

**Strongest reading.** If the whole voltage drops over 1 um, the average field is of order 1 MV/cm (0.7 to 1.8 MV/cm depending on the trace).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: p. 5; Fig. 1d; Fig. 2d
- **Would settle it:** a measured potential profile along the biased device (operando KPFM).
- **Summary:** The paper's own inputs give 1.8, not 1, MV/cm, and the 1 um width is not shown.

### B-04: 175 V voltage drop

**Claim (verbatim).** "a sharp forward-voltage drop of 175 V" (abstract; conclusion)

**Internal evidence.** Fig. 1d gives 183 V minus about 5 to 6.5 V, consistent with the stated 175 V. Fig. 2d, also at CG = 0 V, gives delta-V between 19 and 66 V with median 46 V (P-13). No other trace in the paper exceeds about 70 V of drop.

**Literature.** Not applicable.

**Alternatives.** As for B-02; also the definition of the ON point is not given, and delta-V changes with the current at which it is read and with slew rate (Fig. 2f).

**Standard practice.** Headline values with device statistics (P-19).

**Strongest reading.** One trace shows a 175 V drop; typical devices show about 46 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d
- **Would settle it:** repeat sweeps of the Fig. 1d device.
- **Summary:** 175 V is a single trace, 2.6 times the largest value in the device statistics.

### B-05: depletion width of 1 um

**Check.** The width is said to come "From the KPFM measurement"; no profile, bias condition or analysis is shown. An equilibrium KPFM step (about 70 mV) does not by itself give the width under 100 V of reverse bias, which would be much larger than at zero bias for an ordinary junction. In the inset of Fig. 1d the n1 and p2 domains are only about 4-7 um wide, so the width matters for punch-through as well.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; p. 12
- **Would settle it:** the KPFM data and the method used to obtain W, preferably under bias.
- **Summary:** The input to the critical-field estimate is not shown.

### B-06: current surge

**Claim (verbatim).** "a pronounced current surge" (abstract)

**Internal evidence.** The Methods (p. 12) say the thyristor measurements used current-source mode: the instrument fixes IAK and the voltage responds. During the snapback of Fig. 1d the current goes from about 15 to 22 uA, which is the sweep advancing, not a surge drawn by the device. No voltage-source measurement or current transient is shown (P-24).

**Literature.** Not needed.

**Alternatives.** The rising current is the programmed sweep.

**Standard practice.** A surge is demonstrated by voltage bias through a load resistor, or a pulse measurement recording I(t).

**Strongest reading.** The device moves to a state that carries the sourced current at a much lower voltage.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12; Fig. 1d
- **Would settle it:** a voltage-pulse or load-line measurement showing I(t) at turn-on.
- **Summary:** Under current sourcing no current surge can be observed; a voltage collapse is.

### B-07: ultralow holding voltage

**Claim (verbatim).** "ultralow holding voltage" (abstract)

**Internal evidence.** Fig. 2d, CG = 0 V: VH median 23 V, range 17-28 V. Fig. 1d: about 5 V. Fig. 2c, CG = 0: about 4 V. Fig. 4b, dark: about 32 V at 0.5 uA. Fig. 2a, CG = 0: 19 V. Low values appear only in particular traces: about 4 to 5 V (Figs. 1d, 2c), about 1.6 V (Fig. 2h), 1-2 V at CG = 8 V (Fig. 2i), about 1 V at 160 C (Fig. 3a). The holding voltage is not defined anywhere (P-13).

**Literature.** Not needed; the comparison is internal.

**Alternatives.** A high ON-state voltage is what series resistance of a long thin channel would give: 19 V at 0.5 uA is 38 MOhm.

**Standard practice.** Holding voltage read at the holding current, with device statistics.

**Strongest reading.** Some traces reach a few volts; across devices at open or zero gate the value is tens of volts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. 4b; Fig. 2h
- **Would settle it:** a defined VH extracted for every device.
- **Summary:** Device statistics give 17-28 V at CG = 0, which is not ultralow.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: the abstract's "current surge and ultralow holding voltage" split into B-06 and B-07
