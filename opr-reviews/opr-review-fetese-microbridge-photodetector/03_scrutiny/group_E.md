# Group E: Latching, comparisons and significance

Passages re-read: p. 2–3 (prior work), p. 8–10; Figs 3, 4b; references [19], [20], [35], [37], [38], [43], [47], [60] (see citations).

### E-01: No latching at any bias or temperature studied

**Claim (verbatim).** "Our device does not latch at any bias or temperature studied, although the contact resistance shortens the electrical current-return time, which ordinarily favors latching (47)." (p. 8)

**Internal evidence.** A latched device stops producing pulses. The arrival-time histograms of Fig. 3 were accumulated at 0.6–0.95 Ic at every temperature from 3.7 to 10.1 K, including 3.7 K where the DC I–V is hysteretic (Ir = 0.88 Ic) and the bias (up to 0.95 Ic) exceeds Ir; Fig. 4b shows a regular pulse train at 10.1 K. These records require the device to return to the superconducting state between laser pulses (400 ns), which is what "self-resets without latching" means operationally. The criterion and monitoring (e.g. SMU voltage) are not stated (P-56), and Fig. 4d stops at ≈11.3 µA. Device 2 is said to behave the same (E-03, not checkable).

**Literature.** Latching in short, low-inductance wires is the expected failure [C-010, C-011]; adding series resistance speeds current return but "can lead to detector latching" [C-001]. The paper's observation is therefore non-trivial and is stated against the right background.

**Alternatives.** Intermittent latching with spontaneous recovery on µs scales would reduce count rates without stopping them; the plateau of ≈48% at 50 nW (D-07) is attributed to noise, and at 170 nW nearly every pulse responds (D-01), which argues against frequent latching.

**Strongest reading.** As written, over the biases (≤0.95 Ic) and temperatures shown, on the 400 ns time scale of the laser period.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c; Fig. 4b; Fig. 1d

### E-02: Current diversion is the main reason for latch-free operation

**Claim (verbatim).** "We suggest that current diversion is the main reason for this latch-free operation." (p. 8)

**Internal evidence.** Recomputed: 3500/(3500 + 400 + 50) = 0.886 (89%) and 417/(417 + 450) = 0.481 (48%); a circuit analysis with the bias-tee capacitor charged to IbRc gives the same fraction. The remaining device current at 0.9 Ic is ≤0.52 × 0.9 Ic = 0.47 Ic, below Ir = 0.88 Ic. The arithmetic is right. But the argument is static. Latching in the cited framework is decided by the competition between the electrical return time and the hotspot cooling time [C-010]: a static drop below Ir is what happens in every SNSPD detection event, and latching occurs when current returns before the hotspot cools. The paper's own L/R estimate for the return (1–9 ps, B-06) is shorter than typical cooling times, which in that framework would favour latching; the argument does not address this. No test (e.g. changing the load, adding series inductance) is reported.

**Alternatives.** Fast cooling through the hBN/SiO2 interface or by phonon escape (the paper mentions this); a slower effective current return set by parasitic inductance (consistent with the ≈200 ps τ30). Neither is excluded.

**Strongest reading.** A hypothesis consistent with the numbers but untested; the paper states it as a suggestion.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8–9; C-010
- **Would settle it:** latching current measured with an added series inductance or a different load impedance, compared with the diversion prediction.

### E-03: Device 2 reproduces latch-free operation, ≈270 ps reset, 187 ps jitter

**Claim (verbatim).** "A second, independently fabricated Fe(Te,Se) microbridge (Device 2; Tc ≈ 13.8 K) showed the same latch-free behavior and a comparable reset time of ≈270 ps at 10 K and 0.95 Ic , with a timing jitter of 187±3 ps at the same bias" (p. 9)

**Internal evidence.** All data are in SI S6, S7 and Table S1, not supplied. The main text notes the jitter was extracted with a Gaussian fit rather than the half-maximum interpolation used for Device 1, so the two jitter values are not directly comparable. How many devices were fabricated and measured is not stated (P-43).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; SI S6, S7 not supplied
- **Would settle it:** Device 2 data (SI S6, S7) with jitter extracted by the same method as Device 1, and the device yield.

### E-04: Reset shorter than the nanosecond-scale reset of low-Tc detectors

**Claim (verbatim).** "The reset time of our van der Waals Fe(Te,Se) photodetector is shorter than the nanosecond-scale reset times typical of established low-Tc superconducting detectors (Supporting Information, Table S2)." (p. 8)

