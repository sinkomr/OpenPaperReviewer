# Group C scrutiny: Conduction-cooled horizontal test and post-test analysis

### C-01: Sign of the frequency shift in conduction test

**Claim (verbatim).** "First RF measurements at about 4 K showed a frequency increase of the π-mode of 1.25 MHz compared to the frequency last measured in the vertical test at Jefferson Lab" (Sec. III-B, p. 9)

**Internal evidence.** Table I: 1.287625 GHz (after plating) to 1.286371 GHz (HTC) is -1254 kHz. Table II: 1.285088 to 1.284938 to 1.283600 GHz, changes of -150 and -1337.5 kHz. Sec. III-A calls both room-temperature changes increases, and Sec. III-B the 4 K one.

**Strongest reading.** The frequency decreased by 1.25 MHz at 4 K and 1.34 MHz at room temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables I, II
- **Would settle it:** Correct the three statements or the table signs.
- **Summary:** Tables I and II show the frequency decreased, not increased.

### C-02: Plastic deformation during HTC assembly

**Claim (verbatim).** "Once integrated in the HTC, however, a much larger increase exceeding 1.3 MHz was observed at room temperature, indicating significant mechanical deformation during assembly" (Sec. III-A, pp. 7-8; Table II; Figs. 20, 28)

**Internal evidence.** Table II shift magnitude 1.34 MHz, retained on disassembly (-87.5 kHz further); Fig. 20 shows a kink; Fig. 28 shows field flatness falling from 97 % to 44 %. The sign error is judged in C-01. The paper states the exact step is unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II; Figs. 20, 28
- **Summary:** A 1.3 MHz shift that persisted after disassembly, a visible kink and a tilted field profile agree.

### C-03: Cooldown gradient 75-135 mK

**Claim (verbatim).** "The thermal gradient over the resonator, as determined by these sensor readings, excluding the sensor at the bottom of cell 1, was between 135 mK and 75 mK during the transition through 17.8 K." (Sec. III-B, Figs. 23, 24, p. 9)

**Internal evidence.** Fig. 24 spread is 0.135 K at 14:40 and 0.07 K at 15:30, as stated. In Fig. 23 the cell-1-bottom sensor is about 0.4-0.5 K above the others when they cross 17.8 K and crosses about 50 min later; its step near 16:40 comes after the transition. The paper says no cause could be determined.

**Alternatives.** The sensor may be badly mounted (then 75-135 mK stands), or cell 1 bottom was really warmer (then the gradient was about 0.5 K, above the 180 mK of the vertical test).

**Standard practice.** State the gradient with and without an excluded sensor (P-11).

**Strongest reading.** 75-135 mK among five sensors; up to about 0.5 K if the sixth is right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 23, 24
- **Would settle it:** Post-test calibration and mounting check of that sensor.
- **Summary:** True of five sensors; the excluded sixth reads several hundred mK higher at the transition, with no identified fault.

### C-04: Flange heating from the input connection

**Claim (verbatim).** "In all cases, the temperature peak lagged the reflected-power peak by 15 - 30 minutes, indicating that the heat generated at the interface between the input cable and the feedthrough required time to propagate" (Sec. III-C, Figs. 26, 27, p. 10)

**Internal evidence.** Fig. 26 shows flange peaks near 23, 19.5 and 43 K lagging the power; Fig. 27 shows discoloration; a new cable restored passband measurements.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 26, 27
- **Summary:** Flange temperature, discoloured connector and recovery after cable replacement agree.

### C-05: Deformation further degraded the film

**Claim (verbatim).** "it is likely that this deformation caused further harm to the Nb3 Sn film on the inside of the resonator, resulting in a significantly reduced overall performance at cryogenic temperatures." (Sec. III-A, p. 8)

**Internal evidence.** π mode: 16.9 mT in the HTC (Fig. 30, run ended by the input line) against 19.4 mT before shipping (Fig. 13). Near 17 mT, Q0 is about 1.6-1.8×10^9 in the HTC against about 1×10^9 in Fig. 13. The low-field Q0 is lower (3.3×10^9 at 2.6 K against about 7×10^9 at 4.3 K), so extra residual loss exists. The 1.3 MHz deformation is about six times the earlier one that degraded the film.

**Literature.** [C-003] reports about 100 nΩ added low-field resistance after room-temperature tuning of a few hundred kHz, which supports damage as a cause. The single-cell test in this cryostat [C-002] found ambient field components at Tc up to about 15 µT over three cooldowns (lowest in the second), and dRres/dB = (7 ± 5) nΩ/µT for Nb3Sn on their cavity.

**Alternatives.** Trapped flux: Fig. 25 fluxgates read 40-130 µT in places. Excess Rs ≈ 272.6/3.3e9 - 272.6/7e9 = 83 - 39 = 44 nΩ, or more since BCS loss is lower at 2.6 K; at 7 nΩ/µT about 6 µT trapped would explain it (range about 4-22 µT for 12-2 nΩ/µT). Nothing in the paper excludes this. The 40-130 µT readings cannot all be trapped field (that would give far lower Q0), so offsets are likely part of them.

