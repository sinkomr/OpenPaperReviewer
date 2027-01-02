# Phase 5: Methods deep-dive

## Topic 1: Device fabrication and characterization

**What the paper does.** CVD wires, TEM, suspended dual-gate devices, in-situ Ar milling before Ti/Au (pp. 4-5). SEM images of each measured device.
**What standard practice requires.** A per-device list of dimensions, fabrication steps and cooldowns.
**Assessment.** Sound for the gating scheme (Fig. 2(a), Fig. S1). Gap: Device C data coincide with Fig. 4 of ref [38] [C-001], which gives other dimensions, temperature and contact step; Fig. 1(f) swaps the NW/NR labels of B and C; thickness of B-C is not documented.
**Claims affected.** A-02, A-07, C-03.
**What would close it.** A device table and a statement of which data were published before.

## Topic 2: Conductance measurement and terminal configuration

**What the paper does.** Lock-in, four-terminal for A and B with metal probes across the channel, two-terminal for C; no series correction in plots (p. 5).
**What standard practice requires.** For ballistic wires, attention to probe invasiveness [C-002]; measured series resistance when two-terminal values are compared with e2/h.
**Assessment.** Sound: both R2t and R4t maps and R_C are shown for A, and raw values are plotted. Gap: four-probe values in a ballistic channel are not justified; no R_C for C.
**Claims affected.** A-03, C-02.
**What would close it.** Multi-probe transmission measurement; R_series for C.

## Topic 3: Identification of plateaus

**What the paper does.** Colour maps with drawn dashed lines and single line cuts (Figs. 2-4).
**What standard practice requires.** Transconductance maps versus gate and field, several cuts, quantified flatness, repeat sweeps.
**Assessment.** Gap: only Device C shows a long flat step (0.94) and Device B one at 2e2/h; the Device A features are weak shoulders. No fan diagram or angle dependence, so Landau-level or quantum-Hall origin is open (l_B = 25.7 nm/sqrt(B/T) ≈ 8.6 nm at 9 T).
**Claims affected.** B-02, B-04, C-01, C-05.
**What would close it.** dG/dV_g(V_g, B) and angle dependence on the same devices.

## Topic 4: Source-drain spectroscopy

**What the paper does.** One dI/dV map at 8 T with guide lines (Fig. 4(c)).
**What standard practice requires.** Resolved diamond edges, ideally in transconductance, bias-drop correction, field dependence.
**Assessment.** Gap: the drawn diamond is not traced by the data (D-01); apexes lie at the bias limits; zero-bias gate position differs from Fig. 4(a) by about 2 V.
**Claims affected.** D-01, D-02, D-03.
**What would close it.** Wider bias range, dG/dV map, ΔE at several fields.

## Topic 5: Modelling and energy scales

**What the paper does.** Kwant band structure of a 30 × 30 nm wire with Jeon parameters [C-003] (Note S2); scaling estimates (pp. 10, 13).
**What standard practice requires.** Simulated conductance at the experimental field and sizes, wavefunction localisation, one consistent velocity and g.
**Assessment.** Sound: parameters are sourced and listed, so the model can be rebuilt. Gap: no simulated conductance; v_F 1e6 m/s in estimates against A/ħ = 4.2e5 m/s in the model; g_s = 18.6 against g* = 43; Zeeman energy of 10-22 meV against surface spacing of 2-8 meV; Device B's perimeter scaling reversed.
**Claims affected.** E-01 to E-05, B-05.
**What would close it.** G(E) simulations and mode density plots.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** One device per configuration; mobility for four devices; no uncertainties; no data or code statement.
**What standard practice requires.** Stated device counts, uncertainties on derived quantities, data availability [C-011].
**Assessment.** Gap.
**Claims affected.** A-07, D-02, D-03.
**What would close it.** Data deposit; uncertainties; number of devices and cooldowns showing each feature.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Same samples and dimensions | departs | A-07, C-03, E-03 |
| P-2 | Derived numbers, uncertainties | departs | D-02, D-03, E-04 |
| P-3 | Figures show the text | departs | B-02, D-01 |
| P-4 | Absence control | complies (0 T) for plateaus | B-03, C-04 |
| P-5 | Processing and raw data | not enough detail to tell | Topic 3 |
| P-6 | Counts, selection, reproducibility | departs | A-06, F-01; Topic 6 |
| P-7 | Plateau reproducibility, flatness | departs | B-02, C-01 |
| P-8 | Excluding quantum Hall origin | departs | B-04, E-01 |
| P-9 | Independent ballistic test, probes | departs | A-03, A-08 |
| P-10 | Bias spectroscopy shows edges | departs | D-01 |
| P-11 | Model and scales consistent | departs | B-05, E-03, E-04 |
| P-12 | Reused data identified | departs | C-03 |
| P-13 | Conclusions traceable | departs | G-01, B-01 |
| P-14 | Simulated conductance, data availability | departs | E-05; Topic 6 |

## Effect on verdicts

No verdict changed.