**Internal evidence.** Table S2 is not supplied. The numerical comparison with typical large-area SNSPDs holds: NbN meanders reset on ns scales [C-003], and a recent tuned NbN device recovers in ≈7 ns [C-001]. The comparison is not like for like: the reset of typical detectors is long because they have thousands of squares (Lk/R), and short low-Tc wires reset fast too but tend to latch [C-003, C-011]. The 8.4-square bridge's advantage comes from geometry, and its own τ30 is not established as a device time (B-04).

**Literature.** MgB2 nanowires with a 130 ps reset [C-018] and a ≈0.8 ns cuprate recovery [C-005] are cited by the paper itself (p. 8).

**Alternatives.** Not applicable.

**Strongest reading.** The measured output-pulse decay (≈0.2–0.27 ns) is shorter than the ns-scale reset of typical large-area low-Tc SNSPDs; it does not show a material advantage over low-Tc devices of the same square count.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-003; C-001; C-018
- **Would settle it:** comparison with low-Tc devices of comparable square count read out with the same chain, or Table S2 with square counts.

### E-05: Lk□ ≈ 44 pH between MgB2 (≈2 pH) and SNSPD films (10^2–10^3 pH)

**Check.** Recomputed 43.9 pH/□ (B-06). [C-014] (opened in full) states that SNSPD films "exhibit extremely large values of Lk (102 -103 pH/square)" and gives MgB2 "Lk ∼2 pH/square"; [C-018] reports 1.3–1.6 pH/□ for MgB2 nanowires. The comparison is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: Whether any iron-based superconductor can work as a fast self-resetting switching photodetector above LHe temperature had remained open

**Claim (verbatim).** "Whether Fe(Te,Se), or any iron-based superconductor, can operate as a fast, self-resetting switching photodetector above liquid-helium temperature has therefore remained open." (p. 3)

**Internal evidence.** The paper surveys prior Fe-based detector work (refs 35–38).

**Literature.** [C-016] (abstract) reports Co-doped BaFe2As2 nanowires characterized "in their transport and intrinsic noise properties". [C-017] (full text) reports photoresponse of Fe-shunted Ba-122 microbridges with relaxation times of ≈1.0–1.75 ns, a bolometric response. [C-015] (full text) reports lock-in-detected bolometric photocurrent maps of FTS flakes with chopping at 300–1000 Hz. None reports a self-resetting switching photodetector. [36] was not opened. This review did not run an independent literature search beyond these sources.

**Alternatives.** Not applicable.

**Strongest reading.** As written, within the sources checked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-015; C-016; C-017

### E-07: Narrowing and thinning would cut the threshold by two orders, and more toward single photons

**Claim (verbatim).** "If the present threshold of ≈104 absorbed photons per pulse scales with switching volume (44, 62, 64), narrowing the channel to 50–100 nm and thinning it to ≈5 nm would reduce it by about two orders of magnitude." (p. 9)

**Internal evidence.** Recomputed cross-section ratio (0.95 µm × 36 nm)/(0.075 µm × 5 nm) = 0.0342/0.000375 ≈ 91, i.e. about two orders, as stated. The following steps (localization in a hotspot of tens of nm, bias closer to Ic) are order-of-magnitude arguments. The threshold itself rests on D-05 (SI) and on the threshold interpretation (D-04, not established). The paper notes the competing suppression of superconductivity in thin flakes and edge damage.

**Alternatives.** If the present response is a low-efficiency single-photon process (D-04 alternative), volume scaling of a threshold does not describe it.

**Strongest reading.** The arithmetic is correct and the statement is explicitly conditional; the projected route to single-photon detection is not supported by any measurement here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** threshold energy measured on bridges of two or more widths or thicknesses.

### E-08: Iron-based superconductors are candidates for fast photodetectors with simpler cryocoolers

**Claim (verbatim).** "These results identify iron-based superconductors as candidates for fast photodetectors with simpler, lower-power cryocoolers." (Abstract)

**Internal evidence.** The device gives fast optical responses at 10.1 K without latching (B-09, E-01), a temperature above what liquid-helium-class operation requires. The claim is worded as candidacy, which this evidence meets. Performance degrades toward 10 K (jitter 370–470 ps, Ic ≈ 12 µA), no cryocooler is used, and the device is not single-photon sensitive; the paper states these limits.

**Literature.** Operation of other higher-Tc detectors at 20–25 K [C-005, C-014] sets the context; the paper does not claim to match them.

**Strongest reading.** As written, read as candidacy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 2–4 at 10.1 K; p. 9–10

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
