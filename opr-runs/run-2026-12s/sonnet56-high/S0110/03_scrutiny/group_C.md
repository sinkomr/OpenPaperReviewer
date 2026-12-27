# Group C: Comparison between cryostats and with NbN

### C-01: More symmetric response in the 14 T system

**Claim (verbatim).** "the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system" (Abstract)

**Internal evidence.** Fig. 4b: up and down traces nearly coincide, switching at +4.0 and −4.1 mA, returning at about −3 and +3 mA (±0.5 mA). Fig. 4a: switching ±12 mA, return ∓2 mA. So the hysteresis loop is much narrower in Fig. 4b. In polarity the two runs are equally symmetric: η from switching currents is 0.00 ± 0.04 (CCR) and −0.01 ± 0.13 (14 T, one step of 1 mA on 4 mA).

"Same film" is stated, but the resistive slope is about 2.7 Ω in Fig. 4b and 7.3 Ω in Fig. 4a (C-03).

**Literature.** A diode effect is a difference between I_c+ and |I_c−| [C-001]; there is none here to suppress.

**Alternatives.** The loop closes because the switching current fell from 12 to 4 mA, close to the retrapping current. A higher actual sample temperature, different contacts or a different piece would do that. None is excluded.

**Standard practice.** Same sample, mount-independent thermometry and identical protocol in both systems (P-4).

**Strongest reading.** In the 14 T run the hysteresis is much smaller.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. 4a,b; C-001
- **Would settle it:** Repeat both runs with an on-chip thermometer and the same bonded contacts.
- **Summary:** Hysteresis is smaller in the 14 T run; polarity symmetry is the same in both, so no asymmetry was suppressed.

### C-02: The 14 T system thermalizes the sample better

**Claim (verbatim).** "a 14T cryogenic system with improved sample thermalization" (Abstract)

**Internal evidence.** No thermal conductance, thermometer at the sample, or heating test is reported; Fig. 5 is a drawing. Both mounts use insulating tape; the difference asserted is helium vapour.

The transport data do not show it either (from traced values):

- Switching current at the same nominal 4.5 K: 12.2 mA (CCR), 4.0 mA (14 T). Better heat sinking does not lower a switching current; at zero voltage the film dissipates nothing.
- The return current is higher in the 14 T run (about 3.0 against 2.0 mA), the direction better cooling would give, but the resistive slope there is 2.7 times smaller, which alone would raise it by about 1.6 at equal power. I_r²R is (2.0 mA)² × 7.3 Ω = 29 µW and (3.0 mA)² × 2.7 Ω = 24 µW (about 16–46 and 17–33 µW for ±0.5 mA). This compares thermal links only if T_c minus bath temperature is the same in both runs, which the switching currents put in doubt: it neither shows nor excludes better cooling.

**Literature.** Thermal hysteresis is demonstrated by measuring the temperature of the structure [C-002].

**Alternatives.** The sample in the 14 T insert may sit warmer than the thermometer reads. A linear extrapolation of the CCR values (17 mA at 4 K, 12 mA at 4.5 K) gives 4 mA near 5.3 K; this is speculation, since contacts, a different piece or a trapped field could also lower I_s.

**Standard practice.** Thermometry at the sample and R(T) measured in both systems (P-3, P-4). The methods say R(T) was measured in the 14 T system, but it is not shown.

**Reply the paper allows.** A sample in helium vapour can be expected to couple better than one on a cold finger behind insulating tape (§3.2.4, Fig. 5). That is a design expectation, reasonable but not a demonstration for this mount.

**Strongest reading.** Vapour cooling could improve thermal contact; it is not demonstrated.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a,b and 5; C-002
- **Would settle it:** R(T) from both systems overlaid, and a calibrated on-chip thermometer under bias.
- **Summary:** No thermal measurement is given, and the lower switching current in the 14 T run argues against a colder sample.

### C-03: Same electrical configuration

**Claim (verbatim).** "The same four-probe configuration, current source, and nano-voltmeter were used for these measurements." (§2)

