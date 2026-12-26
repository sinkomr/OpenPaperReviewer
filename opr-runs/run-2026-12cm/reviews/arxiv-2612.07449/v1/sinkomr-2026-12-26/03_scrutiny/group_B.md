# Group B: electrical drive

### B-01: all-electrical control through intrinsic SOC

**Claim (verbatim).** "Here we show that the gates that already define the quantum dots can control the spins on their own, using only the weak intrinsic spin-orbit coupling at the silicon-oxide interface." (Abstract)

**Internal evidence.** Coherent gate-driven oscillations at P1 (Fig. 2f–h) and benchmarked gates at four sites (Fig. 4b). No micromagnet is described.

**Literature.** Electrical spin control through interface SOC in Si-MOS is established for singlet-triplet qubits [C-007].

**Alternatives.** Leakage of the gate tone into the antenna line: with f_gate = 0.54 MHz × sqrt(0.1 k), where 0.1 is the gate power relative to P0 and k the power coupling into the antenna line (taking the antenna response as linear in amplitude), one electron needs k = (0.14/0.54)²/0.1 = 0.67; five electrons needs (1.03/2.11)²/0.1 = 2.4, which is impossible for passive coupling. Assumes equal line loss (A-03). Stray magnetic field of the gate current itself is not estimated in the paper; the sevenfold change with occupancy at P1 (B-03) points to an orbital, electric mechanism. Hyperfine EDSR is negligible at 800 ppm.

**Standard practice.** Field-angle dependence of the Rabi frequency would test SOC directly (the paper leaves it to future work).

**Strongest reading.** The claim as written; the SOC attribution rests on elimination and occupancy dependence, not on an angle scan.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f–h, Fig. 4; C-007
- **Summary:** Gate-driven rotations are shown and no ordinary non-electric route is large enough.

### B-02: four qubits driven

**Check.** Fig. 4b has electrically driven Xπ/2 and Yπ/2 values at P1–P4, and Fig. 3h uses calibrated gate-drive times at each. Which gate drives P2–P4 is not stated in the main text.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Gate-driven GST is shown for all four sites.

### B-03: gate-drive Rabi frequencies at P1

**Claim (verbatim).** "With electrical drive, Tπ/2 decreases from 1.77 µs to 945.2 ns and 242.3 ns, corresponding to 0.14, 0.26 and 1.03 MHz" (p. 4; Abstract; Fig. 2f–h)

**Internal evidence.** f = 1/(4Tπ/2): 0.141, 0.265, 1.032 MHz. Ratio 1770.8/242.3 = 7.31 (text: 7.3). Fringe periods in Fig. 2h (about 1 µs) and the first maximum in Fig. 2g (about 1.8 µs) agree. Fig. 2f shows only one broad maximum, consistent with 0.14 MHz.

**Literature.** Not needed.

**Alternatives.** Drive-amplitude drift would not produce a sevenfold change.

**Standard practice.** No uncertainty on Tπ/2 (P-3); it does not affect the trend.

**Strongest reading.** As written, for one site of one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f–h, Table I
- **Summary:** Values recompute and match the chevrons.

### B-04: antenna Rabi frequencies

**Check.** 1/(4Tπ/2) gives 0.540, 0.580, 2.110 MHz; ratio 3.9. Fringe periods in Fig. 2c–e agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c–e
- **Summary:** Recomputes and matches fringe periods.

### B-05: gate versus antenna efficiency

**Claim (verbatim).** "so gate drive is comparable to antenna drive for one electron and more efficient for three and five" (p. 4)

