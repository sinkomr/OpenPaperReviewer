# Phase 3: Group D, Phase and polarisation state

### D-01: fields phase-locked at π/2

**Claim (verbatim).** "With the two orthogonal fields intrinsically phase-locked at 𝜋⁄2 by the excitation geometry" (Abstract; p. 5)

**Internal evidence.** In Fig. 2a and 2b (0 V) E_Y has its minimum and maximum at 1.09 and 1.37 ps and E_XZ at 1.08 and 1.35 ps. Quadrature at about 1.8 THz would need an offset near 0.14 ps. Digitising all nine voltages gives a cross-correlation lag of 0 to 20 fs, correlation 0.96–0.995 at that lag, and an FFT phase within about 25° of zero from 1 to 2.5 THz (two independent digitisations). Fig. 3a–c and 3h are reproduced by the Fig. 2 traces only after advancing E_XZ by 0.16–0.18 ps. The two sets of panels disagree on the relative timing.

**Literature.** No source fixes a π/2 phase by geometry. [20] [C-003] attributes a temporal shift between the components to different relaxation dynamics, not to geometry.

**Alternatives.** A different time zero between the two polariser settings, or a shift applied in plotting one of the figures. The paper mentions neither. Which figure reflects the measurement cannot be decided from the paper.

**Standard practice.** Both components on one time base, with the polariser method calibrated (P-10). SI S4 and S5 show no E_Y–E_XZ phase. (Checklist P-5, P-10.)

**Strongest reading.** The two pulses have nearly the same shape and similar amplitude; their relative delay is not established.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–d against Fig. 2f, Fig. 3
- **Would settle it:** Raw E_Y(t) and E_XZ(t) on a common delay axis, with the delay-line settings.
- **Summary:** Fig. 2 traces are in phase; Fig. 3 uses the same pulses about 0.17 ps apart.

### D-02: phase stays near −π/2 at all voltages

**Claim (verbatim).** "The phase difference remains approximately −𝜋/2 across the entire voltage range, confirming that gating tunes the ellipticity while preserving the handedness of the emitted THz." (Fig. 2 caption, p. 9)

**Internal evidence.** Fig. 2f plots about 1.46π (equivalent to −0.54π). The waveforms of Fig. 2a–d, from which an FFT phase would follow, give about 0 at every voltage (D-01). The frequency or band at which the plotted phase was evaluated is not stated. The text on p. 9 says π/2, the caption −π/2.

**Literature.** None.

**Alternatives.** As D-01.

**Standard practice.** A phase spectrum with the analysis band. (Checklist P-5, P-10.)

**Strongest reading.** The plotted phase is constant with voltage, but does not follow from the plotted waveforms.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2a–d, 2f
- **Would settle it:** The phase spectra computed from the Fig. 2 data.
- **Summary:** The plotted waveforms do not have the plotted phase.

### D-03: equal amplitudes at +10 V

**Claim (verbatim).** "At a specific gate voltage of 10 V, the two orthogonal amplitudes become equal" (Introduction, p. 3; pp. 7, 10; Fig. 2 caption)

**Internal evidence.** Fig. 2f: ratio 1.16 (0 V), 1.08 (10 V), 0.87 (50 V). Linear interpolation puts unity near 24 V. No data exist between 10 and 50 V. Fig. 4b: S1 is still −0.07 at 10 V and crosses zero near 23 V.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Data between 10 and 50 V. (Checklist P-7.)

**Strongest reading.** The amplitudes are equal to within 8% at 10 V, as "approximately equalize" (p. 7) says; exact equality interpolates to about 24 V. The 8% imbalance changes χ by well under 1°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f, Fig. 4b
- **Would settle it:** A measurement near 25 V.
- **Summary:** Only approximately equal: the ratio is 1.08 at 10 V and crosses unity near 24 V.

### D-04: near-circular emission at +10 V

