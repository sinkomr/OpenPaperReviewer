# Group B: SOT switching observations

### B-01: Field-free asymmetric SOT switching

**Claim (verbatim).** "we demonstrate field-free spin-orbit torque (SOT)-induced asymmetric magnetization switching in an … heterostructure, characterized by different critical switching currents under opposite current polarities" (Abstract)

**Internal evidence.** Fig. 2(e) shows one loop per Fe preset (four in all), each with two Rxy states 10 to 20 mΩ apart and different thresholds for the two current polarities: small-threshold transitions near 15 to 25 mA in modulus, large-threshold transitions near 35 to 40 mA (±5 mA; transitions are gradual, over 10 to 20 mA). Fig. 2(f) (Type I) and Fig. S7 (Types II to IV) show pulse trains: switching for ±40 mA and for one asymmetric pair, none for ±30 mA and for the opposite pair, repeated 4 to 6 times. The pulse trains do not depend on a loop sweep, so they test the polarity asymmetry directly. Fig. 2(b),(c) show the same asymmetry with small applied fields. The data are from one Hall bar. The pulse widths and delays are given (50 μs; 5 s).

**Literature.** The phenomenon (asymmetric critical currents from a noncollinear in-plane field) is described in [38] by its title (C-003, not read) and, with a different origin, in [39] (full text, C-001). It is not new in kind. See `04_references/ref_39.md`.

**Alternatives.** Joule heating (see C-05: not a source of polarity dependence), an Oersted field of the current (about 0.75 Oe for 4×10^10 A/m² in a 3 nm layer, estimated from H = Jt/2, small against the 10 Oe scale and odd in current), and a contribution of the Fe planar Hall signal to Rxy (B-08). None can reproduce the Fe-state-dependent pattern of Fig. 2(e) while keeping the polarity dependence of Fig. 2(f).

**Standard practice.** Switching claims normally give the fraction of the perpendicular magnetization switched, device-to-device repeats and the loop or pulse statistics (P-20, P-24). Here the switched signal is about 1.2% of the saturated AHE (0.016 Ω / 1.37 Ω) and about a third of the low-field step (0.016 / 0.05 Ω); the fraction is not stated. These are gaps in the characterization of the effect; the effect itself is shown.

**Strongest reading.** At zero field, with the Fe layer preset along one of four ⟨100⟩ axes, current pulses of up to ±40 mA reversibly change the Hall resistance of one Hall bar by 10 to 20 mΩ, with different thresholds for positive and negative pulses; this repeats over 4 to 6 pulse cycles. That is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e),(f); S7
- **Summary:** polarity-dependent thresholds at zero field are shown in loops and pulse trains on one device; the switched fraction is small and not stated.

### B-02: Deterministic switching for four Fe states

**Check.** Fig. 2(e) shows a loop for each of the four presets, and the pulse trains of Fig. 2(f) (Type I) and S7 (Types II to IV) show repeated two-state toggling. There is one loop per preset and one device, so "deterministic" rests on 4 to 6 cycles each (P-20). The loops of Types II and IV are irregular near the thresholds (a shoulder in Type II; a loop that does not close in Type IV), but both end states are clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** four presets give two-state switching in loops and pulse trains; one device.

### B-03: Threshold values and current densities

**Claim (verbatim).** "All switching curves display clear offsets, with the small switching current appearing at about ±30 mA, corresponding to a current density of 3.09×106 A/cm2, and the large switching current at about ±40 mA, corresponding to a current density of 4.13×106 A/cm2." (p. 7)

