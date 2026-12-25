# Group C: Controlled experiments

### C-01: Pump on and off

**Claim (verbatim).** "switching on an additional pump in the vicinity of the cryostat reduces T2 from 142 µs to 83 µs. Switching it off restores the initial value." (Sec. III C 1)

**Internal evidence.** Fig. 4b shows four decays with visibly faster decay with the pump on and recovery after. The effect is large compared with the noise. One cycle, no uncertainty on the T2 values, no pump type or distance. The traces are also offset by 50 us horizontally, which the caption does not say.

**Literature.** None needed.

**Alternatives.** Drift is made unlikely by the return to 142 us. Vibration, stray field and electrical pickup from the pump are not separated here.

**Standard practice.** A repeated on/off sequence with error bars would be usual (P-10); the effect size makes it optional.

**Strongest reading.** Running this pump nearby shortens T2 reversibly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Large, reversible change on switching the pump.

### C-02: Mechanical origin of the dominant contribution

**Claim (verbatim).** "Two controlled experiments ... establish the mechanical origin of the dominant contribution." (Abstract)

**Internal evidence.** Pump test (Fig. 4b) and damping weights (108 us) show a mechanical pathway for the added dephasing. Screw tightness (Fig. 4c) changes T2 at high field (about 58 to 41 us near 10 kG). The pump experiment perturbs the reference state; it does not remove the reference-state dephasing, and even tightening leaves T2 flat near 58 us at 7 K, where the paper's own model assigns a large part to phonons and Mo (Fig. 16).

**Literature.** None needed.

**Alternatives.** For the baseline dephasing: an unmodelled bath, or field or electrical noise; these are argued (Sec. III D), not measured. Damping weights argue for a mechanical route for the pump effect.

**Standard practice.** No accelerometer, no second probe, no isolation run that lowers the baseline toward the model floor (P-4, P-15).

**Strongest reading.** Mechanical changes to the setup alter T2 by tens of percent, so vibrations contribute measurably to dephasing. That they are the dominant part of the undisturbed rate at low temperature is inferred from the model, not shown by these two tests.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c, 16
- **Would settle it:** A vibration-isolation run at low temperature in which T2 rises substantially above the plateau, with accelerometer data.
- **Summary:** Vibration sensitivity is shown; dominance of the baseline rate is not tested.

### C-03: SNR excludes instrumental artefacts

**Check.** Equal signal-to-noise (17-19, 'roughly estimated') shows detection sensitivity did not change. It does not exclude added phase noise from the pump through stray fields, electrical pickup or cavity microphonics, which change decay shape without changing the initial signal-to-noise. The damping-weight result argues against the electrical routes, so the mechanical reading is not at risk from this gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C 1, Fig. 4b
- **Would settle it:** Measure field and pickup with the pump running but mechanically decoupled.
- **Summary:** Unchanged SNR excludes gain changes, not pump-induced phase or field noise.

### C-04: About twice the noise when loosened

**Check.** App. K gives total 1.4 and 2.8 microdegrees at 7 K for the two tightness states, and Fig. 4c shows two bands following the two series. The factor refers to the total, fitted amplitude, with 10 percent uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, App. K
- **Summary:** Fitted totals differ by a factor of two.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
