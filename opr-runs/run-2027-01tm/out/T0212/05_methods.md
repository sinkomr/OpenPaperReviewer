# Methods deep-dive

## Topic 1: Hysteresis-area extraction

**What the paper does.** Integrates |up - down| of symmetrized Rxx over the hysteretic range (p. 2), in Ohm.T, and compares 14 thicknesses (Fig. 2a) and 9 angles (Fig. 3c).

**What standard practice requires.** A stated window and normalization that make devices of different resistance and geometry comparable (unverified judgement).

**Assessment.** Gap. No normalization is given, and the window only as the range where hysteresis is observed, without limits. Integrating the Fig. 1c curves gives 5.6, 2360 and 26000 Ohm.T for D2, D3, D4, against about 65, 380 and 120 in Fig. 2a. Dividing by mean resistance keeps that order; dividing by each device's own field-induced resistance change gives 1.1, 1.7 and 0.87 T, but the paper states no such normalization. The Fig. 3a 0 degree traces are the same D3 loop as Fig. 1c (300 Ohm per mOhm.cm). The angle series of one device (Fig. 3c) agrees with the Fig. 3a traces in where the maximum lies, not everywhere in size.

**Claims affected.** B-05, B-06, E-02, E-10.

**What would close it.** Raw sweeps, geometry, window and code; areas divided by a zero-field or mean resistance.

## Topic 2: Samples, layer number and replication

**What the paper does.** Four devices described (D1 post-patterned, D2-D4 pre-patterned), thickness by AFM; Fig. 2a shows 14 thicknesses.

**What standard practice requires.** For MnBi2Te4, the septuple-layer number and parity, since hysteresis depends on them [C-008].

**Assessment.** Gap. Ten devices are undescribed; no layer number; one device per thickness. The AFM profiles for D1-D4 are a sound part of the characterization.

**Claims affected.** B-05, C-07, E-02, E-10.

**What would close it.** A device table with layer number; replicates.

## Topic 3: Consistency between figures

**What the paper does.** Shows Rxx in Fig. 1b (against T) and Fig. 1c (against B).

**What standard practice requires.** The same quantity to agree at a common condition (2 K, zero field), or the difference explained.

**Assessment.** Gap. D1: about 0.044 h/e2 in Fig. 1b against 0.0017 h/e2 in Fig. 1c (factor about 27). D4: about 1.4 against 0.83 h/e2. D3 agrees roughly. Fig. 1c of D1 also draws only one sweep per channel.

**Claims affected.** A-04, B-01, B-06.

**What would close it.** Corrected axes or a statement of different contacts or cooldowns.

## Topic 4: Angular analysis

**What the paper does.** RMS deviation from cos2 θ and CW-CCW RMS (Figs. 4, 5).

**What standard practice requires.** A stated fit function, and a reference model valid below saturation; coherent rotation can itself be hysteretic [C-011].

**Assessment.** Gap. The Fig. 5 magnitudes do not follow from Fig. 4, and the reference model is not justified. Taking angle sweeps in both directions at eight fields is a sound design.

**Claims affected.** D-01, D-04, D-06, D-07.

**What would close it.** Fit code and a macrospin or linear-chain model.

## Topic 5: Symmetrization, artefacts and controls

**What the paper does.** Symmetrizes Rxx, antisymmetrizes Rxy; compares temperatures.

**What standard practice requires.** The two-branch pairing stated; repeat and sweep-rate tests; a null measured in both directions (unverified judgement).

**Assessment.** Gap. None of these is given; the 25 K and D1 nulls draw one sweep. The D4 branches are shifted by about 0.3 T at 5-8 T. The temperature series at five temperatures below TN is a useful control.

**Claims affected.** A-03, B-01, B-08, E-04, E-05.

**What would close it.** Raw data, sweep rates, repeated loops.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results, or a reason they cannot be shared.

**Assessment.** Gap.

**Claims affected.** B-05, B-06, D-04.

**What would close it.** Deposit raw sweeps and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 6 |
| P-2 | Uncertainties carried through | not enough detail to tell | C-05; Topic 1 |
| P-3 | Null where hysteresis absent | departs | B-01, B-08 |
| P-4 | Alternatives tested by measurement | departs | E-02, E-03, E-06 |
| P-5 | Processing described and visible | departs | A-03, D-04; Topics 1, 5 |
| P-6 | Figures agree, numbers recompute | departs | B-05, B-06, D-04; Topic 3 |
| P-7 | Separate measurements, separate data | complies | E-01 |
| P-8 | Conclusions match results | departs | E-06, E-10 |
| P-9 | Number of independent devices | departs | Topic 2 |
| P-10 | Layer number and parity | departs | Topic 2 |
| P-11 | Fields against spin-flop values | departs | C-06, E-03 |
| P-12 | Coherent-rotation reference valid | departs | D-01, D-06 |
| P-13 | Area normalized across devices | departs | Topic 1 |
| P-14 | Sweep rate, history, repeats | departs | E-04, E-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
