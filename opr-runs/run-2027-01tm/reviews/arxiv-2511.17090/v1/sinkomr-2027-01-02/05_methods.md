# Phase 5: Methods deep-dive

## Topic 1: Identification of edge transport

**What the paper does.** Takes resistance peaks as gap transport and, in the 3 µm device, a maximum near h/2e2 as quantized helical transport (pp. 6, 13).

**What standard practice requires.** A gate plateau at the expected value, repeated across lengths, with nonlocal configurations [C-015, C-014, C-001]; bulk and edge conduction separated where bulk may contribute [C-005, C-002].

**Assessment.** Gap. The device geometry allows the test (six probes), and it was done on this material elsewhere [C-001], but not in this paper.

**Claims affected.** B-04, D-02, D-03, D-07, E-03, E-06.

**What would close it.** Nonlocal (h/6e2) and repeated local sweeps on the same 3 µm device in the memristor circuit.

## Topic 2: Characterization of the memory

**What the paper does.** Continuous up and down sweeps at several back-gate voltages and amplitudes (Figs. 3-5).

**What standard practice requires.** Retention, endurance, cycle-to-cycle spread, and the rate dependence of the loop. This is the review's judgement of field practice (recollection); only the abstracts of Lanza et al. [C-013] and Chua [C-012] were opened, and they name none of these tests.

**Assessment.** Sound for showing a pinched, history-dependent loop and its dependence on amplitude and back-gate voltage. Gap for non-volatility, stability and computing function.

**Claims affected.** C-05, C-06, E-05, E-07.

**What would close it.** Write, hold and read against time; repeated cycles; sweep-rate series.

## Topic 3: Measurement circuit and processing

**What the paper does.** Shorts gate to drain; quotes current sweeps of ±10 µA and bias amplitudes up to ±10 V; reports V between two side probes and its derivative.

**What standard practice requires.** A stated source circuit, series resistance, sweep rate and differentiation procedure [P-3, P-6].

**Assessment.** Gap. The relation between ±10 µA and ±10 V is not given (a series resistance of about 1 MΩ would connect them; this is an inference). The bias voltage also sets the top gate, so the current axis is a gate axis whose scale depends on that circuit. The dV/dI method is not described.

**Claims affected.** D-02, C-08, C-10.

**What would close it.** Circuit diagram with values, sweep rate, and derivative or lock-in parameters.

## Topic 4: Consistency of figures and text

**What the paper does.** Presents the same quantities in several panels.

**What standard practice requires.** One value per quantity (P-9).

**Assessment.** Gap. Fig. 4a slopes are about ten times Fig. 4c; text on VBG = -2 V disagrees with Figs. 4c,d; carrier types reversed on p. 8; L = 10 µm against the Fig. 1c scale bar; Fig. 2c up-sweep does not follow the stated trend. Fig. 4c,d, the Fig. 3a inset and the quoted ratio 22.5 agree with each other.

**Claims affected.** A-02, A-03, B-03, C-02, C-08, C-09.

**What would close it.** Correct the panels or sentences; release raw traces.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** Shows one device of each size; no uncertainties; no data or code statement.

**What standard practice requires.** Numbers of devices and sweeps, uncertainties, data availability (P-1, P-2, P-10).

**Assessment.** Gap. Ref. 30 [C-001] gives about 20 devices for the material; this paper gives no count.

**Claims affected.** C-06, D-02, E-06.

**What would close it.** Device and sweep counts, spread, and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties | departs | Topic 5; C-11, D-02 |
| P-3 | Circuit and calibration | departs | Topic 3 |
| P-4 | Negative control | not enough detail to tell | low-amplitude and VBG near 0 loops serve in part (C-11, Fig. 4d) |
| P-5 | Alternatives tested | departs | D-03, B-05 |
| P-6 | Processing described | departs | Topic 3 |
| P-7 | Evidence in proportion | departs | D-03 |
| P-8 | Conclusions match results | departs | E-05, E-06, E-07 |
| P-9 | Internal consistency | departs | Topic 4 |
| P-10 | Devices and sweeps | departs | Topic 5 |
| P-11 | Quantized plateau and length | departs | D-02 |
| P-12 | Nonlocal confirmation | departs | Topic 1 |
| P-13 | Bulk separated from edge | departs | Topic 1 |
| P-14 | Retention and endurance | departs | Topic 2 |
| P-15 | Rate and amplitude dependence | departs (amplitude shown, rate not) | Topic 2 |

## Effect on verdicts

No verdict changed.
