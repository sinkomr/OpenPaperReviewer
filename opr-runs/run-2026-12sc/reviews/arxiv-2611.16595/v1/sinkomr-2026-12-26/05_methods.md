# Methods deep-dive

## Topic 1: material and junction

**What the paper does.** Shadow-junction wires grown and coated in one MBE run, transferred and contacted (p. 2, Appendix C).
**What standard practice requires.** A statement of alloy composition and how it is known (unverified judgement; Ref. 27 gives STEM-EDX composition analysis for its wires [C-004]).
**Assessment.** Gap: no Sb fraction, diameter or junction length. The growth route itself is sound and published.
**Claims affected.** A-01 (note only).
**What would close it.** State x, diameter, gap length, and the growth batch characterisation.

## Topic 2: spectroscopy and anharmonicity

**What the paper does.** Two-tone spectroscopy against gate and power; α = 2(f02/2 − fq) (p. 3).
**What standard practice requires.** Fitted line positions with uncertainties, as in Ref. 22 [C-001].
**Assessment.** Spectroscopy sound; the resonator and qubit maps agree with each other. Gap: the quoted α does not match the plotted lines (B-05); no uncertainties.
**Claims affected.** B-05, B-06, B-07.
**What would close it.** Publish the line-cut fits.

## Topic 3: time-domain measurements

**What the paper does.** Rabi, T1, Ramsey; 60 repeated T1 (Fig. 3, Appendix A).
**What standard practice requires.** Fits with stated models and repeated measurements where values fluctuate.
**Assessment.** Sound. Refits reproduce T1 and T2*; the repeat series is a good practice. T2* depends on the envelope chosen; operating points and devices are not named.
**Claims affected.** C-01 to C-04.
**What would close it.** Name device and bias per figure.

## Topic 4: relaxation budget

**What the paper does.** Compares 13 T1 values with one radiative estimate, T1 = C/(ω²Cc²Z0) (Fig. 4).
**What standard practice requires.** A budget including Purcell, line and dielectric terms, using the frequency-dependent admittance, with reference devices where possible [C-002; C-003].
**Assessment.** Gap. The estimate is exceeded by 11 of 13 points, so it does not measure the channel. Purcell and dielectric terms and junction loss are not discussed. The paper does state that the curve is not a strict bound.
**Claims affected.** D-03, D-04, D-05.
**What would close it.** Simulated Re Y(ω) of the real line, a Purcell term from measured g and κ, and a varied-Cc or co-fabricated transmon control.

## Topic 5: statistics and selection

**What the paper does.** Fig. 4 shows one to four frequencies per device with fit errors.
**What standard practice requires.** A stated selection rule and uncertainties that include temporal scatter.
**Assessment.** Gap, minor. The trend is pooled across devices; fit errors understate the roughly 10 % fluctuation seen in Fig. 5.
**Claims affected.** D-01, D-02.
**What would close it.** Time-averaged T1 and more frequencies per device.

## Topic 6: processing and availability

**What the paper does.** Mean subtraction per gate voltage or power (Fig. 2); no data or code statement.
**What standard practice requires.** Described processing and accessible data.
**Assessment.** Processing described and unlikely to move line positions; data availability is a gap.
**Claims affected.** none.
**What would close it.** Deposit traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | B-05; Topics 2, 5 |
| P-3 | controls for main results | departs | D-04; Topic 4 |
| P-4 | processing described | complies | Topic 6 |
| P-5 | evidence proportionate | departs | D-04, E-02 |
| P-6 | internal consistency of numbers | departs | B-05, D-09 |
| P-7 | sample size and selection | departs | D-02; Topic 5 |
| P-8 | anharmonicity against spectrum | departs | B-05, B-07 |
| P-9 | radiative estimate as ceiling | departs | D-04 |
| P-10 | full loss budget | departs | Topic 4 |
| P-11 | composition of wires | departs | A-01; Topic 1 |

## Effect on verdicts

No verdict changed.
