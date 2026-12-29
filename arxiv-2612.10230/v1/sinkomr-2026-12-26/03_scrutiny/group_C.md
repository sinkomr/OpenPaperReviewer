# Phase 3: Group C, TLS spectroscopy

### C-01: Fewer strong TLSs in SiO2 junctions

**Claim (verbatim).** "Comparative TLS spectroscopy reveals lower spectral densities of strongly coupled TLSs in SiO2 junctions." (Abstract)

**Internal evidence.** All three SiO2 flux qubits (16.9-21.3 /GHz) lie below both Al2O3 qubits (46.7, 69.5); the pair measured simultaneously in one band gives 46.7 vs 17.4; the gap survives cutoff percentiles 1-5 (ED Fig. 8). Fixed-frequency qubits give 151 vs 246 /GHz. But both Al2O3 flux qubits are on one chip (SI p.23); chips for the fixed-frequency set are not stated. Its witness qubits have T2E/T1 of about 0.2, which lies inside the 0.1-0.6 of the chips carrying SiO2 qubits 3 and 4 (only the qubit 5 chip is at 1.2), so witness quality does not by itself explain the gap.

**Literature.** Junction-defect number scales with junction area [C-006]; the junction areas of the flux qubits are not given. The group's earlier work found echo coherence depends strongly on junction deposition vacuum [C-001].

**Alternatives.** (1) Chip or deposition-run differences (water and hydrocarbons, ED Fig. 9): not excluded. (2) Different junction areas: not stated. (3) Frequency band: partly excluded by the matched pair.

**Standard practice.** Controls made in interleaved runs, several chips per type, areas stated (P-4, P-11, P-16).

**Strongest reading.** The SiO2-junction qubits measured here show fewer resolved TLSs than the Al2O3-junction qubits measured here, by about 1.6 (fixed frequency) to 3 (flux tunable).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 5; paper: SI p.23; paper: ED Fig. 11
- **Would settle it:** Al2O3 and SiO2 junctions of equal area, alternated across several runs in the same chamber, scored blind with the same pipeline.
- **Summary:** Measured qubits differ clearly, but the flux-tunable Al2O3 arm is a single chip with unstated junction areas, so a material-level difference is not isolated.

### C-02: Densities 18.6 and 58.1

**Check.** (69.5+46.7)/2 = 58.1; (17.4+21.3+16.9)/3 = 18.5; ratio 3.1 (P-10). No uncertainty is given on the ratio; qubit-to-qubit spread is visible in Table 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 5
- **Summary:** Follows from Table 5 with equal qubit weights.

### C-03: Every SiO2 qubit lower

**Check.** Highest SiO2 value 21.3, lowest Al2O3 46.7 /GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 5
- **Summary:** Table 5 shows no overlap.

### C-04: TLSs come from junction oxides

**Claim (verbatim).** "their different TLS densities suggest that the observed TLSs arise predominantly from these junction-associated oxides" (p.3)

**Internal evidence.** The inference needs everything else equal. Flux-bias coupling, bands, chips and deposition conditions differ, and the paper itself reports fabrication variability.

**Literature.** Area-scaling studies place many detectable defects in junction barriers [C-006].

**Alternatives.** Chip-level surface or interface TLSs that differ between runs.

**Standard practice.** Field-bias spectroscopy to locate defects, which the paper proposes as future work (P-16).

**Strongest reading.** A large share of resolved TLSs in these qubits is plausibly junction related.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI p.23; C-006
- **Would settle it:** DC electric-field and strain tuning to classify TLS locations.
- **Summary:** A nominally shared stack on separate chips and runs does not isolate the oxides.

### C-05: Modest rise in coupling and width

**Claim (verbatim).** "The reduction in density is accompanied by a modest increase in the mean coupling rate, g/(2πVzpf ), from 17.1 kHz µV−1" (p.3; Table 5)

**Internal evidence.** SiO2 couplings 28.5, 19.5, 10.8 against Al2O3 17.3, 16.9; combined 19.8 vs 17.1. Half-widths 14.2, 8.7, 2.5 vs 4.5, 4.9. No uncertainties.

**Literature.** None needed.

**Alternatives.** Qubit-to-qubit fabrication variation, noted by the paper.

**Standard practice.** Intervals by qubit (P-3).

**Strongest reading.** Pooled means are higher for SiO2; per-qubit values straddle the Al2O3 values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 5
- **Would settle it:** More qubits per type with intervals.
- **Summary:** Per-qubit SiO2 values span a factor of 2.6 in coupling, so a 16 % rise is not resolved.

### C-06: Deposition background and variability

**Check.** The wording is 'may contribute'. The RGA scans are not from the studied runs, as the SI states; [8] reports a vacuum effect on coherence [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p.23, ED Fig. 9; C-001
- **Summary:** A hedged hypothesis consistent with witness-qubit data.

### C-07: Fixed-frequency density also lower

**Check.** Means and boxes agree in direction; boxes overlap and no interval or chip assignment is given (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 11
- **Summary:** 151 vs 246 TLS/GHz over three qubits each.

### C-08: Fixed-frequency widths comparable

**Claim (verbatim).** "with comparable coupling strengths and linewidths between the two junction types" (p.3)

**Internal evidence.** The means differ by a factor 3.3 in linewidth and 1.5 in coupling, but the boxes of ED Fig. 11c, d have similar medians, with a much wider upper range in linewidth for SiO2.

**Literature.** None.

**Alternatives.** 'Comparable' may refer to medians; the text cites no medians.

**Standard practice.** State medians with intervals.

**Strongest reading.** Median couplings and linewidths are comparable; means are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p.26, ED Fig. 11c, d
- **Would settle it:** Report medians, means and intervals together.
- **Summary:** Medians in ED Fig. 11 are similar, but mean linewidths are 1.7 vs 0.51 MHz and mean couplings 5.8 vs 3.8 kHz.

### C-09: Larger reduction for strong TLSs

**Check.** 26.4/3.2 = 8.2; excluding boundary fits changes 8.2 and 15.8 to 7.7 and 13.7 (P-6). These are properties of the measured qubits; transfer to the material is judged in C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, SI p.22
- **Summary:** Read directly from the data of these five qubits; robust to excluding bound-limited fits.

### C-10: Stability metrics favour SiO2

**Check.** 0.30/0.18, 0.085/0.039 and 0.0181/0.0045 reproduce the ratios; bootstrap and leave-one-out are reported (P-3). It describes these qubits, with the control limits of C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 6; paper: SI p.24
- **Summary:** Collision-rate ratios 1.7, 2.2 and 4.0, above one with any qubit left out.

## Group C summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
