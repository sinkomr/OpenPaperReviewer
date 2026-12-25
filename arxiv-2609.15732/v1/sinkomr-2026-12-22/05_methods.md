# Phase 5: Methods

## Topic 1: Device structure and interface

**What the paper does.** Sputtered BFO, lift-off, anneal, Ti/Pt electrodes (pp. 5, 19); TiOx drawn in Fig. 1a.

**What standard practice requires.** The functional layer identified by imaging or profiling, and a control without it (checklist P-3; reviewer's judgement).

**Assessment.** Sound: full lithographic process, electrode thicknesses and growth conditions are given. Gap: no interface measurement or control; phase evidence only in unavailable supplement; thickness 26 vs 28 nm.

**Claims affected.** A-01, A-02, A-06, B-03.

**What would close it.** STEM-EELS or depth profile; inert-electrode control; XRD in the main text.

## Topic 2: XPS

**What the paper does.** Fig. 1d, e; two spots averaged, flood gun (p. 19).

**What standard practice requires.** Stated charge reference and constrained multiplet-aware fits; Fe2+/Fe3+ main peaks overlap and satellites help [C-005].

**Assessment.** Bi 4f sound. Gap: Fe 2p components high in energy, no reference or constraints.

**Claims affected.** A-04, B-06.

**What would close it.** Refit with reference line shapes and satellites.

## Topic 3: Switching statistics, yield, endurance and retention

**What the paper does.** 100 crosspoints, over 400 sweeps; endurance and retention on a representative device (Fig. 2).

**What standard practice requires.** Per-cycle endurance on several devices [C-004]; stated yield threshold and variability over devices.

**Assessment.** Sound: all 100 crosspoints are mapped and plotted, failures marked, and about 1e5 s retention with a stable window on one device. Gap: yield threshold ON/OFF > 1; minima quoted for C2C; endurance about 30 points on one device; mean DR not reproducible from Fig. 2e, f.

**Claims affected.** C-01 to C-09.

**What would close it.** Raw per-device data; threshold curve; every-cycle endurance.

## Topic 4: Multilevel programming and computing

**What the paper does.** Sweeps to +/-1 V (Fig. 3); one write and one erase pulse (Fig. 5).

**What standard practice requires.** Target-programmed, non-overlapping level distributions [C-001].

**Assessment.** Gap: states overlap; levels were not pulse-programmed; Fig. 5 is two-level; polarity, read voltage and energy inconsistent.

**Claims affected.** D-01 to D-04, F-01 to F-05.

**What would close it.** Program-verify of 16 levels on several devices with waveforms.

## Topic 5: Noise

**What the paper does.** 4096-point current records, PSD exponent, time-lag plots (Fig. 4).

**What standard practice requires.** Consistent time base, instrument noise floor, fit range, RTN amplitude relative to level spacing (reviewer's judgement, P-11).

**Assessment.** Sound: all 16 traces and spectra are shown. Gap: sampling interval stated as 10 and 30 ms, about 40 ms implied; no noise floor or amplitude statistics.

**Claims affected.** E-01 to E-05.

**What would close it.** Time stamps, floor measurement, Delta I / I table.

## Topic 6: Consistency across data sets, and availability

**What the paper does.** Presents currents at 0.7 V in Figs. 2-5; data on request (p. 20).

**What standard practice requires.** One account of which device and state range each figure uses.

**Assessment.** Gap. Approximate conductances: Fig. 2 memory states about 0.6 to 360 uS (I / 0.7 V; representative devices about 40 to 360 uS), Fig. 2h 55 to 110 uS, Fig. 3 0.03 to 0.3 uS, Fig. 4 0.9 to 18 uS, Fig. 5 about 55 to 440 uS (depending on whether the read was 1 V or 0.7 V). The ranges may reflect different protocols, but the paper does not say how they relate. No repository; no supplement.

**Claims affected.** D-01, E-03, B-05.

**What would close it.** A table of device, protocol and conductance range per figure; deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainty and calibration | departs | claims C-09, F-03 |
| P-3 | self-compliance control | departs | claim B-03; Topic 1 |
| P-4 | processing described | departs | claims A-04, C-04; Topics 2, 5 |
| P-5 | evidence matches conclusions | departs | claims B-09, G-01 |
| P-6 | internal consistency | departs | claims A-02, E-05, F-02; Topic 6 |
| P-7 | sample numbers and selection | departs | claims C-01, C-03, C-07 |
| P-8 | per-cycle multi-device endurance | departs | claim C-07; Topic 3 |
| P-9 | sneak path or read margin | departs | claim B-08 |
| P-10 | non-overlapping levels | departs | claims D-01, D-02; Topic 4 |
| P-11 | noise time base and floor | departs | claim E-05; Topic 5 |
| P-12 | Fe 2p energies | departs | claim A-04; Topic 2 |

## Effect on verdicts

No verdict changed.
