# Group D: Gate and slew-rate control

### D-01: Increasing CG lowers VBO, leaves snapback current unchanged, lowers VH

**Claim (verbatim).** "Increasing CG (i) lowers the snapback voltage (VBO), (ii) leaves the snapback current unaffected, and (iii) decreases the holding voltage (VH)." (p. 6)

**Internal evidence.** (i) VBO: Fig. 2a (one device) shows blocking branches ending at ≈ 54, 46, 37, 29, 23 V for CG = 0–8 V; Fig. 2e (device statistics, about 15–20 points per box) gives medians ≈ 27, 22, 17, 12 V for CG = 2, 4, 6, 8 V, and Fig. 2d gives a median ≈ 68 V at CG = 0 V. This part is established across devices. (ii) The breakover current in Fig. 2a is ≈ 0.02–0.025 µA for every CG, as stated. (iii) VH: Fig. 2a ON branches at 0.45 µA lie at 19.2, 15.8, 10.9, 7.6, 5.6 V (± 0.1 V); no device statistics for VH vs CG are shown. I compared these five ON branches with those of Fig. 2f (attributed to dIAK/dt = 1E-3 to 1E-1 µA/s) and the first five of Fig. 3a (attributed to RT–100 °C at CG = +2 V) at eight current levels from 0.45 to 0.04 µA, through the knee where voltage changes fastest. Corresponding curves agree within ≤ 0.21 V at every level (≤ 0.16 V at every level above 0.04 µA) (for example at 0.05 µA: 21.30/21.29/21.21 V for the first curve, 8.17/8.23/8.07 V for the fifth), about two pixels at the reading resolution, the width of a plotted line, while their blocking branches differ (VBO 54 vs 58 vs 61 V for the first curve). Three different control variables producing the same five ON-state curves to within 0.2 V is not what independent measurements give; at least two of the three attributions of these ON branches are not shown by independent data (see E-01).

**Literature.** Gate-current triggering lowers VBO in a thyristor (standard; [35], not opened).

**Alternatives.** For (i), CG is a metal contact on p2, so a positive CG drives gate current and forward-biases J3; this is ordinary cathode-gate triggering and is what the claim describes. Gate current values are not reported.

**Standard practice.** P-19, P-20, P-23: device statistics for each quantity reported, and panels that are independent measurements.

**Strongest reading.** Across devices, VBO falls with positive CG from a median of ≈ 68 V at 0 V to ≈ 12 V at 8 V, at a roughly constant breakover current in the device shown; the VH dependence rests on one panel whose ON branches are indistinguishable from those attributed to slew rate and to temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-01
- **Basis:** paper: Fig. 2a; Fig. 2d; Fig. 2e; Fig. 2f; Fig. 3a
- **Would settle it:** the raw data files for Figs. 2a, 2f and 3a with device identities, and VH statistics vs CG.
- **Summary:** VBO falling with CG is shown across devices; the VH trend rests on Fig. 2a, whose ON branches coincide within ≈ 0.2 V with Figs. 2f and 3a.

### D-02: CG-independent snapback current confirms space-charge-modulation snapback

**Check.** The constant breakover current in Fig. 2a is shown for one device. A fixed trigger current is expected for many S-type NDR mechanisms (a holding/trigger current set by transistor gains, by thermal runaway, or by a filament threshold), so its constancy does not single out collapse of the J2 space-charge region; nor is a "threshold current density" computed (device width not given).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-01
- **Basis:** paper: Fig. 2a; p. 7
- **Would settle it:** breakover current density vs device width and temperature, compared with a model prediction.
- **Summary:** A CG-independent trigger current is consistent with, but not specific to, the proposed space-charge mechanism.

### D-03: VH independent of CG once the gate trigger is removed

**Check.** Fig. 2c shows the three curves (CG = 0, 1, 2 V) coinciding, with VH ≈ 3.8 V. Since the measurement window follows removal of CG (inset), all three are measured at CG = 0, so the coincidence is expected; the observation as stated holds, and the attributed cause ("restored band-bending at J3") is untested but is the trivial expectation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** B-03
- **Basis:** paper: Fig. 2c and inset
- **Summary:** The three post-gate curves coincide, as they must when all are measured after CG returns to zero.

