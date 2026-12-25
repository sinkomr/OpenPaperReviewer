# Group E: Comparison, novelty and significance

### E-01: Priority rests on the three-input count and an undemonstrated energy, since the paper's own table has an initialization-free 16-function gate.

**Claim (verbatim).** "we have developed the first initialization-free programmable SOT logic device that is capable of the complete set of 16 Boolean logic operations within a single device with only three inputs and ultralow power of < 1 fJ/bit" (Conclusion; Introduction)

**Internal evidence.** Fig. 5e lists [30] as initialization "none" with 16 functions and four inputs. The Conclusion's sentence includes "only three inputs", so [30] alone does not defeat it; the introduction's "we for the first time demonstrate an initialization-free ... programmable" device with 16 gates, which omits the input count, is too broad. What could be new is the three-input count, which depends on B-02, and the energy, which is not demonstrated (C-02).

**Literature.** [30] demonstrated initialization-free complete Boolean logic with an integrated bias-field line [C-001].

**Strongest reading.** A version of initialization-free 16-function logic with fewer counted inputs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5e; C-001
- **Would settle it:** A claim limited to what distinguishes this device from [30].
- **Summary:** [30] already had initialization-free 16-function logic; the remaining priority rests on the three-input count and an energy that was not demonstrated.

### E-02: A comparison table cannot establish priority, and it omits a cited two-device adder and an earlier majority-gate adder proposal.

**Claim (verbatim).** "As compared in Fig. 5e, the two-level three-device full adder is the first initialization-free spintronic full adder." (p. 5)

**Internal evidence.** The adder is a proposal with the encoding conflict of D-03. The table omits [26], cited in the reference list.

**Literature.** [26] reports a two-device full adder that needs an initializing current [C-003]; [C-006] proposes a current-driven majority-gate adder.

**Strongest reading.** Not found in my limited search: a built initialization-free spintronic full adder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-006
- **Would settle it:** A working design and a systematic comparison.
- **Summary:** A comparison table cannot establish priority, and it omits a cited two-device adder and an earlier majority-gate adder proposal.

### E-03: One element performs many functions, but no circuit-level comparison counts drivers, sensing or field generation.

**Claim (verbatim).** "Such programmable SOT logic devices can remarkably simplify the computing circuits compared to the traditional charge-based von Neumann architecture" (Conclusion)

**Internal evidence.** The sentence continues to "other spintronic logic proposals (see comparison in Fig. 5e)". Figs. 2-4 show one element taking many gate functions and Fig. 5e counts inputs and devices against other spintronic proposals; against CMOS there is only the schematic of Fig. 1a. The device needs bipolar two-level current drivers, encoding selection, a field source and Hall or junction sensing, none counted.

**Strongest reading.** A single element can replace some gate networks at the logic level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 2-4, 5e, Conclusion
- **Would settle it:** A circuit design with transistor count, area, delay and energy against CMOS.
- **Summary:** One element takes many gate functions, but no circuit comparison with CMOS counts drivers, sensing or field generation.

### E-04: The advantages are worded as potential; cascadability and scalability are untested.

**Claim (verbatim).** "Such logic devices are advantageous also for the potential of all-electrical operations, excellent cascadability, scalability, and integration compatibility with CMOS circuits and high-output MTJs." (Conclusion)

**Internal evidence.** All data are from one 5 µm Hall cross with an external field. Potential for all-electrical operation and material compatibility are reasonable; "excellent cascadability" and scalability have no result behind them.

**Strongest reading.** Potential for all-electrical operation and compatibility with CoFeB/MgO technology. The sentence says "for the potential of" (Conclusion), so a caveat that cascading and scaling are untested leaves it standing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Conclusion
- **Would settle it:** Two cascaded devices; scaled devices.
- **Summary:** Potential compatibility is reasonable; "excellent cascadability" and scalability are not tested or simulated.

### E-05: Too vague to test as written.

