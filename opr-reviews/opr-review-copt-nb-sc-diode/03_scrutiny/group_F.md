# Group F: Magnetization control and write–read

Re-read: pp. 13–17, Fig. 5a–f (rendered, insets zoomed at 300–500 dpi), Methods.

### F-01: ΔIc(+H, +M) = −ΔIc(−H, −M) over the field range

**Check.** The −M field sweep is only in Fig. S5, not supplied. The main text offers no field-dependent −M data.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13, Fig. S5 not supplied
- **Would settle it:** Fig. S5 with both magnetization states on one plot.

### F-02: Sign of ΔIc reverses with magnetization at zero field

**Claim (verbatim).** "In particular, the sign of ∆IC switches when the CoPt magnetization is reversed at zero field, which can be expressed by ∆IC(+M) = −∆IC(−M)." (pp. 13–14)

**Internal evidence.** The field-initialized evidence (Fig. S5) is missing, but the main text has independent evidence in Fig. 5: after +60 mA writes, ΔIc ≈ +1.2 to +1.35 mA; after −60 mA writes, ≈ −0.9 to −1.2 mA, over 8 alternating cycles with 3 I–V curves each and small standard deviations (Fig. 5e). The sign reversal is clear and repeated. The equality ΔIc(+M) = −ΔIc(−M) holds only approximately: Fig. 5e shows a mean offset of ≈ +0.15 mA, and the single I–V pair of Fig. 5c reads (from the plot) ΔIc ≈ +1.7 mA and ≈ −0.5 mA, i.e. an M-independent part of ≈ +0.6 mA in that measurement. These written states are only ≈ 43% reversed (B-03), yet ΔIc is as large as after field saturation (Fig. 2a, +1.2 mA at 0°), so ΔIc is not simply proportional to net Mz; this does not affect the sign reversal.

**Literature.** Reversal of vortex-diode polarity with the ferromagnet's magnetization is directly observed in Nb/EuS, where reversing the magnetization reverses vortex flow and the I–V asymmetry [C-004]; ad hoc item P-44 is met.

**Alternatives.** A remanent magnet field is the same for both written states and cannot reverse sign with the write current; it can contribute the M-independent offset.

**Standard practice.** P-44 complies through Fig. 5.

**Strongest reading.** As written for the sign; the magnitudes are approximately, not exactly, opposite.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c, 5e; C-004

### F-03: Time-reversal-odd response

**Check.** A diode sign that follows the magnetization (F-02) is by definition odd under the reversal of the only time-odd quantity present at zero applied field; the claim follows, and "consistent with" the vortex scenario is appropriately weak.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: Written states give opposite nonreciprocity

**Check.** Fig. 5c: after +60 mA, Ic+ ≈ 12.0 mA, |Ic−| ≈ 10.3 mA; after −60 mA, Ic+ ≈ 10.9 mA, |Ic−| ≈ 11.4 mA (read from the zoomed plot). The signs of ΔIc are opposite, as stated. The panel labels "Ic,+(−M)" and "Ic,+(+M)" are placed such that it is hard to tell which trace each refers to (P-5, cosmetic). That the states are "retained during cooling" is inferred from the SDE itself; no low-temperature AHE after cooling is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: Polarity controllable after repeated thermal cycling

**Claim (verbatim).** "Figure 5e shows that the polarity of the field-free SDE remains controllable by positive and negative write pulses after repeated thermal cycling." (p. 17)

**Internal evidence.** Fig. 5e: 8 cycles alternating +/−, every + write gives ΔIc ≈ +0.9 to +1.35 mA and every − write ≈ −0.9 to −1.2 mA, separated by ≈ 2 mA against error bars ≤ 0.3 mA. Each cycle includes warming to 300 K and cooling to 5.4 K. One device; 8 cycles is few but enough for "remains controllable" as a proof of concept, which the paper itself calls it (Conclusions).

**Literature.** n/a.

**Alternatives.** None that would make the sign follow the write polarity.

**Standard practice.** More cycles and devices would be needed for a reliability claim; not for this one.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5d, 5e

### F-06: On/off ratio 10⁶; stability and repeatability confirmed

**Claim (verbatim).** "As shown in Figure 5f, the output resistances of the two magnetic states form two well-separated distributions, with an on/off ratio of 10^6. These results confirm the stability and repeatability of the all-electrical write–read operation." (p. 17)

**Internal evidence.** The normal-state output is ≈ 30 Ω (V ≈ 350 mV at ≈ 12 mA in Fig. 5c, or ~32 Ω in Fig. 1f). A ratio of 10⁶ implies a "superconducting" reading of ≈ 30 μΩ, i.e. ≈ 0.3 μV at 11 mA with 2 ms pulses: this is the voltage noise floor of the measurement, not a property of the device, and the floor is not stated (P-4, P-21). Any zero-resistance state gives a ratio set by the instrument. "Distributions" are 4 points per state. The read current (11 mA) lies only ≈ 0.1 mA above Ic+ of the resistive state (≈ 10.9 mA in Fig. 5c) and ≈ 1 mA below Ic+ of the superconducting state; the margin against Ic fluctuations is not characterized.

**Literature.** n/a.

**Alternatives.** n/a.

**Standard practice.** Read error rates over many cycles and the measurement floor.

**Strongest reading.** In 8 cycles the two written states always gave a resistive and a zero-resistance (below the noise floor) output at 11 mA; the 10⁶ figure is floor-limited and the stability claim rests on 8 cycles.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, 5f, Fig. 1f
- **Would settle it:** read-error statistics over hundreds of cycles with the voltage floor stated.

## Group F summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-02, F-05 (C-03, G-01)
- Registry changes made in this phase: none
