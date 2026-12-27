# Group B: Thyristor switching characteristics

### B-01: Forward blocking and abrupt snapback

**Claim (verbatim).** "this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback" (Abstract, p. 1)

**Internal evidence.** S-shaped current-source I–V curves with a high-voltage blocking branch, a negative-differential-resistance branch and a low-voltage ON branch appear in Figs. 1d, 1g, 2a, 2c, 2f, 2h, 2i, 3a and 4b, at currents from nA to 100 µA, and box plots of VBO, VH and ΔV over many devices (Figs. 2d, 2e, 2g, 3e, 4c; about 5–20 points per box) show that the behaviour is reproducible across devices. The question raised under D-01/D-04/E-01 about shared ON branches in Figs. 2a, 2f and 3a does not touch this claim: Figs. 1d, 1g, 2c, 2h, 2i and 4b show distinct S-curves.

**Literature.** S-shaped I–V with snapback is the defining DC signature of a p-n-p-n thyristor under current drive; it is also produced by non-junction mechanisms, for example the bulk charge-order melting in an organic salt whose "voltage-current characteristics ... are essentially the same as those of a conventional thyristor" [C-005].

**Alternatives.** The observation itself (S-shaped I–V) stands; which mechanism produces it is judged under C-01 and B-07.

**Standard practice.** Current-source tracing of the S-curve is the usual way to see the NDR branch safely. Bias mode is stated (Methods p. 12).

**Strongest reading.** Devices on the PNPN lateral heterostructure reproducibly show forward blocking followed by snapback to a low-voltage branch under current drive.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 1g, 2c, 2d, 2h, 4b
- **Summary:** S-shaped blocking-snapback-ON curves appear in many panels and in device statistics.

### B-02: Bistability

**Claim (verbatim).** "this multijunction architecture exhibits thyristor-like nonlinear switching, including ... bistability" (Abstract, p. 1)

**Internal evidence.** All I–V data are taken with a current source (Methods p. 12). Under current drive an S-shaped curve is single-valued in current but not in voltage: its blocking branch and its ON branch, both of positive slope, cover a common voltage range, for example in Fig. 2c (blocking branch from 0 to ≈ 18.7 V at ≤ 0.1 µA, ON branch at ≈ 3.8 V up to 2 µA) and in Fig. 1g. Two states of positive differential resistance at one voltage are what bistability under voltage drive means, and their stability follows from the positive slopes by standard circuit reasoning; the measurement therefore shows the bistable characteristic, although switching between the two states under voltage drive is not shown. The only panel presented as hysteresis, Fig. 2i, shows a blocking branch (≈10 nA up to ≈50 V) and an NDR branch back to ≈2 V; in the log inset the two branches are the up-going blocking branch and the snapback branch of one S-curve, not a distinguishable forward and reverse sweep (B-09). No voltage-source sweep, load-line measurement or switching between two states at a fixed voltage is shown; under the rubric a missing optional control of this kind is a note, not a reason to lower the verdict. (Verdict changed in Phase 7 from Partially Supported, Major, after the defence pass; see `07_verification.md`.)

**Literature.** That an S-type NDR implies two stable operating points under voltage bias with a series load is standard thyristor theory (refs [18], [19], not opened in this run; unverified).

**Alternatives.** Any S-type NDR element (thermal, filamentary, charge-order [C-005]) is bistable under a suitable load; bistability as such does not discriminate the PNPN mechanism, but the claim here is only that the device is bistable.

**Standard practice.** P-24, P-25: a voltage-biased sweep through a load resistor showing jump-up at VBO and jump-down at VH, or two stable currents at one applied voltage.

