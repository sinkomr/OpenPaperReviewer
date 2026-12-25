# Phase 5: Methods deep-dive

## Topic 1: STM, nc-AFM and grid-overlay site determination

**What the paper does.** Constant-current STM and constant-height AFM at 4.7 K (Sec. 2); site found by aligning a (1×1) grid to the bare-surface contrast (S-Fig. 12).

**What standard practice requires.** Registry against a known substrate pattern; intramolecular contrast read with a defined tip termination [C-016].

**Assessment.** Sound for site and orientation: several images, both techniques and a stated limit on H positions. Gaps: tip termination not identified, no positional uncertainty, undistortion not quantified.

**Claims affected.** A-02, A-04, A-05 (verdicts unchanged).

**What would close it.** Stated tip condition, registry error, and counts.

## Topic 2: Spectroscopy

**What the paper does.** Lock-in dI/dV, 10 mV at 137 Hz, setpoint +1.0 V, 15 pA; averaged and Savitzky–Golay smoothed (Sec. 2; Fig. 4a).

**What standard practice requires.** Smoothing parameters, number of spectra, and attention to tip-induced band bending on a semiconductor [C-017].

**Assessment.** Adequate for approximate level positions. Gaps: an x-axis tick in Fig. 4a is mislabelled; smoothing window and spectrum count missing; no resolved HOMO peak.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Corrected axis, unsmoothed spectra, wider filled-state window.

## Topic 3: Thermal stability and controls

**What the paper does.** Anneals H2Pc layers to 250 °C and about 50 °C and images them (Sec. 3.2; S-Fig. 14); CoPc and CuPc behaviour is taken from the literature.

**What standard practice requires.** A bracketed onset with stated durations and product identification (unverified judgement, P-15), and a same-conditions control.

**Assessment.** Gap. Duration, ramp, temperature measurement and counts are missing; no MPc control; the SI prints "0 °C" where 50 °C is meant by its heading and caption.

**Claims affected.** D-02, D-05, D-06, G-01, G-02.

**What would close it.** Anneal series on one substrate with H2Pc and CuPc, plus N 1s and C 1s spectroscopy or temperature-programmed desorption.

## Topic 4: Samples and preparation

**What the paper does.** Stoichiometric data from a 200 nm PLD film on YSZ; reduced-surface data from a flux-grown crystal (Sec. 2). H2Pc of 98 % dye content, degassed over 12 h.

**What standard practice requires.** Comparisons across studies hold the substrate and preparation fixed, or show the difference does not matter.

**Assessment.** The preparation is documented and the two surfaces are deliberately chosen. Gap: the CoPc and CuPc studies used single crystals [C-001, C-002], so the H2Pc-versus-MPc comparison also changes the substrate; evaporation temperature of H2Pc is not given.

**Claims affected.** G-01, G-03.

**What would close it.** CuPc on the same film, or H2Pc heating on a single crystal.

## Topic 5: Telling H2Pc from metalated Pc

**What the paper does.** STM and AFM appearance, plus the thermal behaviour (Sec. 3.3).

**What standard practice requires.** A cavity-sensitive probe, such as XPS N 1s [C-006].

**Assessment.** Gap: the body states that STM appearance is almost the same as CuPc and that AFM can hardly access the cavity. The paper words the result as a non-observation, which holds (E-01); absence is not shown.

**Claims affected.** E-01, E-02, E-05.

**What would close it.** XPS or tip-induced tautomerization.

## Topic 6: Statistics, processing and availability

**What the paper does.** Coverage from molecule counts; representative images; ImageJ processing; no data statement.

**What standard practice requires.** Numbers of molecules, images and preparations; processing parameters; data access.

**Assessment.** Raw images accompany the filtered ones (S-Figs. 11, 12), which is sound. Counts, filter parameters and a data statement are missing.

**Claims affected.** A-06, D-02, E-04.

**What would close it.** A table of counts and deposited image data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Processing described | departs | Topics 1, 6 |
| P-3 | Uncertainties and calibration | departs | Topics 1–3 |
| P-4 | Absence controls | departs | Topic 3; D-05, G-01 |
| P-5 | Alternatives tested | departs | D-02, G-02, G-04 |
| P-6 | Raw beside filtered | complies | Topic 6 |
| P-7 | Evidence for tier-3 claims | departs | G-01, G-03, G-04 |
| P-8 | Conclusions match results | departs | C-06, E-01, G-03 |
| P-9 | Internal consistency | departs | fR 30,010 Hz vs 31.2 kHz; bias captions vs labels; SI 0 °C |
| P-10 | Figures readable and distinct | departs | Fig. 4a tick; no repeated panels found |
| P-11 | Sample sizes stated | departs | Topic 6 |
| P-12 | Cavity-sensitive identification | departs | Topic 5 |
| P-13 | Tip termination known | not enough detail to tell | Topic 1 |
| P-14 | Band bending considered | departs | Topic 2 |
| P-15 | Onset bracketed, products identified | departs | Topic 3 |
| P-16 | Immobility by repeat images | departs | C-02 |

## Effect on verdicts

No verdict changed.
