# Group B: Magnetic-field-driven phase and remanent bias

### B-01: Asymmetric regime, sensitive to the target junction

**Check.** Fig. 2(a,b) shows an I_SW modulation of about 3-13 nA on a larger baseline (read +-1 nA), and the Fig. 3 insets show similar relative modulation depth at V_BG = -7 V (about 2-6 nA) and 10 V (about 10-40 nA), which is what the stated regime predicts. The ratio I_SW^R/I_SW^T is not given. Note that "sensitive to the target junction" holds for the modulation amplitude; the measured offset is the sum of the target phase, minus the reference phase, plus the flux offset (carried to B-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Modulation depth in Figs. 2-3 fits the asymmetric regime; the ratio is not quoted.

### B-02: Period 460 uT is one flux quantum

**Check.** Phi_0 / 0.46 mT = 2.07e-15 Wb / 4.6e-4 T = 4.5 um^2. The loop in Fig. 1(a) (two wires a fraction of a micron to about a micron apart, a few microns long, scale bar 1 um) is read to enclose a few um^2, which is consistent within the reading uncertainty. The loop area is not stated, so the check is by eye. Fig. 2(a,b) shows about three periods across +-0.7 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 0.46 mT corresponds to about 4.5 um^2, consistent with the micrograph; area not stated.

### B-03: Phase offset evolves continuously between saturated values

**Internal evidence.** Fig. 2(c): about 28 points per sweep direction at 5 mT spacing (counted on a 400 dpi render in Phase 7); the fitted offset goes from about +1.2 pi (-40 mT) to about -1.2 pi (red) or -1.5 pi (blue) at +40 mT (read +-0.1 pi), passing through zero smoothly, and flattens beyond about |40-50| mT. Step sizes between neighbouring points are at most about 0.45 pi (blue branch, -15 to -10 mT), well below pi, so the 2 pi ambiguity of a phase measurement does not affect the continuity. Device 2 (Fig. S2a) shows the same type of curve (B-09). No error bars are drawn, and the scatter between neighbouring points is small compared with the excursion. **Literature.** [41] [C-002] reported abrupt switching in related devices, so the observation is different from that work (B-04). **Alternatives.** The claim is about the fitted offset, which is what Fig. 2(c) shows; the alternatives to its meaning are treated in B-06. The size depends on the cross-talk correction (B-10), and delta-phi_0 differs between Fig. 2(c) (about 2.4-2.6 pi) and Fig. 3 (about 2.1 pi) at the same setting (P-14); that does not affect "continuous". **Standard practice.** Both sweep directions are shown (P-6 partly met); the fit boundary uses one current polarity (B-06).

**Strongest reading.** The fitted offset of the interference pattern changes continuously and hysteretically with H_par between plateaus about 2.1-2.6 pi apart; this is what is written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); SM Fig. S2(a)
- **Summary:** Fig. 2(c) shows a smooth, hysteretic offset between plateaus; its amplitude differs between Figs. 2c and 3.

### B-04: Contrast with abrupt 0-pi transitions of [41]

**Check.** [41] [C-002] reports "an abrupt switch between pi and 0 phases within the superconducting window" and attributes it to "the discrete flipping of the EuS domains"; the paper's description is accurate. The two sets of observations are from different devices (a different EuS texture, here with a measurable spin-orbit contribution), so the contrast is between observations, not a contradiction. [41] also calibrates the magnet zero-flux offset with a non-magnetic loop on the same chip, which this paper does not report.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [41] reports abrupt switching attributed to domain flipping, as cited.

### B-05: Hysteresis and a remanent phase bias at zero field

