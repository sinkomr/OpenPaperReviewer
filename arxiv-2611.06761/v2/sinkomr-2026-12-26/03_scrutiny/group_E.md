# Group E: Temperature, field, circulator and axion requirements

### E-01: Noise rises only modestly up to 100 mK

**Claim (verbatim).** "increases modestly at mixing chamber temperatures up to 100 mK." (Sec. VI, p. 12; Sec. IV D 2)

**Internal evidence.** Fig. 5: at 10, 50 and 100 mK for two pumps; 100 mK curves lie about 0.5–0.7 quanta above 10 mK near the minima, and 50 mK is indistinguishable from 10 mK within the uncertainty. 0.6 on about 2.7 is 22 %; the text says about 30 %.

**Literature.** Janssen et al. [C-004] see signal-to-noise improvement fall as temperature raises idler noise.

**Alternatives.** A change in gain or calibration with temperature could mimic a rise; two pumps agree and the size matches the idler occupation (E-02).

**Standard practice.** P-6, P-12: the comparison in which the effect is small (50 mK) is shown.

**Strongest reading.** Added noise is unchanged within about 0.3 quanta to 50 mK and higher by about 0.6 quanta at 100 mK, for 1.3 and 1.325 GHz pumps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 5 for two pump settings.

### E-02: The rise matches idler thermal noise

**Claim (verbatim).** "The rise between 10 mK and 100 mK is, on average, 0.6 quanta, and close to that expected from the increased idler occupation" (Sec. IV D 2, p. 8)

**Internal evidence.** Idler occupation at 2.2 GHz recomputed: 2.6×10⁻⁵, 0.14 and 0.53 at 10, 50 and 100 mK; observed rise 0.6 quanta.

**Literature.** Malnou et al. [C-007] show that idler input noise adds to the signal-referred noise.

**Alternatives.** Loss before the TWPA at mixing-chamber temperature would also add (1−η)/η × Δn_S, with Δn_S = 4.55 quanta at 400 MHz from 10 to 100 mK. Agreement to within about 0.3 quanta therefore limits such loss to (1−η)/η ≲ 0.08, about 0.3 dB; it does not constrain elements that stay at another temperature. The paper does not use this.

**Standard practice.** P-7, P-13.

**Strongest reading.** The size of the rise is as expected from idler occupation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed occupations agree with the observed 0.6 quanta.

### E-03: Shielded minus unshielded residual

**Check.** Statistics of the difference are given (0.02 mean, 0.12 standard deviation), with the device cycled above its transition before cooling shielded; no spectra shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Asserted statistics of a proper comparison.

### E-04: Noise unaffected by Earth's field

**Claim (verbatim).** "We demonstrated that the noise level is unaffected by Earth’s magnetic field within our cryostat" (Sec. VI, p. 12; abstract)

**Internal evidence.** A two-layer µ-metal shield was fitted, the device warmed to 19 K and recooled; residuals at three conditions average 0.02 quanta with 0.12 standard deviation (E-03). The abstract's broader words "magnetic field insensitivity" rest on this and on E-05.

**Literature.** Howe et al. [C-003] report no change on removing a shield (there with the cryostat cold) on an NbTiN device [84].

**Alternatives.** A shield that attenuates little at the device would also give a null; its shielding factor is not measured.

**Standard practice.** P-6, P-21: the control is there, including a cooldown through the transition in low field.

