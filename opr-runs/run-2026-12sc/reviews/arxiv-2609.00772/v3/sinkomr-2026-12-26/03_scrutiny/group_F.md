# Group F: Architecture, abstract and conclusions

### F-01

**Claim (verbatim).** "We developed three types of flux memory and draw comparisons among them for circuit design. We demonstrate the utility of flux memory by using an in-situ flux detector and characterize each approach" (Abstract, p.1)

**Internal evidence.** Fig. 5 (SJJ), Fig. 8 (flux lock) and Fig. 9 (htron) show each cell changing the detected flux under its control inputs. The comparisons are largely qualitative design arguments; see D-06 and Table 1 claims for the quantitative ones.

**Literature.** SJJ and two-junction flux DACs have precedent [C-001].

**Alternatives.** Direct pickup of control current by the detector would be linear and reversible; hysteresis (Fig. 5), thresholds (Fig. 8) and staircases (Fig. 9b) exclude it.

**Standard practice.** One device of each type; device count not stated (P-15).

**Strongest reading.** Three cell types operate as programmable flux sources at below 30 mK.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 8, 9
- **Summary:** All three cells are built and each is shown modulating a flux detector.

### F-02

**Claim (verbatim).** "once flux is set in a memory cell, benchtop DC control sources can be powered off, leaving the on-chip flux bias in place" (Abstract, p.1)

**Internal evidence.** Fig. 7b and p.9: supplies off, resonance unchanged for about 22.7 h. The sentence says 'a memory cell', which one SJJ demonstration satisfies; flux lock and htron were not tested this way.

**Literature.** Established behaviour of flux DACs [C-001].

**Alternatives.** A source still connected; excluded by the authors' statement only.

**Standard practice.** A record of source state, such as disconnection (P-8).

**Strongest reading.** The statement holds for the SJJ cell.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Summary:** Shown once, for the SJJ cell.

### F-03

**Claim (verbatim).** "We propose that flux memory can be arranged in a two-dimensional configuration to multiplex control signals and reduce how line counts scale" (Abstract, p.1)

**Internal evidence.** Fig. 2 and p.3: N rows and N columns address N² cells with 2N lines. This is arithmetic.

**Literature.** Multiplexed addressing of flux DACs is established; [C-001] uses three-dimensional addressing, which scales as the cube root of the cell count, and [C-002] uses a demultiplexer. The paper does not compare.

**Alternatives.** None for a proposal.

**Standard practice.** Whether it works is judged in F-04 and F-05.

**Strongest reading.** The proposal is coherent and has precedent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001
- **Summary:** As a proposal, row-column addressing gives 2N lines for N×N cells.

### F-04

**Claim (verbatim).** "our experimental results pave the path to the proposed scalability" (Abstract, p.1)

**Internal evidence.** Every measurement is of a single cell. No half-selected cell (α only or Δ only) is shown to keep its state, no margins are given, and no second cell is measured.

**Literature.** [C-001] makes unchanged state under partial selection an explicit operating condition and analyses margins across device spread. A preliminary htron memory array reported far higher error rates than its isolated cell, attributed to the row-select heaters [C-003, abstract only].

**Alternatives.** Half-select disturb, crosstalk between lines, or parameter spread could leave no common operating window.

**Standard practice.** Margin or disturb map for one cell, then a small array (P-7).

**Defence considered.** The abstract calls the scalability 'proposed' and 'pave the path' is modest. That concedes the array is not built, not that selection is untested. In the reported operations one line is swept or pulsed to load or unload (Figs. 7a, 8), and the other line's setting is not stated.

**Strongest reading.** The results show the single-cell building blocks; they do not yet show that row-column selection works.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5-9; C-001
- **Would settle it:** Measure α-Δ operating margins with half-select disturb on at least a 2×2 array.
- **Summary:** Single-cell programming is a prerequisite; selectivity in an array is untested.

### F-05

**Claim (verbatim).** "By selectively biasing the 𝛼 and Δ control lines, we can control any cell in the 2D grid" (p.3)

**Internal evidence.** Fig. 2 is a schematic titled 'proposed'. The text says 'We laid out the flux memory cells in a 2-dimensional (2D) grid', but no layout image, device or measurement of a grid appears.

**Literature.** Array selectivity needs margin conditions [C-001].

**Alternatives.** Not applicable: no data.

**Standard practice.** Addressed write and read of several cells (P-7).

**Strongest reading.** A grid is designed or proposed; control of any cell is expected, not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Write a pattern into an array and read every cell, including after writing neighbours.
- **Summary:** No grid data are shown.

### F-06

**Check.** SJJ uses Δ to load and α to unload (Fig. 7a); flux lock likewise (Fig. 8); htron uses heater α and channel Δ (p.6), though Fig. 9 does not show the heater waveform.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; paper: Figs. 7-9
- **Summary:** Each design has α and Δ inputs that are used in operation.

### F-07

**Check.** Lines = 2N and devices = N², so lines = 2√(devices). The same paragraph and the abstract state N² → 2N. The sentence should say lines scale with the side of the grid.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3; paper: Fig. 2
- **Would settle it:** Correct the sentence.
- **Summary:** With 2N lines for N² devices, lines scale as the square root of device count.

### F-08

**Claim (verbatim).** "We demonstrate the use of flux memory to flux bias a transmon qubit and show the tunability of the qubit state to a target frequency which remained stable on chip for 20 hours." (Abstract, p.1)

**Internal evidence.** Fig. 6 (tuning), Fig. 7a (stepwise states) and Fig. 7b (about 22.7 h at 9.815 GHz) support each part.

**Literature.** On-chip flux DACs biasing superconducting circuits are reported [C-001]; recent work adds them to fluxonium qubits [C-005].

**Alternatives.** External bias left on (excluded by statement); the quantized steps show a closed loop supplies the bias.

**Standard practice.** One run; qubit coherence with the cell present not measured (P-14).

**Strongest reading.** The statement holds as written for one device and one run; it claims nothing about coherence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7
- **Summary:** SJJ-biased transmon tuned in steps and held near 9.8 GHz for over 20 h, once.

### F-09

**Claim (verbatim).** "We have also shown the stability of these non-volatile memory elements as function of time in the order of 20 hours which makes them suitable candidates for quantum information processing applications." (Conclusion, p.12)

**Internal evidence.** 'These ... elements' refers to the three types in the preceding sentences. Only the SJJ cell was timed (A-03). No T1, T2 or flux noise of the transmon under cell bias is reported.

**Literature.** A recent flux-DAC study reports checking qubit coherence with the DAC in place [C-005]; that is the kind of evidence suitability needs.

**Alternatives.** The cells could add flux noise or dissipation through shunt resistors that affect coherence; untested.

**Standard practice.** Retention for each type and coherence comparison (P-9, P-14).

**Strongest reading.** One SJJ cell held a bias for about a day, an encouraging first result for this use.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b; C-005
- **Would settle it:** Time each cell type and compare transmon T1 and T2 under cell and room-temperature bias.
- **Summary:** Stability is shown for one SJJ cell, and no qubit coherence or flux-noise data bear on suitability.

## Group F summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
