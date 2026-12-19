# Group C: Comparison between the two cryostats and the NbN reference

Sources used in this group: C-001, C-002 (as in Group B).

Readings from Fig. 4 at 300 dpi, enlarged (±0.4 mA unless stated).
- Fig. 4a, Mo, CCR, 4.5 K: I_sw = +12.1 (forward), −12.0 (backward); I_r = −2.0 (forward), +2.1 (backward); normal branch 0.15 V at 20 mA = 7.5 Ω.
- Fig. 4b, Mo, 14 T system, 4.5 K (22.4 px per mA): I_sw ≈ +4.2 (forward), −4.0 (backward); I_r ≈ −3.0 (forward), +3.9 (backward) (±0.5 mA; Phase 7 re-reading from the pixel positions gave I_sw ≈ +4.0 and −3.9, I_r ≈ +3.4 and −3.3, ±0.4 mA, so the 14 T return current is 3.0 to 3.9 mA and I_r/I_sw lies between 0.7 and 0.9); resistive branch from 0.012 V at 5 mA to 0.054 V at 20 mA, 2.8 ± 0.3 Ω.
- Fig. 4c, NbN, CCR, 10 K: I_sw = +11.6, −12.1; I_r = −1.3, +1.2; branch ≈ 65 Ω.
- Fig. 4d, NbN, 14 T system, 12 K: forward sweep only, ±4 mA, a smooth S-shaped curve with no jump.

With η = (I_sw − I_r)/(I_sw + I_r) as defined in Eq. 1, I_r/I_sw = (1 − η)/(1 + η): η = 0.71 ↔ 0.17, η = 0.16 ↔ 0.72, η = 0.84 ↔ 0.087.

### C-01: The 14 T trace is more symmetric

**Claim (verbatim).** "for the same film measured in the 14 T cryogenic system, the hysteretic I-V behavior persists, but the pronounced current-direction asymmetry is largely suppressed, resulting in a nearly symmetric I-V response" (Sec. 3.2.4, p. 8)