**Claim (verbatim).** "These results pave an intriguing way for the development of next-generation high-performance large-scale in-memory computing chips based on chirally asymmetric spin-orbit torque switching." (abstract; Conclusion)

**Internal evidence.** A test would need a stated performance target (error rate, density, energy, speed) and an array-level result.

**Strongest reading.** The work is one element-level demonstration that could motivate further study.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion
- **Would settle it:** Array-level results against stated targets.
- **Summary:** Too vague to test as written.

### E-06: The demonstrated truth tables do not need the asymmetry: symmetric thresholds below 2 mA give the same outputs.

**Claim (verbatim).** "These compact and scalable computing devices are enabled by the chirally asymmetric spin-orbit torque switching of a Ta/FeCoB bilayer with a significant perpendicular Dzyaloshinskii-Moriya interaction field." (abstract)

**Internal evidence.** The inputs sum to +4, -2 or -8 mA. A device with symmetric thresholds of ±1.5 mA, or anything below 2 mA, gives the identical output for every one of them; the offset that makes AND and OR comes from the unequal input values 2 and -4 mA. What the logic needs is polarity-set switching that reverses with H_x. The asymmetry fixes which input values work.

**Alternatives.** Ordinary field-assisted SOT switching with a symmetric window explains the logic.

**Standard practice.** No symmetric control device (P-5).

**Strongest reading.** The logic uses field-reversible SOT switching; this device's thresholds happen to be asymmetric and the chosen encoding suits them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 2-4
- **Would settle it:** The same truth tables, or their failure, on a device with symmetric thresholds.
- **Summary:** The demonstrated truth tables do not need the asymmetry: symmetric thresholds below 2 mA give the same outputs.

### E-07: A small loop shift is seen, but it is not shown to cause a 2.6-fold current asymmetry.

**Claim (verbatim).** "Such excellent programmability is enabled by the chirally asymmetric SOT switching due to the perpendicular effective magnetic field (H_DMI^z) arising from the interplay of the Dzyaloshinskii-Moriya interaction (DMI) and anisotropy fluctuations" (p. 1)

**Internal evidence.** At the operating field H_DMI^z is about 5 to 10 Oe (±3) against a coercivity of about 180 Oe, a few percent, while the switching currents differ by 3.1/1.2 = 2.6. No quantitative link is given. Anisotropy fluctuations are not measured.

**Literature.** [31] proposes the intralayer DMI mechanism and reports correlated asymmetry in several bilayers [C-002].

**Alternatives.** A field misalignment of 0.5 to 1 degree at 600 Oe gives a perpendicular component of 5 to 10 Oe, odd in H_x; the non-monotonic H_x dependence (peak near ±1200 Oe) argues against this being all of it. Geometry or heating effects tied to current polarity at the two-arm junction are not tested.

**Standard practice.** No alignment check, no loop shift against current, no control without DMI (P-13).

**Strongest reading.** An H_x-odd perpendicular loop shift of order 5-20 Oe exists with the sign matching the current asymmetry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1f; C-002
- **Would settle it:** Loop shift and switching thresholds with field angle calibrated, on a low-DMI control.
- **Summary:** A small loop shift is seen, but it is not shown to cause a 2.6-fold current asymmetry.

### E-08: Parts of the listed goal had been met before; the combination with low power and scalability had not been shown.

**Claim (verbatim).** "So far, this has remained a major challenge." (p. 1; abstract)

**Internal evidence.** "This" is all 16 functions in one device, initialization-free, low-power and scalable.

**Literature.** [30] had shown initialization-free complete logic [C-001]; [28] all 16 electrically with its own write sequence [C-009].

**Strongest reading.** Meeting all four properties together remains open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-009
- **Would settle it:** A table of prior work against the four properties.
- **Summary:** Parts of the listed goal had been met before; the combination with low power and scalability had not been shown.

## Group E summary

- Verdicts: 0 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
