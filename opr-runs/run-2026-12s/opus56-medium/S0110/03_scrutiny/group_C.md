# Group C: Comparison between the two cryostats

### C-01: More symmetric response in the 14 T system

**Claim (verbatim).** "the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system with improved sample thermalization" (Abstract; Sec. 3.2.4, p. 7-8; Fig. 4a, b)

**Internal evidence.** The hysteresis is much smaller in Fig. 4b (switching from +4 and -4 mA, return near 3 mA) than in Fig. 4a (12 and 2 mA). Symmetry between polarities is the same in both: exact within reading error. "Improved sample thermalization" is not measured: no film temperature, thermal resistance or relaxation time is reported for either system.

**Literature.** Hysteresis normally shrinks as the critical current and the dissipated power fall [C-003].

**Alternatives.** The switching current itself fell by a factor of 3, from 12-14 to 4-5 mA. Before switching the film dissipates almost nothing, so better cooling cannot lower that current. Something else changed: film temperature, trapped flux or stray field, contact heating or current path. A film with a lower switching current shows less hysteresis whatever the cooling.

**Standard practice.** The same contacts, a check that Ic agrees at low dissipation, and a film-side thermometer are needed (P-5, P-7).

**Strongest reading.** The film shows much less hysteresis in the 14 T system.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a and 4b, p. 7
- **Would settle it:** Both systems at matched switching current and unchanged contacts, with a thermometer on the film.
- **Summary:** Hysteresis is much smaller in the 14 T system, but polarity symmetry is unchanged and better thermalization was not measured.

### C-02: Values of eta for Mo

**Claim (verbatim).** "decreases from 0.71 in the CCR to 0.16 in the 14 T cryogenic system" (Sec. 3.2.4, p. 8)

**Internal evidence.** Fig. 4a gives (12 - 2)/(12 + 2) = 0.71, as stated. Fig. 4b gives about (4 - 3)/(4 + 3) = 0.14, compatible with 0.16. The quoted reduction (77.5%, 4.4-fold) follows. With the 2 mA segments of Fig. 4a the CCR value could lie anywhere from 0.50 to 0.75; no uncertainty is given.

**Literature.** None cited.

**Alternatives.** None: this is arithmetic on read values. What eta means is judged in C-03.

**Standard practice.** An uncertainty from the current step should be given (P-1).

**Strongest reading.** Eq. 1 applied to these sweeps gives the stated values, and the drop is far larger than the step uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b, p. 7; Eq. 1, p. 8
- **Summary:** Both values are reproduced from Fig. 4a and 4b, and the drop exceeds the uncertainty from the current step.

### C-03: Eta as a measure of diode-like shift

**Claim (verbatim).** "the diode-like shift in the I-V characteristic is quantified by the parameter" (Sec. 3.2.4, p. 8; Eq. 1)

**Internal evidence.** Eq. 1 looks like the usual diode efficiency, but the paper defines Ic- as the current for "the transition from the normal state to the superconducting state" and Ic+ as the superconducting-to-normal current of the same sweep. That is (switching - return)/(switching + return). With like compared to like, Fig. 4a gives (12 - 12)/(12 + 12) = 0.

**Literature.** The efficiency in the literature uses the critical currents of the two directions [C-001].

**Alternatives.** Any hysteretic superconductor, with no broken symmetry, has a non-zero eta by this definition.

**Standard practice.** The standard definition should be reported beside this one (P-8).

**Strongest reading.** Eta is a valid relative width of the hysteresis loop. It says nothing about direction dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1 and its definitions, p. 8; C-001
- **Would settle it:** Eta recomputed from superconducting-to-normal currents of both polarities.
- **Summary:** Eq. 1 compares a switching with a return current, so it measures hysteresis width; the standard diode efficiency for Fig. 4a is zero.

### C-04: Same measurement configuration

**Claim (verbatim).** "The Mo thin films were investigated in both cryogenic systems using the same electrical measurement configuration." (Sec. 2, p. 3)

**Internal evidence.** At ± 20 mA, where the film is resistive, Fig. 4a gives 0.147 V, or 7.4 ohm (as in Fig. 1a). Fig. 4b gives 0.054 V, or 2.7 ohm. The normal-state resistance between the voltage taps therefore differs by a factor of 2.7. The paper does not mention it.

**Literature.** None needed.

**Alternatives.** Remounting with a different tap spacing or current path, a different piece of film, or a film only partly normal at 20 mA in the 14 T system. The last is unlikely, since the curve is straight and extrapolates close to the origin. None is discussed.

**Standard practice.** A single set of contacts, or a stated geometry for each mounting, is needed to compare currents (P-5).

**Strongest reading.** The same type of four-probe measurement and the same instruments were used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a and 4b, p. 7, slopes at 20 mA
- **Would settle it:** Tap spacing, film width and R(T) of the same mounted film in both systems.
- **Summary:** The normal-state resistance is 7.4 ohm in one system and 2.7 ohm in the other, so geometry, contacts or sample state differed.

### C-05: NbN in the CCR