**Strongest reading.** The devices show S-type NDR with blocking and ON branches of positive slope over a common voltage range, which is the bistable characteristic of a thyristor; switching between the states under voltage bias is not shown (a note).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** B-01
- **Basis:** paper: Fig. 2c; Fig. 1g; Methods p. 12 (current-source mode)
- **Would settle it:** a voltage-source sweep up and down through a series resistor, showing switching between the two states over a stated voltage window (optional).
- **Summary:** Blocking and ON branches of positive slope overlap in voltage, the bistable characteristic; voltage-driven switching between them is not shown.

### B-03: Electrical latching

**Claim (verbatim).** "this multijunction architecture exhibits thyristor-like nonlinear switching, including ... electrical latching" (Abstract, p. 1)

**Internal evidence.** Fig. 2c is the latching evidence: the inset timing shows the anode current forced at 0.2 µA from 4 to 8 ms, CG = 2 V from 4 to 6 ms, and a measurement window ≈ 6.2–7.8 ms after CG is removed; p. 7: "The device remains ON even after removing the CG, establishing successful latching." In Fig. 2c the three curves (CG = 0, 1, 2 V) coincide, with breakover at ≈ 0.1 µA and ≈ 18.7 V and ON branch at ≈ 3.8 V. A forced anode current of 0.2 µA exceeds this breakover current, so with a current source the device must sit on its ON branch whether or not CG was ever applied; the window measurement cannot distinguish latching from the CG = 0 S-curve. The Fig. 2c curves also extend to 2 µA, ten times the 0.2 µA pulse in the inset, so how the curves were obtained from the pulse scheme is unclear. Fig. 2h marks IL = 5 nA and IH = 3.2 nA on a single S-curve (B-08).

**Literature.** Latching in a thyristor means that, once triggered by the gate, the device stays on after the gate signal is removed while the anode is biased below the untriggered breakover voltage (refs [18], [19], not opened; unverified).

**Alternatives.** The ON state is forced by the current source (above). Nothing in the paper excludes this.

**Standard practice.** P-24: anode biased with a voltage source through a load at VAK < VBO(CG = 0); gate pulse applied; anode current monitored after the pulse, showing the device remains on above IL and turns off below IH.

**Strongest reading.** The devices hold a low-voltage ON branch when a current above the breakover current is forced, and show a gate-lowered breakover (D-01); gate-triggered latching below VBO(CG = 0) is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-01
- **Basis:** paper: Fig. 2c and inset; p. 7
- **Would settle it:** a voltage-biased gate-pulse test with a load resistor at VAK below VBO(CG = 0), with the anode current recorded after the pulse.
- **Summary:** The latching test forces a current above breakover with a current source, so the ON state after gate removal is not a test of latching.

### B-04: VBO ≈ 183 V and ΔV ≈ 175 V

**Claim (verbatim).** "The device exhibits a forward-blocking voltage of ~183 V ... a sharp forward-voltage drop of 175 V" (Abstract, p. 1)

**Internal evidence.** Fig. 1d, read at 300 dpi: breakover at 183 ± 2 V and ≈ 15 µA, ON branch at ≈ 5 ± 1 V, so ΔV ≈ 178 ± 3 V, consistent with the stated 175 V. The text (p. 4) calls 183 V the "(maximum)". The device statistics at CG = 0 V (Fig. 2d, about 20 devices) give VBO ≈ 45–86 V (median ≈ 68 V) and ΔV ≈ 19–66 V (median ≈ 46 V): the 183 V device lies more than twice above the largest value in the distribution, and the paper does not say whether it is part of it, what distinguishes it (channel length, layer number), or how many devices exceeded 100 V. Fig. 1d is "open gate"; Fig. 2d is "CG = 0 V", a different condition that the text sometimes treats as the same ("avalanche mechanism at zero bias", Fig. 1f caption). No open-gate distribution is given against which the 183 V device could be placed, and the conclusion (p. 10) generalises the value to "Such 2D LHS-based thyristors show VBO=183V", so the "(maximum)" of p. 4 is not carried into the abstract or the conclusion. No uncertainty or repeat sweep is given. The power at breakover is 183 V × 15 µA ≈ 2.7 mW (calculation).

