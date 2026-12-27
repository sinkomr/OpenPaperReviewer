# Methods deep-dive

## Topic 1: noise calibration and absolute level

**What the paper does.** Cross-correlation chain calibrated with a 100 Ω resistor (Fig. 2); excess noise is bias minus zero bias.

**What standard practice requires.** Calibration, and a Johnson-noise check on each device at zero bias [C-003].

**Assessment.** Sound for the calibration itself (reproduced to a few percent) and for low-resistance wires. Gap: the SiO2 long wire reads 8.4 K at 3.5 K; 15% roll-off across the band for that wire.

**Claims affected.** A-01, A-04, A-05

**What would close it.** S_V(0) against T for every wire; spectra; RC correction.

## Topic 2: device resistance and geometry

**What the paper does.** Two-terminal measurement; contacts stated to be about 1 Ω.

**What standard practice requires.** Length series or four probes; reservoir design [C-003].

**Assessment.** Gap: 13-18 Ω of series resistance follows from Table 1 and R(T).

**Claims affected.** A-03, B-01, B-02, B-06, B-07

**What would close it.** Test structures from one deposition.

## Topic 3: Fano-factor fits

**What the paper does.** One-parameter fit of Eq. (7); chi-square error bars.

**What standard practice requires.** Report goodness of fit and include resistance uncertainty.

**Assessment.** Fit procedure consistent where refitted; chi-square not reported; errors on F exclude the series resistance, which dominates.

**Claims affected.** B-01, B-04, B-05

**What would close it.** Reduced chi-square and a systematic error budget.

## Topic 4: electron-phonon fits and toy model

**What the paper does.** Eq. (3) solved for a coarse list of Γ; best chosen by squared error; toy model adds a(T).

**What standard practice requires.** Identifiable parameters with uncertainties [C-008]; an independent thermometer.

**Assessment.** Model curves agree with this review's uniform-limit estimates. Gap: Γ on a coarse grid without errors; toy model insensitive to Γ. The dV/dI data give a second thermometer, not used, which agrees with the noise temperature (17-33 K).

**Claims affected.** C-02, C-03, C-04, C-06, D-04, D-05

**What would close it.** Weighted continuous fits; resistance thermometry; one G(T) law.

## Topic 5: substrate comparison

**What the paper does.** One 30 µm wire on each substrate.

**What standard practice requires.** Co-fabricated devices, more than one each, and a substrate thermometer [C-003].

**Assessment.** Gap: n = 1 per substrate, control wire undocumented, no monitor wire.

**Claims affected.** D-01, D-02, D-03, D-06, E-02

**What would close it.** Co-deposited wires and monitor wires.

## Topic 6: processing and availability

**What the paper does.** Raw data and notebooks deposited.

**What standard practice requires.** Each figure reproducible from deposit.

**Assessment.** Largely sound and unusually complete for some wires; wire 1-12 mostly missing; per-figure settings (band, cuts) not recorded.

**Claims affected.** A-08

**What would close it.** Complete files and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data deposited | departs | A-08 |
| P-2 | analysis repeatable | departs | A-08; Topic 6 |
| P-3 | consistent samples and values | departs | A-09, E-02 |
| P-4 | numbers recompute | departs | A-02, B-06, C-05 |
| P-5 | figures match text | departs | B-02, C-02 |
| P-6 | separate panels, separate data | complies | no repeated panels seen |
| P-7 | comparison without the effect | departs | D-02 |
| P-8 | alternatives tested by measurement | departs | B-05, D-06 |
| P-9 | second independent measurement | departs | C-03; Topic 4 |
| P-10 | conclusions match results | departs | E-01, D-04 |
| P-11 | values within limits | not enough detail to tell | B-01 |
| P-12 | processing described | departs | A-04, A-08 |
| P-13 | unprocessed data available | departs | A-08 |
| P-14 | robust to processing | not enough detail to tell | A-04 |
| P-15 | number of devices | departs | D-01 |
| P-16 | analysis choices disclosed | departs | A-08, C-04 |
| P-17 | scatter fits errors | not enough detail to tell | B-04 |
| P-18 | uncertainties propagated | departs | B-01, C-04 |
| P-19 | zero-bias Johnson check | departs | A-05 |
| P-20 | series resistance, reservoirs | departs | A-03 |
| P-21 | substrate temperature measured | departs | D-06 |
| P-22 | parameters identifiable | departs | D-04 |
| P-23 | second thermometer | departs | C-03 |

## Effect on verdicts

No verdict changed.
