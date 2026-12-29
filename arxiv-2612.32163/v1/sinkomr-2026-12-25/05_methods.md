# Phase 5: Methods deep-dive

## Topic 1: Functional testing of the fabricated circuits

**What the paper does.** 4.2 K, 100 kHz, waveforms for the gates (Fig. 2h), adder (Fig. 3d) and processor (Fig. 4c); margins quoted in dB (pp. 5, 7, 8).

**What standard practice requires.** Inputs and expected outputs beside measured outputs; margin definition; number of chips [checklist judgement].

**Assessment.** Sound for the gates (40/40 labels match truth tables) and the processor (48 pulses at exactly the predicted positions, none extra). Gap for the adder: only one of sixteen input bits is shown, the vectors are not listed, and one labelled output has no pulse. Margins have no definition, data or chip count.

**Claims affected.** B-06, B-07, C-01, D-02.

**What would close it.** List the ten vectors with expected sums; show the raw VS1 record; define the margins.

## Topic 2: Numerical energy estimates

**What the paper does.** JSIM_n at 0 K, excitation-source power integrated, averaged over ten vectors; 16 kBT ln2 added to the quasi-reversible adder (p. 5).

**What standard practice requires.** A stated method [C-005], a specified baseline, like-for-like ratios, and consideration of noise and spread [C-002].

**Assessment.** The addition of the erasure term is stated and is under 1% at 1 GHz; the noise-free choice has support at gate level [C-001, C-004]. Gaps: the netlist and junction count of the irreversible baseline are not given; the 12% ratio compares different junction processes; no spread over vectors or over fabrication parameters; no energy simulation of the processor; RQFP 33 kBT has no stated conditions.

**Claims affected.** B-02, B-03, C-05, C-06, D-04.

**What would close it.** Publish both netlists; give ratios at equal junction parameters; add a Monte Carlo over parameter spread.

## Topic 3: From low-speed function to low-power computing

**What the paper does.** Demonstrates function at 100 kHz; argues energy at 1 GHz from simulation.

**What standard practice requires.** For a low-power claim, operation near the target frequency and preferably measured power, as done for AQFP adders [C-007] and processor units [C-010].

**Assessment.** Gap: no measurement above 100 kHz and no measured energy.

**Claims affected.** E-02, E-03.

**What would close it.** A high-frequency test with excitation-power measurement.

## Topic 4: Scope of the processor demonstration

**What the paper does.** Emulates instruction memory and NIA buffers with a pattern generator and supplies addresses in a fixed order (p. 8).

**What standard practice requires.** Saying which functions close the loop on chip [C-010].

**Assessment.** Stated in Results and the Fig. 4 caption; absent from abstract and Conclusions. The datapath result itself is strong: an independent reading of Fig. 4c reproduces Extended Data Table 1. The pulse grid is 120 us, that is one instruction per 12 excitation cycles; the paper does not state this, so throughput and energy per instruction cannot be taken from the per-cycle figures.

**Claims affected.** D-01, D-04.

**What would close it.** A closed-loop run on several data sets; state latency and cycles per instruction.

## Topic 5: Availability

**What the paper does.** Data on reasonable request (p. 9); no code or netlists.

**What standard practice requires.** Data and netlists deposited (core card C-AVAILABILITY).

**Assessment.** Gap: the simulated ratios cannot be reproduced without netlists and parameters.

**Claims affected.** C-05, C-06.

**What would close it.** A repository with netlists, input vectors and waveform records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainty or spread stated | departs | B-02, B-07, C-05 |
| P-3 | Like-for-like energy ratios | departs | C-06 |
| P-4 | Expected outputs for all inputs | departs (adder only) | C-01; Topic 1 |
| P-5 | Waveform acquisition described | not enough detail to tell | Topic 1 |
| P-6 | Conclusions match result scope | departs | D-01, E-02, E-03 |
| P-7 | Values beyond limits accounted for | complies | Methods p. 8 states operation beyond fmax |
| P-8 | Numbers recompute | complies (one figure annotation excepted) | C-02, C-08, C-10, C-01 |
| P-9 | Separate panels, separate data | complies | B-06, D-02 |
| P-10 | Chips and runs stated | departs | Topic 1 |
| P-11 | Baseline circuit specified | departs | C-05; Topic 2 |
| P-12 | Noise and spread considered | departs (noise argued, spread not) | C-11, Topic 2 |
| P-13 | Operation near claimed frequency | departs | E-03; Topic 3 |
| P-14 | Energy measured or said to be simulated | complies for disclosure; no measurement | E-03 |
| P-15 | On-chip versus emulated functions | complies in Results, not in abstract | D-01; Topic 4 |

## Effect on verdicts

No verdict changed.
