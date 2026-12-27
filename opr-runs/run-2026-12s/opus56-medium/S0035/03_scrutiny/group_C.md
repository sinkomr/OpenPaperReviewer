# Group C: Avalanche and regenerative mechanism

### C-01: Ionization index of 32

**Claim (verbatim).** "showing the high impact ionization value n=32 for Fig. d" (Abstract; Fig. 1 caption, p. 4; Fig. 1f; p. 5; Conclusion)

**Internal evidence.** The fit cannot come from Fig. 1d. Its axis runs from ln(V) = 2.84 to 3.18, that is 17 to 24 V, and the fitted line covers 17.2-18.8 V. Fig. 1d starts at about 30 V and breaks over at 183 V, where ln(V) = 5.21. The slope drawn is 32 (from -3.3 to -0.42 over 0.09), so the number is a correct slope of some other curve. That curve also departs from the model: ln(1-1/M) reaches 0, meaning M diverges, near 19-20 V, yet points continue to 24 V. The saturation current used to define M is not given.

**Literature.** The source of the method writes ln(1-1/M) = n(ln V - ln VB), so the line must cross zero at the breakdown voltage [C-001]. Here that is about 19 V, not 183 V. The same source reports n of 6-16 in MoS2.

**Alternatives.** Any current that rises steeply over a small voltage range gives a large slope: contact turn-on, trap filling or a leakage path.

**Standard practice.** State the curve, the reference current and the fit range, with an uncertainty; repeat over devices (P-6).

**Strongest reading.** An unidentified curve rises with a log slope of about 32 between 17 and 19 V. No index has been measured for the 183 V device.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1f; Fig. 1d; C-001
- **Would settle it:** The fit repeated on the Fig. 1d data, with the reference current stated.
- **Summary:** The fit covers 17-24 V, but the curve it is attributed to starts near 30 V and breaks over at 183 V.

### C-02: More efficient than conventional semiconductors

**Claim (verbatim).** "demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors" (Conclusion, p. 11)

**Internal evidence.** No comparison table or curve is in the main text. The exponent n is not a measure of efficiency: with M = 1/(1-(V/VB)^n), at V = 0.9 VB, n = 32 gives M = 1.04 and n = 4 gives M = 2.9. A larger n means less multiplication below breakdown and a more abrupt onset.

**Literature.** Reference 36 makes the same link, taking n of 6-16 as "more efficient" than silicon [C-001], so the reading is not unique to this paper. The empirical form dates from work on junctions in germanium [C-008]. Neither shows a gain comparison for these devices.

**Alternatives.** A sharp onset from other causes.

**Standard practice.** Compare gain at a stated field, or ionization coefficients.

**Strongest reading.** The onset is abrupt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Conclusion p. 11, no comparison shown; C-001; C-008
- **Would settle it:** Ionization coefficients against field, set beside published values for Si, GaAs and SiC.
- **Summary:** No comparison is shown, and a larger exponent means a sharper onset, not more multiplication at a given voltage.

### C-03: Temperature trend as avalanche evidence

**Claim (verbatim).** "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication." (Abstract; Fig. 1 caption, p. 4; Fig. 1g; p. 7)

**Internal evidence.** Fig. 1g shows VBO rising from 29 ± 2 V at 21 °C to 71 ± 2 V at 120 °C, a factor of 2.4. In the same panel the on-state voltage also rises, from about 1.5 to 12.5 V at 50 nA, and the blocking current at fixed voltage falls. So the whole characteristic becomes more resistive, not only the breakdown. With gate +2 V the trend reverses (Fig. 3e); the paper assigns this to thermal leakage (p. 8), which is reasonable but shows that thermal effects other than avalanche act on VBO. It is one device.

**Literature.** Reference 36 also takes a positive coefficient as support, and adds that VCr then saturates and that the measured trend is "a cumulative effect of the three factors" [C-001].

**Alternatives.** Falling mobility, contact changes and trap occupancy raise the voltage needed for a given current. Nothing shown separates them.

**Standard practice.** Compare the size of the coefficient with a phonon-scattering estimate, and extract M(V, T).

**Strongest reading.** The sign of the coefficient at gate 0 V is the one avalanche would give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; Fig. 3e; C-001
- **Would settle it:** M(V) at each temperature for several devices, with a single-junction device as control.
- **Summary:** The sign agrees with avalanche, but on-state voltage rises too and other causes are not excluded.

### C-04: Photocurrent as avalanche evidence

**Claim (verbatim).** "The avalanche multiplication of carriers across the junction J2 is evidenced from the exponential increase of IAK with photo-illumination." (p. 5, Fig. 1e)