**Internal evidence.** 0.14, 0.26, 1.03 × 3.16 = 0.44, 0.82, 3.3 MHz against 0.54, 0.58, 2.11: the arithmetic holds (the text's 0.45, 0.84 follow from unrounded inputs).

**Literature.** Linearity of Rabi frequency in amplitude is normally measured, and can fail at high drive [C-001].

**Alternatives.** Unequal line transmission (A-03); saturation.

**Standard practice.** Rabi frequency against drive power on both lines (P-20). None is shown in the main text.

**Strongest reading.** At the source powers used, the gate drive, given 10 dB less, reaches 0.26–0.49 of the antenna Rabi frequency; extrapolated to equal delivered power it would be comparable or faster.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001
- **Would settle it:** Rabi frequency against source power for both lines.
- **Summary:** The √10 rescaling assumes linear Rabi response and matched lines, neither shown.

### B-06: antenna drive has an electric part

**Check.** g-factor changes are far below the observed factor 3.9 and a displacement of the dot by tens of nm changes an antenna field negligibly. One consequence the paper's comparisons inherit: the 'antenna' reference is itself partly EDSR at P1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 2c–e
- **Summary:** Occupancy dependence of 3.9 cannot come from a purely magnetic drive.

### B-07: comparison of drive speed with published EDSR

**Claim (verbatim).** "The five-electron Rabi frequency of 1.03 MHz approaches control speeds obtained using micromagnet-assisted EDSR in Si/SiGe [1, 30] and intrinsic EDSR at an orbital-degeneracy point in SiMOS [43]" (p. 4)

**Internal evidence.** The paper's value is 1.03 MHz at five electrons.

**Literature.** Yoneda et al. [1] report 16.6 MHz oscillations, linear in amplitude to about 20 MHz [C-001]. Kawakami et al. [30] report 5.0 and 3.1 MHz [C-002]. Gilbert et al. [43] report 7 MHz away from the degeneracy point and 81 MHz near it [C-003]. The ratios to 1.03 MHz are 16, 3–5, and 7–79. All three were read as arXiv versions.

**Alternatives.** The cited speeds were each obtained at their own drive amplitude, and Rabi frequency grows with amplitude [C-001, C-002], so a comparison per unit drive voltage could come out differently; the sentence compares control speeds, and neither the main text nor the sources as read give a common normalization. The paper points to Supplementary Section S8, not supplied, which may. The same comparison is stated as a result on p. 2 ("comparable to micromagnet-assisted EDSR"), so that summary statement needs narrowing too.

**Standard practice.** State the compared values (P-12).

**Strongest reading.** 1.03 MHz is within a factor of about 3 to 5 of the early micromagnet result in Si/SiGe [30] and well below [1] and [43].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** A table of Rabi frequencies with drive amplitudes for the cited devices.
- **Summary:** The cited works report Rabi frequencies 3 to 80 times faster than 1.03 MHz.

### B-08: site dependence of the enhancement

**Check.** Tπ/2 = T2*/Q from Fig. 3g,h gives f(5e)/f(1e) = 0.64 at P3, 0.54 at P4 and 0.97 at P2 (reading error about ±0.1), matching 0.6, 0.5 and 'unchanged' without Fig. S3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3g,h
- **Summary:** Ratios follow from Fig. 3g,h.

### B-09: candidate mechanisms

**Check.** Larger valence orbitals at higher occupancy and order-of-magnitude Rabi enhancement for p and d electrons are reported [C-010, C-011]. The paper says it cannot separate the mechanisms. The Stark-shift support (S9) was not supplied; refs [66–71] not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-010; C-011
- **Summary:** Stated as possibilities, with published precedent.

### B-10: independence of drive gate

**Check.** No main-text data compare drive gates.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 7
- **Would settle it:** Supplementary Section S7.
- **Summary:** Evidence is in Supplementary Section S7, not supplied.

### B-11: no parasitic leakage

**Claim (verbatim).** "We find no evidence that the observed spin rotations arise from parasitic leakage into the on-chip ESR antenna or neighboring gate electrodes" (p. 7)

**Internal evidence.** Only asserted in the main text.

**Alternatives.** For the antenna line, the estimate under B-01 shows leakage cannot produce the five-electron rate. For neighbouring gates, leakage would still be electric drive but would matter for addressability.

**Standard practice.** Transmission between lines at the qubit frequency at base temperature (P-6).

**Strongest reading.** Antenna-line leakage is implausible as the main cause; the measured statement cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Section S2.
- **Summary:** Transmission data are in Supplementary Section S2, not supplied.

### B-12: spectral site selectivity

**Claim (verbatim).** "the Larmor frequencies of the four sites differ by 2–12 MHz, several times the 0.5–2 MHz Rabi frequencies employed, so a tone resonant with one qubit is off-resonant with its neighbors by many linewidths" (p. 7)

**Internal evidence.** The electrically driven Rabi frequencies are 0.14–1.03 MHz over P1 and about 0.33–0.43 MHz at the best occupancies of P2–P4 (from Fig. 3g,h), not '0.5–2 MHz', which matches the antenna values at P1. Against the lower electrical values the 2 MHz spacing is several Rabi frequencies, but only 1.9 times 1.03 MHz.

**Alternatives.** For a square π/2 pulse (242 ns, 1.03 MHz) a spin detuned by 2 MHz that saw the same amplitude would flip with probability f²/(f²+Δ²)·sin²(π√(f²+Δ²)t) ≈ 0.2. The amplitude a neighbour sees from that gate is unknown and probably smaller.

**Standard practice.** Idle or simultaneous benchmarking of neighbours (P-21). Which sites are 2 MHz apart is in Section S4, not supplied.

**Strongest reading.** Sites are spectrally distinct by many linewidths; the gate error on neighbours is unmeasured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Table I, Fig. 3g,h
- **Would settle it:** Crosstalk benchmarking with the neighbour loaded.
- **Summary:** Margins over the Rabi frequency are small at the 2 MHz end, and no crosstalk was measured.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-08, B-12
- Registry changes made in this phase: none