**Literature.** None needed for the value itself.

**Alternatives.** At 183 V, current paths other than the PNPN channel need excluding (P-29): the Si+ substrate under 285 nm SiO2 (183 V / 285 nm ≈ 6.4 MV/cm if the substrate is at cathode potential; its state is not stated), surface leakage in ambient air, and contact-edge breakdown. The paper states none of these were checked. This bears on whether 183 V is the PNPN blocking voltage; it does not change the reading of the plot.

**Standard practice.** P-20, P-22: a headline single-device value is usually accompanied by its rank in the distribution and the device's geometry; P-3: repeat sweeps.

**Strongest reading.** One device reached a forward blocking voltage of ≈ 183 V with a ≈ 178 V snapback under open gate; across about 20 devices at CG = 0 V the blocking voltage is 45–86 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-01
- **Basis:** paper: Fig. 1d; Fig. 2d; p. 4
- **Would settle it:** the VBO distribution under open gate with the 183 V device placed in it, its channel geometry and layer number, and the substrate potential during the sweep.
- **Summary:** 183 V is a single-device maximum, more than twice the largest VBO in the paper's own CG = 0 device statistics (45–86 V).

### B-05: 183 V across 1.2 nm, critical field ~1 MV/cm

**Claim (verbatim).** "a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm, corresponding to a critical electric field of ~1 MV cm-1" (Abstract, p. 1)

**Internal evidence.** The field is computed on p. 5 as ECritical = VBO/WDepletion with WDepletion ≈ 1 µm "From the KPFM measurement" (lateral width of the J2 depletion region; data not shown, A-03). Recomputed: 183 V / 1 µm = 1.83 MV/cm; for the Fig. 2d median VBO of 68 V, 0.68 MV/cm. The thickness plays no part in this field: 183 V / 1.2 nm would be 1.5 × 10^9 V/cm. The abstract's wording ties the voltage to the thickness, which the paper's own calculation does not do; the arXiv listing abstract drops "across an active-material thickness of ~1.2 nm". Further, W is taken from a zero-bias KPFM measurement, but the depletion width at a reverse-biased junction grows with bias; VBO/W with the zero-bias W is an upper bound on the average field only if W does not expand, and the peak field of a non-uniform profile exceeds the average (for a triangular profile, by 2×). No uncertainty is given for W or E. With domains ≈ 2–3 µm wide (Fig. 1d inset), a depletion region that grows under 183 V could reach through a base (punch-through), which the paper does not consider.

**Literature.** None cited for the field estimate.

**Alternatives.** Punch-through of a base region at high bias (above); field redistribution into contacts.

**Standard practice.** P-3, P-4, P-15, P-17: the length over which the voltage drops should be stated with its uncertainty and the bias at which it was measured.

**Strongest reading.** If ~1 µm of the lateral J2 junction carries the whole 183 V, the average lateral field is ≈ 1.8 MV/cm, of order 1 MV/cm; the 1.2 nm thickness is the film thickness, not the length over which the field acts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-04, A-03
- **Basis:** paper: Abstract p. 1; p. 5; Fig. 1d inset
- **Would settle it:** KPFM or scanning-probe potential profiles across J2 at several reverse biases up to breakover, giving the length that carries the voltage.
- **Summary:** The field comes from a lateral ~1 µm width (183 V/1 µm ≈ 1.8 MV/cm), not the 1.2 nm thickness the abstract names; W is unshown and from zero bias.

### B-06: Ultralow holding voltage

**Claim (verbatim).** "a pronounced current surge and ultralow holding voltage" (Abstract, p. 1)

