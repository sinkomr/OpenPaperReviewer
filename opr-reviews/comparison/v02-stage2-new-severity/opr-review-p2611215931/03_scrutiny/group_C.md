# Group C: Anomalous phase under axial-field sweeps (Fig. 2)

### C-01: Flux period of 460 uT

**Check.** Fig. 2a,b (400 dpi) give a period of 0.48 +- 0.03 mT (a) and 0.46 +- 0.03 mT (b), matching 460 uT. The implied loop area is Phi_0/0.46 mT = 4.5 um^2, plausible for the loop of Fig. 1a (scale bar 1 um) though the area is not stated. A period of one flux quantum is standard for a two-junction loop.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The measured period matches the stated value; the loop area is not given for a cross-check.

### C-02: The phase offset evolves continuously between opposite saturated values

**Check.** Fig. 2c shows about 28 points per sweep at 5 mT steps; neighbouring points differ by at most about 0.3 pi (about 1 rad, re-measured from marker positions in Phase 7), so the evolution is continuous at the field resolution and the unwrapping of a total change of 2.5-2.65 pi (read from the plot) is unambiguous in practice. The two saturated plateaus (about +1.2 pi for negative field, -1.3 to -1.5 pi for positive field, +-0.05 pi) are visible; between sweeps they agree within about 0.1 pi (one symbol) at -50 to -65 mT but differ by 0.1-0.25 pi at +50 to +65 mT, where the blue branch turns back up, so the plateaus are not exactly flat or identical. What the figure does not show: error bars, the field-axis correction applied, or the sweep rate. The cross-talk correction affects the slope of the plateaus, not continuity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c shows a smooth, hysteretic evolution between two plateaus; its amplitude is treated in C-04 and E-01.

### C-03: Contrast with abrupt 0-pi transitions in [41]

**Check.** [41] (C-002, full text read) reports "an abrupt switch between pi and 0 phases within the superconducting window" and attributes it to "the discrete flipping of the EuS domains", so the citation is accurate. The contrast is between different devices: in [41] superconductivity exists only in a narrow window near the coercive field, whereas the present target junction is superconducting across +-110 mT, so the two experiments are in different regimes, which the sentence does not claim to compare further.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [41] reports what it is cited for; the devices differ in regime.

### C-04: A continuous, hysteretic anomalous phase shift under axial-field sweeps

**Claim (verbatim).** "we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps" (Abstract; p. 2)

**Internal evidence.** What is measured is the position of the interference pattern of a two-arm loop as a function of axial field, extracted by a sinusoidal fit (Fig. 2a-c) after a correction for a 1 degree field misalignment (SM p. 9). The pattern shifts by 2.5-2.65 pi between the saturated states, hysteretically; device 2 shows the same qualitative behaviour (Fig. S2a, about 1 pi). The paper reads the shift as the anomalous phase of the target junction. Order of magnitude: 1 degree of tilt gives a perpendicular component of 0.7 mT at 40 mT, i.e. 1.5 flux periods; over the 80 mT span of Fig. 2c this is about 1.4 mT, 3 periods or 19 rad, more than twice the measured excursion of about 8.5 rad. A 0.1 degree error in the angle therefore moves delta phi_0 by about 0.6 pi, as large as the signal at the low-excursion gate settings. The method for determining the angle is not given. The mismatch between Fig. 2a,b (raw H_perp axis, pattern shift between 40 and -25 mT of about 1.8 rad read from the plotted maxima) and Fig. 2c (corrected, about 0.84 rad modulo 2 pi for the same two fields) is consistent with the correction being large and applied only to Fig. 2c.

**Literature.** [20] (C-012, full text read) measured the same kind of continuous hysteretic phase offset in an InAs nanowire SQUID and excluded trapped-flux and vortex shifts by estimating the screening parameter (below 0.01) and by limiting the perpendicular field to 0.8 mT, noting abrupt phase jumps from trapped fluxons for perpendicular fields above about 3 mT. [41] (C-002) calibrated the zero-flux offset using a loop of two nonmagnetic junctions. [35] (C-010) reports that only a minor stray field penetrates the wire. [1]-[16] establish that phi_0 needs spin-orbit coupling and a Zeeman or exchange component perpendicular to the current's spin-orbit axis ([14], C-001: for a field along the wire axis, "only white and black regions are found", i.e. 0 or pi but no phi_0 in a single channel).

