# Phase 5: Methods deep-dive

## Topic 1: Device fabrication and replication

**What the paper does.** Etched BSTS2 wires with AlOx barriers; four devices on one chip (pp. 1-2, SI S2).

**What standard practice requires.** Per-device parameters and the number attempted.

**Assessment.** Gap. Blockade in all four is sound evidence; periods differ fivefold, dimensions per device and yield are absent.

**Claims affected.** A-02.

**What would close it.** A device table.

## Topic 2: Transport measurement and extracted circuit parameters

**What the paper does.** Lock-in dI/dV, FFT of the gate trace, diamond height (pp. 2, 6).

**What standard practice requires.** A stated diamond-height reading, and capacitances that close.

**Assessment.** The gate period is sound (5.1 mV from raw data in every segment). Gap: EC, CΣ, α and Table S1 disagree by factors of two; vac is not stated (10 µV follows from the notebooks).

**Claims affected.** A-04, A-05, D-04.

**What would close it.** One consistent set of EC, CΣ, α with uncertainties.

## Topic 3: Trap spectroscopy in field

**What the paper does.** Hand-drawn lines on the (Vbg, B) map; slopes set in the notebook; α from Eq. 1 (pp. 3-4).

**What standard practice requires.** Fitted positions with uncertainties; α fixed independently before testing the Zeeman slope [C-001].

**Assessment.** The shift and its line are solid: a fit to raw jump positions gives −4.3 ± 0.9 T/V, and a phase map follows the line over 0-290 mV. Gaps: no fit, no uncertainty, no independent α, inverted arithmetic for trap 1, occupation sign.

**Claims affected.** B-05, B-06, B-07, C-03, C-04, C-07, E-04.

**What would close it.** Phase or peak-position fits; α from bias spectroscopy.

## Topic 4: Controls

**What the paper does.** Repeated observation in sweeps and in a second device (Figs. 1, 2, S3).

**What standard practice requires.** A comparison where the effect should be absent.

**Assessment.** Sound but under-used: the second channel recorded over the same back-gate sweeps shows no jump along the region-1 line (found in this review from the deposited data). No field-angle dependence or up/down sweep comparison.

**Claims affected.** B-01, B-02, C-03.

**What would close it.** Show the second channel; rotate the field.

## Topic 5: Simulation

**What the paper does.** Pauli master equation, 22 states (SI S5), code deposited.

**What standard practice requires.** Fixed and tuned parameters separated, agreement quantified.

**Assessment.** Parameter table and code are a strength. Gaps: EC in the table differs from the code; offsets K and q0 are set in code; trap-drain rate set to zero; agreement judged by eye. SI says 22 states with n up to 10, main text n up to 9.

**Claims affected.** D-01 to D-04.

**What would close it.** Overlay with residuals; full parameter list.

## Topic 6: Data, code and processing

**What the paper does.** Raw CSV files and notebooks on Zenodo [C-006]; Fig. 1b smoothed; bias offsets compensated.

**What standard practice requires.** Raw data and described processing.

**Assessment.** Sound. The deposit let this review check most findings directly. Bias offsets are applied by hand per file, which the Methods text describes only generally.

**Claims affected.** none.

**What would close it.** Nothing required.

## Topic 7: Sensing performance

**What the paper does.** Detects a strongly coupled trap.

**What standard practice requires.** A charge sensitivity figure [C-007].

**Assessment.** Gap.

**Claims affected.** F-02, F-04.

**What would close it.** Noise spectrum on a flank; a deliberate sensing target.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 6 |
| P-2 | Code available | complies | Topic 6 |
| P-3 | Uncertainties on quantities | departs | Topic 3; B-05 |
| P-4 | Uncertainty propagation | departs | Topic 3 |
| P-5 | Null comparison | not enough detail to tell | Topic 4; B-01 |
| P-6 | Alternatives tested | departs | C-03, E-02 |
| P-7 | Processing described | complies | Topic 6 |
| P-8 | Features without processing | complies | B-03 |
| P-9 | Evidence matches claim | departs | F-02, F-04 |
| P-10 | Conclusions match results | departs | F-02, F-06 |
| P-11 | Values consistent | departs | B-05 |
| P-12 | Derived numbers recompute | departs | A-04, C-04, E-04 |
| P-13 | Separate panels, separate data | complies | A-01; shared files hold separate channels |
| P-14 | Device numbers | not enough detail to tell | Topic 1 |
| P-15 | Charging energy consistency | departs | A-04, D-04 |
| P-16 | Independent lever arm or g | departs | C-03 |
| P-17 | Zeeman sign and occupation | departs | C-07 |
| P-18 | Sensitivity shown | departs | F-02 |
| P-19 | Fixed and tuned parameters | complies | D-01; Topic 5 |

## Effect on verdicts

No verdict changed.
