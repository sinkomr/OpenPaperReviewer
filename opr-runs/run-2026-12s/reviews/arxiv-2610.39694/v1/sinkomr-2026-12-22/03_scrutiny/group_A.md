# Group A: Transport

### A-01: As-deposited supercurrent

**Claim (verbatim).** "In this device, a clear zero-resistance state is observed and the current range over which this state appears varies systematically with ∆Vg." (p. 3, Fig. 2a)

**Internal evidence.** Fig. 2a and 2e(i) show dV/dI = 0 within noise over about ±0.2 µA at ΔVg = 40 V, widening with gate voltage. **Literature.** Gate-tunable supercurrent in MoRe edge-contacted graphene is established [C-004]. **Alternatives.** A short through the leads would not be gate-tunable. **Standard practice.** Two- or four-probe wiring is not stated (P-8); the zero reading makes series lead resistance unlikely in the measured segment. **Strongest reading.** As written, for one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Map and cut show a gate-tunable zero-resistance region in the as-deposited device.

### A-02: Supercurrent after 150 °C

**Check.** Fig. 2b and 2e(ii) show a gate-tunable zero-resistance region at positive ΔVg. One device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b and 2e(ii) show it.

### A-03: Ic ordering

**Check.** Arrows read ≈ 0.21 and ≈ 0.14 µA (±0.02). It is a statement about these two devices only: junction widths and graphene layer number are not given, so it is not an effect of annealing by itself (see A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** True of the two devices shown (arrows near 0.21 and 0.14 µA); widths and layer number unknown.

### A-04: No zero resistance at 500 and 900 °C

**Check.** Fig. 2e(iii) has a zero-bias dip from ≈ 100 to ≈ 88 Ω; 2e(iv) is flat near 1120 Ω. Consistent with Fig. 3b(iii).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** Cuts show about 88 Ω minimum at 500 °C and about 1.1 kΩ at 900 °C.

### A-05: Transparency and its degradation

**Claim (verbatim).** "These results demonstrate that MoRe electrodes form transparent superconducting contacts to graphene without annealing and the transparency of the graphene/MoRe interface is degraded by post-annealing." (p. 3)

**Internal evidence.** Supercurrent in the as-deposited and 150 °C devices, none at 500 and 900 °C. No contact resistance, IcRN, excess current, interference pattern or junction width is given. Recomputed: with Ic = 0.21–0.42 µA (arrow to switching peaks) and RN ≈ 80 Ω, IcRN = 17–34 µV, about 0.014–0.028 of Δ/e if Δ = 1.76 kB × 8 K (Tc taken from [C-004], not measured here). The high-bias resistance changes only from ≈ 80 Ω (as-deposited) to ≈ 100 Ω at 500 °C, which by itself does not show a severely worse interface; at 900 °C it rises to about 1.1 kΩ, which does indicate a much worse contact or channel.

**Literature.** The ballistic demonstration in [C-004] used four-point measurements and Fabry–Pérot oscillations of Ic; neither ballisticity test appears here, although the section heading says "ballistic contacts".

**Alternatives.** Loss of supercurrent at 4.2 K can also come from a lower electrode Tc after annealing (none measured), oxidation in the ~0.2 Pa anneal (MoO2/MoOx seen at ≥ 700 °C), or damage to the channel, or device-to-device differences (one device per temperature; mono- or bilayer not assigned). Nothing excludes them.

**Standard practice.** P-7, P-8, P-9 not met.

**Strongest reading.** An as-deposited MoRe edge-contacted device carries a supercurrent at 4.2 K; the devices annealed at 500 and 900 °C do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-004
- **Would settle it:** Two-stage measurement of the same devices before and after annealing, with contact resistance, IcRN and electrode Tc.
- **Summary:** A supercurrent is shown and lost by 500 °C; transparency is never quantified and its cause is not isolated.

### A-06: 'Exclusively' as-deposited

**Claim (verbatim).** "we demonstrate that the highest contact transparency is exclusively achieved in the as-deposited state." (p. 2)

**Internal evidence.** Only Ic of two working devices of unstated width can be compared; the 150 °C device also reaches zero resistance and has the lower high-bias resistance (≈ 70 vs ≈ 80 Ω). **Alternatives.** Geometry and device variation. **Strongest reading.** The as-deposited device shown had the larger Ic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Width-normalised contact resistance on several devices per condition.
- **Summary:** No transparency measure and one unmatched device per condition; the 150 °C device also has a supercurrent.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
