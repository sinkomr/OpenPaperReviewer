# Phase 3: Group C, High-frequency drive

### C-01: No unity efficiency at 7 GHz

**Check.** Both edges of the zeroth step stay on their own side of zero up to the node in Fig. 3a,b; Fig. 3c stays within about ±33 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Summary:** Neither zeroth-step edge crosses zero and |eta| stays below about 35 %.

### C-02: Non-monotonic response at 7 GHz

**Claim (verbatim).** "The diode efficiency shows small initial increase with increasing P, followed by decrease to a broad dip at intermediate powers, and then increase again." (Sec. 2.2, p. 8; Fig. 3c)

**Internal evidence.** Phi+: about 20 % to 22 % near 5 dBm, then 11 % near 14 dBm, then rising. Phi-: |eta| 13-14 % at low power, 20 % near 9 dBm, about 1 % near 15-16 dBm. Flux-odd behaviour, which holds at 1.2 and 9.2 GHz, would make the branches mirror images. The unequal low-power values (20 against 13-14 %) suggest the two flux set points were not the symmetric pair, or drifted. The same kind of mismatch appears at 9.4 GHz (19.5 against 15.5 %).

**Literature.** Not applicable.

**Alternatives.** Flux offset or drift between the two maps; unequal I_sw resolution. No repeat or flux calibration between maps is reported.

**Standard practice.** Stating the flux of each map and its uncertainty, or one repeat (P-4, P-8).

**Strongest reading.** Both branches are non-monotonic with power at 7 GHz; the shape and depth of the dip are not the same at the two flux points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Flux sweeps at 7 GHz at several powers, as done at 9.2 GHz in Fig. S3.
- **Summary:** Non-monotonic in both branches, but the two branches differ by far more than the scatter and this is not discussed.

### C-03: Half-integer steps and harmonics

