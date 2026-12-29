# Phase 3: group B, Junction transport

### B-01: gap voltage

**Check.** Table 1 gives Vg = 5.53–5.58 mV for four junctions and Fig. 2 shows the current rise near ±5.6 mV. It agrees with the 5.6 mV of ref 22 [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Four I-V curves and Table 1 show 5.53–5.58 mV.

### B-02: low subgap leakage

**Claim (verbatim).** "low subgap leakage currents" (Abstract; Sec. 4)

**Internal evidence.** Recomputed Rsg/RN: 673/40.0 = 16.8; 460/12.3 = 37.4; 5.7k/64.3 = 89; 385k/3.83k = 101. All match Table 1. Fig. 2 shows clear gap structure and small subgap current, visibly larger for (a) (about 4.5 µA at 3 mV, 3 mV/673 Ω).

**Literature.** Ref 22 reports Rsg/RN ≈ 60 at 2.2 A/cm² and above 10 at 25 kA/cm² [C-001]; ref 29 reports 121 [C-002].

**Alternatives.** Heating or noise would raise, not lower, subgap current.

**Standard practice.** P-12: values are given for four junctions, at 3 mV and 2.3 K.

**Strongest reading.** The four junctions shown, Jc 1.13 to 1.21k A/cm², have low dc subgap leakage, lower at low Jc.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 2
- **Summary:** Table 1 ratios recompute and are in line with earlier NbN junctions, for the four junctions shown.

### B-03: Rsg/RN values

**Check.** Values recompute from Table 1 (see B-02); 89 is a lower bound and 101 is consistent with "approximately 100".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Text matches Table 1 and its ratios recompute.

### B-04: tabulated Ic

**Claim (verbatim).** "The critical current Ic listed in the second column of Table 1 was directly obtained from the measured current–voltage characteristics." (Sec. 3; Table 1)

**Internal evidence.** For junction c Table 1 gives Ic = 64.3 µA, the same digits as its RN = 64.3 Ω. Fig. 2c shows the zero-voltage current reaching about ±49 µA, and the tabulated IcRN = 3.18 mV gives 3.18 mV / 64.3 Ω = 49.5 µA. 64.3 µA × 64.3 Ω would be 4.13 mV. Junctions a and b agree: 81.4 × 40.0 = 3.26 mV, 273 × 12.3 = 3.36 mV.

**Literature.** Not applicable.

**Alternatives.** A transcription error copying RN into the Ic cell explains all the numbers.

**Standard practice.** P-8.

**Strongest reading.** Ic for a and b is as tabulated; for c it is about 49.5 µA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1 row c; paper: Fig. 2c
- **Would settle it:** Correct the Ic entry of junction c.
- **Summary:** Junction c is listed as 64.3 µA but Fig. 2c and its own IcRN give about 49.5 µA.

### B-05: comparable to earlier junctions

**Claim (verbatim).** "The obtained gap voltages and subgap leakage currents were comparable to those previously reported for NbN/AlN/NbN junctions fabricated using different processes" (Sec. 3, p. 3)

**Internal evidence.** Table 1 gives 5.53–5.58 mV and Rsg/RN of 17 to 101.

**Literature.** Ref 22: 5.6 mV, Rsg/RN ≈ 60 at 2.2 A/cm², above 10 at 25 kA/cm² [C-001, abstract]. The comparison holds at low Jc; at 1.21 kA/cm² the value of 16.8 is compatible with a ">10 at 25 kA/cm²" bound but does not show equal quality at high Jc.

**Alternatives.** None relevant.

**Standard practice.** A same-voltage, same-Jc comparison would sharpen it (optional).

**Strongest reading.** Gap and low-Jc leakage are comparable with ref 22.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Table 1
- **Summary:** Matches the figures in the abstract of ref 22.

### B-06: process does not degrade junctions

**Claim (verbatim).** "These results indicate that the fabrication process applied in this work does not degrade the electrical characteristics of the junctions." (Sec. 3, p. 3)

**Internal evidence.** No junction from the same trilayer was made by a reference process; the argument is a comparison with other films and processes.

**Literature.** Ref 22 sets the benchmark [C-001]; its IcRN is 3.5 mV, the present 3.18–3.35 mV.

**Alternatives.** A modest degradation could be hidden by film-to-film differences.

**Standard practice.** P-5: a split-wafer control would be needed for a strict statement.

**Strongest reading.** The process yields junctions of a quality in the range reported earlier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, no same-trilayer control; C-001
- **Would settle it:** Junctions from one trilayer processed both ways.
- **Summary:** Comparable quality is shown; absence of degradation has no same-trilayer control.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
