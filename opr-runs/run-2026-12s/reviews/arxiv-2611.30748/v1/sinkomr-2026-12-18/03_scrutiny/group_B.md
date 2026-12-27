# Group B: Open-gate switching and its figures of merit

### B-01: Forward-blocking voltage of ~183 V

**Claim (verbatim).** "The device exhibits a forward-blocking voltage of ~183 V" (Abstract, p. 1)

**Internal evidence.** Fig. 1d (read at 300 dpi): the blocking branch peaks at V = 183 ± 3 V with I = 16 ± 1 µA, then the voltage falls at about constant current. This is one curve; the text calls it "(maximum)" (p. 4) but also "A representative I–V characteristic curve" (p. 3) and the Fig. 1d caption "typical thyristor characteristics", and the abstract and conclusion do not qualify it. The "(maximum)" is the paper's own disclosure, but the conclusion then states "Such 2D LHS-based thyristors show VBO=183V" for the class, so the limitation is not carried into the conclusions (rubric rule on stated limitations does not lower it to Minor). For comparison in the paper: Fig. 2d, about 20–25 devices at CG = 0 V, gives V_BO median ≈ 68 V (box 60–76 V, whiskers 45–86 V): 183 V is about 2.7 times the median and 2.1 times the largest. Other devices: Fig. 1g (CG = 0, 21 °C) ≈ 29 V, Fig. 2c ≈ 18 V, Fig. 2h ≈ 5 V, Fig. 4c dark median ≈ 70 V. The conclusion generalises: "Such 2D LHS-based thyristors show VBO=183V".

**Literature.** None needed for the value.

**Alternatives.** The substrate potential is not stated; if the Si substrate were grounded, 183 V over 285 nm SiO2 is 6.4 MV/cm (calculation), close to oxide breakdown, so substrate leakage or oxide stress could shape the curve. The 16 µA at breakover dissipates about 3 mW (calculation) in a micrometre-scale channel, so self-heating cannot be excluded. No repeat sweep and no return trace are shown.

**Standard practice.** A single best device reported as "the device" needs the distribution and a statement of selection (P-21, P-22) and the substrate bias (P-14).

**Strongest reading.** One device reached a breakover near 183 V in one current-source sweep; typical devices in the paper break over at 45–86 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d; p. 4
- **Would settle it:** The V_BO distribution of devices of identical geometry from the same flake, with the 183 V device identified, repeat sweeps and the substrate bias stated.
- **Summary:** 183 V is one device's value; the paper's own statistics give 45–86 V.

### B-02: Forward blocking, snapback and bistability in the four-segment device

**Claim (verbatim).** "this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability" (Abstract, p. 1)

**Internal evidence.** The I–V curves in Figs. 1d, 1g, 2a, 2c, 2h and 2i show a high-impedance branch, a drop of V at rising I, and a low-voltage branch; Fig. 2i and Fig. 2h show hysteresis on the return. Statistics over about 20–25 devices (Fig. 2d) show V_BO, V_H and ΔV for all of them, so the qualitative behaviour recurs. Magnitudes vary widely between panels (V_BO from 5 V to 183 V; breakover current from 2.5 nA to 16 µA), which is not discussed.

**Literature.** None needed for a descriptive observation.

**Alternatives.** The attribution to "thyristor" action is judged under G-06, not here: this claim only reports an S-shaped, hysteretic I–V.

**Standard practice.** Several devices and traces, as shown.

**Strongest reading.** The device reproducibly shows S-shaped, hysteretic switching in current-source mode.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 2a, 2d, 2h, 2i
- **Summary:** An S-shaped hysteretic I–V appears in many devices, with wide parameter spread.

### B-03: The multijunction structure, unlike single-junction diodes, gives the switching

**Claim (verbatim).** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching" (Abstract, p. 1; p. 3)

**Internal evidence.** The sentence is a comparison with single-junction diodes. No single-junction device is measured in reverse bias to breakdown, no two-junction device is shown, and no junction-by-junction measurement or current-gain data are given. Rectification is only stated (A-07).

**Literature.** The p-n-p-n regenerative picture is standard (Moll et al., C-006, not opened), but showing that a structure follows it requires a control.

**Alternatives.** S-type negative resistance in a series of Schottky contacts and heterojunctions, thermally driven switching or filamentary conduction, charge trapping in SiO2 or at adsorbates (ambient, no passivation), all give S-shaped I–V (Ridley, C-007, not opened). Nothing in the paper separates these from regenerative p-n-p-n action.

