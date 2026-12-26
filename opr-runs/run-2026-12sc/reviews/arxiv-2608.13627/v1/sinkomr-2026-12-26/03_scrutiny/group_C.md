# Phase 3: Group C: Purcell protection and filter simulation

### C-01: Lifetime above filter-free limit

**Claim (verbatim).** "Relative to the filter-free Purcell limit, the filters substantially extend the qubit lifetime" (Abstract; p. 5; Fig. 3c)

**Internal evidence.** Median T1 against Eq. (3) bar, read from Fig. 3c (+/- 1 us): H1 66/7, H2 60/9.5, H3 60/22, L1 30.5/7, L2 24/7.5, L3 30/29 us. Ratios about 9, 6, 2.7, 4, 3, 1.0. The bars use kappa_r from the paper and a g_qr that is not given; no filter-free device was measured. The HPF T1 data are from the planar chip, while the HPF readout numbers are from the flip-chip.

**Literature.** Eq. (3) is the single-mode Purcell rate [C-004, C-005]. Higher modes make the true limit lower than this above the resonator (LPF) and longer below it (HPF) [C-005].

**Alternatives.** Authors' possible reply: a multimode calculation (black curve, Fig. 3g) puts the filterless limit lower, restoring a margin for L3. The paper does not evaluate it for L3 and its own comparison uses Eq. (3). The same physics means the HPF ratios may be overstated; by how much cannot be computed without g.

**Standard practice.** P-4: no uncertainty or inputs for the bars. P-19: partly met.

**Strongest reading.** For five of six qubits T1 is several times the single-mode filter-free estimate; with multimode limits unevaluated, the size of the gain per qubit is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-005
- **Would settle it:** g_qr, detuning and uncertainty for each bar, a multimode filterless calculation per qubit, or a measured filterless control.
- **Summary:** Five of six qubits exceed the single-mode limit about 2.7 to 9 times; one sits at it, and multimode limits are not evaluated.

### C-02: All qubits exceed the limit

**Claim (verbatim).** "In both filters, the measured relaxation times clearly exceed the corresponding filter-free Purcell limit" (p. 5; Fig. 3c)

**Internal evidence.** Read from a 300 dpi crop of Fig. 3c: L3 median 30 +/- 1 us, Eq. (3) bar 29 +/- 1 us, box lower edge about 27 us, lower whisker about 21 us. This is not a clear excess. The other five qubits do exceed their bars.

**Literature.** Single-mode formula [C-004].

**Alternatives.** The authors' reply: a multimode limit is lower than the bar for a qubit above its resonator [C-005], as the no-filter curve of Fig. 3g illustrates. It is not computed for L3, and the paper's "corresponding" limit is Eq. (3).

**Standard practice.** P-13.

**Strongest reading.** Five of six qubits clearly exceed the Eq. (3) limit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** The L3 numbers, and a filterless limit including higher modes.
- **Summary:** For L3 the median equals the limit and the lower quartile falls below it.

### C-03: Protection against order

**Claim (verbatim).** "the Purcell protection deepens at higher filter order." (Abstract; p. 6)

**Internal evidence.** Measured: mean T1 of five qubits 35, 38, 47, 60 us for orders 5-11 (Fig. 3b). Simulated: the T1 limit grows with order (Fig. 3f). But the sizes disagree (C-06). If 1/T1(N) = 1/T_int + 1/T_P(N) with T_int = 60 us, the data need T_P = 84, 104 and 217 us for orders 5, 7 and 9, against about 1e3, 2e4 and 3e5 us read from Fig. 3f at 4.9 GHz.

**Literature.** None needed.

**Alternatives.** Qubit-to-qubit or position-dependent variation in junction and surface loss; a fabricated stopband much leakier than simulated (package modes); qubit frequencies above the stated 4.9 GHz. None is tested.

**Standard practice.** P-7: not met. One set of qubits per order, no replicate group, no frequency table.

**Strongest reading.** Simulated Purcell limits improve with order; measured mean T1 is higher for the 11-order than for the 5-order group. That the measured difference is Purcell protection is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3f, S4c
- **Would settle it:** T1 against frequency for each order compared quantitatively with the model, with replicate groups or with a switchable filter.
- **Summary:** Simulation gives deeper protection and mean T1 rises with order, but the measured rise is not shown to be a Purcell effect.

### C-04: Order as sole variable

**Claim (verbatim).** "so that the filter order is the only variable across the groups." (p. 4)

**Internal evidence.** One planar chip carries the 5- to 11-order filters with identical qubit and resonator designs (pp. 2, 4), which removes chip-to-chip fabrication differences. Qubit frequencies, junction and surface loss, and position are not shown to match between groups. In Fig. 3c a single qubit's T1 spreads from about 36 to 82 us.

**Literature.** None needed.

**Alternatives.** Spatial variation of loss across one chip, and two-level defects, can change T1 by a comparable amount (general knowledge, not checked here).

**Standard practice.** P-14: the unit of replication for the order comparison is one group per order.