**Claim (verbatim).** "the NbN film exhibits hysteretic and nonreciprocal I-V characteristics in the CCR" (Sec. 3.2.4, p. 8; Fig. 4c)

**Internal evidence.** Fig. 4c shows a clear loop: switching at +11.5 mA (forward) and -12 mA (backward), return near 1 mA. The two switching currents agree within about 0.5 mA, so the response is reciprocal. The stated 0.84 is again (11.5 - 1)/(11.5 + 1), a loop width.

**Literature.** As for B-02 [C-001].

**Alternatives.** Heating hysteresis explains the curve.

**Standard practice.** As for B-02 (P-8).

**Strongest reading.** NbN shows strong hysteresis in the CCR, as Mo does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. 4c, p. 7
- **Would settle it:** Repeated switching currents at both polarities.
- **Summary:** NbN is clearly hysteretic in the CCR, but its positive and negative switching currents agree, so it is not nonreciprocal.

### C-06: No hysteresis in NbN in the 14 T system

**Claim (verbatim).** "with no appreciable hysteresis or current-direction asymmetry, as shown in Figure 4" (Sec. 3.2.4, p. 8; Fig. 4d)

**Internal evidence.** Fig. 4d shows one curve, labelled "I+ (forward)". Hysteresis is a difference between two sweeps and cannot be read from one. The text speaks of "positive and negative current sweeps" (p. 8), but no second sweep is shown or described. The sweep also stops at 4 mA, where the film is not clearly in its normal state.

**Literature.** None cited.

**Alternatives.** The film may be hysteretic beyond 4 mA. The rounded curve with finite slope is also what a film close to Tc shows, with or without good cooling.

**Standard practice.** Both sweep directions over the range used in the CCR (P-7).

**Strongest reading.** On one forward sweep to 4 mA the curve is odd in current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d, p. 7, legend shows the forward sweep only
- **Would settle it:** The backward sweep, over ± 20 mA, at 10 K.
- **Summary:** Only a forward sweep to 4 mA is shown, so absence of hysteresis cannot be judged.

### C-07: Identical electrical conditions for NbN

**Claim (verbatim).** "samples were also measured in both systems under identical electrical conditions" (Sec. 2, p. 3-4)

**Internal evidence.** Fig. 4c was taken to ± 20 mA and Fig. 4d to ± 4 mA, with a visibly finer step. The temperatures also differ, 10 K and 12 K. The paper gives these numbers but no reason, and gives no Tc for NbN.

**Literature.** None needed.

**Alternatives.** At 12 K the film is closer to its transition, so its critical current and hysteresis are smaller in any cryostat. The comparison cannot separate temperature from cooling.

**Standard practice.** One variable at a time (P-7).

**Strongest reading.** The same instruments were used on a NbN film in both systems.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c and 4d, p. 7, axes and temperature labels
- **Would settle it:** NbN at one temperature and one current range in both systems, with its R(T).
- **Summary:** The two NbN curves were taken at 10 K to 20 mA and at 12 K to 4 mA, so the conditions were not identical.

### C-08: NbN eta falls to zero

**Claim (verbatim).** "thin film decreases from 0.84 in the CCR to zero in the 14 T cryogenic system" (Sec. 3.2.4, p. 8)

**Internal evidence.** 0.84 is reproduced from Fig. 4c. Eq. 1 can be applied to a forward sweep, but Fig. 4d has no jump: the voltage rises smoothly from low current. No voltage criterion is given for either current, so "zero" states that a smooth curve is odd in current.

**Literature.** None cited.

**Alternatives.** As for C-07: higher temperature gives the same change.

**Standard practice.** A voltage criterion and an uncertainty (P-1).

**Strongest reading.** The loop seen at 10 K in the CCR is not seen in a forward sweep at 12 K in the 14 T system.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06, C-07
- **Basis:** paper: Fig. 4c and 4d, p. 7; Sec. 3.2.4, p. 8, no criterion
- **Would settle it:** As for C-07, with a stated voltage criterion.
- **Summary:** The zero comes from a smooth curve at another temperature and range, with no switching event or criterion.

### C-09: NbN lacks weak links

**Claim (verbatim).** "NbN is highly stable against oxidation under the present conditions and, therefore, is not expected to develop oxide-mediated Josephson weak links similar to those proposed in the Mo film." (Sec. 3.2.4, p. 7)

**Internal evidence.** No structure, composition or growth details are given for the NbN film. The statement is worded as an expectation.

**Literature.** None cited.

**Alternatives.** Sputtered films can have weakly coupled grain boundaries without oxide, so absence of oxide does not by itself mean absence of weak links.

**Standard practice.** At least R(T), thickness data and an image of the control film (P-6).

**Strongest reading.** NbN is a different superconductor in which oxide weak links are less likely.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2.4, p. 7, no NbN characterization
- **Would settle it:** Characterization of the NbN film (R(T), TEM or XPS).
- **Summary:** No data on the NbN film are given, so its lack of weak links is an assumption.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-05, C-06, C-07, C-08
- Registry changes made in this phase: none
