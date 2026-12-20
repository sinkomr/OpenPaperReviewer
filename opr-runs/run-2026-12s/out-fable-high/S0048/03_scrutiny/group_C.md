# Phase 3, Group C: Electrical transport and photoconductivity

Values read from Fig. 4 and Fig. S7 as listed in `00_extraction.md`. k = 8.617 × 10⁻⁵ eV K⁻¹.

### C-01: Resistance rises on cooling

**Check.** Fig. 4(a) shows the resistance rising from 2.5 MΩ at 270 K to 13.6 MΩ at 4 K: dR/dT is negative throughout, which is all the sentence claims. The cited work likewise reports that "dρ/dT is negative and CrPS4 single crystal shows a semiconducting behavior" [C-004]. The size of the rise is far smaller than in that work; this is taken up under C-03 and C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted resistance increases monotonically on cooling, as in the cited transport study.

### C-02: Two features in R(T), near T* and at TN

**Claim (verbatim).** "it shows two anomalies: one at T*, below which it showed a sudden rise and the second one at TN, below which the resistance becomes temperature-independent." (Sec. 3C, p. 9)

**Internal evidence.** Fig. 4(a) shows what is described: the resistance is flat at 8.6 MΩ between about 115 and 150 K, rises again below about 115 K, and is flat at 13.6 MΩ below about 45 K. The marker T* is drawn at 135 K, the centre of the plateau, not at 120 K. The data are one cooling sweep on one sample; no warming sweep, second sample, contact geometry or uncertainty is given (P-18). There is a burst of noise at 230–250 K.

**Literature.** The cited transport study shows activated behaviour from 175 to 300 K and reports no plateau [C-004]; it does not extend the comparison to lower temperature.

**Alternatives.** As an observation of this sweep the features are plain. Whether they are intrinsic is a separate question (C-03, C-05).

**Standard practice.** A transport anomaly is normally shown to reproduce on warming and on a second sample (P-18); optional for the bare observation.

**Strongest reading.** In this sweep the resistance has a plateau at about 115–150 K and saturates below about 45 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** The single cooling sweep shows a plateau at about 115–150 K and a flat resistance below about 45 K, as described.

### C-03: Reduced spin-dependent scattering makes R temperature-independent below TN

**Claim (verbatim).** "the long-range spin ordering reduces spin dependent scattering, which is reflected in a decrease in the slope of resistance as a function of temperature below TN" (Sec. 5, p. 15)

**Internal evidence.** The resistance is flat at 13.6 MΩ from about 45 K to 4 K. With I = 0.1 µA this is a voltage of 0.1 µA × 13.6 MΩ = 1.36 V. Between 270 and 175 K the resistance rises by 7.6/2.5 = 3.0, an effective activation energy of k·ln(3.0)/(1/175 − 1/270) K⁻¹ = 8.617 × 10⁻⁵ × 1.10/0.00201 = 0.047 eV; between 100 and 50 K it rises by 13.3/9.6 = 1.4. Over the whole range it changes by a factor 5.4. The two-probe dark current of Fig. S7 changes by a similar factor (10 V/5.9 µA = 1.7 MΩ at 300 K; 10 V/1.4 µA = 7.1 MΩ at 5 K), and those I–V curves are strongly non-linear at every temperature.

**Literature.** The cited study finds an activation energy of "about 0.166 eV" from 175 to 300 K [C-004]. That gives R(175 K)/R(270 K) = exp(0.166/8.617 × 10⁻⁵ × 0.00201) = exp(3.87) = 48, against 3.0 here: the temperature dependence in Fig. 4(a) is sixteen times weaker than in the reference the paper cites for semiconducting behaviour (P-13, P-28).

**Alternatives.** Spin-disorder scattering changes the mobility of carriers that are already present. In a semiconductor with a gap above 1 eV the carrier density, not the mobility, sets the low-temperature resistance, and a resistance that stops changing between 45 and 4 K is the ordinary signature of a parallel conduction path, of contact-limited transport, or of the measuring circuit reaching a limit. None of these is examined, and no magnetoresistance, which would test spin-dependent scattering directly, is reported (P-7).

**Standard practice.** Ohmic contacts, sample dimensions, the voltage limits of the source and an Arrhenius plot compared with earlier work (P-28).

**Strongest reading.** The measured resistance stops changing below about 45 K. Nothing shows that this is a property of carriers scattering from spins.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); Fig. S7; C-004
- **Would settle it:** Magnetoresistance across TN, together with I–V linearity at 0.1 µA, a second sample and a statement of the source compliance and voltmeter input range.
- **Summary:** The flat 13.6 MΩ below 45 K and a temperature dependence sixteen times weaker than in the cited work point to extrinsic or instrumental limits that are not excluded.

### C-04: The octahedral distortion changes hopping and hence transport

**Claim (verbatim).** "The octahedral distortion changes the Cr-S-Cr bond length and angle, which modify the electron hopping strength and hence the electron transport." (Sec. 5, p. 15)

**Internal evidence.** No evidence is offered beyond the plateau in Fig. 4(a). The distortion itself is not shown (B-08), and no estimate is given of how large a change in bond length or angle would be needed to produce a plateau, or of why a change in hopping would give a plateau and not a step or a change of slope.

**Literature.** None cited.

**Alternatives.** The resistance in Fig. 4(a) is not shown to be intrinsic (C-03). A plateau in a two-channel conductor arises wherever one thermally activated channel freezes out and a weakly temperature-dependent one takes over; that needs no structural change (P-7).

**Standard practice.** A mechanism is supported by an estimate of its size, or by a measurement that varies the proposed cause.

