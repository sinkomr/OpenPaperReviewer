# Scrutiny, group D: Electrochemical performance

### D-01: One device at one low current

**Claim (verbatim).** "with an areal capacitance of 205 µF/cm2" (Abstract; Fig. 3f)

**Internal evidence.** 205 corresponds to the 0.01 µA (0.26 µA/cm2) point of device e4 (≈207). The abstract gives neither current nor device. At 0.01 µA discharge (≈2230 s) exceeds charge (≈1940 s) by about 1.15 times (Fig. 3d), and at 0.005 µA by 1.3-1.55 times (complete cycles of S19a), so these low-current values are not from balanced cycles. A charge-based value at 0.01 µA (≈200 µF/cm2) is still close to 205. Device e8 gives ≈170 at the same current (S20e). Capacitance uses the area of one electrode, energy uses two (Eqs. 2, 4).

**Literature.** No source needed.

**Alternatives.** Drift, a slow faradaic or relaxation current, or a current offset could lengthen discharge; none is examined. Fig. 3i shows about 100 % efficiency at 10 µA/cm2, so the imbalance is shown only at low current.

**Standard practice.** P-10, P-11, P-12: state device count, current, normalisation and resolve the efficiency above 100 %.

**Strongest reading.** Device e4 delivers roughly 150-210 µF per cm2 of one electrode at 0.26-2.6 µA/cm2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d-f, S19, S20, Eq. 2
- **Would settle it:** Steady-state GCD of several devices with charge and discharge capacities tabulated.
- **Summary:** One device at one low current, normalised to one electrode, where discharge already lasts somewhat longer than charge; a second device gives about 170.

### D-02: Follows from 0.0124 µWh/cm2 over an 8 nm electrode thickness only

**Claim (verbatim).** "volumetric energy density of ~15.5 mWh/cm3" (Abstract; p.6; Eqs. 3-5)

**Internal evidence.** 0.0124e-6 Wh/cm2 / 8e-7 cm = 15.5e-3 Wh/cm3: the arithmetic agrees. Over 28 nm: 0.0124e-6/2.8e-6 = 4.4 mWh/cm3. The electrode-only basis is stated in Methods, the SI, the Table S1 footnote and the Conclusions, but the abstract and p.6 set the number beside the 28 nm stack without it. Digitizing the positive-branch discharge of Fig. 3d (Eqs. 3-4) gives ≈0.016 µWh/cm2 at 0.01 µA and ≈0.017 at 0.005 µA, about 30 % above the stated maximum of 0.0124, so that maximum is not reproduced from the plotted traces. These are also the cycles whose discharge outlasts the charge (D-01).

**Literature.** Table S1 says its volumetric values are on electrode volume; its Wang et al. value matches the source's 15.7 mWh/cm3 [C-004], whose main text does not state the volume basis.

**Alternatives.** Not an interpretive claim.

**Standard practice.** P-13: give stack- and footprint-normalised values beside electrode-volume values.

**Strongest reading.** About 15.5 mWh per cm3 of electrode material; about 4 mWh per cm3 of the 28 nm stack.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 4-5, Fig. 3d, Table S1
- **Would settle it:** Report both normalisations in the abstract, and the cycle and integral behind 0.0124.
- **Summary:** Follows from 0.0124 µWh/cm2 over an 8 nm electrode thickness only; over the quoted 28 nm stack it is about 4.4 mWh/cm3.

### D-03: The plotted values run from about 215 to 11 µF/cm2.

**Check.** Fig. 3c endpoints match. The dip at 100 mV/s (≈61, below the 150 and 200 mV/s values) is not monotonic and is not explained; it does not change the stated endpoints.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The plotted values run from about 215 to 11 µF/cm2.

### D-04: The trend is shown

**Claim (verbatim).** "The extracted areal capacitance decreases from ~249 µF cm-2 to ~85 µF cm-2 with increasing current" (p.6; Fig. 3e,f)

**Internal evidence.** Points in Fig. 3f match the text. At 0.005 µA the discharge lasts 1.3-1.55 times the charge in each complete cycle (S19a). Q_dis/(ΔV A), ΔV = 2.5 V, from the plotted traces gives about 1.1-1.5 times the reported values (≈300 against 249 at 0.005 µA; ≈130 against 85 at 0.5 µA). At 0.005 µA the reported value lies between the charge-based (≈200) and discharge-based (≈300) figures, so the extraction rule used is not evident.

**Literature.** None needed.

**Alternatives.** A constant offset current, slow relaxation or noise would inflate discharge at the smallest currents.

**Standard practice.** P-11.

**Strongest reading.** Capacitance falls with current; the absolute values below about 1 µA/cm2 are not reliable as shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, S19a
- **Would settle it:** Tabulate Q_ch, Q_dis and the integration limits per cycle.
- **Summary:** The trend is shown, but the low-current values come from cycles with discharge longer than charge.

### D-05: The inputs (current

