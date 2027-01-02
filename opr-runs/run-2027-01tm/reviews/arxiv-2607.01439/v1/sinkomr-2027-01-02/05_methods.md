# Methods deep-dive

## Topic 1: Hall transport, gating and sheet density

**What the paper does.** Single-carrier analysis of linear Ryx(B) to ±4 T at 400 mK, back gate through 290 nm SiO2 (Figs. 2, 4, S5; App. A).

**What standard practice requires.** Read a Hall density as a total only for one channel; in thin TI flakes both surfaces and any bulk channel are considered, with gate capacitance as a cross-check [C-005].

**Assessment.** Sound: slopes in Figs. 4 and S6 reproduce the quoted densities, and App. A states that a second channel is not excluded. Gap: no thickness, no dual gate. The gate capacitance, 7.4e10 cm^-2 per volt (ε = 3.9, 290 nm), allows about 7e12 cm^-2 over 100 V; device 4 holds only 2.1e12 at 0 V yet changes by 0.75e12 and shows no resistance peak, which a single n-type channel does not explain.

**Claims affected.** D-06, F-01, B-05.

**What would close it.** Thickness by AFM, two-carrier or dual-gate analysis.

## Topic 2: Replication and device-to-device spread

**What the paper does.** One device per capping method (Table I, Fig. S6); two plus two non-baked devices; up to three chips per baking temperature (Fig. 5).

**What standard practice requires.** A stated number of independent devices and a spread for each condition (P-20, P-21).

**Assessment.** Sound for the baking trend, whose end-to-end change exceeds the bars. Gap for the capping ranking and the factors of 2–3: same-recipe devices span 0.21–1.06e13 cm^-2.

**Claims affected.** B-05, C-03, C-04, A-04.

**What would close it.** Three or more devices per condition, tabulated with thickness.

## Topic 3: Quantum-oscillation processing

**What the paper does.** Fig. 2d: polynomial background over 4–13 T and 150-point smoothing. Fig. 3d: interpolation, symmetrization, outlier removal, |B| < 2 T excluded, Savitzky–Golay first derivative, Fourier transform.

**What standard practice requires.** Parameters stated and features shown to survive their variation (P-13, P-15); a period tied to an independently known density or area [C-001, C-006].

**Assessment.** Gap. Window, outlier rule, polynomial order and sampling are not given. The Hall-density bar is 6–12 times the calculated period (D-11). The 1.73 T^-1 dominance is not recovered from the plotted trace (E-04). The derivative weights the spectrum by frequency. Raw data are shown in Fig. S8a, which is good practice.

**Claims affected.** D-10, D-11, E-01, E-04, E-05, E-06.

**What would close it.** Deposit the traces and code; show spectra with and without the derivative, for several windows, for +B and −B separately.

## Topic 4: Nanowire geometry and controls

**What the paper does.** One etched wire; SEM width (of a similar wire in Fig. 3b), thickness assumed 60 nm.

**What standard practice requires.** Measured cross-section and gate-dependent oscillation map [C-006].

**Assessment.** Gap: neither is present, and there is no baked or unetched wire.

**Claims affected.** E-03, E-05, E-06, E-07, F-02.

**What would close it.** AFM of the measured wire, gate map, control wire.

## Topic 5: Bulk characterization

**What the paper does.** PPMS Hall, MR and SdH on a cleaved flake (Fig. S1).

**What standard practice requires.** Agreement between Hall and SdH densities.

**Assessment.** Sound: both give about 1e17 cm^-3. Gap: flakes used for annealing are 1.8 and 4.7 times denser (Fig. S2), so one flake does not fix the reference density behind the target n*.

**Claims affected.** A-04, B-04.

**What would close it.** Densities of several flakes, including the one exfoliated from.

## Topic 6: Availability of data and code

**What the paper does.** No statement.

**What standard practice requires.** Data and analysis available or described well enough to repeat (P-1, P-2).

**Assessment.** Gap.

**Claims affected.** E-04, D-11.

**What would close it.** A repository with the traces and processing script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Uncertainties stated | departs | Topic 2 |
| P-4 | Uncertainties propagated | departs | claims B-04, E-05 |
| P-5 | Calibration and geometry | not enough detail to tell | 00_extraction, methods |
| P-6 | Nanowire control | departs | Topic 4 |
| P-7 | Protection against expectation | not enough detail to tell | not stated |
| P-8 | Alternatives tested | departs | claims E-01, E-03, E-06 |
| P-9 | Tier-3 evidence | not applicable | no tier-3 claim |
| P-10 | Independent lines | departs | claims E-03, F-01 |
| P-11 | Conclusions match results | departs | claims A-02, C-01, F-02 |
| P-12 | Values beyond limits | complies | no value beyond a limit found |
| P-13 | Processing described | departs | Topic 3 |
| P-14 | Raw data shown | complies | Fig. S8a; Topic 3 |
| P-15 | Robust to processing | departs | claim E-04 |
| P-16 | Same values everywhere | departs | claims D-03, D-05; SI mu2 |
| P-17 | Numbers recomputable | departs | claims B-04, D-11 |
| P-18 | Figures match text | departs | claims D-10, D-11 |
| P-19 | Separate data | complies | Figs. 2, 4, S5 traces differ |
| P-20 | Device numbers | departs | Topic 2 |
| P-21 | Effect sizes | departs | claim B-05 |
| P-22 | Choice of shown devices | not enough detail to tell | "representative", "exemplary" |
| P-23 | Scatter | complies | Topic 2: spread is wide and shown |
| P-24 | Multi-channel Hall | departs | Topic 1 |
| P-25 | SdH period | departs | claim D-11 |
| P-26 | Gate phase alternation | departs | claim E-06 |
| P-27 | Measured cross-section | departs | claim E-05 |

## Effect on verdicts

No verdict changed.