### D-04: VBO and VH decrease with increasing dIAK/dt

**Claim (verbatim).** "The dependence of the DC I-V characteristics on the current slew rate (dIAK/dt) of the 2D thyristor reveals that both VBO and VH decrease with increasing dIAK/dt (Fig. 2f)." (p. 7)

**Internal evidence.** VBO: Fig. 2g statistics (about 10 points per box) give medians ≈ 55, 41, 33, 25, 18 V for 1E-3 to 1E-1 µA/s, a clear decrease across devices. VH: Fig. 2f is the only VH evidence; its five ON branches coincide within ≤ 0.21 V with those of Fig. 2a (CG series) and Fig. 3a (temperature series), see D-01. The Fig. 2f inset gives ΔV ≈ 25 → 5.5 V; subtracting from the Fig. 2g medians gives VH ≈ 30, 21, 21, 16, 12.5 V, a decrease, but whether the inset and box plots come from the same devices is not stated. The inset ΔV values (25 V at 1E-3) also do not match the main panel's own ΔV (≈ 58 − 19 ≈ 39 V at 1E-3). The Fig. 2g caption "dt sec varying from 0.01s to 1s in steps of 0.5s" cannot produce the five slew-rate levels plotted (cosmetic).

**Literature.** Slew-rate dependence of breakdown in MoS2 FETs is attributed to the ionization of mid-gap defect states [C-001].

**Alternatives.** See D-05.

**Standard practice.** P-19, P-20.

**Strongest reading.** VBO falls with increasing current slew rate across devices; VH's dependence rests on a panel that is not an independent measurement and on an indirect inset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f; Fig. 2g; Fig. 2a; Fig. 3a; C-001
- **Would settle it:** raw data for Fig. 2f with device identity, and VH statistics vs dIAK/dt.
- **Summary:** VBO falling with slew rate is shown across devices; VH rests on Fig. 2f, whose ON branches coincide with Figs. 2a and 3a.

### D-05: Transient narrowing of the J2 depletion region explains the slew-rate effect

**Check.** At the slew rates used (1E-3 to 1E-1 µA/s) and a breakover current of ≈ 0.02 µA (Fig. 2f), the time to reach breakover is ≈ 0.02/1E-3 = 20 s down to 0.02/0.1 = 0.2 s (calculation). Depletion widths in a junction follow the bias on the scale of dielectric relaxation and carrier transit (far below a millisecond for any reasonable resistivity; an order-of-magnitude judgement), so a junction that "fails to maintain its steady state" over 0.2–20 s needs a slow process: trap charging (as C-001 concludes for MoS2), adsorbates in ambient air, or heating. None is tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-04
- **Basis:** paper: Fig. 2f, 2g; Methods p. 12; C-001
- **Would settle it:** VBO vs slew rate in vacuum and at several temperatures, or with a pulsed measurement spanning µs to s.
- **Summary:** The 0.2–20 s timescale points to slow processes such as traps, not transient depletion narrowing; no test distinguishes them.

### D-06: A lower dI/dt minimizes the voltage drop

**Check.** The preceding sentence (p. 7) says a higher injection rate gives "smaller ΔV ... and VH", and the Fig. 2f inset shows ΔV largest (≈ 25 V) at the lowest slew rate; the main panel shows VH largest (≈ 19 V) at the lowest slew rate. "A lower dI/dt minimizes voltage drop" is the opposite of both, whichever voltage drop is meant. No heating or long-term stability data are shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** D-04
- **Basis:** paper: p. 7; Fig. 2f and inset
- **Would settle it:** a corrected statement, and heating or stability data if the stability claim is kept.
- **Summary:** The paper's own inset and text show the largest voltage drop at the lowest dI/dt.

### D-07: Negative CG raises VBO and VH; photocurrent at J2 enhanced

**Check.** No data for CG < 0 V appear in the main text, for either the I–V or the photocurrent; supplementary material referred to on p. 12 was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** I–V and photocurrent maps at CG < 0 V.
- **Summary:** The negative-gate behaviour is stated without data in the material available.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01 (headline gate control)
- Registry changes made in this phase: none