**Strongest reading.** Filter order is the only intended design variable across groups on one chip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 4; Fig. 3b,c
- **Would settle it:** Frequencies and per-qubit T1 for every group, and a repeat chip with the order positions swapped.
- **Summary:** One chip and identical design, but qubit frequency, loss and position differences between groups are not controlled or replicated.

### C-05: Measured T1 trend

**Check.** Means of 35, 38, 47 and 60 us rise monotonically, and the 5- and 11-order bars are well apart. The bars are not defined, and adjacent points overlap. The observation is accepted; its cause is judged in C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The four means rise monotonically; neighbouring error bars overlap and are undefined.

### C-06: Model against measured trend

**Claim (verbatim).** "The predicted lifetimes confirmed the measured trends and their improvement with the order, in agreement with the experimental results." (p. 5)

**Internal evidence.** Take T_int = 60 us (the 11-order mean) and add the simulated Purcell rate. Fig. 3f at 4.9 GHz (the maximum qubit frequency; lower frequencies give longer limits): T_P about 1e3, 2e4, 3e5 us for orders 5, 7, 9, so T1 = 56.6, 59.8, 60.0 us. Fig. S4c at 5 GHz, location 0.1 mm, 3.61e2, 8.03e3, 1.14e5 us gives 51.5, 59.6, 60.0 us. Measured: 35 +/- 4, 38 +/- 5, 47 +/- 7 us. The sign of the trend matches; the size does not. Order 7 differs from the prediction by about 20 us, four times its bar. No quantitative overlay is shown.

**Literature.** None needed.

**Alternatives.** Authors' possible reply: the S4c and 3f models use assumed coupling positions and Q_c = 500. A factor 4-500 in the Purcell rate, needed here, is outside what those choices change (for HPF orders 5-9 the two locations of Fig. S4 differ by about 1.6-3.6 times, towards longer limits at 2.5 mm). The sign agreement stands (Figs. 3b, 3f).

**Standard practice.** P-10: the agreement is asserted without a comparison plot.

**Strongest reading.** Model and data both rise with order (Figs. 3b, 3f); they do not agree in magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 3f; Fig. S4c
- **Would settle it:** Overlay of predicted 1/(1/T_int + 1/T_P) on Fig. 3b using each qubit's measured frequency and position.
- **Summary:** Only the direction agrees: with equal internal loss the simulations give at most 9 us change across orders, against 25 us measured.

### C-07: Expected order dependence

**Check.** Figs. 3d-g show monotonic deepening at the qubit frequencies for symmetric filters of orders 5 to 13.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Simulated stopband rejection and T1 limits grow with order.

### C-08: Floor of simulated T1

**Claim (verbatim).** "reflecting a floor set by the substrate loss assumed in the model rather than by the Purcell effect" (p. 5)

**Internal evidence.** Curves flatten near 1e6 to 1e7 us, far above any measured T1. No loss tangent or participation is stated.

**Literature.** None needed.

**Alternatives.** A numerical floor would look similar.

**Standard practice.** P-2: not met.

**Strongest reading.** The flattening does not affect any conclusion.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** The loss value and how it enters Re[Yq].
- **Summary:** The substrate loss value used in the model is not given.

### C-09: Two sections against one

**Check.** Figs. S3c and S3e show the two-section limit far above the one-section limit below the HPF edge and above the LPF mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The simulation shows many orders of magnitude between them.

### C-10: Asymmetric filter limits

**Claim (verbatim).** "the T1 limit spans several orders of magnitude and grows as the total order m + n increases" (Suppl. II C; Fig. S4c-g)

**Internal evidence.** HPF at 0.1 mm: (m,n) = (9,5), total 14, gives 3.25e2 us, while (7,7), total 14, gives 8.03e3 us. (5,13), total 18, gives 4.45e3 us, below (5,9), total 14, at 5.83e3 us. LPF at 0.1 mm, row m = 5: 31.8, 40.9, 36.4, 43.9, 45.6 us as n goes 5 to 13: nearly flat and not monotonic.

**Literature.** None needed.

**Alternatives.** A misprinted entry would not explain the whole m = 5 row.

**Standard practice.** P-12.

**Strongest reading.** The limit spans several orders of magnitude; it rises strongly when both sections are raised together.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4c, S4f
- **Would settle it:** Restate in terms of min(m,n) and (m,n), or explain the non-monotonic entries.
- **Summary:** The tabulated limits are set mainly by the weaker section, not by m + n.

### C-11: Position dependence

**Check.** Entries read from Fig. S4 are larger at 2.5 mm, for example HPF (13,13) 6.71e6 against 2.17e6 us.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The tabulated values at 2.5 mm exceed those at 0.1 mm in the entries compared.

### C-12: Voltage node

**Check.** Figs. S2c and S2e show the coupling vanishing at 2.5 mm of 5 mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Simulated dissipation vanishes at mid-line, as expected for this standing wave.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other claims depend on: C-01, C-05
- Registry changes made in this phase: none