**Internal evidence.** The map covers anode voltages up to 4 V, against breakover voltages of 45-183 V. No current-voltage or current-power curve, no exponential fit and no gain above unity are shown. At 4 V over the stated 1 µm the field is 0.04 MV/cm, 46 times below the field at 183 V.

**Literature.** No source is cited.

**Alternatives.** Ordinary photocurrent collection in a reverse-biased junction, which also grows with bias.

**Standard practice.** Multiplication referred to the unity-gain photocurrent, up to breakover (P-6).

**Strongest reading.** J2 collects photocarriers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e; p. 5
- **Would settle it:** Photocurrent at J2 against voltage up to breakover, normalized to the low-bias plateau.
- **Summary:** The map stops at 4 V, far below breakover, and shows no gain or exponential fit.

### C-05: Photocurrent peaks at J2

**Check.** Fig. 1e shows the peak at 6.0-6.6 µm, on the line marking the middle junction, up to 0.14 µA. The Methods give a spot of ~1 µm and a step of ~0.1 µm; the Fig. 4 caption calls 0.1 µm the spot size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Summary:** The map shows the peak at the middle junction.

### C-06: Regenerative switching

**Claim (verbatim).** "The switching from the high- to low-impedance (“OFF” to “ON” state) is driven by a regenerative process." (Abstract; pp. 4-5)

**Internal evidence.** The evidence is the shape of the curve. No gain of either equivalent transistor is given, so the condition that the two gains sum to one is not tested, although the third electrode makes the lower transistor measurable. No device with one or two junctions, or one material, is shown. At 21 and 40 °C and gate +2 V the blocking current is linear in voltage up to breakover (Fig. 3c), with no upturn; the open-gate curves are not shown this way.

**Literature.** S-type characteristics occur in WSe2 and MoS2 without any p-n junction, through thermal feedback, in vertical devices 20-40 nm thick [C-002], and in double-injection diodes with deep traps, where they are "similar to silicon-controlled rectifiers" [C-003].

**Alternatives.** (1) Double injection with trap filling: not addressed. (2) Joule heating: with k = 1.4 W/m/K and 285 nm of SiO2, 183 V × 15 µA = 2.7 mW gives 3 K over 200 µm² or 56 K over 10 µm², so it is not excluded for Fig. 1d; the devices at 54 V × 24 nA = 1.3 µW warm by less than 0.03 K, which does exclude it for them. (3) Substrate gating: 183 V across the oxide is 1.4 × 10^13 charges per cm² and could change the polarity of n1; the substrate potential is not stated.

**Standard practice.** Transistor gains, a control without the PNPN sequence, and the substrate condition (P-7, P-10).

**Strongest reading.** Switching with positive feedback and hysteresis, whose onset a gate can shift, is shown and is what a thyristor would do. That the feedback is the coupled p-n-p/n-p-n action started by avalanche is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4-5; Fig. 3c; C-002; C-003
- **Would settle it:** Common-base gains of both equivalent transistors up to breakover, and the same sweep on p-n and p-n-p devices from the same flake.
- **Summary:** Gate-shifted switching with feedback is shown; that it is coupled-transistor regeneration is not, for lack of gains or a control device.

### C-07: On-state carried by two forward junctions

**Claim (verbatim).** "After snapback, the conduction is solely sustained primarily through the forward-biased junctions J1 and J3." (p. 7; also p. 5)

**Internal evidence.** Two forward junctions in materials with optical gaps near 1.6 eV should drop a few volts in total. Fig. 1d (about 5 V), Fig. 1g at 21 °C (1.5 V) and Fig. 2h (1.6 V) come close. The typical devices do not: VH is 17-28 V in Fig. 2d, 19 V in Fig. 2a and 32 V in the dark in Fig. 4b. The paper mentions series resistance in the on-state (p. 7), which allows part of the voltage to drop outside the junctions without contradicting forward-biased J1 and J3. A constant resistance does not explain it, because the voltage is nearly constant from 0.1 to 0.5 µA (19.8 to 19.1 V in Fig. 2a); a 20 V ohmic drop at 0.1 µA would become 100 V at 0.5 µA.

**Literature.** Photoluminescence of these heterostructures lies at 1.53-1.6 eV [C-005]; the electronic gap is larger, but not by a factor that reaches 20 V.

**Alternatives.** A high-field region that survives at J2 or at a contact, as in a sustained breakdown.

**Standard practice.** Potential mapping in the on-state.

**Strongest reading.** In a few devices the on-state voltage is near that of two forward junctions; in typical devices some 15-30 V remains elsewhere.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 2d; Fig. 4b; C-005
- **Would settle it:** KPFM or a floating probe along the channel in the on-state.
- **Summary:** Typical on-state voltages of 17-33 V are far above two forward junctions; where the rest drops is not measured.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
