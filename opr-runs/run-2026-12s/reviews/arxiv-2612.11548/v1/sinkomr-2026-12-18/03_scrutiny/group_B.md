# Phase 3: Group B (negative differential resistance and the circuit principle)

### B-01: Measured DC characteristic exhibits NDR

**Claim (verbatim).** "the measured DC current–voltage characteristic exhibits a region of negative differential resistance that enables voltage amplification with a series load." (Abstract)

**Internal evidence.** Fig. 1(c) shows dIT/dVT < 0 between about 8 and 82 µV (minimum current ≈ −3.8 nA), shaded as NDR, and a mirror-image region at negative voltage; Fig. 6(a) shows the same region for 22–73 pW, so the NDR is not a feature of one smoothed trace. The slope at the operating point, read from the zoom window of Fig. 1(c) (39.8 µV, −1.15 nA; 44.7 µV, −1.42 nA, ±0.03 nA), is −55 ± 8 nS, rd = −18 ± 3 kΩ, against the stated |rd| ≃ 19.2 kΩ: agreement within the reading uncertainty. The characteristic in Fig. 1(c) is "smoothed" (App. A4: local cubic smoothing); the unsmoothed trace is not shown, but the Fig. 6(a) traces are of the same form at this voltage scale, so smoothing is not creating the NDR (P-9 to P-11).
**Literature.** The paper's point is that the NDR here sits at low voltage because of heating, which [24] (C-001) proposes and the data show. The paper's [20] (Giaever and Megerle) is cited for the older bias-driven NDR; I did not open it and make no use of it.
**Alternatives.** An artefact of the measuring circuit (a negative-impedance converter effect of a transimpedance amplifier) would not depend on the heater power, which Fig. 6 excludes.
**Strongest reading.** The characteristic has a region of negative differential resistance of slope about −(55 nS), of the size given. The words "that enables voltage amplification with a series load" are shown in Group C.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 6(a)
- **Summary:** The NDR is shown directly and reproduced across heater powers; the slope reads as stated.

### B-02: Circuit model and stability

**Claim (verbatim).** "In the quasistatic resistive-circuit model, local stability requires 0 < RL,eff < |rd |. Within this domain, the gain is positive and greater than unity, increasing as the effective load approaches |rd |." (p. 3)

**Check.** From VT = Vin − RL,eff IT and dIT/dVT = −1/|rd|: dVT/dVin = 1/(1 + RL,eff dIT/dVT) = 1/(1 − RL,eff/|rd|) = Eq. 1. For 0 < x < 1 this is > 1 and rises towards infinity as x → 1. For a voltage-controlled (N-type) characteristic driven through a series resistance, the load line is steeper than the characteristic exactly when RL,eff < |rd|, so the intersection is a stable operating point in the quasistatic circuit. [24] gives the same gain formula, GV = |rd|/(|rd| − RL) (C-001; `ref_24.md`). The paper itself notes that local stability does not guarantee a unique intersection and that parasitic reactances are outside the "quasistatic" model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Derivation reproduces Eq. 1 and agrees with [24].

### B-03: Output voltage reconstructed from current

**Claim (verbatim).** "For finite-amplitude measurements, the voltage gain is obtained by linearly fitting the reconstructed junction-voltage change versus the applied input modulation." (App. A4)

**Internal evidence.** Every gain, waveform and LTHD in Figs. 3, 4, 5, 7 and 8 is built from the measured current change and the nominal input: δVT = δVin − RL,eff δIT with δVin = V0 sin φ "programmed" through a 10⁻⁵ divider and RL,eff = RL + 0.70 kΩ (Eq. A2; Fig. 3 caption: "current-reconstructed"). The text says the junction voltage was acquired (App. A2, "filtered ... DC–3 Hz") but no figure compares it with the reconstruction, and no calibration (transimpedance gain, divider ratio, Rseries) or uncertainty is given. The quoted ± values (s.d. over ten cycles, or s.e. in Fig. 5) are statistical only. Sensitivity (calculation): for the 14 kΩ point, G = 11.4 dB means |gV| = 3.72 and RL,eff δI/δVin = −2.72. A 5 % error in this term (current calibration or divider ratio) gives G = 11.1 to 11.7 dB; the 10 dB threshold is crossed only if the term is 20 % too large. An error in Rseries of 0.1 kΩ shifts the term by 0.7 % (0.04 dB). So the systematic uncertainty is likely small but is unreported. The agreement of the measured gains with Eq. 1 (Fig. 5a) uses rd from a separate sweep of the same junction through the same current amplifier, so it checks the circuit law and the quasi-static assumption but not the amplifier calibration.
**Literature.** [24] defines the gain through the same circuit law (C-001).
**Alternatives.** Offsets and drift: the paper alternates modulated and adjacent reference points, which removes slow drift (App. A4). Dynamic effects: absent by construction in a stepped quasi-static scheme.
**Standard practice.** A direct measurement of the output node, or at least a calibration of the current channel and the divider, is normal for a gain demonstration (P-5, P-25); the junction-voltage channel exists in the setup.
**Strongest reading.** The gain is inferred, through an exact circuit law and nominal calibrations, from the current response; the inferred values are very probably good to a fraction of a dB, which is smaller than the margin above 10 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption ("current-reconstructed"), App. A2, App. A4, Eq. A2
- **Would settle it:** the measured junction voltage plotted against the reconstruction for one operating point, with the calibration of the current channel and divider.
- **Summary:** Output is inferred, not measured; calibration and systematic uncertainty are unreported but probably below 0.4 dB.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
