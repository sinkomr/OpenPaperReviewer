# Group B: Shielding and environment

### B-01: Magnet field

**Check.** ED Fig. 2 (simulation) gives 6.019 to 6.024 T in the 10 mm sphere, a peak-to-peak of 0.09 %, within the quoted ±0.05 %; the stored energy 0.5 × 3.39 H × (49.141 A)² = 4.09 kJ agrees with 4.1 kJ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2; p. 6
- **Summary:** Simulation gives 6.02 T and the device was run near 6 T.

### B-02: 6 T beside below 50 nT

**Claim (verbatim).** "magnetic environments of 6 T and below 50 nT can coexist within an axial separation of 270 mm" (Abstract)

**Internal evidence.** ED Fig. 1b is a static finite-element result: 7.7 to 38 nT over the PJVS box. The measurement reported is that SQUID-based readings resolve a field variation of approximately 5 nT on energizing the magnet (p. 6). No reading, SQUID position or absolute field is shown. A change of 5 nT does not fix the total field, which includes any remanent and ambient flux present at cooldown. The text calls the distance horizontal (pp. 5, 8, 9) and the abstract axial.

**Authors' reply.** The paper says simulations and cryogenic measurements validate the field distribution and its stability (pp. 5, 9), the simulated region is conservatively enlarged (ED Fig. 1), and the array works. No measured distribution is shown, and neither a working array nor a small change fixes the absolute value.

**Literature.** No outside source is needed for this point. A SQUID magnetometer reads changes of flux from an arbitrary zero (textbook property, not checked against a source here).

**Alternatives.** Ordinary reasons for a real field above the simulated one: remanence of the steel and permalloy layers after magnet cycling, trapped flux in the niobium, ambient field through the openings, and reduced permalloy permeability at 4 K. The simulation as described tests none of these.

**Standard practice.** An absolute field at the chip position, for example by a fluxgate or a rotated sensor during commissioning (P-17).

**Strongest reading.** With the magnet at 6 T, the field in the PJVS region changes by about 5 nT (as reported); simulation puts the magnet's stray field there below 38 nT.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 1; p. 6
- **Would settle it:** An absolute field measurement at the chip position, cold, before and after energizing, with the sensor readings shown.
- **Summary:** The <50 nT is simulated; the only measurement reported is a ~5 nT change, without data.

### B-03: Eight orders of attenuation

**Claim (verbatim).** "The magnetic field is reduced from 6 T at the QHR device to below 50 nT in the PJVS working region over a horizontal distance of 270 mm, achieving a total attenuation exceeding eight orders of magnitude" (System design, p. 5; Methods, p. 9)

**Internal evidence.** 6 T / 50 nT = 1.2×10⁸. The caption of ED Fig. 1 gives about 25 mT of unshielded stray field at the PJVS position, so distance alone supplies 6 T / 25 mT = 240 (2.4 orders) and the shields 25 mT / 38 nT = 6.6×10⁵ (5.8 orders). The p. 5 wording (total attenuation over the distance) is consistent with this; the Methods sentence on p. 9, that the shielding architecture achieves eight orders, is not.

**Literature.** None needed.

**Alternatives.** The values are simulated, so model assumptions (permeabilities, ideal superconductor, openings) set them.

**Standard practice.** State the split between distance and shields, and the material parameters used (P-2, P-17).

**Strongest reading.** Simulation: about 8 orders from magnet centre to chip, of which the shields give about 6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: ED Fig. 1
- **Would settle it:** Material parameters and boundary conditions of the simulation, and the measurement of B-02.
- **Summary:** Eight orders include distance fall-off; the shields themselves give about 5.8 orders, in simulation.

### B-04: Additional attenuation

**Check.** 3.51×10⁻⁵ T / 3.83×10⁻⁸ T = 916 (colour-bar maxima of panels a and b): under 10³, not over it. The reply that most of the region is attenuated by more (the panel b minimum is 7.7 nT) holds pointwise, but not for the two bounds the caption compares.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 1
- **Would settle it:** Correcting the wording to 'about three orders'.
- **Summary:** The caption's own values give a factor of about 920, just under three orders.

### B-05: Microwave isolation

**Claim (verbatim).** "Full-wave electromagnetic simulations show that the microwave transmission coefficient between the PJVS and QHR regions remains below −180 dB across the 16–20 GHz band (Extended Data Fig. 3), demonstrating negligible electromagnetic leakage" (System design, p. 5)

**Internal evidence.** The four-layer curve in ED Fig. 3b lies between about -183 and -227 dB, so the simulated statement is reproduced. The curve is Savitzky-Golay smoothed (window 11) and the unsmoothed result is not shown. Levels near -200 dB are a power ratio of 10⁻²⁰.

**Literature.** Ref. [100] found that imperfect isolation of the PJVS microwave bias shifted its resistance-based current by -10 to -30 µA/A, in a different device at 10 mK [C-001].

**Alternatives.** Leakage along bias leads, the microwave line, sidewall openings and imperfect joints normally dominates over transmission through closed metal layers; the description does not show these are in the model.

**Standard practice.** A measurement of the QHR with microwave power on and off (P-16). The paper itself says no direct experimental evidence of perturbation exists. Its Hall comparison was made with microwaves on (p. 6) and agrees to 8×10⁻⁹ ± 1.4×10⁻⁸, which bounds any effect on R_xy at about that level, not the transmission.

**Strongest reading.** An idealized model predicts transmission below -180 dB, and no effect on R_xy is seen at the 10⁻⁸ level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3; C-001
- **Would settle it:** The Hall resistance and R_xx measured with the microwave bias off and on.
- **Summary:** The simulation shows it; leakage through wiring and joints is not measured, only bounded in effect by the Hall comparison.

### B-06: Temperatures below 4 K

**Check.** Page 6 gives a PJVS set point from 3.8 K to 4.2 K and p. 10 a nominal 4.2 K; Fig. 1a labels about 4.2 K. These contradict 'below 4 K' for both subsystems.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, p. 10
- **Would settle it:** The temperature used during each comparison, with a log.
- **Summary:** The PJVS is stabilized at 3.8-4.2 K and operates at a nominal 4.2 K.

### B-07: Cause of the margin loss

**Claim (verbatim).** "This reduction originates from global thermal regulation constraints rather than direct heat load transfer from the QHR subsystem." (System design, p. 5)

**Internal evidence.** The bias margin is said to fall from about 2.4 mA to about 1.4 mA, with 'see Methods'; the Methods hold no margin data and no thermal test.

**Literature.** None cited.

**Alternatives.** Heat from the magnet leads or switch, a higher chip temperature, trapped flux (margins are sensitive to it) or microwave delivery through the longer path could each reduce the margin.

**Standard practice.** Margins at matched chip temperature with the magnet off and on, and QHR current off and on (P-5, P-13).

**Strongest reading.** The margin is smaller in the integrated system than standalone; the cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Flat-spot data at several temperatures, magnet off and on.
- **Summary:** No data separate the two causes.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
