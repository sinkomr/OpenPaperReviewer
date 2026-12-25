# Group B: Second-harmonic response

### B-01: Quadratic current dependence

**Claim (verbatim).** "all V 2ω signals display a quadratic dependence on I ω at 100 K and 300 K, which confirms the second-order nonlinear nature of the response." (p. 2, Fig. 2(a,b))

**Internal evidence.** Fig. 2(a) follows the fits well; Fig. 3(a,b) is close to linear in I^2.

**Literature.** Standard signature [C-011].

**Alternatives.** Joule-heating voltages are also quadratic in current, so this establishes second order, not origin.

**Standard practice.** Sample-2 traces show steps near 1 and 2 mA that are not discussed. (P-10)

**Strongest reading.** Second-order voltages at 100 and 300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a,b), 3(a,b)
- **Summary:** The traces are close to quadratic, with small steps in sample 2.

### B-02: NLHE in bulk EuTe4

**Claim (verbatim).** "Here, we report a NLHE in bulk EuTe4 single crystals" (Abstract)

**Internal evidence.** A transverse 2-omega voltage quadratic in current is measured on one device per current direction. V_abb depends weakly on frequency (Fig. S1(a)). Order of magnitude: with rho = 33 mOhm cm and the quoted 3.6 um/V, w d^2 is about 2.7e-12 m^3 (from V = 3.6 uV at 5 mA), e.g. w = 0.5 mm, d = 74 um, so E = I rho/(wd) = 45 V/m and V = 3.6e-6 x 45^2 x 5e-4 = 3.6 uV, consistent with a bulk crystal.

**Literature.** Symmetry allows the response [C-004]. Standard demonstrations use phase-sensitive detection and reversal of current and probes [C-011, C-012].

**Alternatives.** Thermoelectric: EuTe4 has a reported Seebeck coefficient of 550/400 uV/K at 300 K on heating/cooling [C-007], so a 2-omega temperature difference of about 6.5-9 mK (3.6 uV / 550 or 400 uV/K) between the Hall contacts would give 3.6 uV. Contact rectification and mixing of the longitudinal voltage through misalignment are also possible. Frequency independence does not exclude a fast thermal response.

**Standard practice.** No phase data, probe or current reversal, or thermal control (P-14, P-15); one device per direction (P-13). These matter because the symmetry-forbidden signals are large (B-07). (P-4, P-5, P-6, P-13, P-14, P-15)

**Strongest reading.** Second-order transverse voltages consistent with an NLHE are present in these devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, S1; C-007; C-011; C-012
- **Would settle it:** Reversal of current and voltage leads, the harmonic phase, and a measurement of the 2-omega temperature gradient, on a second device.
- **Summary:** A Hall-geometry second-harmonic voltage is shown; its separation from thermal and contact sources is not.

### B-03: Persists to 400 K

**Claim (verbatim).** "which persists up to 400 K" (Abstract)

**Internal evidence.** Fig. S2 shows a smooth quadratic V_abb at 400 K, about -0.9 uV at 5 mA.

**Literature.** No conflicting source.

**Alternatives.** Its origin carries the same open alternatives as B-02; the claim of persistence is about the signal.

**Standard practice.** 400 K is the measurement limit. (P-9)

**Strongest reading.** The Hall-geometry signal is present up to 400 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(c), S2
- **Summary:** A quadratic V_abb of about -0.9 uV is visible at 400 K.

### B-04: Symmetry constraints followed at 300 K

**Claim (verbatim).** "Crucially, the V 2ω components follow the symmetry constraints at 300 K." (p. 2, Fig. 2)

**Internal evidence.** Fig. 3: at 300 K warming |V_abb/V_bbb| is about 4.6 and |V_aaa/V_baa| about 2.3 (7.65/3.35).

**Literature.** Not applicable.

**Alternatives.** Leakage through misalignment (SI Eqs. S8, S9) can give residuals.

**Standard practice.** V_baa at 300 K warming is -0.8 uV in Fig. 2(b), rises to about +3 uV in Fig. 3(b) and is -3.35 uV in Fig. 3(d). (P-9, P-11)

**Strongest reading.** Allowed components exceed forbidden ones at 300 K, by a moderate factor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 3(a,b,d)
- **Would settle it:** Raw V_baa(I) with measurement frequency and sign convention stated.
- **Summary:** Allowed signals are larger, but by 2-5 and the V_baa value is inconsistent between figures.

### B-05: Magnitude relations over the whole cycle

