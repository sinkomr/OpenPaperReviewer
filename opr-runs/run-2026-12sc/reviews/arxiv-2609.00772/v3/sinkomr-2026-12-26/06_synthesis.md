# Review of "Superconducting Flux Memory for Cryogenic Applications"

| | |
|---|---|
| Paper | arXiv:2609.00772v3 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports three on-chip persistent-current flux memories (single junction, two-junction "flux lock", heater-cryotron) read by an in-situ flux detector, and uses the single-junction cell to bias a transmon. The data show that all three cells can be programmed, and that the single-junction cell tunes a transmon in discrete steps and holds it for about a day in one run. The quantitative comparison with design does not hold as stated: the htron staircase in Fig. 9b reads 36 mΦ0 per step, not the 43.8 mΦ0 of Table 1 or near the 62.5 mΦ0 design. Retention was timed for one cell type only, and no array or half-select measurement supports row-column scaling beyond a proposal.

**In plain language.** The paper shows small superconducting circuits that remember a magnetic setting after the power supplies are switched off. One of them kept a quantum bit tuned for about a day. The idea of wiring many of them in a grid to save cables has not been tried here, and some of the quoted numbers do not match the graphs.

## 2. What the paper establishes

- Three cell types change their flux output under their control inputs (F-01, C-01, C-04, D-02, D-03).
- The single-junction cell is hysteretic (B-02), biases a transmon through its sweet spot (B-05), saturates as a junction-limited cell should (B-06) and moves it in discrete steps (B-07).
- With supplies off it held one state for about 22.7 h (B-10, F-02, F-08, B-13).
- The htron staircase shows equal, quantized steps (D-03), and the flux-lock step agrees with Table 1 and is within 8% of design (C-03, E-03).
- Row-column addressing is a coherent proposal with precedent (F-03).

Done well: an in-situ detector reads all three cells, the transmon comparison with a room-temperature source is shown side by side (Fig. 6), and the retention record samples every minute.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Measured step sizes do not match the table or verify the design (D-04, E-01, E-04)

