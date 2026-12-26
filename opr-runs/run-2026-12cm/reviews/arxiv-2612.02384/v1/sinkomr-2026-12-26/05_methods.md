# Methods

## Topic 1: Diode J-V measurement and extraction

**What the paper does.** Keithley 4200 sweeps -5 to +6 V in both directions; rectification at ±5 V; Ron and Von from the linear plot; ideality factor from point-to-point slopes (pp. 8-9, Fig. S6).

**What standard practice requires.** A stated noise floor, a fit for n over a linear region of ln J, and a stated Ron procedure (unverified judgement).

**Assessment.** Sound: both sweep directions are shown, all 11 reported diodes are plotted, and the headline ratios recompute. Gap: reverse current sits at the floor (about 1 pA), the 1.46 ideality factor is one step out of that floor, and Ron/Von procedures are not stated.

**Claims affected.** B-03, B-05, D-03, D-04.

**What would close it.** Blank sweeps, preamplified low-current data, stated extraction formulas.

## Topic 2: Capacitance and interface-state density

**What the paper does.** C-V from 10 kHz to 5 MHz on F, G, H; high-low formula with td from EDS (supplement).

**What standard practice requires.** A bias and frequency response consistent with the assumed equivalent circuit, series-resistance and leakage checks, conductance data [C-002].

**Assessment.** Gap. Capacitance does not depend on bias (expected if the n- layer is depleted), falls five-fold with frequency, and no conductance or correction is shown. The plotted Dit matches the 100 kHz curve, not the stated 10 kHz one. Sound: raw C-V curves are shown, which made this check possible.

**Claims affected.** C-01, C-02, A-05, F-01, F-03.

**What would close it.** G-V data, series-resistance correction, conductance method, temperature dependence.

## Topic 3: Controls and comparison with the earlier batch

**What the paper does.** Compares with ref 35 data (pp. 11-15).

**What standard practice requires.** Variation of one factor at a time (unverified judgement).

**Assessment.** Gap. Interlayer, anneal, anode, substrate, GaN doping and thickness, and membrane release all differ [C-001]. The comparison device is one of four.

**Claims affected.** D-03, D-04, F-01, F-02.

**What would close it.** A split batch on one GaN wafer and one membrane source.

## Topic 4: STEM-EDS

**What the paper does.** One lamella from device G; maps and line profiles (Figs. 3, S12, S13).

**What standard practice requires.** Like-for-like acquisition and display, quantified profiles (unverified judgement).

**Assessment.** Sound: lattice images resolve both crystals and the line profiles are shown. Gap: no earlier-sample profile, different display processing, unsubtracted background, no Ga in the profile.

**Claims affected.** E-01, E-03, E-04, E-05, E-06.

**What would close it.** Matched quantified EDS or EELS on both processes.

## Topic 5: Sample statistics and consistency

**What the paper does.** 11 of 40 sites reported; box plots; Table S1.

**What standard practice requires.** Yield, selection rule, consistent tables.

**Assessment.** Spread is shown (sound). Gaps: yield and selection not discussed; Table S1 disagrees with Fig. S8c, with an exponent error for device J.

**Claims affected.** B-07, D-05.

**What would close it.** A full table of all sites.

## Topic 6: Raman and availability

**What the paper does.** Raman before and after transfer (Fig. 1b, S4). No data or code statement.

**What standard practice requires.** Line assignment by layer [C-008, C-009]; a data availability statement.

**Assessment.** Gap: two SiC lines labelled GaN; no data statement. The supplement is complete.

**Claims affected.** A-04.

**What would close it.** Corrected labels and deposited raw I-V and C-V files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and description available | departs | Topic 6 |
| P-2 | Uncertainties and extraction | departs | Topic 1; B-05, B-06 |
| P-3 | Controls isolating changes | departs | Topic 3; F-01 |
| P-4 | Processing steps described | departs | Topic 1; B-06 |
| P-5 | Evidence matches claim size | departs | F-01, F-02 |
| P-6 | Values agree and recompute | departs | Topics 2, 5; C-02, B-07 |
| P-7 | Numbers, yield, selection | not enough detail to tell | Topic 5 |
| P-8 | Ideality factor above floor | departs | B-03 |
| P-9 | Valid high-low Dit | departs | Topic 2 |
| P-10 | Like-for-like EDS | departs | Topic 4 |
| P-11 | Raman assignment | departs | A-04 |

## Effect on verdicts

No verdict changed.