**Strongest reading.** At Earth-field level, with and without this shield, noise agrees to about 0.1 quanta. This says nothing about noise at the millitesla fields the paper names as the requirement (see E-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A shield comparison with recooling gives a null within 0.12 quanta.

### E-05: Gain at 1.5 mT on a similar device

**Check.** Gain only, one perpendicular field applied after cooling, on a different device; no data shown and no noise measured. The text states these conditions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An asserted bench result, correctly limited to gain of another device.

### E-06: Kinetic-inductance amplifiers tolerate field

**Check.** Janssen et al. [C-004] keep gain to 50 mT out of plane (their abstract) on an NbTiN device; Boutan et al. [C-005] find gain lost at 20 mT perpendicular but kept above 10 dB beyond 1 T near parallel. Both are far above millitesla level. [65], [66] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sources read support greater robustness than junction devices.

### E-07: A circulator about doubles the noise

**Claim (verbatim).** "The presence of the circulator approximately doubles the noise" (Sec. IV D 4, p. 8; Sec. VI)

**Internal evidence.** Fig. 6: near 420 MHz, about 2.8 quanta without and 5.6 with the circulator at 10 mK.

**Literature.** None needed.

**Alternatives.** From the quoted insertion loss of 1.3–2 dB at the mixing-chamber temperature, N = (N₀+0.5)/η − 0.5 predicts 4.0–4.7 quanta from N₀ = 2.8. The measured 5.6 corresponds to about 2.7 dB effective loss, so loss beyond the quoted value (cable, mismatch, or a higher in-situ loss) is indicated and not discussed.

**Standard practice.** P-6, P-13.

**Strongest reading.** The circulator set-up has about twice the noise at 400–440 MHz, for 1.3 and 1.325 GHz pumps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 6; the size exceeds what the quoted insertion loss alone predicts.

### E-08: The set-up meets the PXS requirement for DFSZ sensitivity

**Claim (verbatim).** "While the circulator doubles the input-referred noise, the setup meets the scientific requirements for the Princeton Axion Search to reach DFSZ sensitivity." (Sec. VI, p. 12)

**Internal evidence.** Fig. 6: the circulator composite is at or below the 7.5-quanta line over about 366–457 MHz at 10 mK (and at isolated points from 360) and 367–457 MHz at 50 mK (the PXS operating temperature). It is about 8–9 quanta near 460 MHz and above 15 by 475 MHz. PXS is described as covering 200–500 MHz and its first cavity 390–480 MHz. So the line is met over about 90 MHz of 300, and 390–457 of 390–480. Only two pump settings were measured with the circulator, and the circulator is specified for 400–450 MHz.

**Literature.** The target is linked to Chakrabarty et al. [C-002], which does not state a 150 mK amplifier target (E-09). No derivation of 7.5 quanta is given; a fixed temperature of 150 mK would be 16 quanta at 200 MHz and 6.3 at 500 MHz.

**Alternatives.** Other pumps (1.35 GHz covers up to about 500 MHz without the circulator) and another circulator might close the gap; neither was measured.

**Standard practice.** P-10, P-22: a DFSZ statement normally follows from a system temperature (cavity plus amplifier), scan rate and integration time.

**Strongest reading.** With 1.3 and 1.325 GHz pumps and this circulator, noise is below the adopted 7.5-quanta line from about 367 to 457 MHz at 50 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; Sec. II
- **Would settle it:** Measure circulator noise with pumps covering 200–500 MHz (at least 390–480) and derive the noise requirement from the scan plan.
- **Summary:** The 7.5-quanta line is met only over about 367–457 MHz, not the PXS band or the whole first tuning range.

### E-09: Source of the 150 mK target

**Claim (verbatim).** "The ADMX collaboration reports a similar amplifier noise target, Tn ≲150 mK, for reaching DFSZ sensitivity[39]." (Footnote 87, p. 18)

**Internal evidence.** The footnote gives a "similar amplifier noise target" and attributes it to the ADMX collaboration through [39]; it supports the 7.5-quanta line of Fig. 6.

**Literature.** In the arXiv version of [39] [C-002], 150 mK is the physical temperature the ADMX cavity reaches (T_phys), and the total noise temperature of the benchmark search is about 300 mK (physical plus detector). The text assumes the detector temperature is of order T_phys or less; it states no amplifier target of 150 mK. The most favourable reading for the paper is that this assumption, with T_phys ≈ 150 mK, implies a detector noise of about 150 mK or less; that is a working assumption of the study, not a target that ADMX reports, and it gives no derivation for PXS. The published Phys. Rev. D version could not be opened.

**Alternatives.** An amplifier noise of about 150 mK can be inferred as 300 − 150 mK, but that is an achieved value, not a stated target.

**Standard practice.** P-22.

**Strongest reading.** ADMX has run with about 150 mK cavity temperature and about 300 mK total noise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: footnote 87; C-002
- **Would settle it:** Cite the source that sets an amplifier target, or derive 7.5 quanta from the PXS sensitivity calculation.
- **Summary:** In the preprint of the cited work, 150 mK is the cavity temperature, not an amplifier noise target.

### E-10: The 365 MHz feature is interference

**Claim (verbatim).** "The feature near 365 MHz, observed with the circulator and outside its vendor-specified band, is likely electromagnetic interference." (Fig. 6 caption, p. 11)

**Internal evidence.** Fig. 6: structure near 362–367 MHz appears in the 1.3 GHz circulator traces only.

**Literature.** None.

**Alternatives.** Interference would not normally require the circulator; mismatch or a resonance of the circulator outside its specified band would also explain it. Neither is tested.

**Standard practice.** P-7: a repeat with the pump off, a moved pump, or a swept spectrum at the analyzer would separate them.

**Strongest reading.** A feature appears with the circulator, outside its specified band; its cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 caption
- **Would settle it:** Repeat with the circulator path terminated at the VTS and with a shifted pump, and check the raw spectrum for a narrow line.
- **Summary:** No test distinguishes interference from a circulator resonance or mismatch.

## Group E summary

- Verdicts: 7 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-09
- Registry changes made in this phase: none