Dip centroids in Fig. 9b give 36.0 ± 1 mΦ0 per step on both branches. Table 1 prints 43.8 mΦ0 and the text says the step pattern verifies the design value of 62.5 mΦ0. The measured step is 42% below design (30% by the table's own figure). The caption's "within 10%" for the junction cells also fails by the table's own numbers for the single-junction cell (4.63/5.2 = 11.0% low); Fig. 7a under the paper's frequency law suggests about 3.8 mΦ0 (27% low, conditional on the 10.2 GHz sweet spot and a symmetric transmon). The flux-lock value does agree with Fig. 8. A resolution needs the data and fit behind each table entry, and a design simulation with kinetic inductance.

![Htron staircase from Fig. 9b](figures/fig9b_htron_steps.png)

*Read the vertical spacing of successive dips on either branch: about 0.036 Φ0. From Fig. 9b of Boyd et al., arXiv:2609.00772v3; cropped from the figure and enlarged.*

#### I-2: Stability is shown for one cell type, once (A-03, F-09)

The paper says each design holds bias for hours, and that "these" elements are stable for about 20 h and so suit quantum information processing. Only the single-junction cell was timed (Fig. 7b). No coherence or flux-noise measurement of the biased transmon is given. The established statement is that one single-junction cell held a bias for about a day. Persistent-current physics makes retention in the other cells likely, but it was not observed. Time-series data for the other cells, repeats and a coherence comparison would resolve this.

#### I-3: Array scaling is proposed, not tested (F-04, F-05)

All data are single cells. No cell is shown to keep its state under half selection, no margins are given, and no grid is measured, although the text says any cell in the grid can be controlled. Established flux-DAC practice treats selectivity as a margin condition (C-001). In the reported operations one line is swept or pulsed to load or unload a cell, and the other line's setting is not stated. The proposal stands; "can control any cell" does not yet. A margin map and a 2×2 array test would resolve it.

#### I-4: Htron capacity advantage is a design expectation (D-05, D-06)

"Hundreds of flux quanta" and more storage than the other cells are not measured. Fig. 9b reaches about 14 quanta at 100 µA; 100 quanta would need about 0.70 mA of persistent current, and no trace critical current is given. That the htron is not limited by a junction critical current is sound. A sweep to saturation would settle it.

## 4. Minor and cosmetic points

- A-05: the barrier expression is dimensionally wrong (NΦ0/Ic should be NΦ0/(L·Ic)); "[Tinkham]" is not in the reference list.
- A-07: earlier work (C-002) reported flux DACs before [11].
- A-08: Fig. 8c steps fall from about 37 to 10 mΦ0 per pulse; one-to-one quantum loading is not shown.
- A-09, A-10, A-11: comparative design statements without data.
- B-01, B-04: the simulation is not overlaid; the reverse sweep in Fig. 5b moves about 0.73 Φ0 with no rail.
- B-03: "0.4 Φ0 at 0 mA" does not match Fig. 5b (0.01, or about 0.55 by continuity).
- B-08: steps in Fig. 7a are 20-31 MHz, not a single 30 MHz.
- B-09: sideband explanation not tested.
- B-11: the 10.2 GHz line is not shown; unexplained weak lines appear at 9.86-9.97 GHz.
- B-12: one event, possibly of about 30 quanta, does not identify thermal activation.
- C-02, C-05, D-08: a threshold value and simulation comparisons that are not shown.
- D-01: htron range is comparable to the other cells.
- D-07: the pulse order as written removes I_Δ while the loop is still normal.
- E-02, E-05: single-junction step extraction and the fabrication-variation explanation are unsupported.
- F-07: control lines scale as the square root of device count, not linearly.
- Methods: Fig. 8a,b Δ-bias units read mA; Fig. 8b is not discussed; [16] has a wrong year (2020 for 1974) and a mistyped DOI.

## 6. References

[11] supports zero static dissipation but is not the first flux-DAC report (read as preprint). [12] supports the htron memory element (abstract only). [16] supports noise-activated escape in general, not this event (abstract only). [13] could not be read; no finding rests on it. Added by the review: Johnson et al. 2010 and Hu et al. 2026.

## 7. Methods

Detector: works and resolves single steps; calibration not given. Step extraction: no method or uncertainty, one value at odds with its figure. Retention: a clean one-run demonstration without repeats or mechanism test. Arrays: no margin data. Parameters and data: Ic, L, M, shunt, heater and transmon values are absent.

## 8. What would settle the open questions

1. The data and fits behind Table 1, with uncertainties, and a simulation including kinetic inductance (I-1).
2. α-Δ margin maps with half-select disturb and a small addressed array (I-3).
3. Retention runs for all three cells, repeated, with sources disconnected, and T1/T2 under cell and room-temperature bias (I-2).
4. Sweeps to saturation for each cell (I-4).
5. A full-range spectrum after the flux event and lifetime against temperature (B-11, B-12).

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: three cell types developed and characterized | established |
| F-02: sources off, bias remains | established |
| F-03: proposed 2N-line arrangement | established |
| F-04: results pave the path to scaling | established in part |
| F-08: transmon biased, tuned, stable 20 h | established |
| B-10: constant bias for over 20 h | established |
| F-09: stability makes the elements suitable for quantum information processing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Persistent-current flux biasing is established and the SJJ cell is shown biasing a transmon. | 1 | Supported | none | High |
| A-02 | A persistent supercurrent with sources and heater off dissipates nothing; no power measurement is shown. | 1 | Supported | none | Medium |
| A-03 | Hours-long retention is shown for one SJJ cell; no time series exists for flux lock or htron. | 2 | Partially Supported | Major | Medium |
| A-04 | N < β/2π = L·Ic/Φ0 follows from the critical-current limit. | 1 | Supported | none | High |
| A-05 | The printed barrier expression is dimensionally wrong: NΦ0/Ic has units of inductance. | 1 | Contradicted | Minor | High |
| A-06 | Eq. (1) follows from flux quantization in the load loop and the mutual inductance. | 1 | Supported | none | High |
| A-07 | Bunyk 2014 describes a second-generation flux DAC; earlier D-Wave work already reported flux DACs. | 1 | Partially Supported | Minor | High |
| A-08 | No loading-by-pulse data are shown, and the unloading steps in Fig. 8c are unequal. | 2 | Unsupported | Minor | Medium |
| A-09 | No drive-flux, mutual-inductance or footprint numbers compare the two cells. | 2 | Unsupported | Minor | Medium |
| A-10 | No two-stage device or parameter-margin data are shown. | 2 | Unsupported | Minor | Medium |
| A-11 | The compliance argument is sound; access to all states is not shown beyond about 14 quanta. | 2 | Partially Supported | Minor | Medium |
| A-12 | A resistive heater pulse dissipates energy at base temperature. | 1 | Supported | none | High |
| B-01 | The simulation shows the generic hysteresis; no parameters are given and it is not overlaid on data. | 1 | Partially Supported | Minor | Medium |
| B-02 | Forward and reverse sweeps follow different paths. | 2 | Supported | none | Medium |
| B-03 | Fig. 5b has no feature at 0.4 Φ0 at 0 mA. | 1 | Contradicted | Minor | High |
| B-04 | Agreement is qualitative; the return sweep shows no rail although it moves much further than the forward sweep. | 2 | Partially Supported | Minor | Medium |
| B-05 | Fig. 6 shows the transmon frequency following the memory-setting current through the sweet spot. | 2 | Supported | none | High |
| B-06 | Saturation at the arc's starting frequency is what a junction-limited cell does. | 2 | Supported | none | Medium |
| B-07 | Fig. 7a shows a clear staircase of discrete frequency states. | 2 | Supported | none | High |
| B-08 | Plotted steps run from about 31 MHz down to about 20 MHz, mean about 26 MHz. | 2 | Partially Supported | Minor | Medium |
| B-09 | No sideband frequencies or mixer-off check are given. | 1 | Unsupported | Minor | Medium |
| B-10 | One run shows an unchanged resonance for about 22.7 h. | 2 | Supported | none | Medium |
| B-11 | The 10.2 GHz resonance is not shown, and unexplained weak lines appear at 9.86-9.97 GHz. | 1 | Unsupported | Minor | High |
| B-12 | One unrepeated event, possibly a loss of many quanta, does not identify thermal activation. | 2 | Unsupported | Minor | Medium |
| B-13 | One cell held a transmon bias for about a day. | 2 | Supported | none | Medium |
| C-01 | Fig. 8 shows stepping by the Δ sweep and by α pulses. | 2 | Supported | none | High |
| C-02 | Neither Ic nor the loop current is given, so 86% cannot be checked. | 1 | Unsupported | Minor | Medium |
| C-03 | The Fig. 8a staircase has about 20 mΦ0 steps, near the 22.5 mΦ0 design. | 2 | Supported | none | Medium |
| C-04 | The plateau starts at 12 to 13 pulses and stays flat to 20. | 2 | Supported | none | Medium |
| C-05 | No simulation of the flux lock appears in the paper. | 1 | Unsupported | Minor | High |
| D-01 | The shown range is about 0.31 Φ0, comparable to the SJJ cell. | 2 | Partially Supported | Minor | Medium |
| D-02 | Detected flux is linear in the input current. | 2 | Supported | none | High |
| D-03 | Fig. 9b shows a regular staircase with equal steps. | 2 | Supported | none | High |
| D-04 | The measured step is 36 mΦ0 in Fig. 9b (43.8 in Table 1) against a 62.5 mΦ0 design. | 2 | Contradicted | Major | High |
| D-05 | The data reach about 14 quanta; no trace critical current or loop limit is given. | 2 | Unsupported | Major | High |
| D-06 | Higher capacity is a design expectation; the measured htron range is not the largest. | 2 | Partially Supported | Major | Medium |
| D-07 | As written, the input current is removed while the loop is still normal, which would trap nothing. | 1 | Partially Supported | Minor | High |
| D-08 | No htron simulation or comparison appears. | 1 | Unsupported | Minor | High |
| E-01 | SJJ is 11% off by the table itself; the htron figure data are 42% off. | 2 | Contradicted | Major | High |
| E-02 | The 4.63 mΦ0 step is not derived, and Fig. 7a suggests about 3.8 mΦ0. | 2 | Unsupported | Minor | Medium |
| E-03 | Fig. 8a gives 20.4 ± 1 mΦ0 and Fig. 8c a mean near 21 mΦ0. | 2 | Supported | none | Medium |
| E-04 | Fig. 9b gives a step of 36 mΦ0, not 43.8. | 2 | Contradicted | Major | High |
| E-05 | No inductance measurement supports the attribution, and kinetic inductance was not modelled. | 2 | Unsupported | Minor | Medium |
| F-01 | All three cells are built and each is shown modulating a flux detector. | 2 | Supported | none | High |
| F-02 | Shown once, for the SJJ cell. | 2 | Supported | none | Medium |
| F-03 | As a proposal, row-column addressing gives 2N lines for N×N cells. | 1 | Supported | none | High |
| F-04 | Single-cell programming is a prerequisite; selectivity in an array is untested. | 2 | Partially Supported | Major | Medium |
| F-05 | No grid data are shown. | 2 | Unsupported | Major | High |
| F-06 | Each design has α and Δ inputs that are used in operation. | 2 | Supported | none | Medium |
| F-07 | With 2N lines for N² devices, lines scale as the square root of device count. | 1 | Contradicted | Minor | High |
| F-08 | SJJ-biased transmon tuned in steps and held near 9.8 GHz for over 20 h, once. | 2 | Supported | none | Medium |
| F-09 | Stability is shown for one SJJ cell, and no qubit coherence or flux-noise data bear on suitability. | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bunyk et al. 2014 (read as arXiv:1401.5504v1) | full_text | confirmed |
| C-002 | Johnson et al. 2010 (arXiv:0907.3757v2) | full_text | confirmed |
| C-003 | Butters et al. 2021 | abstract | confirmed |
| C-004 | Fulton and Dunkleberger 1974 | abstract | confirmed |
| C-005 | Hu et al. 2026 (arXiv:2604.25303v1) | full_text | confirmed |
| C-006 | JCGM 100:2008 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of [11] and Johnson et al. were not opened; [12] and [16] were read as abstracts only; [13] could not be read.
- Values read from figures come from the images embedded in the PDF; no raw data are available. The single-junction step estimate depends on the assumed transmon law.
- "[Tinkham]" was not checked. Literature on htron flux biasing was searched only briefly; novelty was not assessed.
- No person has checked this review.
