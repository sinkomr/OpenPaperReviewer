# Group C: second-harmonic transport

### C-01: gate dependence and hysteresis of the 2ω Hall voltage

**Check.** Fig. 3a shows hysteretic V2ω_xy(Vt) at Vb = 0 with sign changes near -0.43 and -0.65 V and a maximum of 20 µV; the 10 nA excitation is stated. The 0.22 V offset agrees with Fig. S7d. The neutrality point at Vb = 0 does not agree with Figs. 1f, g (about -1.0 to -1.35 V), so a different cooldown, contact set or history is likely and is not stated (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The hysteretic second-harmonic signal is directly shown.

### C-02: intrinsic second-order nature

**Claim (verbatim).** "the observed quadratic dependence … together with the same magnitude yet opposite sign when the source/drain configuration and the detection probes exchanges simultaneously, confirm the intrinsic second-order nonlinear nature" (p. 5)

**Internal evidence.** Fig. 3b shows V2ω linear in (Vω_xx)² for both configurations and odd under exchange; the magnitudes are about 22 and 19 µV at the largest drive. The drive frequency is fixed at 17.777 Hz; no frequency series, contact I-V, two-terminal contact resistances or phase data are shown. The device is read near neutrality where Rxx reaches tens of kΩ (Figs. 3c, e).

**Literature.** Published nonlinear Hall measurements are checked for independence of the drive frequency [C-005].

**Alternatives.** A rectifying contact or junction also gives a quadratic signal that changes sign when source, drain and probes are exchanged; capacitive coupling gives frequency-dependent second harmonics. The sharp gate localization near neutrality does not separate these.

**Standard practice.** Frequency independence, contact linearity, longitudinal 2ω signal (P-11).

**Strongest reading.** A second-order (quadratic, reversible) transverse response is observed. "Intrinsic", in the sense of excluding extrinsic circuit or contact origins, is not shown; it is also not the Hall-physics sense, since skew scattering (C-08) is conventionally extrinsic [C-005].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 15; C-005
- **Would settle it:** V2ω at several frequencies over at least a decade, plus contact I-V curves at the same gate voltages.
- **Summary:** Quadratic and odd behaviour is shown; contact and capacitive artefacts are not excluded.

### C-03: switchable nonlinear Hall response

**Claim (verbatim).** "we demonstrate a ferroelectric-switchable nonlinear Hall effect" (Abstract)

**Internal evidence.** Fig. 3c: pulses toggle the 2ω voltage between about 0 and 15-30 µV, with Rxx between about 0 and 90 kΩ, reproducibly over many pulses; Fig. 3a shows the corresponding offset curves.

**Literature.** Hysteretic longitudinal and nonlinear Hall responses from polarization switching were reported in TDBG [C-004, preprint], and stacking- or ferroelectric-switched nonlinear Hall responses in WTe2 systems [C-014, C-010]. The claim is not new in kind, and is not stated as a priority claim.

**Alternatives.** Contact artefacts would switch together with the carrier density; this affects the physical label (C-02), not the switching of the measured signal.

**Standard practice.** Adequate for switching (P-3).

**Strongest reading.** As written, with "nonlinear Hall" naming the transverse 2ω signal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, c
- **Summary:** The second-harmonic Hall voltage is toggled repeatably by gate pulses.

### C-04: random jumps and domain dynamics

**Check.** The jumps in Fig. 3c are tentatively ("may") assigned to domain dynamics; no test separates them from contact or charge noise, and the further suggestion that 2ω transport probes domain-wall dynamics is not demonstrated (P-3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Correlate the jumps with an independent domain probe or a non-ferroelectric control device.
- **Summary:** The origin of the jumps is not tested.

### C-05: fatigue resistance

**Claim (verbatim).** "The switching properties remains unchanged after switching for more than 1300 times, showing a good fatigue resistance (Fig. 3d)." (p. 5; the abstract says "outstanding")

**Internal evidence.** Fig. 3d shows on values scattered over about 10-25 µV and off values near zero out to about 1300 cycles, with no visible drift. Pulse parameters and temperature are not stated for the series.

**Literature.** Published sliding-ferroelectric endurance is far longer: above 1e11 cycles in bilayer BN [C-002] and no substantial fatigue after 1e6 cycles in 3R-MoS2 [C-009] (abstracts).

**Alternatives.** Not applicable.

**Standard practice.** One device (P-7).

**Strongest reading.** No degradation over about 1300 cycles. "Outstanding" is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-002
- **Would settle it:** Extend cycling by several decades, or drop "outstanding".
- **Summary:** 1300 cycles is stable but many decades short of reported endurance.

### C-06: retention

**Check.** Fig. 3e runs to about 7.0 h with Rxx near 82 kΩ and V2ω near 10-11 µV in the on state and both near zero in the off state. "More than 7 hours" matches the end of the axis; the temperature is 1.7 K (p. 2). This is nonvolatility over that window, not a retention lifetime.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Both states stay distinct for the whole record.

### C-07: switching is a carrier-density offset

**Claim (verbatim).** "the ferroelectric switching of 𝑉𝑥𝑦 2𝜔 is attributed to the shift of carrier density instead of a change in symmetry" (p. 6)

**Internal evidence.** The two branches of Fig. 3a are offset by 0.22 V with the same lineshape sequence; their maxima differ (about 20 and 13 µV), so they are not identical after shifting. A top-gate offset changes D as well as n (p. 2 formulas), which the paper does not separate.

**Literature.** Not needed.

**Alternatives.** The amplitude difference may be from D, drift or noise.

**Standard practice.** Overlay after shifting, or (n, D) maps for both states (P-3).

**Strongest reading.** Switching mainly offsets the gate voltage, hence n and D, of an otherwise similar response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The hysteresis is essentially a gate-voltage offset.

### C-08: chiral scattering

**Claim (verbatim).** "attributed to the chiral scattering induced by Berry curvature" (Abstract)

**Internal evidence.** No scaling of the response with conductivity, no temperature dependence, no angle or symmetry analysis. The main text (p. 5) says that a Berry curvature dipole could also produce the effect if strain breaks C3, and does not test either.

**Literature.** Skew scattering and the Berry curvature dipole scale differently with impurity concentration [C-003]; scaling laws are the usual separation [C-005]. In TDBG, a Berry-curvature-dipole response was reported, with scaling used to separate skew scattering [C-004]; a study of AB-BA TDBG reports both regimes [C-011]. The cited twisted-bilayer-graphene work [C-012] could not be read.

**Alternatives.** Berry curvature dipole, side jump, contact rectification. Authors' best reply: with C3 symmetry the dipole vanishes, leaving chiral scattering; but the text itself allows strain to break C3 (p. 5), dipole responses are reported in TDBG [C-004, C-011], and the device's symmetry was not measured.

**Standard practice.** Temperature- or disorder-tuned scaling V2ω/V² against σ² (P-12).

**Strongest reading.** A second-order Hall signal of undetermined mechanism, for which chiral skew scattering is one allowed candidate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 5-6; C-003; C-004
- **Would settle it:** Scaling of E2ω/E² with σ² across temperature at fixed n and D, with angle-resolved measurement for the dipole term.
- **Summary:** No measurement selects chiral scattering over the Berry curvature dipole the text also allows.

### C-09: mechanisms allowed by theory

**Check.** The statement that skew scattering and side jumps, or with C3 breaking a Berry curvature dipole, can give the response matches the theory sources opened [C-003, C-005] and TDBG reports [C-004, C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-004
- **Summary:** Standard theory.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-07, C-08
- Registry changes made in this phase: none