**Claim (verbatim).** "achieving near-circular polarization (𝜒 ≈ −42°) at +10 V" (Abstract)

**Internal evidence.** With the Fig. 2 traces as plotted at +10 V, the analytic-signal |S3| is below 0.1 (|χ| under 3°): linear polarisation near 45°, not circular. Fig. 4a instead follows from the Methods formula with the amplitudes and the 1.46π of Fig. 2f, and reads −40.7° at 10 V, not −42°. With that phase the formula cannot exceed |χ| = asin(0.99)/2 ≈ 41° at any amplitude ratio.

**Literature.** None.

**Alternatives.** As D-01. Also, one χ from two peak-to-peak values and one phase does not describe a broadband pulse.

**Standard practice.** Time-domain or frequency-resolved Stokes analysis with uncertainty (P-10). (Checklist P-10, P-2.)

**Strongest reading.** If the Fig. 3 timing is correct, χ is about −40° near 10–25 V; if the Fig. 2 timing is correct, the emission is nearly linear.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2a, 2b, 2f, 4a
- **Would settle it:** Common-time-base data, as for D-01.
- **Summary:** The plotted waveforms give nearly linear polarisation; the stated −42° also differs from Fig. 4a.

### D-05: χ at ±90 V

**Claim (verbatim).** "to vertically elongated elliptical polarization ( 𝜒 = −27° ) when gate voltage is − 90 V" (p. 12)

**Internal evidence.** Fig. 4a reads −28.7° at −90 V and −27.4° at +90 V; the text gives −27° and −25°. Fig. 4a also shows −35.5° at +50 V, while S3 = −0.982 in Fig. S5a and the Methods formula with ratio 0.87 give about −39.4°. Both figures depend on the phase disputed at D-01.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-7.)

**Strongest reading.** The Fig. 4a values, subject to D-01.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. S5a
- **Would settle it:** A table of χ at each voltage.
- **Summary:** Text differs from Fig. 4a by 1.7–2.4°; Fig. 4a differs from Fig. S5a by 4° at 50 V.

### D-06: tuning across the Poincaré sphere

**Claim (verbatim).** "enables the polarization tuning across the Poincaré sphere" (Abstract; p. 12)

**Internal evidence.** Even on Fig. 4, |χ| spans only about 27° to 41° with one handedness, a short arc near one pole (S3 from −0.82 to −0.99). On the Fig. 2 timing the states lie near the equator and their azimuth changes with the amplitude ratio. The text itself also says the points lie near the pole.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** State the covered range. (Checklist P-10.)

**Strongest reading.** The polarisation state of the emission changes with gate voltage over a limited arc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4c, Fig. 2e
- **Would settle it:** Measured Stokes parameters after D-01 is resolved.
- **Summary:** Only a limited arc is covered, and which arc depends on the disputed phase.

### D-07: electrical control of chirality

**Claim (verbatim).** "enabling electrical control of terahertz (THz) emission chirality" (Abstract)

**Internal evidence.** Handedness does not change at any voltage (p. 10 says so). What could be tuned is the degree of circularity, which requires a phase near quadrature. The Fig. 2 traces give |S3| ≤ 0.2 at all nine voltages, so that gating changes mainly the orientation of a nearly linear field.

**Literature.** None.

**Alternatives.** As D-01.

**Standard practice.** As D-04. (Checklist P-10.)

**Strongest reading.** Gate control of the E_Y/E_XZ ratio; control of chirality is not shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2a–d
- **Would settle it:** Common-time-base data at several voltages.
- **Summary:** The plotted waveforms carry little chirality at any voltage.

### D-08: polarisation axis does not rotate

**Claim (verbatim).** "The invariance of S₂ ≈ 0 across all voltages confirms that the polarization axis does not rotate with gating and only the ellipticity changes" (SI S6, p. 23)

