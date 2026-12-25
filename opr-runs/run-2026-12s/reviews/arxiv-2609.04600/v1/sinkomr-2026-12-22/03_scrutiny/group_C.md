## Group C: Loop shift and mechanism

### C-01: loop-shift field and its slope

**Claim (verbatim).** "Heff is a linear function of I within the experimental uncertainty, with a slope (dHeff/dI) of zero for the symmetric geometry and of 0.20±0.03 (0.23±0.03) mT/mA for the left (right) cross" (p. 3; Fig. 2a,b)

**Internal evidence.** Fig. 2b values are at most about 0.4 mT. The loops in Fig. 2a have field points spaced about 4 mT and switch in one or two steps (the -1.5 mA loops are gradual), so an edge is located to about ±2 mT from the data shown. The symmetric points, quoted as zero slope, sit mostly at -0.1 to -0.2 mT rather than zero. No finer sweep, repeat count or loop-centre definition is given, although ±0.03 mT/mA is quoted.

**Literature.** The paper takes the method from Pai et al. (ref. 52), whose abstract describes a Hall-voltage technique for spin-orbit torque efficiency [C-015, abstract].

**Alternatives.** Field step, remanence drift, thermal stochasticity of single loops.

**Standard practice.** P-18, P-2, P-4.

**Strongest reading.** Fig. 2b shows monotonic trends of opposite sign in the two mirrored crosses, with scatter of about 0.1 mT and no comparable trend in the symmetric control. That supports a current-induced shift of a few tenths of a mT; it does not support the quoted ±0.03 mT/mA or an exactly zero symmetric offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Loops near both edges with field steps of 0.05 mT or less, many repeats, with statistical error bars on each shift.
- **Summary:** Opposite trends indicate a shift; its size and ±0.03 precision are not shown with 4 mT-spaced loops.

### C-02: Heff explains field-free switching

**Claim (verbatim).** "Such current-induced Heff explains the unnecessity of the in-plane assisting magnetic field during the SOT switching of the Fe3GaTe2/Pt device in the asymmetric geometries" (p. 3)

**Internal evidence.** The paper states nucleation-dominated switching needs a perpendicular effective field above the nucleation field (p. 3). Its Heff at 4 mA is at most 0.9 mT (p. 4), against Hc of 20-45 mT (Figs. 1f, 2c): a factor of 20 or more short unless Hc collapses (C-04).

**Literature.** Cited mechanism papers (refs. 37-40) were not read.

**Alternatives.** Oersted field of the bent current path (see C-03); thermally assisted domain-wall motion; either could act with small fields.

**Standard practice.** P-6.

**Strongest reading.** Some symmetry breaking tied to the current path enables partial switching.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01, C-04
- **Basis:** paper: pp. 3-4; Figs. 1f, 2c
- **Would settle it:** Coercive or depinning field measured under the same pulses used for switching.
- **Summary:** The quoted effective field is far below the measured coercivity.

### C-03: attribution to perpendicular spins

**Claim (verbatim).** "it is a trivial mechanism that current flow in the ferromagnet/Pt layers in the asymmetric geometries … additionally breaks the electric asymmetry transverse to the current and thus generates perpendicular spins" (p. 2)

**Internal evidence.** The geometry dependence shows that the current path matters. Nothing separates a z-polarized spin torque from the out-of-plane Oersted field of the same bent path, which has the same left/right sign reversal. Order-of-magnitude estimate: B = μ0 I/(2πr) with I = 3 mA, r = 1 μm is 0.6 mT, i.e. 0.2 mT/mA, the size of the measured slope; the real value depends on a geometry factor the paper does not compute, although it has a finite-element current model.

**Literature.** Asymmetric-geometry field-free switching in FGT/Pt was attributed to z spins by others [C-001], with a different geometry. Refs. 37-46 not read.

**Alternatives.** Oersted field; nothing in the paper excludes it.

**Standard practice.** P-6: compute Hz from the simulated current density; vary Pt thickness or use a non-spin-Hall overlayer.

**Strongest reading.** Symmetry breaking by the current path enables the effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c,d, 4a; C-001
- **Would settle it:** Biot-Savart Hz from the FEM current density, and a Cu (no spin Hall) control of the same shape.
- **Summary:** The role of the current path is shown; z spins are not separated from the Oersted field.

### C-04: coercivity lowered at 4 mA

**Claim (verbatim).** "This most likely suggests that Hc under the large pulsed current of 4 mA is substantially lowered as reported previously in Refs. 13 and 53" (p. 4)

**Internal evidence.** Fig. 2c shows the opposite direction for one polarity: Hc rises from about 25 mT to about 45 mT (symmetric) and 40 mT (left) at +1.5 mA, and to about 29 mT for both signs in the right cross. Both polarities are used for switching. The paper offers no measurement of Hc under 4 mA pulses.

**Literature.** Yun et al. saw a decrease with current, faster for one polarity [C-001]; Wang et al. report current-assisted Hc reduction in Co3Sn2S2 [C-014]. Neither measures this device.

**Alternatives.** Pulsed Joule heating at 4 mA (about 7 times the power at 1.5 mA) could lower Hc; unmeasured.

**Standard practice.** P-6.

**Strongest reading.** Heating or spin torque may lower Hc at higher current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001; C-014
- **Would settle it:** Hc or depinning field during 4 mA pulses in each geometry.
- **Summary:** The device's own DC data do not show Hc falling to the mT level.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