**Internal evidence.** The ratio of the current densities, 4.13/3.09 = 1.337, equals 40/30 = 1.333, so one geometric factor was used: 30 mA / 3.09×10^6 A/cm² = 9.71×10^-9 cm² = 0.97 μm², which is a width near 88 μm for all layers (11 nm) or near 320 μm for the 3 nm Pt alone. Width, thickness and the layers taken to carry the current are not stated, and the Fe and MCA layers shunt the current. In Fig. 2(e) the small-threshold transitions sit near 15 to 25 mA (±5 mA), not near 30 mA, and the large-threshold transitions near 35 to 40 mA at the edge of the ±40 mA window, so the large threshold may be partly cut off by the sweep range. The pulse tests show that 30 mA suffices for the small-threshold polarity and 40 mA is needed for the other (Fig. 2f, S7), so "about ±30 mA" is the pulse amplitude that works. On p. 12 the paper says ±30 mA is "higher than the small critical switching current", which does not fit a small current "at about ±30 mA".

**Standard practice.** A current density needs a stated cross-section and layer assumption (P-25, P-4); thresholds need a stated criterion (P-22).

**Strongest reading.** Thresholds of order 15 to 25 mA (small) and 35 to 40 mA (large); the pulse tests work at 30 and 40 mA. The densities carry an unstated geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e); p. 7; p. 12
- **Would settle it:** the Hall-bar dimensions, the layer assumption and a stated threshold criterion.
- **Summary:** pulse amplitudes of 30 and 40 mA work as stated; the "small current ≈ 30 mA" is not what the loops show, and J has no stated geometry.

### B-04: Tuning polarity and bias with the Fe state

**Claim (verbatim).** "By controlling the magnetization direction of the IMA layer, both the switching polarity and bias direction can be tuned." (Abstract)

**Internal evidence.** Fig. 2(e): four loops, one per quadrant (I [100], II [010], III [-100], IV [0-10]). Reading them (±5 mA): Type I counterclockwise with the small threshold on the negative side; II clockwise, same side; III clockwise with the small threshold on the positive side; IV counterclockwise, positive side. This matches the paper's stated rule: same polarity for I and IV (and II and III) with opposite bias; same bias for I and II (and III and IV) with opposite polarity (p. 7). The pulse trains agree: Type I switches for +40/−30 and ±40, Types III and IV for +30/−40 and ±40, Type II for −30/+40 and ±40 (Fig. 2f, S7). The four preset directions are at ±45° to the current, so the in-plane components of Fe along x and y change sign in the four combinations, which gives exactly this four-way pattern; a random domain state would not. The logic tables (Figs. 5, 6) apply it a second time on the same device and agree with it (checked row by row).

**Literature.** Related field-programmed behaviour is in [39] (full text, C-001), with an applied field (±0.6 kOe) in place of a preset ferromagnet.

**Alternatives.** A stray-field or domain effect specific to one preset would not follow the sign table over four states. Heating and the Oersted field do not depend on the Fe state.

**Standard practice.** One device, one loop per state (P-20); pulse repeats are given. The preset is made with an external field of 500 Oe, so the control is not electrical, which the paper states (p. 15).

**Strongest reading.** On one Hall bar, presetting Fe along the four ⟨100⟩ directions by a 500 Oe field gives four reproducible switching types that differ in polarity and in which current polarity has the small threshold. That is the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e),(f); S7; Fig. 5(a)
- **Summary:** four presets give four loop types that follow the stated sign rule, in loops, pulse trains and logic tables; one device.

### B-05: Loop shifts with a small applied field

**Check.** Fig. 2(b),(c): loops at ±5 and ±10 Oe along [010] and [100] shift in opposite directions for opposite fields, and the two axes give opposite trends. The loops are vertically offset for display. The Fe preset used is not stated. The shifts are visible as threshold changes of 10 mA or more. Supported as an observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** loops at ±5 and ±10 Oe shift in opposite directions; the Fe state is not stated.

### B-06: Pulse-train switching on Type I

**Check.** Fig. 2(f): levels of about ±8 mΩ (±1 mΩ); switching for ±40 mA (4 to 5 cycles) and for +40/−30 mA (4 cycles), no change for ±30 mA and +30/−40 mA, as stated. The pulse-number axis runs to 200; the traces after pulse 100 are flat. A repeated, sequence-based test on one Fe preset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the pulse-train result is as described for Type I.

### B-07: Reliability and reproducibility

