# Group C: Full-field CW operation

### C-01: CW at 30 MV/m for 1.5 h

**Claim (verbatim).** "With a copper plug, the gun achieved continuous-wave RF operation at a cathode field of 30 MV/m for 1.5 hours." (Abstract, p. 1; Sec. IV, p. 6)

**Internal evidence.** Sec. IV states 1.5 h CW with the plug flush, consistent with abstract and conclusion. Ec is inferred from stored energy and a field model; no calibration or uncertainty is given, and no beam is accelerated. No time trace is shown.

**Literature.** [C-001] records that an earlier module test stopped at about 25 MV/m after a bias-line trip, so this is a later advance. [C-012] shows that RF-based Q0 and field determinations carry systematic errors of several percent or more.

**Alternatives.** A calibration error of 5 to 10% would put Ec between about 27 and 33 MV/m; the comparison with other guns would survive the low end.

**Standard practice.** Field calibration and uncertainty, and a record of trips over the run (P-1, P-4).

**Strongest reading.** The module ran CW for 1.5 h at the stored energy that corresponds to 30 MV/m on a flush plug.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 6; C-001; C-012
- **Summary:** A direct operating report; the field follows from stored energy, with no stated uncertainty.

### C-02: Pressure at full field

**Claim (verbatim).** "During full-field operation, the pressure remained below 1×10-10 Torr" (Abstract, p. 1; Sec. IV, p. 6)

**Internal evidence.** Sec. IV states the reading and that 1×10⁻¹⁰ Torr is the low limit of the gauge. The gauge is on the stalk and cavity line.

**Literature.** [C-001] reports about 1×10⁻¹⁰ Torr cavity vacuum after cooldown in the earlier test.

**Alternatives.** Cryopumping makes the pressure at the cathode likely lower still; partial pressures harmful to photocathodes are not resolved by a total-pressure gauge.

**Standard practice.** A residual gas analysis would be good to have for a photocathode source; not needed for the claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 6; C-001
- **Summary:** Reading stayed at the gauge floor, which the paper states.

### C-03: Q0 quoted for full-field operation

**Claim (verbatim).** "and the intrinsic quality factor was 2.4×109 at the design stored energy" (Abstract, p. 1)

**Internal evidence.** The abstract sentence begins 'During full-field operation' and the preceding sentence defines that as the 30 MV/m, 1.5 h run. In the body, 2.4×10⁹ comes only from the pre-exchange run at 21.4 J with the plug recessed about 2 mm (19.7 MV/m on the tip). No Q0 is reported for the flush run, which followed a filter failure and had higher X-rays. The unplugged cold test gave 1.72×10⁹ (Fig. 2). Table I lists 2.4×10⁹ under operation goals.

**Literature.** [C-001] gives no Q0 for the plugged module.

**Alternatives.** 'Full-field' could be read as design stored energy, which the recessed run did have; the flush and recessed configurations still differ in cathode field, stalk RF coupling and, after the failure, emission.

**Standard practice.** Each headline number attached to the configuration it was measured in (P-6).

**Strongest reading.** Q0 of 2.4×10⁹ was obtained calorimetrically at the design stored energy with the plug recessed 2 mm, before the exchange.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. III, p. 5; Sec. IV, p. 6
- **Would settle it:** A calorimetric Q0 for the flush-position 30 MV/m run, or rewording to name the recessed-plug baseline.
- **Summary:** The value was measured in the recessed-plug baseline, not in the 30 MV/m run the sentence describes.

### C-04: No bias feedthrough heating

**Check.** A plain observation; no temperature or threshold for 'significant' is given, which a future longer run would want.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 6
- **Summary:** Direct observation that the 1.5 h run did not repeat the earlier failure.

### C-05: Raised X-ray level after filter failure

**Check.** Stated as a sequence, not as a cause. [C-001] Fig. 8 plots points near 1 mR/h at 25 to 26 MV/m in an earlier module test with a bias trip and vacuum excursion, although its text reports no measurable field emission up to 25 MV/m; the paper gives no dated run sequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 6
- **Summary:** A temporal report; [24] plots points near 1 mR/h in an earlier test that had an excursion.

### C-06: Plug not the dominant emitter

**Claim (verbatim).** "Additional testing was done with the plug completely removed, producing a comparable X-ray level, which indicates that the plug was not the dominant source of FE X-rays." (Sec. IV, p. 6)

**Internal evidence.** No dose value or stored energy is given for the plug-out test. Without the plug the port edge sees about 46.5 MV/m at this stored energy against 36 MV/m with it (Sec. II).

**Literature.** No external source needed.

**Alternatives.** Emission from the plug with it in could be replaced by emission from the exposed port edge with it out. Against this, the unplugged vertical test showed no X-rays at 46.5 MV/m, but that was before the excursion.

**Standard practice.** Plug-in and plug-out dose against field, or X-ray energy or direction information (P-8).

**Strongest reading.** Emission persists without the plug, so a source in the cavity or stalk exists; the comparison suggests, without proving, that the plug is not dominant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 4; Sec. IV, p. 6
- **Would settle it:** Dose rate against stored energy with the plug in and out, with the values shown.
- **Summary:** Removing the plug also exposes a higher-field port edge, so equal dose does not isolate the emitter.

### C-07: Plug heated to 300 K

**Claim (verbatim).** "In a separate thermal control test, the plug was heated to approximately 300 K while the cavity remained at 4.4 K." (Sec. IV, p. 6)

**Internal evidence.** Sec. III says the plug temperature was not directly measured during insertion; no sensor or inference method is given for this 300 K figure.

**Literature.** [C-009] used a plug tip heater and optical sensors on a bench, not in the module.

**Alternatives.** The figure may be a holder or heater-circuit reading.

**Standard practice.** Sensor location or thermal model (P-4).

**Strongest reading.** The stalk circuit was driven to about room temperature with the cavity held at 4.4 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III, p. 6; Sec. IV, p. 6
- **Would settle it:** A statement of what was measured to give 300 K.
- **Summary:** The test is reported, but how the plug temperature was obtained is not stated.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