**Internal evidence.** VH ≈ 5 V in Fig. 1d; across devices at CG = 0 V, VH ≈ 17–28 V, median ≈ 23 V (Fig. 2d); dark ON-state voltages in Fig. 4d ≈ 31–37 V; Fig. 2a VH ≈ 19 V at CG = 0 falling to ≈ 5.6 V at CG = 8 V. No comparison value is given for "ultralow". The ON-state voltage of 19 V at 0.5 µA corresponds to ≈ 40 MΩ of series resistance (calculation), which suggests contact or access resistance dominates the ON state.

**Literature.** None cited.

**Alternatives.** Not applicable: the claim is a characterisation.

**Standard practice.** P-14: a qualifier in the abstract should match the distribution and name its benchmark.

**Strongest reading.** VH is much lower than VBO in the best device (≈ 5 V vs 183 V); across devices it is ≈ 17–28 V, and no benchmark makes this "ultralow". No conclusion of the paper rests on the adjective: dropping it or adding a benchmark leaves the switching results standing, so the severity is Minor (lowered from Major in Phase 7; see `07_verification.md`).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; Fig. 2d; Fig. 4d
- **Would settle it:** the VH distribution compared with a stated benchmark (for example, the VH of Si SCRs used for the same function).
- **Summary:** Measured VH is 17–28 V across devices at CG = 0; "ultralow" has no benchmark and does not match the statistics.

### B-07: Thyristor switching unlike single-junction diodes

**Claim (verbatim).** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching" (Abstract, p. 1)

**Internal evidence.** No single-junction (or two-junction) device of the same geometry measured in current-source mode to comparable voltage is shown; the diode is described only as rectifying (A-05, no data).

**Literature.** C-001 reports avalanche breakdown with unstable current in single-channel MoS2 FETs, so high-field avalanche events in TMD devices are not unique to multijunctions; whether they show snapback was not assessed here.

**Alternatives.** Snapback could arise in one junction or a contact region (avalanche plus heating or traps) rather than from regenerative PNPN feedback. The control that excludes this is the one the comparison names.

**Standard practice.** P-6: a single-junction and a single-domain device from the same crystal, swept identically.

**Strongest reading.** The comparison is asserted; its evidence is not in the material supplied.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-05, B-01
- **Basis:** paper: Abstract; p. 3
- **Would settle it:** current-source sweeps of single-junction and single-domain devices from the same crystals to ≥ 200 V.
- **Summary:** No single-junction control measured the same way is shown; supplementary material was not available.

### B-08: Latching current exceeds holding current

**Check.** Fig. 2h marks IL = 5 nA and IH = 3.2 nA as horizontal lines on one up-going current-source S-curve; the IH line meets its knee. No gate-removal trace (for IL) or decreasing-current trace (for IH, as described on p. 7) is shown, so the extraction cannot be followed (P-2, P-25). The values are as labelled; the ordering IL > IH is what is expected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-03
- **Basis:** paper: Fig. 2h; p. 7
- **Would settle it:** the gate-removal and decreasing-current traces from which IL and IH were read.
- **Summary:** IL and IH are marked on one S-curve; the measurements described for extracting them are not shown.

### B-09: Dual-sweep hysteresis at CG = 8 V

**Check.** Fig. 2i shows, on linear and log scales, a blocking branch at ≈ 10 nA up to ≈ 50 V and an NDR branch back to ≈ 2 V, then an ON branch to 0.5 µA: the shape of one current-source S-curve. A separate reverse sweep is not distinguishable, and no point shows IAK below the holding current with the device remaining on. The statement about IAK below IH is not visible in the figure (P-18).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-02
- **Basis:** paper: Fig. 2i; pp. 7–8
- **Would settle it:** forward and reverse sweeps plotted in distinct colours, with the current range below IH included.
- **Summary:** Fig. 2i shows a single S-curve; neither a distinct reverse sweep nor conduction below IH is visible.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate (after Phase 7: B-02 changed from Partially Supported to Supported)
- Claims that other groups depend on: B-01 (C, D, F, G), B-02, B-03 (G-03), B-04 (B-05)
- Registry changes made in this phase: none
