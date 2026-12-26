# Methods deep-dive

## Topic 1: Growth and structural characterization

**What the paper does.** PA-MBE at 600 °C; XRD, XRR, AFM, STEM with FFT, synchrotron RSM, SIMS (p.4–5, p.7, SI S1).

**What standard practice requires.** Independent structure and thickness measurements on the grown stack.

**Assessment.** Sound for phase and average thickness: XRR (4.5 nm) and STEM (5 nm) agree, RSM and FFT agree on wurtzite AlN. Gaps: barrier roughness is not quantified; the SIMS depth scale is about twice the XRR thickness with no calibration stated; polarity is drawn, not measured.

**Claims affected.** A-02, A-05, A-06.

**What would close it.** Thickness statistics over several lamellae, SIMS calibration, and a polarity-sensitive image.

## Topic 2: Critical current, IcRN and subgap resistance

**What the paper does.** Takes Ic from the quasiparticle "knee" (p.6) and tabulates Jc, IcRN, Rsg (Table S1).

**What standard practice requires.** Measured Ic, or an explicit statement that it is inferred from the gap current [C-004]; Rsg at a stated bias [C-003, C-004].

**Assessment.** Gap. The inferred Ic is presented as the junction's critical current while the measured switching current is about 7 times smaller. The Rsg bias is not stated, and the 3 µm ratio falls from the order of 100 at low bias to about 4 at 2 mV (Fig. 2(c,d)).

**Claims affected.** C-01, C-02, C-03, B-04.

**What would close it.** A table of measured Isw and retrapping current per junction, Rsg at one bias, and switching statistics against temperature.

## Topic 3: Field and temperature dependence

**What the paper does.** Current-biased field sweep (Fig. 6); voltage-biased sweeps from 20 mK to 8.08 K with an FSE thermometer (Fig. 5).

**What standard practice requires.** Stated field orientation, comparison of the whole pattern with the geometry, and the Tc used in any Δ(T)/Tc plot.

**Assessment.** Gap. Field orientation is stated inconsistently; side lobes far exceed Eq. (2); the Tc of the inset is not stated and is not the electrodes' Tc.

**Claims affected.** C-06, C-07, C-08, D-05, D-10.

**What would close it.** Magnet geometry, current-density reconstruction, sample thermometry and data above Tc.

## Topic 4: Scaling, samples and transport mechanism

**What the paper does.** Area series at 5 nm (Fig. 4a,b), thickness series (Fig. 4c), R(T) with a hopping fit (Fig. S4), 10 nm and milling controls (Fig. S6).

**What standard practice requires.** A sample list with device counts, temperature and error definition; decay length checked against the barrier [C-003].

**Assessment.** Area scaling of RN at 5 nm is sound. Gaps: the thickness series lacks its conditions; the 10 nm devices do not scale with area; the hopping interpretation rests on chosen parameters; no yield or wafer count is given.

**Claims affected.** D-03, D-04, D-06, D-08, D-09, C-09.

**What would close it.** Full sample table, one dataset for figure and table, Isw against thickness at base temperature.

## Topic 5: Data processing and availability

**What the paper does.** dI/dV is extracted numerically (Fig. 5b); data are "available from the corresponding author upon reasonable request".

**What standard practice requires.** Processing parameters and deposited data.

**Assessment.** Gap: the differentiation and smoothing method, fit ranges and fit uncertainties are not given; raw data are not deposited.

**Claims affected.** D-05, C-07, D-06.

**What would close it.** Deposit the I–V data and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 5 |
| P-3 | Same values everywhere | departs | C-02, D-02, D-03 |
| P-4 | Derived numbers recompute | departs | B-03 complies; B-05, D-02 depart |
| P-5 | Figures match text | departs | C-06, D-09 |
| P-6 | Separate measurements, separate data | complies | no duplicated trace noticed by eye in Figs. 2, 4–6, S6 |
| P-7 | Controls for barrier bypass | departs | A-02, D-08, D-09 |
| P-8 | Alternatives tested | departs | B-05, C-03, D-06 |
| P-9 | Independent evidence, matched abstract | departs | C-01, C-09, E-01 |
| P-10 | Values beyond limits | departs | C-02 (IcRN above AB), D-04 |
| P-11 | Sample numbers and error bars | departs | D-03, Topic 4 |
| P-12 | Uncertainties propagated | departs | C-07, Topic 5 |
| P-13 | Ic measured or labelled inferred | departs | C-01, C-02 |
| P-14 | Rsg at stated bias | departs | B-04 |
| P-15 | Thickness decay against barrier | departs | D-04 |
| P-16 | Field pattern against geometry | departs | C-06, C-08 |
| P-17 | Tc of Δ(T) stated | departs | D-05, D-10 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 changed B-04; see 07_verification.md.)
