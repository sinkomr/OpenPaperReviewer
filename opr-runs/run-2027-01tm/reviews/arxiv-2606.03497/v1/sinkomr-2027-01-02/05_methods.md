# Phase 5: Methods deep-dive

## Topic 1: pulsed-gate drive and what is recorded

**What the paper does.** GS610 source, 10 kΩ, oscilloscope node, 100 MΩ, top gate (Fig. S1, p. 17). Oscilloscope inputs are 1 MΩ.

**What standard practice requires.** The voltage at the device, or a calculated rise time far below the times reported. This is circuit reasoning, not checked against a field standard.

**Assessment.** Gap, and the most consequential one. The recorded "Vt" is the source side of 100 MΩ. With C in the range 0.1-1 nF, typical of cryostat wiring (unverified judgement), τ = 10-100 ms, the range of the reported tc.

In Fig. 2b the resistance after switching at 5.69 and 6.09 V does not change when the source returns to base, unlike Fig. 2a (B-08), and the 6.58 V jump coincides with the pulse's end.

**Claims affected.** B-05, B-06, B-07, B-08, B-09, B-11.

**What would close it.** Gate-node waveform through a high-impedance buffer; tc against series resistance; measured line capacitance.

## Topic 2: extraction and fitting of tc, t0

**What the paper does.** tc with error bars against VH, fitted by a three-parameter law (Figs. 2c, S6); only t0 reported (Fig. 2d).

**What standard practice requires.** The definition of tc, repeats, all parameters with uncertainties; Merz behaviour tied to thermal activation [C-015].

**Assessment.** Gap. Points were extracted from the PDF's vector graphics and refitted by least squares on ln tc (calculation by the reviewer).

| T (K) | VH range (V) | Merz t0 (ms), a (V), V0 (V) | Merz rms ln tc | RC form τ (ms), VL, Vc (V) | RC rms |
|---|---|---|---|---|---|
| 1.7 | 5.75-6.65 | 6.8, 0.42, 5.65 | 0.097 | 139, 5.69, 5.75 | 0.096 |
| 5 | 5.76-6.70 | 3.7, 0.97, 5.51 | 0.101 | 2300, 5.72, 5.72 | 0.095 |
| 10 | 5.80-6.70 | 3.3, 1.30, 5.42 | 0.061 | 94, 5.66, 5.76 | 0.036 |
| 20 | 5.80-7.20 | 2.8, 1.77, 5.31 | 0.041 | 1700, 5.70, 5.71 | 0.026 |
| 35 | 5.52-6.60 | 1.1, 0.75, 5.34 | 0.135 | 2200, 5.50, 5.50 | 0.081 |
| 50 | 5.51-6.60 | 1.0, 0.88, 5.31 | 0.122 | 3000, 5.49, 5.49 | 0.075 |
| 65 | 5.35-6.30 | 0.92, 0.78, 5.17 | 0.162 | 3400, 5.33, 5.33 | 0.158 |
| 80 | 5.20-6.30 | 1.3, 0.96, 4.97 | 0.127 | 4400, 5.17, 5.17 | 0.123 |
| 100 | 5.14-6.60 | 1.4, 0.62, 4.99 | 0.123 | 44, 5.08, 5.13 | 0.123 |

The RC form is tc = τ ln[(VH - VL)/(VH - Vc)] with Vc below the lowest VH. Where τ is in seconds, VL and Vc nearly coincide and the expression is effectively a hyperbola, not a physical RC fit. With VL fixed at the 1.7 K baseline of 5.593 V, the Fig. 2c fit gives τ = 60 ms, Vc = 5.75 V, rms 0.17. So the shape of these curves does not favour the Merz law over charging, and does not by itself prove charging.

**Claims affected.** B-04, B-05, B-06, B-07.

**What would close it.** Tabulated data and parameters; tc at fixed overdrive against T with RC-free drive.

## Topic 3: gate hysteresis and polarization

**What the paper does.** Dual-gate maps, single-gate traces at two rates, ΔVt0 against T (Figs. 1, S4, S7).

**What standard practice requires.** Wide sweep-rate and sweep-range series [C-006]; stated capacitances.

**Assessment.** Sound for the existence of a top-side switch and its constancy with temperature. Gaps: rate window of two; sweep ranges unstated (the jumps sit at ±5.7 V, while loops are plotted over windows inside that range, so the full sweep must be stated); 0.35 V in Fig. 1f against 0.22 V in Fig. S7d; neutrality point at Vb = 0 differing between Fig. 1f, g and Fig. 3a.

**Claims affected.** A-06, A-07, B-02.

**What would close it.** Sweep protocol for each figure, and ranges, rates over decades.

## Topic 4: stacking identification

**What the paper does.** SHG at one position for each hBN (Fig. 1b).

**What standard practice requires.** A stacking-sensitive probe (unverified judgement).

**Assessment.** Gap: SHG shows broken inversion only; the shift equals about one interface [C-001, C-008].

**Claims affected.** A-07.

**What would close it.** Surface-potential or microscopy data on the hBN flake.

## Topic 5: second-harmonic transport

**What the paper does.** Lock-in at 17.777 Hz, 90° phase, real part at least ten times the imaginary; quadratic and exchange-odd checks (Fig. 3b, p. 15).

**What standard practice requires.** Those checks plus frequency independence, contact linearity and scaling [C-005, C-003].

**Assessment.** The quadratic and reversal checks are done and pass. Frequency, contact and scaling checks are absent. Near neutrality the sample resistance is high, which makes contact and capacitive effects more likely.

**Claims affected.** C-02, C-08, D-01.

**What would close it.** Frequency series, contact I-V, σ² scaling.

## Topic 6: replication and availability

**What the paper does.** One device; several Hall bars for twist angle. No data or code statement.

**What standard practice requires.** Stated number of independent units and available data.

**Assessment.** Gap: which Hall bar and contacts each figure uses is unstated.

**Claims affected.** A-07, C-05, C-06.

**What would close it.** Contact map per figure, deposited traces, a second device.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and capacitances stated | departs | B-02; Topic 2 |
| P-3 | Controls and alternatives measured | departs | A-04, C-02, C-08 |
| P-4 | Fit and extraction described | departs | B-04, B-05; Topic 2 |
| P-5 | Claims matched to evidence | departs | B-09, D-01, D-02, D-03 |
| P-6 | Agreement between figures | departs | B-02, B-08, C-01; Topic 3 |
| P-7 | Devices and repeats | departs | Topic 6 |
| P-8 | Gate voltage during pulses | departs | Topic 1 |
| P-9 | Activation-law temperature dependence | departs | B-06; Topic 2 |
| P-10 | Trapping separated from switching | departs | A-06; Topic 3 |
| P-11 | Second-harmonic artefact checks | departs | C-02; Topic 5 |
| P-12 | Mechanism by scaling | departs | C-08 |
| P-13 | SHG discriminates stacking | departs | A-07; Topic 4 |

## Effect on verdicts

No verdict changed.