**Strongest reading.** A feature in R(T) occurs in the temperature range where phonon and lattice anomalies are reported; no causal link is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Sec. 5 p. 15; Fig. 4(a)
- **Would settle it:** Resistivity under uniaxial strain or pressure near 120–150 K on a sample whose intrinsic activated transport has first been established.
- **Summary:** The mechanism is asserted without an estimate or a test, the distortion is not shown, and the resistance is not shown to be intrinsic.

### C-05: Transport and optoelectronic response change significantly at T*

**Claim (verbatim).** "Furthermore, both the electrical transport and optoelectronic response also change significantly at T*." (Abstract)

**Internal evidence.** Transport: a plateau at about 115–150 K in one cooling sweep (C-02). Photocurrent: a broad maximum at 150–200 K and a fall by a factor 3 between 150 and 50 K, sampled at 12 temperatures with none between 100 and 150 K (C-06). The paper marks T* at 135 K in Fig. 4(a) and at 150 K in Fig. 4(b), against 120 K for the Raman data and "(~120 K)" in the abstract; with the step in S at 140–170 K (Fig. 5f) and the mark at 110 K in Fig. 8, the temperature called T* spans 110–170 K across the paper (P-14). Both measurements are on a single device each, with no uncertainty and no repeat (P-18).

**Literature.** The temperature dependence of the resistance is sixteen times weaker than in the cited transport study [C-004] (C-03), so the quantity that shows the plateau is not established as the intrinsic resistivity.

**Alternatives.** For the resistance: two parallel conduction channels, or contact-limited transport (the I–V curves of Fig. S7 are non-linear). For the photocurrent: the known thermally activated change of the excited-state relaxation near 100–150 K [C-003], which changes carrier generation and lifetime without any lattice change. Neither is excluded (P-7).

**Standard practice.** Reproduction on warming and on a second device, linear I–V, a temperature grid fine enough to locate the feature (P-18, P-28).

**Strongest reading.** One resistance sweep and one photocurrent series each show a feature somewhere between about 100 and 200 K. They are not located at a common temperature, and neither is shown to be intrinsic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a, b); Fig. S7; Fig. 5(f); C-004; C-003
- **Would settle it:** R(T) and photocurrent on a second device with ohmic contacts, on cooling and warming, with points every 5–10 K between 80 and 180 K.
- **Summary:** Features exist in single-device data between about 100 and 200 K, but at 135 K and 150 K rather than one T*, on a resistance that is not shown to be intrinsic.

### C-06: Photoconductivity anomalies across T* and TN

**Claim (verbatim).** "The photoconductivity shows anomalies across T* and TN" (Sec. 3C, p. 9)

**Internal evidence.** Fig. 4(b) is consistent with Fig. S7: recomputing OFF − ON at −10 V gives 1.16 × 10⁻⁵ A (5 K), 4.58 × 10⁻⁵ A (150 K) and 3.71 × 10⁻⁵ A (300 K), as plotted (P-15). The series has a broad maximum at 150–200 K and falls to 1.45 × 10⁻⁵ A at 40–50 K. With points at 100, 150 and 200 K only, a feature "at T*" cannot be located to better than 100–200 K, and the curve drawn through the points is a spline, not data. Near TN the series steps from 1.25 to 1.5 × 10⁻⁵ A between 20 and 30 K; the dark current at 30 K (−2.1 µA) is itself an outlier from its neighbours (−1.45, −1.6 µA), so the step is comparable to the point-to-point scatter. No uncertainties are given (P-3, P-19).

**Literature.** None cited for the photoconductivity.

**Alternatives.** See C-05.

**Standard practice.** Enough temperature points to resolve the feature, and an error estimate from repeated I–V sweeps (P-19).

**Strongest reading.** The photocurrent at −10 V has a broad maximum between 150 and 200 K and decreases threefold on cooling to 50 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. S7(c, d)
- **Would settle it:** The same series with points every 10 K from 20 to 200 K and repeat sweeps giving an error bar.
- **Summary:** A broad photocurrent maximum at 150–200 K is shown, but twelve points with none between 100 and 150 K cannot locate an anomaly at T*, and the TN step is within scatter.

### C-07: The photocurrent drop indicates a modified electronic environment due to octahedral distortion

**Claim (verbatim).** "The photoconductivity with temperature also shows a sudden drop around T*, indicating a modification of the electronic structural environment due to octahedral distortion." (Sec. 5, p. 15)

**Internal evidence.** The fall of the photocurrent is gradual over 150 → 50 K as sampled (C-06); "sudden" is not resolved by the grid. The attribution to octahedral distortion has no support beyond the temperature range, and the distortion is not shown (B-08).

**Literature.** Kim et al. show that in this range the excited Cr³⁺ ions change from fluorescence to phosphorescence on cooling, "governed by activated reverse intersystem crossing from the low to high-spin states", with the multi-peak band "negligible above 150 K" [C-003]. A change of the dominant excited state and its lifetime near 100–150 K is an established, purely electronic reason for the photoresponse to change there.

**Alternatives.** That crossover; trap freeze-out; the temperature dependence of the contact barriers evident in the non-linear I–V curves. None is examined (P-7).

**Standard practice.** As for C-04.

**Strongest reading.** The photocurrent decreases on cooling below about 150 K. Its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Fig. 4(b); Sec. 5 p. 15; C-003
- **Would settle it:** Photocurrent spectra and transient photoconductivity across 80–180 K, compared with the PL lifetime crossover reported for the same temperature range.
- **Summary:** The decrease is gradual on a coarse grid, and a known excited-state crossover at 100–150 K offers an electronic explanation that is not excluded.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (F-01)
- Registry changes made in this phase: none