**Check.** Half-integer features are labelled and visible. Capacitance or nonequilibrium effects can also produce fractional steps, but the dc diode effect independently requires a second harmonic (A-03) [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b,d,e; C-001
- **Summary:** Half-integer steps are visible and agree with the second harmonic needed for the dc diode effect.

### C-04: Sign reversal at 9.2 GHz

**Claim (verbatim).** "As the microwave power increases, 𝜂 initially exhibits a weak power dependence, and then drops to zero and undergoes a sign-reversal with further increasing 𝑃" (Sec. 2.2, p. 8; Fig. 3f; Fig. S3)

**Internal evidence.** Fig. 3f: the two branches cross zero near 9.5 dBm and reach about -39 % and +33 % near 13 dBm, far above the point scatter. Fig. S3 repeats it as flux sweeps: eta(Phi) at 10, 11 and 12 dBm is opposite in sign to that at 5 dBm, periodic and odd in flux (P-4, P-11).

**Literature.** Predicted for ac-driven interferometers [C-002][C-004]. An earlier experiment from an overlapping group also reports power-switched polarity in InSb SQUIDs [C-005].

**Alternatives.** A flux jump would not give a smooth crossing in both branches and in flux sweeps.

**Standard practice.** One device and one cooldown; adequate for an observation.

**Strongest reading.** As claimed, for SQUID-1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f; paper: Fig. S3
- **Summary:** Both flux points cross zero together near 9.5 dBm and flux sweeps at 10-12 dBm independently show the reversal.

### C-05: Oscillations at high power

**Claim (verbatim).** "followed by oscillations at higher powers." (Sec. 2.2, p. 8; Fig. 3f)

**Internal evidence.** After the first reversal |eta| at 9.2 GHz peaks near 13 dBm, falls, and peaks again near 18.4 dBm, in both branches. It does not change sign again up to 20 dBm: the oscillation is in magnitude, not polarity. Many points above 14 dBm take simple ratios (0, 1/13, 1/11, 1/9, 1/7, 1/5, 1/3), which is what integer counts of a finite bias step give when I_sw is only a few to some tens of steps (my inference; the step is not stated). Point-to-point resolution there is of order 5-30 points.

**Literature.** Oscillatory eta(P) is predicted [C-002].

**Alternatives.** Quantization noise explains the fine structure; it does not easily explain the matching broad maxima.

**Standard practice.** The bias step and the threshold defining I_sw should be stated (P-3, P-9).

**Strongest reading.** The magnitude of the reversed efficiency varies non-monotonically at high power; values where I_sw is small are coarse.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; paper: Fig. S4e
- **Summary:** The magnitude rises and falls coherently in both branches, though the resolution is coarse and the sign stays reversed.

### C-06: Reversal at 9.4 and 10.8 GHz

**Check.** Fig. S4e crosses near 14.5 dBm and Fig. S5c near 18 dBm. At 10.8 GHz the reversed values reach only about ±10-14 % at the end of the range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4e; paper: Fig. S5c
- **Summary:** Both supplementary figures show the two branches crossing.

### C-07: Frequency-driven evolution

**Claim (verbatim).** "the dependence of the diode efficiency evolves from monotonic enhancement with increasing microwave power in the adiabatic regime to non-monotonic behavior beyond this regime, and ultimately to sign-reversal" (Abstract)

**Internal evidence.** SQUID-1: monotonic at 1.2 GHz, non-monotonic at 7.0 GHz, reversed at 9.2, 9.4 and 10.8 GHz. SQUID-2: monotonic at 1.45 GHz, non-monotonic at 8.0 GHz, no reversal (A-05).

**Literature.** The progression is what RSJ theory predicts with rising drive frequency [C-002].

**Alternatives.** Antenna coupling varies with frequency, so different maps cover different ac-current ranges; each map nevertheless reaches past the node or shows the crossing.

**Standard practice.** Five frequencies on one device is adequate to show the progression in that device (P-8).

**Strongest reading.** As claimed, for SQUID-1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 3c, 3f; paper: Figs. S4e, S5c
- **Summary:** The progression is measured in SQUID-1 at five frequencies; SQUID-2 shows only the first two stages.

### C-08: Reversal power rises with frequency

**Claim (verbatim).** "This trend is also observed experimentally for 𝑓 = 9.2 GHz, 9.4 GHz, and 10.8 GHz, where the power required for polarity reversal increases with increasing frequency" (Sec. 2.2, p. 10)

**Internal evidence.** Reversal is at about 9.5, 14.5 and 18 dBm generator power at 9.2, 9.4 and 10.8 GHz. The paper states that the power at the device is unknown because the antenna coupling is unknown (p. 13). The zeroth step closes at about 13.5-14 dBm at 9.2 GHz and about 18 dBm at 9.4 GHz (±1 dB), so reversal sits about 4 dB below closure in both: the 5 dB 'shift' is coupling. In my RSJ run with the paper's model, changing Omega by 2 % (0.80 to 0.817) moves the first reversal by about 0.1 dB, against about 5 dB observed. At 10.8 GHz the step has not closed by 20 dBm, so no comparison is possible.

**Literature.** Frequency-dependent antenna coupling is noted in the earlier work on the same kind of set-up [C-005].

**Alternatives.** Coupling resonances of antenna and wiring explain the whole shift between 9.2 and 9.4 GHz.

**Standard practice.** Compare on an axis fixed by the device, such as drive relative to first node or current calibrated from the 1st-step widths (P-14).

**Strongest reading.** Reversal is seen at all three frequencies; the data do not show how its drive amplitude depends on frequency. The abstract and Sec. 3 (p. 11) do not use this trend: their frequency dependence rests on the change of behaviour from 1.2 to 9.2 GHz, so removing the sentence leaves them standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.2; paper: Figs. 3, S4, S5; C-005
- **Would settle it:** Replot eta against drive calibrated at each frequency by the node position or a Shapiro-step fit.
- **Summary:** Generator power is not comparable across frequencies; measured from the step node, 9.2 and 9.4 GHz reverse at the same drive.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