**Internal evidence.** The resistive branch is ohmic at about 7.3 Ω in Fig. 4a (R(T) gives about 7.5 Ω) and about 2.7 Ω in Fig. 4b, 37 % as much, up to 20 mA. NbN shows about 66 Ω (Fig. 4c) and at most 15 Ω at 4 mA (Fig. 4d, far below its range in 4c). The paper does not mention this.

**Literature.** Not needed.

**Alternatives.** Different voltage taps or contacts, a different piece, or a film that is only partly normal in the 14 T run. "Same instruments" may be true in all cases.

**Standard practice.** Normal-state resistance checked between setups (P-4).

**Strongest reading.** The same instruments were used; whether the same contacts and segment were measured cannot be told.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 4a, 4b
- **Would settle it:** R at 10 K measured in both systems.
- **Summary:** The 14 T resistive slope is 2.7 times smaller than in the CCR, with no explanation.

### C-04: η for Mo falls from 0.71 to 0.16

**Claim (verbatim).** "For the 128 nm thick Mo film η decreases from 0.71 in the CCR to 0.16 in the 14 T cryogenic system." (§3.2.4)

**Internal evidence.** The numbers reproduce, but only as switching-versus-retrapping ratios from one sweep: CCR (12 − 2)/(12 + 2) = 0.71; 14 T (4 − 3)/(4 + 3) = 0.14, or 0.16 with 4.0 and 2.9 mA. No uncertainty is given; with ±0.5 mA on each current, the 14 T value is uncertain by about ±0.1. The quoted 77.5 % and 4.4-fold follow arithmetically.

With currents of opposite polarity (the diode efficiency), η is 0.00 ± 0.04 and −0.01 ± 0.13.

**Literature.** See [C-001].

**Alternatives.** Not applicable beyond the definition.

**Standard practice.** Standard definition and uncertainties (P-2, P-10, P-12).

**Strongest reading.** A measure of hysteresis, (I_s − I_r)/(I_s + I_r), falls from about 0.7 to about 0.15.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Eq. 1, Fig. 4a,b; C-001
- **Would settle it:** Recompute η from I_s+ and |I_s−|.
- **Summary:** The values are hysteresis ratios, not diode efficiencies; the diode efficiency is zero within resolution in both runs.

### C-05: Eq. 1 quantifies the diode-like shift

**Claim (verbatim).** "For quantitative analysis the diode-like shift in the I-V characteristic is quantified by the parameter (η) calculated using equation.1" (§3.2.4)

**Internal evidence.** Below Eq. 1, I_C− is defined as the normal-to-superconducting current and I_C+ as the superconducting-to-normal current of one negative-to-positive sweep. Eq. 1 then compares switching with retrapping. It is non-zero for any hysteretic curve, however polarity-symmetric.

**Literature.** I_c+ and I_c− are the critical currents in the two opposite directions; retrapping currents are distinct [C-001].

**Alternatives.** None.

**Standard practice.** Standard definition (P-12).

**Strongest reading.** η measures the relative width of the hysteresis loop.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: §3.2.4, Eq. 1; C-001
- **Would settle it:** Use the two switching currents.
- **Summary:** Eq. 1 as defined measures hysteresis, not polarity asymmetry; the paper's diode signal comes from this.

### C-06: NbN in the CCR is hysteretic and nonreciprocal

**Claim (verbatim).** "At T = 10 K, the NbN film exhibits hysteretic and nonreciprocal I-V characteristics in the CCR" (§3.2.4)

**Internal evidence.** Fig. 4c: clear hysteresis. Switching at +11.6 and −12.2 mA, return near ∓1.1 mA: the traces are point reflections within one current step. η from switching currents is −0.02 ± 0.04.

**Literature.** See [C-001].

**Alternatives.** Hysteresis read as nonreciprocity.

**Standard practice.** As for B-02 (P-12).

**Strongest reading.** NbN is hysteretic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** Polarity-resolved switching statistics.
- **Summary:** Hysteresis is shown; nonreciprocity is not, since switching currents match within one step.

### C-07: NbN in the 14 T system is nearly symmetric without hysteresis

**Claim (verbatim).** "the response becomes nearly symmetric for positive and negative current sweeps, with no appreciable hysteresis or current-direction asymmetry, as shown in Figure 4 (d)." (§3.2.4)

