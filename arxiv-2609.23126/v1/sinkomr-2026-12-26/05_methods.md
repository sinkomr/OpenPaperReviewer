# 05 Methods deep-dive

## Topic 1: Noise calibration and reference plane

**What the paper does.** Y-factor with a heated 50 Ω load (0.3–0.9 K) on a switch arm, L-TWPA pumped (p. 6, 9, Fig. 3a); S-TWPA noise from SNR improvement and Eq. 2.

**What standard practice requires.** A switched reference at the amplifier input, the unpumped loss of the amplifier under test measured against a through line, and a path-mismatch term [C-005] [C-006] [C-004].

**Assessment.** Sound: a temperature-variable source on the same cold switch, a matched cable, and an L-TWPA fit whose values are consistent with the plotted output powers (at 5.475 GHz, Y ≈ 1.5 gives about 0.8 K). Gap: the unpumped S-TWPA loss is not measured or corrected; load and attenuator thermometry and the use of the Callen–Welton form at 0.3 K (hf/k_B = 0.26 K) are not stated.

**Claims affected.** D-02, D-03, D-04, D-05.

**What would close it.** Unpumped S21 against a through line, and an uncertainty budget.

## Topic 2: Absolute power and compression

**What the paper does.** Quotes input-referred probe and pump powers (Figs. 2b–d) without saying how they were calibrated.

**What standard practice requires.** A stated input-line calibration with uncertainty [C-003]; this review would also measure each stage's compression alone.

**Assessment.** Gap. It matters because the cascade's compression point sits about 6 dB above an estimate from the second stage's expected compression.

**Claims affected.** C-01, E-03, B-08.

**What would close it.** Attenuation calibration; L-TWPA-only compression at the same bias.

## Topic 3: Gain measurement and additivity

**What the paper does.** Measures each stage's on/off gain alone and both together (Fig. 2a), and against S pump power (Fig. 2b).

**What standard practice requires.** The same, with the band stated.

**Assessment.** Sound: the additivity test is a good control and agrees to 0.17 dB on average. Gap: the band shown is 0.4 GHz; G^B at 5.503 GHz is 27.5 dB in Fig. 2c and about 29.4 dB in Fig. 2a, with no explanation; Fig. 3b's G^S differs from Fig. 2a's by about 0.3 dB although captioned as a zoom.

**Claims affected.** B-01 to B-05.

**What would close it.** State the settings of each data set and show the full band.

## Topic 4: Controls for the benefit of cascading

**What the paper does.** Compares gain with each stage alone.

**What standard practice requires.** The same comparison for noise and compression.

**Assessment.** Gap: no single-amplifier noise or compression under the same conditions.

**Claims affected.** E-01, E-03, E-04.

**What would close it.** Long TWPA alone, short TWPA alone and cascade, at one plane in one cooldown.

## Topic 5: Data processing, formulas and uncertainty

**What the paper does.** Plots smooth 81-point curves; dashed bands in Fig. 3; no equation for T^B_Sys or Fig. 2d.

**What standard practice requires.** Stated processing, formulas and uncertainty evaluation.

**Assessment.** Gap. Eq. 2 reproduces Fig. 3c to about 0.02 K. T^B_Sys is 0.025 K below (T^L_Sys+T_Q)/ΔSNR^S on average. Fig. 2d does not follow from Fig. 2c. Bands, averaging and repeats are not described.

**Claims affected.** C-06, D-04.

**What would close it.** Equations, inputs and the analysis code.

## Topic 6: Replication and availability

**What the paper does.** One pair of devices, one operating point; no data or code statement.

**What standard practice requires.** Data available; scope stated.

**Assessment.** Gap, acceptable for a demonstration if stated.

**Claims affected.** E-02.

**What would close it.** Deposit the traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | Topic 5; D-03 |
| P-3 | Power and noise calibration described | departs | Topics 1, 2 |
| P-4 | Single-amplifier comparison | departs | Topic 4; E-01 |
| P-5 | Alternatives tested | departs | B-06, B-08, C-04, C-05 |
| P-6 | Processing and formulas stated | departs | Topic 5; C-06 |
| P-7 | Abstract and conclusion match results | departs | B-02, B-03, E-02 |
| P-8 | Values against established limits | departs | D-05 |
| P-9 | Consistency and recomputation | departs | A-03, B-04, C-06, Topic 3 |
| P-10 | Number of devices and cooldowns | not enough detail to tell | Topic 6 |
| P-11 | Unpumped insertion loss accounted | departs | D-02 |
| P-12 | Idler input accounted | departs | A-07, E-05 |
| P-13 | Reference plane at amplifier input | departs | D-02 |
| P-14 | Compression consistent with stage levels | not enough detail to tell | C-01 |

## Effect on verdicts

No verdict changed.