**Internal evidence.** Fig. S5a shows S2 from −0.07 to −0.14, and Fig. 4b shows S1 from −0.54 to +0.57. The azimuth ψ = ½ atan2(S2, S1) is about 94° at −90 V, 112° at 0 V and −4° (176°) at +90 V: the major axis turns by about 80° (from near vertical to near horizontal), as Fig. 3 shows. S2 ≈ 0 only confines ψ to near 0° or 90°.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-7.)

**Strongest reading.** The major axis switches from near vertical to near horizontal as S1 changes sign, as the main text itself describes (p. 10).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5a, Fig. 4b, Fig. 3
- **Would settle it:** Plot ψ against voltage.
- **Summary:** The plotted S1 and S2 imply that the ellipse axis turns.

### D-09: degree of linear polarisation near zero

**Claim (verbatim).** "The near unity degree of circular polarization and near zero degree of linear polarization at +10 V independently confirm the ellipticity analysis presented in the main text." (SI S6, p. 23)

**Internal evidence.** Fig. S5b shows a degree of linear polarisation of 0.15 at 10 V (caption: ~0.1). Both degrees are functions of the same two amplitudes and one phase as χ, so they are not independent.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** An independent measurement, such as a rotating-analyser scan. (Checklist P-6, P-7.)

**Strongest reading.** The degree of circular polarisation computed from the same inputs is 0.99.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5b
- **Would settle it:** Polariser-angle scan at 10 V.
- **Summary:** 0.15 is not near zero, and the quantities are not independent.

### D-10: S1 zero crossing confirms the operating point

**Claim (verbatim).** "The zero crossing of S1 coincides with the ellipticity minimum, independently confirming that +10 V is the operating point of near-perfect circular THz emission." (p. 10)

**Internal evidence.** In Fig. 4b S1 is −0.07 at 10 V and +0.15 at 50 V; it crosses zero near 23 V. S1 is computed from the same amplitudes as χ.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Data near the crossing. (Checklist P-6, P-7.)

**Strongest reading.** 10 V is the sampled voltage with the largest |χ| on Fig. 4a, already within about 1° of the most that the plotted phase allows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** A finer voltage step from 0 to 50 V.
- **Summary:** S1 does not cross zero at 10 V, and the check is not independent.

### D-11: parametric loops show the control in real space

**Claim (verbatim).** "This panel-by-panel evolution constitutes a direct, real-space visualization of how Fermi pocket reshaping translates into macroscopic polarization control." (p. 10, Fig. 3)

**Internal evidence.** Panels 3a, b, c and h equal the Fig. 2 pulses with E_XZ advanced by 0.16–0.18 ps (median point-to-curve distance 0.02–0.045 field units, against 0.31–0.42 with no shift). No such shift is stated. The loops are open single-cycle trajectories, not ellipses.

**Literature.** None.

**Alternatives.** A stated or unstated time-zero correction.

**Standard practice.** State any delay correction and how it was measured (P-5). (Checklist P-5, P-10.)

**Strongest reading.** The loops show how amplitude changes alter a trajectory built with a 0.17 ps offset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3 against Fig. 2a–d
- **Would settle it:** The delay correction and its calibration.
- **Summary:** Fig. 3 contains a time offset absent from Fig. 2.

### D-12: handedness fixed over the sweep

**Claim (verbatim).** "the rotation direction of the polarization vector remains fixed, confirming that the handedness is preserved while the ellipticity is tuned electrically" (p. 10)

**Internal evidence.** Fig. 3 shows one sense at eight voltages. With the Fig. 2 timing |S3| is at most about 0.2 and near zero at some voltages, too small to establish a handedness from digitised curves.

**Literature.** None.

**Alternatives.** None that matters for this statement.

**Standard practice.** Nothing further needed. (Checklist P-10.)

**Strongest reading.** Fig. 3 as drawn has one sense of rotation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 2, Fig. 3
- **Would settle it:** As D-01.
- **Summary:** Depends on the disputed time offset.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 9 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