**Alternatives.** (1) Trapped Abrikosov vortices in the Al of the loop after each polarisation at +-200 mT: with a 1 degree tilt the perpendicular field is 3.5 mT, comparable to the roughly 3 mT above which [20] saw fluxon jumps (Al film of a different thickness, so only an order-of-magnitude comparison); vortices of opposite sign for opposite polarisation would mimic a history-dependent, field-odd shift. The near-coincidence of the two branches at large negative field argues against random trapping but not against a reproducible, sign-odd contribution; nothing in the paper tests it. A gate-independent loop flux (vortices, stray field or the tilt correction) would add the same amount to delta phi_0 at every gate setting, so it cannot produce the 1.6 pi change of delta phi_0 with V_BG (E-01) and is bounded by the smallest measured excursion (0.52 pi at V_BG = -7 V); that narrows alternative (1) to part of the absolute size and of the remanent difference, and leaves alternative (2) as the open one for the gate dependence. (2) The reference junction's own axial-field and back-gate response, which is unmeasured (the back gate is global). (3) The out-of-plane stray flux of the EuS: for an in-plane magnetised wire the stray field is mostly in the plane of the loop, and [35] reports it as minor, so this is low plausibility. (4) A non-SOC origin: the paper's own model gives |phi_0| of at most 0.12 pi (see G-07), more than ten times smaller than the measured excursion of 2.5 pi. (5) Symmetry: for a junction that is mirror-symmetric about its midplane, a purely axial exchange field cannot give phi_0 (reviewer's symmetry argument; consistent with [14]). A large phi_0 at the saturated plateaus therefore needs a transverse magnetisation component or a longitudinal asymmetry, neither of which is shown; [44] (C-003) attributes a transverse component to the multidomain state near coercivity, whereas the plateaus here are the saturated state.

**Standard practice.** A null interferometer made of two nonmagnetic junctions measured with the same polarisation protocol (P-6, P-23), a stated and uncertainty-bearing field-axis calibration (P-5), and an exclusion of trapped flux (P-22). None is shown.

**Strongest reading.** The interferometer's interference pattern shifts continuously and hysteretically with the target wire's magnetisation, by roughly 2-2.7 pi between saturated states, and this shift depends on gate voltage (E-01). That it is the anomalous phase of the target junction is the natural reading but is not established against loop-flux and reference-junction contributions, and its size is not accounted for by the proposed mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2a-c; SM p. 9 (cross-coupling correction); paper: Fig. 7c; C-001; C-002; C-010; C-012
- **Would settle it:** the same field-and-gate protocol on a loop of two nonmagnetic junctions, with the cross-coupling angle and its uncertainty stated.
- **Summary:** A reproducible hysteretic interference-pattern shift is shown; its attribution to a phi_0 of the target junction lacks controls and a mechanism of the right size.

### C-05: Remanent phase bias at zero field

**Claim (verbatim).** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias." (p. 2)

**Internal evidence.** Fig. 2c: the two branches at H = 0 read +0.40 pi (increasing-field branch) and -0.375 pi (decreasing-field branch), a separation of 0.78 +- 0.05 pi. Fig. 5b (End Matter), same V_BG and V_PG, gives a saturated remanent difference of 0.42 +- 0.03 pi (readings at H_D = 40-60 mT, error bars about +-0.03 pi), i.e. about half. At H = 0 the cross-talk correction does not enter (same field for both branches), so this discrepancy is not removed by the correction uncertainty of C-04; it may reflect different protocols or sessions, which the paper does not say. Device 2 (Fig. S2a) shows branches separated at zero field by about 0.8 pi (red +0.40 pi, blue -0.40 pi, measured on a 500 dpi render in Phase 7), as large as the Fig. 2c value and about twice the Fig. 5b value. The phase is defined only relative to an arbitrary common offset (Fig. 2 caption), so what is shown is a difference between two zero-field states, not an absolute bias.

**Literature.** [20] (C-012) reports a remanent, history-dependent phase offset (phi_int, total change about pi) in an InAs nanowire without a magnetic insulator, so the phenomenon is not specific to EuS.

**Alternatives.** Trapped flux (C-04, alternative 1) would also give a sign-odd remanent difference; the magnetic origin is likely but untested.

**Standard practice.** A repeat of the remanent difference with stated protocol, several cycles and error bars (P-3, P-14, P-18).

**Strongest reading.** Two reproducible zero-field states of the interferometer, differing in interference phase by 0.4-0.8 pi depending on the figure, are selected by the sign of the preceding field excursion.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2c; paper: Fig. 5b; paper: Fig. 2 caption; C-012
- **Would settle it:** repeated zero-field readouts after each polarisation, with the protocol stated, to show the size and repeatability of the remanent difference.
- **Summary:** Two history-selected zero-field states exist, but their separation differs by a factor of about two between Fig. 2c and Fig. 5b.

### C-06: Device 2 shows a continuous, hysteretic evolution

**Check.** Fig. S2a shows a hysteretic phi_0(H_par) for device 2 with separated branches at zero field, over a range of about +-0.9 pi (axis +-pi; the excursion read from the plot is about 1.1 pi, half that of device 1); one pair of sweeps, no error bars in panel a; the zero-field branch separation is about 0.8 pi (as in device 1, Fig. 2c), and the decreasing-field branch turns back up above 40 mT and crosses the red branch near +40 mT. Qualitative reproducibility is shown; quantitative agreement is not claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A second device shows the same qualitative hysteresis with about half the excursion.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05 (D, E, H)
- Registry changes made in this phase: none
