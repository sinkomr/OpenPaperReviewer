# Methods deep-dive

## Topic 1: Demonstration of multiplexed operation

**What the paper does.** One SQ1 sweep (Fig. 4 left) and single-row noise (Fig. 4 right); firmware task timings (Fig. 3).

**What standard practice requires.** Settling and crosstalk against row dwell with several rows switching, as in [C-005].

**Assessment.** Gap: no data from two or more rows are shown (the text says the tuning sweep multiplexed all rows), no stated dwell, no row-switching waveform. The single-row and SSA-locked tests are sound checks of the analog chain and lock.

**Claims affected.** C-01, D-02, D-09, E-03, E-04.

**What would close it.** A column with tens of rows at a stated dwell: waveforms, crosstalk, noise.

## Topic 2: Noise measurement

**What the paper does.** Open-loop SSA-output spectra with SSA biased and SQ1 biased; glitches removed from the SQ1 data.

**What standard practice requires.** A numerical noise expectation, stated spectral-estimation settings, referral to TES input current, and the aliasing penalty sqrt(N) [C-001].

**Assessment.** Sound: both bias states shown, which isolates the SSA-plus-electronics floor; 4 K and RF limitations stated. Gap: no expected values, transimpedance, sample rate, filtering or glitch criterion; the quoted 10 Hz knee disagrees with the plot.

**Claims affected.** D-03, D-04, D-05, D-06, D-07, D-08, D-09.

**What would close it.** A noise budget in pA/rtHz at the TES input, overlaid on spectra, with processing settings.

## Topic 3: Timing

**What the paper does.** Fig. 3 gives 450, 400 and 150 ns; bound about 600 ns.

**What standard practice requires.** Measured typical and worst-case times and margin (unverified judgement).

**Assessment.** Sound design separation of I/O (PIO, DMA) from arithmetic; gap: measurement method and worst case not stated.

**Claims affected.** B-04, C-01, C-02.

**What would close it.** Logic-analyser traces and a long run counting overruns.

## Topic 4: Power budget

**What the paper does.** 50 mW per microcontroller, about 1 W per column, MCE digital 500 mW per column, MCE 500 W for 192 columns.

**What standard practice requires.** A per-card budget over matching functions, with method [C-001].

**Assessment.** The total comparison agrees with an independent figure of 85 W per 32 columns [C-001]. The digital-only saving (about 86 W) does not give the stated "hundreds of watts". No picoMUX budget is given.

**Claims affected.** C-04 to C-08, E-01.

**What would close it.** A table of measured supply currents per card.

## Topic 5: Cost, complexity and availability

**What the paper does.** Asserts lower cost and complexity; gives no data or code statement.

**What standard practice requires.** Parts cost and a stated complexity measure; firmware and schematics or a statement of availability.

**Assessment.** Gap.

**Claims affected.** E-01, E-02, E-03, D-01.

**What would close it.** Bill of materials and a firmware/hardware repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and firmware availability | departs | Topic 5 |
| P-2 | Uncertainty and method of numbers | departs | Topics 3, 4; C-04 |
| P-3 | Control for excess noise | departs | D-09, D-05 |
| P-4 | Processing steps described | departs | Topic 2 |
| P-5 | Conclusions trace to results | departs | E-01, E-02, E-03 |
| P-6 | Numbers recomputable | departs | C-06, D-04 |
| P-7 | Figures match the text | departs | D-04 |
| P-8 | Number of units tested | not enough detail to tell | D-02, E-04 |
| P-9 | Multiplexed operation against dwell | departs | Topic 1 |
| P-10 | Multiplexed noise and aliasing | departs | D-07, D-09 |
| P-11 | Per-column power like for like | not enough detail to tell | Topic 4 |
| P-12 | Task timings measured, worst case | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 lowered the severity of C-06 and D-07 from Major to Minor (see 07_verification.md).