**Claim (verbatim).** "Throughout the entire thermal cycle, the symmetry-dictated magnitude relations (|V 2ω abb | ≫ |V 2ω bbb | and |V 2ω aaa | ≫ |V 2ω baa |) are preserved in principle." (p. 3)

**Internal evidence.** Fig. 3(c) at 200 K: V_abb +0.92 / V_bbb -2.35 uV (warming), -1.15 / -1.9 (cooling). Fig. 2(a) at 100 K: V_bbb -15 against V_abb +28. Figs. 2(b,d) and S1(c,d) (13.7 Hz, warming): at 100 K V_baa -5.0 against V_aaa -1.7 uV, and at 140 K -9.2 against -7.8. (The Fig. 2 caption factor 0.2 would give V_aaa about -8 at 100 K; Figs. 2(d) and S1(c) do not agree with it.)

**Literature.** Not applicable.

**Alternatives.** Part of this is V_abb crossing zero near 200 K, but the 100 K ratios are far from any crossing.

**Standard practice.** Forbidden signals this large need a quantitative account. (P-7, P-9)

**Strongest reading.** The inequality holds near 300 K and above, not throughout.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(a,b,d), 3(c), S1(c,d)
- **Would settle it:** A table of allowed and forbidden components at all temperatures with a misalignment model.
- **Summary:** At 200 K the forbidden V_bbb exceeds the allowed V_abb; in Fig. S1 the forbidden V_baa exceeds the allowed V_aaa at 100 and 140 K.

### B-06: Origin of forbidden signals

**Claim (verbatim).** "The residual symmetry-forbidden signals (e.g., V 2ω bbb and V 2ω baa) likely originate from slight contact misalignments or CDW domains." (p. 2; SI Note 1)

**Internal evidence.** Eqs. S8-S9 give leakage proportional to an angle times an unmeasured chi_bba combination; no angle or fit is given.

**Literature.** Not applicable.

**Alternatives.** Thermoelectric or contact voltages also appear in forbidden channels.

**Standard practice.** An angle estimate from the linear off-diagonal voltage is the usual check. Domains of a single mm2 phase with in-plane polar axis flipped cancel rather than create forbidden elements; rotated domains could. (P-5)

**Strongest reading.** Misalignment or domains are possible contributors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. S8-S9, Figs. 2(a), 3(c)
- **Would settle it:** Angle-dependent (multi-terminal disc) measurement of the 2-omega tensor.
- **Summary:** No misalignment angle is estimated, and the forbidden signals are not small.

### B-07: Consistency across frequencies

**Claim (verbatim).** "Furthermore, while the nonlinear signals exhibit some variation with frequency, their temperature-dependent behavior remains consistent across different frequencies" (p. 3, SI Note 4)

**Internal evidence.** Fig. S1(a): V_abb nearly frequency independent. Fig. S1(d): V_baa warming at 300 K about -3.4, -0.9, -0.4 uV at 13.7, 137.7, 537.7 Hz. Fig. S1(c): V_aaa varies about two-fold, not monotonically.

**Literature.** Not applicable.

**Alternatives.** Capacitive or thermal time constants.

**Standard practice.** Measurement frequency of Figs. 2-4 is not stated. (P-5, P-11)

**Strongest reading.** V_abb, and to a lesser degree V_bbb, keep their temperature dependence across frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Would settle it:** Frequency and phase for every panel.
- **Summary:** True for V_abb; V_baa at 300 K changes about 8-fold and V_aaa about 2-fold.

### B-08: Artefacts ruled out

**Claim (verbatim).** "This rules out artifacts such as thermal effects and parasitic capacitive coupling." (p. 3)

**Internal evidence.** Only frequency sweeps. SI Note 4 itself attributes V_aaa frequency dependence to capacitance and a 2-omega thermoelectric voltage.

**Literature.** EuTe4 has a very large Seebeck coefficient, hysteretic between heating and cooling [C-007].

**Alternatives.** A Joule-heating gradient that follows the drive (thermal time short against the period) is frequency independent. The statement that transverse voltage is largely unaffected by longitudinal gradients is not shown; asymmetric contacts or crystal shape give transverse gradients.

**Standard practice.** No thermometry, phase, or comparison with a heater-driven gradient. (P-5, P-15)

**Strongest reading.** Strong capacitive coupling in V_abb between 14 Hz and 1.4 kHz is unlikely; thermal voltages are not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Note 4; C-007
- **Would settle it:** Quantify the gradient (on-chip thermometry) and multiply by the measured Seebeck tensor.
- **Summary:** Weak frequency dependence of one channel does not exclude thermoelectric voltages.

### B-09: Sign reversal of V_abb