**Standard practice.** A control in which the effect should be absent (P-6): a single-junction MoSe2/WSe2 diode of the same lateral dimensions, taken to breakdown, and a two-junction device.

**Strongest reading.** The four-segment device switches (the observation half of the sentence, B-02); that a multijunction structure is needed, unlike a single junction, is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-07
- **Basis:** paper: p. 3; no control data
- **Would settle it:** Reverse-bias I–V to breakdown of a single junction and of a two-junction device from the same flake, with the same contacts.
- **Summary:** The four-segment device switches; the comparison with a single-junction diode is stated but no such control is shown.

### B-04: Forward-voltage drop of 175 V

**Claim (verbatim).** "a sharp forward-voltage drop of 175 V" (Abstract, p. 1)

**Internal evidence.** Fig. 1d: from V_BO = 183 V down to about 5 ± 1 V on the ON branch, so ΔV ≈ 178 ± 4 V, consistent with 175 V. Fig. 2d gives the device distribution at CG = 0: ΔV median ≈ 46 V (whiskers 19–66 V); the largest in that set is 66 V, 2.7 times lower. Since ΔV = V_BO − V_ON, the same single-device issue as B-01 applies. Fig. 2h has ΔV of about 3 V and Fig. 2c about 14 V.

**Literature.** None needed.

**Alternatives.** As for B-01.

**Standard practice.** As for B-01.

**Strongest reading.** One device drops by about 175 V; typical devices drop by 19–66 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 1d; Fig. 2d
- **Would settle it:** As for B-01.
- **Summary:** 175 V is the single device in Fig. 1d; the distribution in Fig. 2d is 19–66 V.

### B-05: Ultralow holding voltage

**Claim (verbatim).** "a pronounced current surge and ultralow holding voltage" (Abstract, p. 1)

**Internal evidence.** V_H is about 5 V in Fig. 1d, about 1.6 V in Fig. 2h, about 4 V in Fig. 2c, and 23 V (median; whiskers 17–28 V; about 20–25 devices) in Fig. 2d; the ON-state voltage is 11–26 V in Fig. 3d and about 30 V dark in Fig. 4d. The paper gives no definition of "ultralow" and no comparison value. "Pronounced current surge" is a feature of the current-source drive: the current is set by the source and the 100 µA end point is the sweep limit. The paper does not quote a measured surge current.

**Literature.** None given.

**Alternatives.** Not applicable; the issue is a missing reference.

**Standard practice.** A relative metric (V_H/V_BO, or a value against stated devices) (P-13).

**Strongest reading.** V_H is a few volts in the best devices and about 23 V in the typical device; whether that is "ultralow" is not defined.

- **Headline:** no (an adjective in an abstract sentence; the paper gives its V_H values and no conclusion depends on the word)
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2h, 1d, 3d
- **Would settle it:** A stated benchmark for V_H and the V_H distribution of the devices.
- **Summary:** "Ultralow" has no benchmark and the typical V_H in Fig. 2d is 17–28 V.

### B-06: Ultralow standby power

**Claim (verbatim).** "ultralow standby power" (Abstract, p. 1)

**Internal evidence.** No standby-power number or comparison appears. OFF-state data: Fig. 1d, blocking current rises to about 16 µA at 183 V, about 3 mW at breakover (calculation); Fig. 1g, about 5.5 nA at 29 V, about 0.16 µW (calculation); Fig. 2i, about 10 nA at 50 V at CG = 8 V. These span four orders of magnitude between devices, and the Fig. 1d device is in the milliwatt range.

**Literature.** None given.

**Alternatives.** Not applicable.

**Standard practice.** An OFF-state leakage or power at a stated fraction of V_BO, compared with a reference device (P-13).

**Strongest reading.** OFF-state currents of 5 nA to 16 µA were measured in different devices.

**Severity (Phase 7 re-rating).** The words sit in the abstract's final sentence as a prospect ("enables a new route to ... ultralow standby power"); no measured conclusion of the paper rests on them, so deleting or rewording them leaves every conclusion standing. Lowered from Major to Minor, in line with B-05 and G-03.

- **Headline:** no (a prospect listed in the abstract; no result is a standby-power measurement and no conclusion depends on it)
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1g, 2i; Abstract last sentence
- **Would settle it:** Leakage current at a stated fraction of V_BO for the device population, with a benchmark.
- **Summary:** No standby-power metric is given, and the OFF-state power of the Fig. 1d device is about 3 mW.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-04), B-02 (G-01, G-03, G-06), B-03 (G-06)
- Registry changes made in this phase: none