**Claim (verbatim).** "confirming the reliability and reproducibility of the asymmetric switching behavior" (p. 8)

**Internal evidence.** Fig. 2(f) and S7 show 4 to 6 cycles per pulse condition on one device. There is no count of failures, no endurance run, no statistics over many pulses and no second device. In Fig. S7 the Rxy levels drift between types (about ±8 mΩ for II, +8/−4 mΩ for III, +4/−4.5 mΩ for IV) and in III the toggle at ±30 mA is not flat (about 1.5 mΩ).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** "Reliability" needs counts of switching events and failures over many pulses or devices (P-20, P-21).

**Strongest reading.** The behaviour repeated over a few cycles for each of the combinations shown, on one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f); S7
- **Would settle it:** an endurance run of 10^3 or more cycles with the error count, and a second device.
- **Summary:** 4 to 6 cycles on one device show repeatability, not reliability.

### B-08: Rxy as the MCA magnetization

**Claim (verbatim).** "The logic output states “0” and “1” are defined by the magnetization direction of the MCA layer, with upward magnetization corresponding to logic “1” and downward magnetization corresponding to logic “0”, as detected by the anomalous Hall resistance Rxy." (p. 11)

**Internal evidence.** The switched signal is about 16 mΩ peak to peak (Fig. 2f: ±8 mΩ ±1). The Fe planar Hall signal of the same device type is ±28 mΩ (Fig. 1d, ±2) and its low-field steps are about 0.05 Ω (Fig. 1c inset, ±0.02), so a change of the Fe state could give a signal of the same order. With the preset at 45° to the current the PHE is at an extremum and is insensitive to small rotations (a 10° rotation gives about 28 mΩ × (1 − cos 20°) ≈ 1.7 mΩ); a jump to another easy axis would give a larger step. The Discussion says no change of Fe was seen (B-09) and shows no data. The signal is about 1.2% of the saturated AHE, so only a small fraction of the layer switches, which is not discussed. The polarity pattern (Fig. 2e,f) follows SOT symmetry, which supports an MCA origin.

**Literature.** The separation of AHE and planar Hall contributions by harmonic and field-angle analysis is standard (Garello et al., C-007; abstract read) and thermoelectric terms in SOT Hall measurements are a known confound (Avci et al., C-008; abstract read). The paper cites neither.

**Alternatives.** Fe planar Hall contribution from a partial rotation or a domain change of the Fe layer; thermoelectric contributions (the 5 s delay before readout makes these unlikely); partial switching of MCA.

**Standard practice.** A pulse-then-field-sweep test or a repeat with the Fe layer at a PHE null direction would separate the terms (P-24).

**Strongest reading.** The Rxy toggling is most plausibly the AHE of a small switched fraction of the MCA layer; the Fe planar Hall contribution is not excluded by data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c),(d); Fig. 2(f); C-007; C-008
- **Would settle it:** Rxy after pulses with the Fe preset near a PHE null (current along ⟨100⟩), or a field sweep after pulses.
- **Summary:** the SOT pattern supports an MCA origin; the Fe planar Hall term is of similar size and is not excluded by data.

### B-09: No change of the Fe layer by pulses

**Claim (verbatim).** "In our devices, no detectable modification of the Fe magnetization is observed by pulsed currents" (p. 15)

**Internal evidence.** No data are shown. The remainder of the sentence gives an explanation (the thick MCA layer limits the spin current reaching the Fe). The Fe anisotropy fields are 120 and 298 Oe (A-03) and the Oersted field of the current is below 1 Oe, so a change by pulses is not expected, which makes the statement plausible. The statement bears on B-08 and on the non-volatility of the presets used in the logic.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** A null result that a reading depends on is shown (P-6).

**Strongest reading.** Unshown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15 (no data)
- **Would settle it:** Rxy or the PHE signal after a pulse sequence, with an in-plane field sweep.
- **Summary:** no data are shown for the stated null result; plausible from the anisotropy values.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-08 (for C-01 to C-05, E-01)
- Registry changes made in this phase: none
