# Group F: Relearning and flexible operation (Fig. 6, batch B)

### F-01: Second train reaches the first-train level 3.5 to 8 times faster

**Check.** Fig. 6b (300 dpi, +/- 0.2): t1/t2 about 4.4 (0.3 mW cm-2), 8.2 (0.54), 6.9 (2.25), 3.5 (4.57), 6.3 (5.61); t1 = 5 s, so t2 = 0.6 to 1.4 s. Agrees. Five powers on one device, measured in sequence from low to high (the paper notes the history), a read bias of 0.5 V (the conductance is read under a forward bias, not at zero bias), non-monotonic in power; the 0.06 mW cm-2 point has a retained fraction of about 1 but no t2. A rough check: with 40 to 50 % of the change retained and an initial rate of the second train of 0.17 to 0.77 uS/s (Fig. 6c), a deficit of 0.2 to 0.7 uS (the first-train change of 0.4 to 1.3 uS times the non-retained 50 to 60 %) is recovered in about 0.9 to 1.3 s, consistent with the quoted times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6b gives t1/t2 of 3.5 to 8.2 on one device, read under 0.5 V bias.

### F-02: The devices show relearning

**Claim (verbatim).** "The devices also show relearning" (Abstract; Sec. 3.3)

**Internal evidence.** What is shown is F-01: the second train reaches the end level of the first train sooner. This follows from the retention of 40 to 50 % of the first-train change at the start of the second train; it is a saving by a residual trace, which is the form of relearning the paper invokes [35,36]. The rate of the second train does not exceed that of the first at low power (ratio 0.57 to 0.64 below 1 mW cm-2, and about 0.09 at 0.06 mW cm-2, read from Fig. 6c and not discussed in the text), and the speed-up has no clear dependence on power. The measurement is conductance under a 0.5 V read bias, in batch B, on one device, unlike the zero-bias operation of the title. No control (a long rest, or a naive device) is shown.

**Strongest reading.** After a first train, a retained trace makes a second train recover the earlier level 3.5 to 8 times sooner, under a read bias; no faster rate of change is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-c, p. 11
- **Would settle it:** the same two-train protocol at zero bias, with the retained fraction as a variable (rest times) on several devices.
- **Summary:** A retained trace gives the speed-up; no faster rate and no zero-bias demonstration.

### F-03: Bending modulates the response under illumination

**Claim (verbatim).** "Bending therefore modulates the response under illumination by up to a factor of two, partly reversibly, and the irreversible part (about 25 % after the whole sequence) is consistent with the cracking of the ITO electrode under bending" (Sec. 3.3, p. 10-11)

**Check.** Fig. 6d (300 dpi, +/- 1 %): about 27.5 % (flat), about 17.5 % (compressive 2.5 mm), about 24 % (tensile 2.5 mm), about 12.5 % (large tension), about 21 % (flat after). 27.5/12.5 = 2.2 (up to a factor of two or a little more); recovery from 12.5 to 21 %; irreversible loss (27.5 - 21)/27.5 = 24 %. Agrees. Cracking of ITO is offered as consistent with, not shown (no resistance or microscopy). One device, one measurement per state (stated), read at about 0.7 V under 160 Hz trains, so this is not a zero-bias measurement. The ordering of the states (compressive, tensile 2.5 mm, large tension, flat) mixes mechanical cycling with the sequence; the reversible fraction cannot be separated from drift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6d values reproduce the quoted numbers; single device, read under bias, with ITO cracking only suggested.

### F-04: Stored change cannot be distinguished from degradation

**Check.** Fig. 6d: stored change just after the last pulse is about 12 % (flat), about 7 to 9 % in the bent states, and about 7 % when flat again, as stated. The paper's own conclusion from it, that the reduction cannot be separated from the irreversible degradation, is a stated limitation. It implies that no reversible mechanical modulation of the stored synaptic part is shown (H-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6d gives 12.3 to 7-8 to 6.9 %; the paper states the limit itself.

### F-05: Piezopotential expected to contribute through the defect population

**Claim (verbatim).** "A piezopotential is generated in the ZnMgO layer under strain, as demonstrated on the photovoltaic performance of the same stack [22], and it is expected to contribute to the reversible part through the same field-controlled defect population" (Sec. 3.3, p. 11)

**Check.** The generation of a piezopotential in this stack rests on [22], which I could reach only as a record (C-008). The contribution to the reversible part is an expectation, and the paper itself says "our data do not allow however to separate this contribution from the structural one". It also rests on the field-controlled defect population of E-13, itself a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, p. 11
- **Would settle it:** the bending experiment on several devices with the ITO resistance measured in each state and a second flexible electrode that does not crack.
- **Summary:** An expectation not tested here; the paper states that the data cannot separate it from structural effects.

### F-06: Frequency dependence preserved in all bending states

**Claim (verbatim).** "The pulse frequency dependence is preserved in all bending states (Figure 6e), so that the device keeps operating as a synapse on a flexible substrate." (Sec. 3.3, p. 11)

**Check.** Fig. 6e (+/- 0.3 %): the flat state rises from about 1.2 % (10 Hz) to about 5.6 % (160 Hz); tensile 2.5 mm from 0.5 to 4.2 %; the compressive state is non-monotonic (about 5.7 % at 5 Hz with a large error bar, about 2.8 % at 10 Hz, about 3.8 % at 100 Hz); the large-tension state has points only from 25 Hz, one marked "weak onset" (open), at 1.4 to 3.3 %. The trend is preserved in two of four states and unclear in the other two. Changes are small (1 to 6 %), one device.

**Strongest reading.** The change at the end of a train increases with frequency in the flat and 2.5 mm tension states; the compressive and large-tension states are noisier and have fewer points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e, p. 11
- **Would settle it:** repeated measurements with error bars in each state, on several devices.
- **Summary:** Trend visible in two of four states; the others are noisy or sparse.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03, F-04 (H-02)
- Registry changes made in this phase: none
