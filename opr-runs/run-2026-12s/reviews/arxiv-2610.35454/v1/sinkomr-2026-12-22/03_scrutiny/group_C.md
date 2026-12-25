# Group C: Electrochemistry and poling

### C-01: n-type character

**Check.** All four Mott-Schottky curves have positive slope (Fig. 3a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Positive slopes are visible.

### C-02: Donor densities

**Claim (verbatim).** "The core–shell sample exhibited a higher donor density (~ 1019 cm⁻³) relative to pristine TiO₂ (~ 1016 cm⁻³)" (p. 8, Table 1)

**Internal evidence.** Calculation: N_d is proportional to 1/slope. Inset slopes are about 2.0, 1.8 and 1.36 (1e11 F-2 cm4 V-1) for 7.5, 15 and 20 min, so N_d(7.5)/N_d(15) ≈ 0.9. Table 1 gives 9.068e19 and 1.095e19, a ratio of 8.3. The 20/15 ratio (1.32) agrees with the slopes. A value near 9.1e18 for 7.5 min would fit; the printed exponent disagrees with Fig. 3a by about tenfold. Absolute values use geometric area on a rod array and an unstated permittivity.

**Literature.** No source cited.

**Alternatives.** Roughness changes apparent C and N_d by the square of the area factor.

**Standard practice.** State ε, area, fit window and frequency dependence (P-5).

**Strongest reading.** The core-shell electrodes show a far smaller 1/C² slope than bare TiO2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Table 1
- **Would settle it:** Correct the 7.5 min entry and state the fit parameters.
- **Summary:** Trend holds; the 7.5 min value disagrees with the plot.

### C-03: Onset shift direction

**Claim (verbatim).** "its onset potential was shifted cathodically by 0.26 V." (p. 8, Table 1)

**Internal evidence.** Table 1: TiO2 -0.384 V, 15 and 20 min -0.119 V. That is a shift of +0.265 V, toward positive (anodic) potential. Linear intercepts read from Fig. 3a are about -0.03 V (TiO2) and -0.18 V (core-shell), which would be cathodic by about 0.15 V, so the table and the plot disagree. The quantities behave as flat-band potentials, not photocurrent onsets (Fig. 3b onsets are near +0.3 V).

**Literature.** No source needed.

**Alternatives.** Sign error in the text, or wrong values in the table.

**Standard practice.** Show fit lines and intercepts (P-8).

**Strongest reading.** Either the table or the stated direction is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Table 1, Fig. 3a
- **Would settle it:** Show the Mott-Schottky fits and restate the shift.
- **Summary:** Table 1 values give an anodic shift.

### C-04: Unpoled enhancement over TiO2

**Check.** At 1.23 V the unpoled core-shell samples give 0.62-0.84 against 0.35 mA cm-2. At 0.75 V the 7.5 and 15 min samples (0.20, 0.19) lie below bare TiO2 (0.23). One electrode per condition is shown. The text cites Fig. 3a; the data are in Fig. 3b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Replicates, and state the potential range.
- **Summary:** Holds above about 0.85 V, not at all potentials.

### C-05: Volcano in the unpoled state

**Claim (verbatim).** "yielding a volcano-shaped thickness dependence with a maximum of 1.9 mA cm⁻² at 1.23 V vs RHE" (p. 8)

**Internal evidence.** The passage is about the unpoled state. Fig. 3b at 1.23 V gives 0.62, 0.74, 0.84 mA cm-2 for 7.5, 15, 20 min: monotonic, maximum at 20 min, and less than half of 1.9. A volcano with a 15 min maximum appears only after poling (Fig. 3c: 1.25, 1.89, 1.34; Fig. 3d: 0.86, 1.61, 1.16).

**Literature.** No source needed.

**Alternatives.** Figure 3 panels mislabelled; nothing in the paper indicates this.

**Standard practice.** Replicate electrodes (P-9).

**Strongest reading.** The narrower statement established is that after ±10 V poling the 15 min electrode is the highest of three, on one electrode each; as stated for the unpoled state it is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d, p. 8
- **Would settle it:** Replicate J-V for each thickness, unpoled and poled, with spread.
- **Summary:** Unpoled data are monotonic and reach 0.84, not 1.9.

### C-06: 1.9 mA cm-2 at 1.23 V

**Claim (verbatim).** "reached 1.9 mA cm⁻² at 1.23 V versus RHE under AM 1.5G illumination for the optimized 15-mins sample" (Abstract)

**Internal evidence.** Fig. 3c (+10 V poled) reads 1.89 ± 0.02 at 1.23 V. The abstract does not say it is poled; unpoled it is 0.74. Calculation: integrating the ASTM G173-03 global spectrum [C-009] up to 413 nm (3.0 eV, the gap the paper assigns) gives 1.86 mA cm-2 at unit absorption and conversion (1.75 for 3.02 eV). The reported value is at this limit. Calibration used a Si reference cell without a stated spectral-mismatch correction; no IPCE; electrode area and replicates unstated.

**Literature.** The hydrothermal analogue reached 1.43 [C-001].

**Alternatives.** Xe-lamp spectrum richer in UV than AM 1.5G; absorption tail below 3.0 eV; error in illuminated area; dark or poling-related transient current (dark traces in Fig. 3c are near zero).

**Standard practice.** IPCE integration, mismatch factor, masked area, several electrodes (P-2, P-7, P-9, P-12).

**Strongest reading.** One poled 15 min electrode showed 1.9 mA cm-2 under this lamp.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c, p. 15; C-009
- **Would settle it:** IPCE on the same electrode integrated against AM 1.5G, with a masked area.
- **Summary:** True only after poling, unreplicated, and at the AM 1.5G limit for a 3.0 eV gap.

### C-07: Exceeds hydrothermal benchmark

**Claim (verbatim).** "exceeding the established hydrothermal benchmark." (Abstract)

**Internal evidence.** 1.89 (poled) against 1.43 mA cm-2. Unpoled, the best value here is 0.84.

**Literature.** Wu et al. report 1.43 [C-001]; the abstract does not say whether that is a poled value, and the full text could not be read. Another hydrothermal study reports 0.78 [C-011].

**Alternatives.** Differences in lamp, area or TiO2 baseline between laboratories; the TiO2 baseline here (0.35) is below both cited baselines.

**Standard practice.** Like-for-like poling state and IPCE-checked values (P-7).

**Strongest reading.** The poled 15 min electrode gave a higher number than the published 1.43.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; C-001
- **Would settle it:** Compare unpoled with unpoled, and poled with poled, under mismatch-corrected light.
- **Summary:** Only the poled value exceeds it; unpoled values are well below.

### C-08: Same trend in every poling state

**Check.** Unpoled ordering at 1.23 V is 20 > 15 > 7.5 min; in both poled states it is 15 > 20 > 7.5 (Fig. 3b-d).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d
- **Would settle it:** Restrict to the poled states.
- **Summary:** Unpoled ordering differs.

### C-09: Negative poling suppresses below unpoled

**Claim (verbatim).** "negative poling (−p, antiparallel) suppressed the photocurrent density of all samples below their unpoled levels (Fig. 3d)." (p. 9)

**Internal evidence.** At 1.23 V: unpoled 0.62, 0.74, 0.84; after -p 0.86, 1.61, 1.16 mA cm-2 (7.5, 15, 20 min). All are higher after negative poling. Only the 7.5 min curve falls below its unpoled curve, and only below about 1 V.

**Literature.** No source needed.

**Alternatives.** Electrochemical or surface activation by the poling treatment itself, independent of polarity, would raise both.

**Standard practice.** Repeated measurements in a stated order (P-8).

**Strongest reading.** -p currents are lower than +p currents.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3d
- **Would settle it:** Same electrode measured unpoled, +p, -p, +p in sequence.
- **Summary:** All three samples are higher after -p than unpoled at 1.23 V.

### C-10: Self-polarization inference

**Claim (verbatim).** "The modest gain under +p poling, together with the pronounced loss under −p poling, indicates that the as-deposited STO shells are predominantly self-polarized along the favorable direction" (p. 9)

**Internal evidence.** Both premises fail. +p raises the current by factors of 2.0, 2.6 and 1.6 (7.5, 15, 20 min) and -p raises it too (C-09).

**Literature.** A vacancy-containing SrTiO3 also responds to field treatment [C-002].

**Alternatives.** Polarity-independent activation plus a smaller polarity-dependent part.

**Standard practice.** PFM of the as-grown shell (P-13).

**Strongest reading.** The as-grown polar direction is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-09
- **Basis:** paper: Fig. 3b-d
- **Would settle it:** Out-of-plane PFM phase of as-grown and poled films.
- **Summary:** Its premises disagree with Fig. 3.

### C-11: Photocurrent governed by ferroelectric polarization

**Claim (verbatim).** "the photocurrent density is reversibly and systematically governed by the ferroelectric polarization state." (p. 9)

**Internal evidence.** At 1.23 V, +p exceeds -p by 0.39, 0.28 and 0.18 mA cm-2 (7.5, 15, 20 min): a polarity dependence. Both exceed the unpoled values by more (C-09). No sequence of repeated switching on one electrode is shown, bare TiO2 was not poled, and it is not stated whether curves come from the same electrodes. No polarization is measured.

**Literature.** Field treatment changes PEC response through vacancy motion in SrTiO3-x [C-002].

**Alternatives.** Ion or vacancy migration, proton insertion, FTO or TiO2 reduction, surface cleaning, or contact changes under ±10 V for 10 min in a sandwich cell; none is tested.

**Standard practice.** Poled TiO2 control, switching cycles, decay with time, PFM or P-E loop (P-3, P-4, P-13).

**Strongest reading.** The photocurrent depends on poling history, and on polarity, in these single measurements. This drops the attribution to ferroelectric polarization, which is the content of the claim, so it is not counted as a narrower form of it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d, p. 15; C-002
- **Would settle it:** Poled bare TiO2 and several +/- cycles on one core-shell electrode, with PFM.
- **Summary:** Both polarities raise the current; no control or reversibility test.

### C-12: Turnover from transport resistance

**Check.** No resistance, impedance or transient measurement is reported. Unpoled data also show no turnover (C-05).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, p. 9
- **Would settle it:** EIS as a function of thickness.
- **Summary:** Asserted without a measurement.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-09, C-11, C-06
- Registry changes made in this phase: none