**Internal evidence.** Fig. 2(c): at nominal H_par = 0 the branches sit at about +0.4 pi and -0.4 pi (read +-0.1 pi), a separation of about 0.8 pi; Fig. 1(b,c) separately shows hysteresis tied to the EuS. Device 2 (Fig. S2a) also shows two separated branches at zero field. **Alternatives.** Hysteresis of the superconducting magnet and of trapped flux in the leads acts through the out-of-plane component that remains after the cross-talk correction. At the full, uncorrected 1 degree a 0.18 mT branch gap (0.4 flux quantum) needs a hysteretic axial offset of about 10 mT; the plateau slopes of Fig. 2(c) bound the residual tilt to about 0.05 degree or less (B-06, B-10), which would need about 200 mT (0.184 mT / sin 0.05 degree), not a credible remanence (the magnet's remanence is not given in the paper; that judgement is mine, unverified). The EuS-linked scale of the hysteresis (switching near +-8 mT in Fig. 2c, abrupt changes near +-25 mT in Fig. 1) and the gate dependence (C-02) argue that the junction itself carries it; no non-magnetic control run on the same protocol is shown (P-6). **Strongest reading.** Two distinct phase branches exist at nominal zero applied field, set by field history, with a separation of about 0.8 pi in device 1; the EuS is the likely cause.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 1(b,c), SM Fig. S2(a)
- **Summary:** Two branches about 0.8 pi apart at zero field; magnet remanence is not excluded by a control.

### B-06: The shift is an anomalous Josephson phase of the target junction

**Claim (verbatim).** "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps." (Abstract 2; p. 2)

**Internal evidence.** The fitted offset of the loop's interference pattern depends on field history (Fig. 2c) and strongly on back-gate voltage (Fig. 3a), and the isolated target junction is nonreciprocal at zero field (Fig. 6). The loop measures phi_T - phi_R plus a flux offset, so a junction phase is one of several contributions.

**Literature.** Established phi_0 interferometry holds one junction fixed and checks that an apparent shift has the same sign on the positive and negative switching-current branch [C-006]; accounts for kinetic and geometric inductance [C-004]; and calibrates the magnet's zero-flux offset with a non-magnetic loop on the chip [C-002]. For a field along the wire, single-channel theory gives no phi_0 [C-001]; the paper itself needs a transverse exchange component (E-09), which its source places near coercivity [C-003], not at saturation where the phase here is largest.

**Alternatives.** (1) Cross-talk: 1 degree of tilt turns 80 mT of axial field into 1.4 mT, 3.0 flux quanta or about 6 pi, 2.3-2.9 times the observed excursion, so the correction, of unstated procedure and uncertainty (B-10), has to be accurate to a few percent. The paper's own Fig. 2(c) bounds what is left: beyond 40 mT the offset still drifts by only about 0.004 pi per mT (read: 1.26 pi at -40 mT to 1.38 pi at -65 mT; -1.19 pi at 40 mT to -1.30 pi at 70 mT, red branch), and attributing all of that drift to a residual tilt gives at most about 0.05 degree, or about 0.35 pi of the 2.4-2.6 pi excursion. A linear cross-talk ramp also cannot make the saturating, hysteretic shape of Fig. 2(c) or the factor-four gate dependence. (2) Magnet hysteresis acting through the residual tilt: bounded in the same way (B-05). (3) EuS stray flux through the loop: an axial dipole gives no perpendicular field in its own plane, but a wire some 100 nm off the loop plane gives at most a few tenths of a flux quantum by my order-of-magnitude estimate (moment about 1e-15 A m^2, loop 4.5 um^2; unverified, and [C-008] finds only minor stray field inside the wire); it would saturate with the magnetisation, like the data. (4) The reference junction: the back gate acts on both wires (p. 1) and its own field and gate response is not bounded. (5) Transparency or harmonic changes shift a one-polarity single-sinusoid fit (Fig. 2a,b show one polarity), and the diode asymmetry (Fig. 6) means the polarities differ. (6) Loop inductance [C-004]. For the junction: the hysteresis is tied to the EuS (Fig. 1); the amplitude changes by a factor of four with the back gate at fixed field, geometry and magnet (Fig. 3a), which (1)-(3) cannot do; device 2 shows the same sign (Fig. S2). The gate-independent part, about 0.5 pi at V_BG = -7.5 V, is where such artefacts could sit (a residual tilt of 0.05 degree would supply about 0.35 pi of it).

**Standard practice.** A non-magnetic control loop, both polarities and a field-angle scan are normal (P-6, P-23, P-24, P-25); none is shown.

**Strongest reading.** The interference pattern of this loop shifts hysteretically with the EuS history by about 2.1-2.6 pi between +-40 mT, with gate-tunable magnitude (about 0.5 pi to 2.1 pi), a property of the EuS-covered wire and its junction. That all of it is an anomalous phase of the junction's current-phase relation, and not partly a flux, reference-junction or fit artefact, rests on the gate dependence and has no direct control.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 3(a), Fig. 1(b,c); SM p. 9 (1 degree misalignment); C-001; C-002; C-003; C-004; C-006
- **Would settle it:** The same protocol on a loop of two non-magnetic junctions on the same chip and magnet, with phase from both current polarities and an angle scan of the field.
- **Summary:** Hysteretic gate-tunable shift is shown; attributing all of it to the junction's phi_0 has no control.

### B-07: Phase difference evolves continuously with excursion size

**Internal evidence.** Fig. 5(b), read +-0.03 pi: about 0.06 pi (1 mT), 0.01 pi (5 mT), 0.20 pi (10 mT), 0.31 pi (20 mT), 0.38 pi (30 mT), 0.42 pi (40 mT), 0.39 pi (50 mT), 0.41 pi (60 mT); error bars about +-0.03 pi. The rise is monotone within the error bars and saturates beyond about 30 mT, as a gradual reconfiguration of the magnetisation would. The protocol (negative excursion, return to zero, positive excursion without resaturation) is stated. **Alternatives.** The same magnet artefacts as B-05 would also vary with excursion; the saturation at about 30 mT near the scale of the EuS coercive field supports the EuS. **Strongest reading.** The zero-field offsets prepared by opposite excursions differ by an amount that rises from 0 to about 0.4 pi with excursion size and saturates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b)
- **Summary:** Fig. 5(b) rises to about 0.4 pi and saturates near 30 mT.