**Standard practice.** Separate film damage from trapped flux by a second cooldown in low field, or a re-test in the vertical dewar (P-3, P-12).

**Strongest reading.** Extra low-field loss appeared in the HTC and further film damage is a likely cause, but it is not separated from trapped flux, and a lower usable field is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 13, 25, 30; C-002; C-003
- **Would settle it:** A vertical 4.3 K re-test after return, with low ambient field.
- **Summary:** Added low-field loss and a large deformation make further damage plausible, but trapped flux is not excluded and no field limit was reached.

### C-06: Heater configuration generates local magnetic fields

**Claim (verbatim).** "the observed variations in the ambient magnetic field during that cooldown, and later in room-temperature measurements, indicate that the new heater configuration interacts with the system in a way that generates local magnetic fields." (Sec. IV, item 3, p. 12)

**Internal evidence.** Fig. 25 shows drifts during heater ramp-down; the room-temperature drift is described, not shown. A field spike also occurred on the first cooldown, run without heaters. The text says values rose then fell; Fig. 25's window and caption show a rise. Readings of 40-130 µT are large compared with the Earth's field inside two magnetic shields and are not discussed.

**Literature.** [C-002] found with its cavity-mounted heaters that thermocurrents, not the heaters, produced the fields.

**Alternatives.** Sensor offsets or zero drift, magnetised components, thermocurrents.

**Standard practice.** Zero the fluxgates and toggle heaters at room temperature with the result shown (P-12).

**Strongest reading.** The fluxgate readings drifted during heater operation; the source is unidentified, as the paper says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-B, Fig. 25; C-002
- **Would settle it:** Heater on/off steps at room temperature with calibrated fluxgates.
- **Summary:** Field drift is seen, but no heater-off control isolates the heaters and the size of the fields is not addressed.

### C-07: Field shift explains feedthrough damage

**Claim (verbatim).** "A pronounced shift of the field toward cell 3—the cell with the RF input flange— in the π-mode was observed. This provides a plausible explanation for the thermal damage observed at the RF input feedthrough" (Sec. III-C, p. 11)

**Internal evidence.** Flange peaks: π 23.3 K, 2π/3 19 K, π/3 43.1 K (Fig. 26). In Fig. 29 the π/3 mode has its smallest peak in cell 3. Coupling strength at the antenna is not reported.

**Alternatives.** Cumulative degradation of the connector over the day, cable loss with high reflected power, long dwell at high forward power.

**Standard practice.** Report Qext for each mode (P-5).

**Strongest reading.** Field tilt may have changed the coupling in the π mode; it is not shown to explain the damage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 26, 29
- **Would settle it:** Qext per mode before and after deformation.
- **Summary:** The strongest heating came in the π/3 mode, where cell 3 holds the least field.

### C-08: Quoted cell field ratios

**Claim (verbatim).** "The measured field ratios of the cells in figure 28 are approximately 1 : 2.1 : 3.2." (Sec. III-C, p. 11)

**Internal evidence.** Fig. 28 after-HTC peaks: 3.6, 7.5, 11.45, i.e. 1 : 2.08 : 3.18. The paper states that the measured S21 phase is proportional to the stored energy, i.e. to field squared (Sec. III-C). Amplitudes are 1.90 : 2.74 : 3.38 = 1 : 1.45 : 1.79, which reproduces the stated 44 % flatness: 1-(3.38-1.90)/2.67 = 0.45. The Bpk values appear consistent with correct use: 14.2 mT (3.3 MV/m flat) × sqrt(3 × 3.2/6.3) = 17.5 mT against 16.9 mT.

**Strongest reading.** Stored-energy ratios are 1 : 2.1 : 3.2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 28, abstract of Sec. III-C
- **Would settle it:** Relabel.
- **Summary:** These are bead-pull phase-shift (energy) ratios; the field ratios are about 1 : 1.45 : 1.8.

### C-09: π-mode peak field and gradient

**Claim (verbatim).** "Applying this method to the π-mode yields a maximum surface magnetic field of approximately 16.9 mT in cell 3, corresponding to an accelerating gradient of about 3.9 MV/m." (Sec. III-C, Fig. 30, p. 11)

**Internal evidence.** 16.9/4.30 = 3.93 MV/m. Cross-check from C-08 gives 17.5 mT, within the ±1.4 mT bars of Fig. 30. Power calibration after a damaged input line is not documented. The value is the highest cell; with amplitudes 0.56 : 0.81 : 1 the cavity average is 0.79 × 3.9 ≈ 3.1 MV/m.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 7, 8; Figs. 28, 30
- **Summary:** Consistent with the initial flat-field estimate and the bead-pull weighting; this is cell 3 only.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-08, C-09
- Registry changes made in this phase: none
