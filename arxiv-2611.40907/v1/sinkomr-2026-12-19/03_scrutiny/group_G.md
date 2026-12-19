# Group G: Comparison with an Al reference

### G-01: the Al reference degrades by 500 mK

**Claim (verbatim).** "In contrast, an Al-based reference circuit measured in the same cryostat shows substantial degradation by 500 mK." (Abstract; Sec. 6, p. 17)

**Internal evidence.** Fig. 7 shows the dressed resonance of the Al device clear at 50 and 100 mK (≈ −12 dB and ≈ −4 dB colour range), weaker and at a higher-power onset at 250 mK, and absent at 500 mK, where the frequency window and colour scale also differ from the other panels (7.282-7.286 GHz, −3.8 to −2.6 dB). Fig. S4 gives the 50 mK characterisation (shift 1.5 MHz; T1 = 14.8 µs, T2* = 6.3 µs). The text says the device is in the same cryostat. The claim is an observation about one device.

**Alternatives.** Differences between devices are in G-02.

**Standard practice.** More than one reference device or a repeat would be normal; one device was shown (P-20).

**Strongest reading.** One Al transmon circuit measured in the same cryostat loses its dispersive feature between 250 and 500 mK.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. S4
- **Summary:** shown in Fig. 7 for one device, with a changed window and scale in the 500 mK panel

### G-02: the Al result is consistent with the larger Nb gap

**Claim (verbatim).** "This behaviour is consistent with the larger superconducting energy gap of the Nb-based electrodes compared with Al." (Sec. 6, p. 18)

**Internal evidence.** The two devices differ in more than the junction gap: fabrication (NPL against Glasgow), readout resonator frequency (7.29 against 5.77 GHz), qubit frequency (4.215 against 8.755 GHz), punchout shift (1.5 against 1.8 MHz) and T1 (14.8 against ≈ 2 µs). The Nb device's resonator material is not stated (Q-13), the Al resonator is Al with T_c = 1.2 K, so at 500 mK (T/T_c = 0.42) its own quasiparticle-induced frequency shift and loss, which depend on the resonator film and not on the junction, can wash out a 1.5 MHz feature. Thermal qubit population at 500 mK is 0.40 for the Al qubit (4.215 GHz) and 0.30 for the Nb qubit (my calculation).

**Alternatives.** Resonator material and its kinetic inductance; qubit frequency and thermal population; coupling and linewidth; one chip against one chip. None is separated by a measurement.

**Strongest reading.** The Al circuit degrades at lower temperature than the Nb circuit; this is what a larger gap would give, and it is also what other differences between the two circuits would give.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Table 2, Fig. S4
- **Would settle it:** an Al-junction qubit with the same Nb resonator and layout, measured in the same cooldown
- **Summary:** consistent with the gap, but the devices differ in several other ways

## Group G summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01 (H-01, H-03)
- Registry changes made in this phase: none