**Internal evidence.** Fig. 4b shows the forward and backward traces nearly on top of each other: switching about 4.0 to 4.2 mA, return about 3.0 to 3.9 mA, so I_r/I_sw ≈ 0.7 to 0.9 (0.72 from the paper's η) against ≈ 0.17 in the CCR (4a): the hysteresis is about four times smaller. The loop is point-symmetric in both cryostats (B-03), so the quantity that changes is the width of the hysteresis, not an asymmetry. Three other quantities also differ between 4a and 4b at the same nominal 4.5 K: the switching current is about 3 times lower (4.0 to 4.2 against 12.1 mA), the resistive branch is 2.8 against 7.5 Ω, and the Tc in the 14 T system is not shown. With the 1 mA step stated for the CCR (p. 3) and a switching current of 4 mA, the step is a quarter of the current scale in 4b.

**Literature.** none needed.

**Alternatives.** (i) The film sits at a different effective temperature in the 14 T system: with I_c ∝ (1 − T/Tc)^n and n between 1 and 2, a ratio of 0.33 to 0.35 between the two switching currents corresponds to T ≈ 5.0 to 5.4 K for the 14 T sample if the CCR sample is at 4.5 K (calculation, Tc = 5.8 K: n = 1 gives T = 5.8 × (1 − 0.2241 × 0.34) = 5.36 K, n = 2 gives T = 5.8 × (1 − 0.2241 × 0.34^0.5) = 5.04 K, with 1 − 4.5/5.8 = 0.2241), a 0.5 to 0.9 K offset; this is a hypothesis. (ii) A different film piece, contacts or voltage-probe spacing (the resistive branch differs by 2.7). (iii) A different source or filtering in the two set-ups (6221 or 2400 are both named, p. 3). Nothing in the paper excludes these.

**Standard practice.** A like-for-like comparison shows Tc (or R(T)) in each cryostat and the same sweep protocol (P-26). Not done.

**Strongest reading.** In the 14 T system the same film shows a loop whose return current is much closer to its switching current (I_r/I_sw about 0.7 against 0.17), with the loop symmetric in both systems; the switching current and the resistive slope also differ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** R(T) and I-V of the same film at the same thermometer temperature in both systems, with sweeps at both orders and a step small against I_sw.
- **Summary:** The hysteresis shrinks from I_r/I_sw ≈ 0.17 to ≈ 0.7; the loop is symmetric in both, and I_sw also drops threefold.

### C-02: "Improved thermalization" in the 14 T system

**Claim (verbatim).** "the present configuration provides more effective thermal coupling to the sample through the combined heat-removal pathways described in the experimental section" (Sec. 3.2.4, p. 8)

**Internal evidence.** The only evidence is Fig. 5 (a schematic), the nominal cooling capacities (CCR "1-1.5 W", 14 T system "0.2-0.5 W", the latter described as "lower than that of the CCR"), and Fig. 6. The experimental section (Sec. 2) does not describe heat-removal pathways at all; they appear in Sec. 3.2.4. No sample temperature, no thermometer position, no thermal conductance and no Tc in the 14 T system is given. Fig. 5 shows an insulating-tape layer between sample and holder in both mounts, so the path from film to bath includes the same tape in both. The data of C-01 point two ways: a smaller hysteresis is what better cooling would give, but a threefold lower switching current is not.

**Literature.** none needed (an exchange-gas or vapour-cooled sample generally has a better thermal link than a bare cold finger in vacuum is common knowledge; recollection, not verified).

**Alternatives.** A sample at a different temperature from the thermometer in either system; different contacts.

**Standard practice.** The thermal link is shown by a measurement: R(T) or Tc in each system, a sweep-rate dependence, or the temperature of the sample under power (P-5, P-25, P-26).

**Strongest reading.** The 14 T sample is in helium vapour and the CCR sample is not; this is a plausible reason for a better link, which the paper does not measure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 3.2.4, p. 8; Sec. 2
- **Would settle it:** the sample temperature as a function of dissipated power in each system.
- **Summary:** A better link is plausible in helium vapour, but no temperature or conductance is measured.

### C-03: η = 0.71 and 0.16

**Check.** From the readings above: CCR, η = (12.1 − 2.0)/(12.1 + 2.0) = 0.72, spread 0.66 to 0.77 for ±0.4 mA; 14 T, η = (4.2 − 3.0)/(4.2 + 3.0) = 0.17 from the first reading and (4.0 − 3.4)/(4.0 + 3.4) = 0.08 from the Phase 7 re-reading, spread about 0 to 0.31 for ±0.5 mA, because the difference is about one current step. The quoted 0.71 and 0.16 agree with the figures within these uncertainties (the 14 T value only loosely). The quoted values carry no uncertainty (P-3, P-4); the 14 T value is poorly determined (±0.14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both values reproduce from Fig. 4a–b (0.72 and 0.17); the 14 T value has an uncertainty near ±0.14.

### C-04: 77.5% and 4.4-fold

**Check.** 1 − 0.16/0.71 = 0.775; 0.71/0.16 = 4.44. Arithmetic is right. With the uncertainties of C-03 the ratio spans about 2-fold to 25-fold.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The percentage and the ratio follow from the two quoted values.

### C-05: η as a measure of the "diode-like shift"

**Claim (verbatim).** "the diode-like shift in the I-V characteristic is quantified by the parameter" (Sec. 3.2.4, p. 8; Eq. 1 on p. 8)

**Internal evidence.** Eq. 1 is η = (|I_c+| − |I_c−|)/(|I_c+| + |I_c−|), with "I_C- ... the switching current corresponding to the transition from the normal state to the superconducting state" and "I_C+ ... from the superconducting state to the normal state during a negative to positive current sweep". Both are currents of one sweep leg: I_C+ is the switching current and I_C− the return current. Hence η = (I_sw − I_r)/(I_sw + I_r), a measure of the width of the hysteresis; it is not zero for a reciprocal, hysteretic loop. In Fig. 4a the true polarity comparison gives 0.004 ± 0.023 (B-03), while η = 0.72.

**Literature.** C-002 defines the diode efficiency from the critical currents "along positive" and "negative direction" with the same meaning in both; C-001 compares I_c+ with |I_c−| and I_r+ with |I_r−|.

**Alternatives.** The authors' reply is that "diode-like shift" is their name for the separation of the two sweep branches, and that η quantifies that separation as defined. This is correct as a description of Eq. 1, and it is why the verdict is Partially Supported and not Contradicted: the narrower statement that stands is that η is an index of the width of the I-V hysteresis (switching against return current of one sweep). It does not stand as a measure of a polarity (diode) shift, which is what the name, the Introduction (p. 1, "Ic+ ≠ Ic-") and Fig. 1b's caption ("diode-like asymmetry") imply.

**Standard practice.** P-23: both currents are switching currents of opposite polarity.

**Strongest reading.** η as defined quantifies the switching-to-return asymmetry (hysteresis) of a leg and is a usable index for comparing cryostats; it does not quantify a diode shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1 and definitions, p. 8; Fig. 4a; C-002
- **Would settle it:** the same table recomputed with I_c+, |I_c−|, I_r+, |I_r−|.
- **Summary:** Eq. 1 compares a switching with a return current: η indexes hysteresis width, not a polarity (diode) shift.

### C-06: NbN is hysteretic in the CCR

**Check.** Fig. 4c: voltage appears at +11.6 mA going up and disappears near +1.2 mA going down; the same at negative current. A hysteretic loop, as stated. The NbN film is not characterized (no Tc, R(T), thickness method; C-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4c shows a switching current near 12 mA and a return near 1 mA.

### C-07: NbN is nonreciprocal in the CCR

**Check.** In Fig. 4c I_c+ = 11.6 mA and |I_c−| = 12.1 mA (±0.4), a polarity parameter of −0.02 ± 0.02; the return currents +1.2 and −1.3 mA. The NbN loop is point-symmetric just as the Mo loop (B-03). The "nonreciprocal" label rests on the same use of η (C-05) as for Mo.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4c
- **Would settle it:** the raw sweeps with both polarities.
- **Summary:** Fig. 4c switching currents are +11.6 and −12.1 mA; the polarity parameter is −0.02 ± 0.02.

### C-08: NbN has no oxide weak links

**Claim (verbatim).** "NbN is highly stable against oxidation under the present conditions and, therefore, is not expected to develop oxide-mediated Josephson weak links similar to those proposed in the Mo film." (Sec. 3.2.4, p. 7)

**Internal evidence.** No statement of how the NbN film was made, what its thickness, composition, Tc or R(T) are, or what structure it has. The film is shown only in Fig. 4c–d. "Under the present conditions" is not defined. The NbN film is 100 nm thick, labelled "NbN-100 nm".

**Literature.** none opened; reactively sputtered NbN films are commonly granular and carry a native surface oxide (recollection, unverified).

**Alternatives.** The authors could reply that the text only says NbN "is not expected to develop" such links, an expectation and not a claim of absence. The Conclusion (p. 10) then restates it as fact ("despite the absence of the oxide-mediated weak-link structure proposed for Mo"), so the premise is used as established. The NbN film may be granular or have intergranular weak links of its own, so the comparison does not isolate "no weak links".

**Standard practice.** A reference sample is characterized as the sample is (P-6, P-27).

**Strongest reading.** The NbN film is another superconducting film with a hysteretic I-V curve; its freedom from weak links is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2.4, p. 7 (asserted); Fig. 4c–d (the only NbN data)
- **Would settle it:** NbN growth details, Tc, R(T) and structure.
- **Summary:** The absence of weak links in NbN is asserted; the NbN film has no characterization.

### C-09: NbN η falls from 0.84 to zero

**Claim (verbatim).** "for NbN thin film decreases from 0.84 in the CCR to zero in the 14 T cryogenic system" (Sec. 3.2.4, p. 8)

**Internal evidence.** The CCR value reproduces: (11.6 − 1.3)/(11.6 + 1.3) = 0.80, (12.1 − 1.2)/(13.3) = 0.82, each ±0.04, against 0.84. Fig. 4d has no switching or return current: it is a smooth curve from about −3 mA to +3 mA with no jump, a forward sweep only (legend: "I+ (forward)"), over ±4 mA against ±20 mA in 4c, at 12 K against 10 K. A parameter built from I_sw and I_r has no switching or return current to use. Calling η zero is a defensible convention for a trace without hysteresis, but it is then a statement about this trace and not a measurement of a diode shift, and it cannot be compared with 0.84 unless the range, temperature and sweep legs are the same. The reduced temperature may be the cause of the smooth shape: the film's Tc is not stated, so 12 K may be near Tc. Hysteresis cannot be assessed from one sweep direction, although the text states "no appreciable hysteresis".

**Literature.** none needed.

**Alternatives.** A transition rounded by being near Tc, or by a different current range; the comparison with 4c is not at the same reduced temperature.

**Standard practice.** The same current range, both sweep directions, and a temperature stated relative to Tc (P-26, P-27).

**Strongest reading.** The CCR value reproduces; in the 14 T system the NbN film shows a smooth, non-switching I-V curve over ±4 mA at 12 K, for which η is not defined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 4d
- **Would settle it:** NbN I-V in both systems at the same reduced temperature, with both sweep legs over the same range.
- **Summary:** 0.84 reproduces; the 14 T NbN curve has no switching, so η = 0 is only a convention, and the conditions differ.

### C-10: "Identical electrical conditions"

**Claim (verbatim).** "NbN thin-film samples were also measured in both systems under identical electrical conditions to compare the two measurement environments." (Sec. 2, pp. 3–4)

**Internal evidence.** In Fig. 4 the NbN panels differ in temperature (10 K against 12 K; a thermal, not an electrical, condition, and stated in the caption), current range (±20 mA against ±4 mA), sweep legs shown (both against forward only) and voltage scale (±2 V against ±0.06 V). The verdict rests on the current range and the sweep legs, which are electrical conditions and are not the same. Sec. 2 gives the sweep as +20 mA to −20 mA in 1 mA steps; Fig. 4d does not cover that. For Mo, the same range is shown in 4a and 4b.

**Literature.** none needed.

**Alternatives.** The 14 T NbN sweep may have been run over a narrower range deliberately; the paper does not say.

**Standard practice.** The two cryostat conditions differ in one variable (P-26).

**Strongest reading.** The Mo traces were taken over the same current range; the NbN traces were not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c–d axes and labels; Sec. 2, pp. 3–4
- **Would settle it:** the protocol and raw NbN data of both systems.
- **Summary:** The NbN panels differ in temperature, current range and sweep legs shown.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-05, C-06, C-07, C-09 (D-07, D-01, E-03)
- Registry changes made in this phase: none
