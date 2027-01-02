# Methods deep-dive

## Topic 1: devices and controls
**What the paper does.** Five WSe2 devices at 1.09-1.47° (monolayer WSe2 in D1-D3, bilayer in D4-D5) and one pristine device at 1.27° (Tab. E1).
**What standard practice requires.** To assign an effect to WSe2, controls matched in twist angle and strain, given the sensitivity of ν = 3 switching [C-005].
**Assessment.** Gap: one pristine device, not matched to D2 or D3, and its 1 < ν < 2 data are not shown. Strength: several WSe2 devices with consistent metallic-regime hysteresis.
**Claims affected.** D-02, D-04, D-05, E-01, E-06.
**What would close it.** Matched pairs, both filling ranges, both sweep directions.

## Topic 2: magnetotransport and quantization
**What the paper does.** Low-frequency lock-in at 20 mK, 0.5-5 nA; several contact pairs in D2 (Fig. E5).
**What standard practice requires.** Ryx with Rxx and a Streda slope; uncertainties for precision statements [C-001].
**Assessment.** Sound for D2 ν = 3. Gaps: no calibration uncertainty for the 0.5 % statement; D3 not quantized; no Rxx trace with the D6 plateau data (only the Fig. E3f map).
**Claims affected.** B-01, B-02, B-03, F-02, F-03.
**What would close it.** Rxx traces with the D6 plateaus and a stated accuracy.

## Topic 3: hysteresis and switching protocol
**What the paper does.** Full forward and backward n-sweeps at fixed B; B-loops at fixed n.
**What standard practice requires.** For memory-type statements, minor loops, repeated pulses, retention [C-001].
**Assessment.** Reversal identification is sound (loop sense plus n-hysteresis). Gap: no return sweeps, sweep rates or repeat counts.
**Claims affected.** C-02, F-01, F-03, C-06.
**What would close it.** Pulse sequences and round-trip sweeps; sweep rates.

## Topic 4: data processing
**What the paper does.** Symmetrizes Rxx and antisymmetrizes Ryx and ΔRyx (Figs. E3, E5, E8, 3); offsets and scales loops (Fig. 2c); draws guide curves.
**What standard practice requires.** State the processing per panel.
**Assessment.** Mostly stated and sound. The |B|^-1 curves are guides, not fits. The E8 caption swaps the order of ΔRyx and ΔRxx.
**Claims affected.** C-06.
**What would close it.** Extracted switching densities and a fit.

## Topic 5: SOC characterization
**What the paper does.** SdH splitting at D < 0 (Fig. E2), none in D6.
**What standard practice requires.** Splitting with a no-WSe2 control [C-007].
**Assessment.** Sound for presence and scale (~0.7-0.9 meV). The band model uses λI = 4 meV (Fig. 1b, S1) without relating it to the measured splitting. Sign of λI not measured.
**Claims affected.** A-01, E-02, E-05.
**What would close it.** A layer-resolved estimate of λI from the splitting and a sign test.

## Topic 6: magnetization calculations
**What the paper does.** HF with 6 bands embedded in 48; flavor occupations assumed and checked (Fig. S2); ΔV scanned (Fig. S3).
**What standard practice requires.** A control with the proposed cause switched off; parameters matched to experiment.
**Assessment.** Gap: no λI = 0 comparison, no ν = 3 calculation, λI value for S2/S3 not stated. The plotted M_orb changes sign unaided.
**Claims affected.** E-02, E-03.
**What would close it.** The three calculations named.

## Topic 7: availability
**What the paper does.** Data on request; no code.
**What standard practice requires.** Deposited source data for figures.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** Repository with figure data and HF code.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and referred material | departs | Topic 7; D-04 |
| P-2 | quantization uncertainty | departs | B-03 |
| P-3 | control isolating WSe2 | departs | Topic 1; D-05 |
| P-4 | processing stated and harmless | complies | Topic 4 |
| P-5 | evidence proportionate | departs | E-01, E-06 |
| P-6 | text matches figures | departs | B-07, C-05, D-04, A-01 |
| P-7 | devices and repeats | departs | C-03, D-02 |
| P-8 | return sweeps and repeats | departs | F-01, F-03 |
| P-9 | Chern insulator criteria | departs | B-01, F-02 |
| P-10 | matched pristine comparison | departs | D-01, D-05 |
| P-11 | calculation control | departs | E-02, E-03 |

## Effect on verdicts
No verdict changed.