**Check.** Fig. 2(c) gives +4.7 uV at 180 K and negative values from 220 K on warming; Figs. 3(c) and S1(a) agree. V_aaa stays negative in the warming data from 100 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2(c), 3(c), S1(a)
- **Summary:** Visible in three figures on warming.

### B-10: Meaning of the sign change

**Claim (verbatim).** "This sign change suggests a temperature-driven reorientation of the polarization direction in certain layers [see Fig. 1(a)] or the evolution of intra- and interlayer domains" (p. 3)

**Internal evidence.** No diffraction or SHG on these devices.

**Literature.** Dong et al. [C-010] model thermally driven redistribution among layer configurations; this is theory and does not compute the Hall sign. [39], [40] were not opened.

**Alternatives.** Competing contributions with different temperature dependence (the paper scaling form itself allows a sign change between intercept and slope terms; Du et al. also note competition can change sign [C-001]).

**Standard practice.** Not tested. (P-5)

**Strongest reading.** One candidate explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-010
- **Would settle it:** Temperature-dependent SHG phase or diffraction on the measured crystal.
- **Summary:** No structural measurement links the sign change to reorientation.

### B-11: Cause of low-temperature deviation

**Claim (verbatim).** "This deviation is likely attributable to capacitive effects induced by Schottky barriers or a drastic increase in contact resistance (Rc), which exhibits a pronounced current dependence at low temperatures" (p. 3, SI Note 6)

**Internal evidence.** Fig. S3(c): strong current dependence at 3 and 20 K. At 40-80 K it is flat or changes by about 2% while V_abb(I) is not quadratic.

**Literature.** Not applicable.

**Alternatives.** Nonlinear bulk conduction or self-heating in a semiconductor.

**Standard practice.** The measurement is two-terminal and cannot separate contacts from sample (P-16); no phase data for a capacitive origin. (P-16)

**Strongest reading.** Contact non-ohmicity probably matters at the lowest temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** Four-terminal I-V and three-terminal contact measurements with phase.
- **Summary:** Plausible at 3-20 K; at 40-80 K the resistance is nearly current independent.

### B-12: Ohmic contacts above 100 K

**Claim (verbatim).** "at higher temperatures (≥ 100 K) [Fig. S3(d)], the Rc is significantly lower (around 150 Ω) and becomes basically independent of the applied current, confirming the presence of good Ohmic contacts." (SI Note 6)

**Internal evidence.** Fig. S3(d) is flat above 100 K. SI Note 3 defines Rc as LI5650 output voltage over measured current with a 1 kOhm series resistor in the circuit; that ratio cannot be below 1 kOhm unless the resistor is subtracted, which is not stated.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** It also includes sample resistance; measured only on the a-direction device as labelled, while the deviation is shown for V_abb (b direction). (P-16)

**Strongest reading.** The two-terminal resistance is current independent above 100 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Note 3, Fig. S3(d)
- **Would settle it:** State the circuit and subtraction; report contact resistance for both devices.
- **Summary:** Current independence is shown; the 150 Ohm value is unexplained with a 1 kOhm series resistor.

### B-13: Response on cooling at high temperature

**Check.** Fig. S4(a,b) shows quadratic traces from 100 to 380 K on cooling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4(a,b)
- **Summary:** Quadratic fits follow the cooling data.

### B-14: Low-temperature cooling behaviour

**Claim (verbatim).** "upon cooling below 100 K, the nonlinear response again deviates from the typical quadratic scaling" (SI Note 7)

**Internal evidence.** The five V_abb(I) curves in Fig. S4(c) (cooling, 3-80 K) and Fig. S3(a) (warming, 3-80 K) coincide, including the irregular 3 K trace. One linear map of page coordinates fits all five vector curves with rms residuals of about 0.04-0.16 pt, at most about 0.15% of the plotted range.

**Literature.** Not applicable.

**Alternatives.** Two sweeps of one sample would not repeat noise this closely. The cooling V_aaa curves of Fig. S4(d) are not repeated elsewhere and also depart from a quadratic form, so the statement holds for that channel.

**Standard practice.** Separate measurements should show separate data (P-12). (P-12)

**Strongest reading.** On cooling, V_aaa deviates from quadratic below 100 K (Fig. S4(d)). Low-temperature V_abb is shown once; which branch it is cannot be told.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S3(a), S4(c,d), SI Note 6
- **Would settle it:** The raw files for both sweeps, or a corrected panel.
- **Summary:** Cooling V_aaa deviates as stated, but the cooling V_abb curves match those shown for warming point for point.

## Group B summary

- Verdicts: 4 Supported, 6 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