**Check.** The two units agree (1.09e-6/8e-7 = 1.36 W/cm3). At 0.5 µA over two 0.0384 cm2 electrodes (6.5 µA/cm2), a rough mean positive-discharge voltage of ≈0.4 V from Fig. S19c gives ≈3 µW/cm2, not 1.09. The current behind 1.09 is not stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S19c, Eqs. 6-7
- **Would settle it:** A table of E, P and Δt per current.
- **Summary:** The inputs (current, discharge time, energy) are not given and a rough estimate from Fig. S19c does not reproduce the value.

### D-06: One device

**Check.** S16b ends at about 72 % (±4) of the normalisation and starts near 95 %; S16a is noisy and starts near 80 %. One device (e7), CV at 1 V/s where the capacitance is small and resistive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S16a,b
- **Would settle it:** Retention for several devices with the normalisation stated.
- **Summary:** One device; the ±1.25 V trace ends near 70-75 %.

### D-07: The trace reaches about 0.1 V after about 4.3 h.

**Check.** The plotted trace starts near 1.16 V and reaches ≈0.1 V near 15500 s, matching the statement to reading accuracy. Half the voltage is lost within about half an hour, so 'moderate' is generous.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Summary:** The trace reaches about 0.1 V after about 4.3 h.

### D-08: Adding VMT changes the Nyquist plot strongly.

**Check.** S22 compares the same device (e8) with and without VMT: a large arc and inclined tail appear. The claim is about impedance only; it does not show that VMT raises capacitance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S22
- **Summary:** Adding VMT changes the Nyquist plot strongly.

### D-09: Fig. 3i shows ~35-40 %

**Check.** Fig. 3i: ≈108 to ≈65-70. S23b (e4) has drops to ≈15 µF/cm2 and ends near 78; S23e (e8) about 90 to 70. 'Stable and reproducible' is stronger than S23 shows. Caption current densities disagree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i, S23
- **Would settle it:** One table of retention per device with current density.
- **Summary:** Fig. 3i shows ~35-40 %, the two S23 devices show about 20-30 % with large transient drops; current density is given as 10 and as 5 µA/cm2.

### D-10: 160 matches the 1.3 µA/cm2 point but contradicts nothing only if the condition is stated

**Check.** Fig. 3f has ≈162 at 1.3 µA/cm2, so the number exists in the data. It is given without condition and differs from the abstract's 205.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Conclusions, Abstract, Fig. 3f
- **Would settle it:** One headline value with its current density.
- **Summary:** 160 matches the 1.3 µA/cm2 point but is stated without that condition, while the abstract gives 205.

### D-11: The paper's own 15.5 mWh/cm3 uses the same normalisation

**Claim (verbatim).** "a volumetric energy density of approximately 275 mWh cm-3, normalized to the active electrode volume" (Conclusions)

**Internal evidence.** Abstract, results and Table S1 give ~15.5 mWh/cm3 on electrode volume. 275 mWh/cm3 with h = 8 nm would need 0.22 µWh/cm2, about 18 times the maximum reported 0.0124.

**Literature.** None needed.

**Alternatives.** A leftover from an earlier draft or a different normalisation; neither is stated.

**Standard practice.** P-8.

**Strongest reading.** The data support about 15.5 mWh/cm3 (electrode volume).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Conclusions, p.6, Eq. 5, Table S1
- **Would settle it:** Correct the conclusion or show the data behind 275.
- **Summary:** The paper's own 15.5 mWh/cm3 uses the same normalisation; 275 is about 18 times larger and appears nowhere else.

### D-12: Competitive against four chosen liquid or gel devices on electrode volume

**Claim (verbatim).** "highlighting the competitive volumetric energy storage performance achieved within an exceptionally thin, fully solid-state, all-2D architecture" (p.6-7; Table S1)

**Internal evidence.** Table S1 lists four devices. Wang 15.7 mWh/cm3 and 0.42 µWh/cm2 agree with the source [C-004]; Lee's 127.5 µF/cm2 agrees [C-005]. Areal energy of this work (0.012) is the lowest listed, about 35 times below Wang.

**Literature.** Huang et al. report 75 mWh/cm3 for an MXene MSC [C-010] (the paper cites it for patterning); LiPON all-solid-state on-chip devices reach 50 µF/cm2 at 3 V [C-006]. Jiang and Hota values were not checked (abstracts only).

**Alternatives.** Electrode-only volume favours very thin electrodes over thick ones whatever the electrolyte.

**Standard practice.** P-13.

**Strongest reading.** Electrode-volume energy density of the same order as some published MSCs, with much lower areal energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; C-004; C-006; C-010
- **Would settle it:** A comparison including solid-state devices, stack volume and areal values.
- **Summary:** Competitive against four chosen liquid or gel devices on electrode volume; higher and solid-state comparators cited elsewhere are left out.

## Group D summary

- Verdicts: 3 Supported, 7 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