**Internal evidence.** Fig. 4d has one trace, "I+ (forward)", from −4 to +4 mA. Read from the bitmap, it is point-symmetric within about 1 mV. In one full sweep the half where |I| falls then matches the half where |I| rises, so within this range there is neither polarity asymmetry nor hysteresis. It was taken at 12 K (not 10 K) over ±4 mA (not ±20 mA) and has no voltage jump; the CCR switching current (about 12 mA) is never reached. Its chord resistance at 4 mA is about 15 Ω against about 66 Ω in Fig. 4c.

**Literature.** Not needed.

**Alternatives.** At 12 K the film may be inside its resistive transition, or the range too small to reach switching.

**Standard practice.** Matched temperature and range (P-4, P-9).

**Strongest reading.** At 12 K and up to ±4 mA the trace is symmetric and not hysteretic. It does not show that the CCR loop disappears under the CCR's conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Both sweeps at 10 K to ±20 mA in the 14 T system.
- **Summary:** Symmetry holds for one 12 K trace up to ±4 mA; it does not show what happens at the CCR's temperature and currents.

### C-08: η for NbN falls from 0.84 to zero

**Claim (verbatim).** "The deduced η for NbN thin film decreases from 0.84 in the CCR to zero in the 14 T cryogenic system." (§3.2.4)

**Internal evidence.** 0.84 reproduces as switching versus return, (12 − 1)/(12 + 1) = 0.85, a hysteresis ratio (C-05). The Fig. 4d trace is point-symmetric, so any one voltage criterion used for both currents in Eq. 1 gives about zero; the paper states no criterion, and there is no switching jump.

**Literature.** See [C-001].

**Alternatives.** The switching feature is absent because the film was not driven to it: peak power about 0.24 mW (4 mA × 0.06 V) against about 10 mW at switching in Fig. 4c (12 mA × 0.8 V), at a different temperature.

**Standard practice.** Same T/T_c and current range (P-4).

**Strongest reading.** No asymmetry appears in a 12 K trace up to ±4 mA. The fall from 0.84 is not a like-for-like measure of cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** As for C-07.
- **Summary:** Zero follows from the symmetric 12 K trace, but that trace never reaches switching and is not comparable with the 10 K, ±20 mA value.

### C-09: NbN cannot have oxide weak links

**Claim (verbatim).** "NbN is highly stable against oxidation under the present conditions and, therefore, is not expected to develop oxide-mediated Josephson weak links similar to those proposed in the Mo film." (§3.2.4)

**Internal evidence.** Asserted. No XRD, XPS, microscopy, R(T) or T_c of the NbN film is shown, and its growth is not described.

**Literature.** NbN exposed to air forms a native oxide of about 0.5–1 nm within minutes, and in sputtered films oxygen can penetrate along grain boundaries [C-012]. In grainy 5 nm NbN films, grain oxidation after 72 h in dry air made intergrain connections resistive [C-011]. Thickness differs (5 nm against 100 nm), so this limits the assertion without showing weak links in this film.

**Alternatives.** Granular NbN with intrinsic weak links.

**Reply the paper allows.** A native oxide under 1 nm is a surface layer on a 100 nm film, and NbN is used for its chemical stability against oxidation [C-012]. That makes the expectation reasonable but shows nothing about the grain boundaries of this film.

**Standard practice.** Characterise a control before using it as one (P-5).

**Strongest reading.** NbN is likely less oxidised than Mo.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.2.4; C-011; C-012
- **Would settle it:** XPS depth profile and TEM of the NbN film.
- **Summary:** The control's freedom from weak links is assumed, not shown, and NbN does oxidise in air.

### C-10: Identical electrical conditions

**Claim (verbatim).** "NbN thin-film samples were also measured in both systems under identical electrical conditions to compare the two measurement environments." (§2)

**Internal evidence.** Fig. 4c: 10 K, ±20 mA, two sweep directions. Fig. 4d: 12 K, ±4 mA, one direction.

**Literature.** Not needed.

**Alternatives.** Unshown matched data may exist.

**Standard practice.** P-4.

**Strongest reading.** Same type of instrument.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Matched NbN data from both systems.
- **Summary:** The two NbN curves differ in temperature, current range and number of sweeps.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-05
- Registry changes made in this phase: none