### B-08: Programmable remanent bias, operation as a Josephson phase battery

**Internal evidence.** Fig. 5 shows that field excursions set zero-field offsets that differ by up to about 0.4 pi. In the sense in which the cited work [20] uses the term, "a persistent phase bias" tuned by a field and read at zero field [C-011], this is a phase battery; each interference pattern is measured at zero field after return from the excursion, so the state persists at least for the duration of that sweep (the acquisition time is not stated). Not shown: retention over longer times, the absolute bias (only differences between preparations are measured), or use of the bias in a circuit. Fig. 2(c) gives a zero-field branch separation of about 0.8 pi against about 0.4 pi in Fig. 5(b); the protocols differ (full saturation against excursions up to 60 mT), so the difference is not a contradiction but is not explained (Q-6). **Alternatives.** As B-05/B-06, since the attribution to a junction phase carries over. **Standard practice.** Retention measurements and use of the bias are good to have, not needed for the claim as stated (P-27). **Strongest reading.** Two (and intermediate) zero-field phase states can be written by field excursions and read after return to zero.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b); C-011
- **Summary:** Field history sets zero-field phase offsets up to about 0.4 pi; retention and use are not shown.

### B-09: Device 2 reproduces the hysteretic continuous evolution

**Check.** SM Fig. S2(a): two branches that cross zero near -8 and +10 mT and separate at zero by about 0.8 pi (read +-0.1 pi); excursion between +-40 mT about 1.1 pi against about 2.4-2.6 pi in device 1, so the type of behaviour but not the magnitude is reproduced; blue branch rises again for H_par above 30 mT. No error bars, one measurement of each branch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** S2(a) shows the same type of loop in a second device with a smaller excursion.

### B-10: Cross-coupling is small and corrected

**Check.** SM p. 9: "approximately 1 degree out-of-plane misalignment" is corrected before the phase is extracted, with no procedure, calibration method or uncertainty. Recomputed: sin(1 degree) x 80 mT = 1.4 mT = 3.0 flux quanta, 2.3-2.9 times the observed excursion; so the correction is not small relative to the signal, and a 0.1 degree error in the angle corresponds to 0.6 pi in delta-phi_0. The plateau slopes of Fig. 2(c) (about 0.004 pi per mT, B-06) limit the residual to about 0.05 degree or less, about 0.35 pi over the sweep, so the correction cannot by itself produce the saturating hysteretic curve, but its size is not documented. The Fig. 3 error bars (phase fit and detection threshold) do not include it. The gate dependence is unaffected by a gate-independent angle error; the absolute size of delta-phi_0 and the 0.5 pi floor at low V_BG are affected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 9; Fig. 2(c); Fig. 3
- **Would settle it:** The calibration procedure for the angle and its uncertainty, with that uncertainty carried into delta-phi_0.
- **Summary:** A correction of about 3 flux quanta over the sweep is applied without a stated method or uncertainty.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-06, B-10 (C, E, F)
- Registry changes made in this phase: none
