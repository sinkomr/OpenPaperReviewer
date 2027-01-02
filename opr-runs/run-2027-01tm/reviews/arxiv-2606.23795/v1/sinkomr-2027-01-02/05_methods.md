# Phase 5: Methods deep-dive

## Topic 1: Spectroscopy and Wannier indexing

**What the paper does.** Gate- and field-dependent STS; gaps from the threshold gap; lines n/n_s = Cφ/φ0 + s (pp. 3, 12).

**What standard practice requires.** Indices from fitted slopes and intercepts over a field range with uncertainties [C-003].

**Assessment.** Sound in outline: points follow integer and rational lines. Gap: no fit uncertainties, narrow flux range (0.535-0.595), gap extraction only in the supplement. Fig. 1C labels (0,1), an integer-s state, as CDW, which the main text does not explain.

**Claims affected.** A-04, A-05.

**What would close it.** A table of fitted (C,s) with errors.

## Topic 2: Real-space current maps

**What the paper does.** δ|I_dc| maps at small bias and their structure factors (p. 4, Figs. 2-4).

**What standard practice requires.** Set point, bias and gate voltage stated for each map, since bias-integrated current depends on them (unverified judgement).

**Assessment.** Sound for periodicities, which are robust to contrast changes. Gap: V_B and V_G of Fig. 2 and V_G of Fig. 3A are not given; set point and height mode only in the supplement, if there.

**Claims affected.** B-03, B-04, D-01.

**What would close it.** A settings table per map.

## Topic 3: Fourier filtering and defect counting

**What the paper does.** Amplitude and phase per wavevector, dislocations from ±2π winding, counted against V_G (Fig. 3).

**What standard practice requires.** Comparison with amplitude zeros and stated processing [C-004].

**Assessment.** Gap: no filter width, counting rule, edge treatment, uncertainty or repeat in the main text; 4 markers against 5 plotted at -0.168 V; amplitude zero forms a line in Fig. 3E, not isolated cores; the commensurate period-two order makes domain walls the expected defect.

**Claims affected.** C-02, C-04, C-05, C-06.

**What would close it.** Filter-width and threshold sweeps, raw maps per voltage, repeated series.

## Topic 4: Density control and tip influence

**What the paper does.** Tunes V_G and images at various V_B (Figs. 3, 4).

**What standard practice requires.** A statement of tip-induced gating and work-function matching at the bias used (unverified judgement; the paper cites its group's work on minimal mismatch).

**Assessment.** Gap. Calculation: from Fig. 1B, ν_LL = 4 near V_G ≈ 3.8 V at 13.8 T gives a gate capacitance ≈ 3.5×10^11 cm⁻² V⁻¹, so the 8 mV step from the gap centre to -0.176 V is ≈ 3×10^9 cm⁻², about one carrier in a 190 nm field. A parallel-plate tip at 0.5-1 nm would induce ≈ 0.6-1×10^10 cm⁻² per mV of bias; real tips and screening reduce this. Fig. 4 uses V_B from 1.6 to 5.6 mV.

**Claims affected.** C-04, D-01, D-05.

**What would close it.** Boundary position and defect count against V_B at fixed V_G.

## Topic 5: Sampling and replication

**What the paper does.** Shows one field of view per state; says "devices" (p. 2) without a number.

**What standard practice requires.** Number of devices and fields of view (C-STATISTICS card).

**Assessment.** Gap. It matters most for the defect counts and the phase-separation morphology.

**Claims affected.** B-07, C-04, D-01, D-05.

**What would close it.** A device and field-of-view list.

## Topic 6: Availability and consistency

**What the paper does.** Data at figshare (p. 11); no code statement.

**What standard practice requires.** Deposited data and analysis code or full description.

**Assessment.** A data deposit is given but was not reachable from this session. Text and figures agree on periodicities and flux ratios; disagreements are the Fig. 1 caption (A-07), the -2 family (A-05) and the Fig. 3 count (C-04).

**Claims affected.** A-05, A-07, C-04.

**What would close it.** Code for the filtering analysis.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | evidence matches claim size | departs | C-05, C-06 |
| P-2 | independent lines of evidence | departs | C-05, D-02 |
| P-3 | conclusions match results | departs | D-06, E-01 |
| P-4 | comparison without effect | complies | B-01, B-02 |
| P-5 | protection against expectation | not enough detail to tell | C-04 |
| P-6 | alternatives tested | departs | B-04, C-05, D-05 |
| P-7 | values consistent everywhere | departs | A-07 |
| P-8 | numbers recompute | departs | B-08, C-04 |
| P-9 | figures show text | departs | A-05, D-03 |
| P-10 | separate panels, separate data | complies | maps in Figs. 2-4 differ visibly; no repeats seen |
| P-11 | sample number stated | departs | Topic 5 |
| P-12 | choices and examples disclosed | not enough detail to tell | B-09 |
| P-13 | processing described | not enough detail to tell | Topic 3 |
| P-14 | raw data shown | departs | C-03, Topic 3 |
| P-15 | robustness to processing | departs | C-04 |
| P-16 | data and code available | not enough detail to tell | Topic 6 |
| P-17 | uncertainties | departs | A-01, A-04 |
| P-18 | calibration described | not enough detail to tell | A-01 |
| P-19 | defect versus amplitude zero, filter | departs | C-02 |
| P-20 | order-parameter symmetry | departs | C-06 |
| P-21 | counting statistics | departs | C-04 |
| P-22 | tip gating | not enough detail to tell | Topic 4 |
| P-23 | fitted indices with errors | departs | A-04 |

## Effect on verdicts

No verdict changed.
