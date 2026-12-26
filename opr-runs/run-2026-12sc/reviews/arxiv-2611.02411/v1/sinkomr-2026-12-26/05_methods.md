# Phase 5: Methods deep-dive

"Deposit" means the reviewer's re-processing of the Zenodo .dat files (see 00_extraction.md, section 6).

## Topic 1: Tunnelling spectroscopy and instrument corrections

**What the paper does.** Two-terminal lock-in dI/dV; the SM says the filter resistance was subtracted.
**What standard practice requires.** State series resistance, offset, excitation and electron temperature.
**Assessment.** Gap in reporting. The deposit shows a 3700 Ω series resistance, a fixed -0.175 mV bias offset (-0.15 to -0.18 mV in Fig. 1) and 8-10 µV excitation; none of these values is in the paper. The offset is larger than the width of the zero-bias peaks, so a reader must know it. It checks out: after correction B = 0 coherence peaks are symmetric to about 15 µV in most scans, and the "zero bias" maps were taken at a programmed -0.165 mV that compensates it.
**Claims affected.** B-04, B-11 (sound). No verdict change.
**What would close it.** One sentence in the methods.

## Topic 2: Extraction of the gap

**What the paper does.** One line cut per VSG, coherence-peak position, five points (Fig. 1d).
**What standard practice requires.** A stated rule, several barrier settings, a spread.
**Assessment.** Gap. Δ at fixed VSG varies with VTG by about 0.06 meV (Fig. 1c, Fig. 2b,d, Fig. S5a,b).
**Claims affected.** A-02, A-03, C-01, E-01.
**What would close it.** Δ and a subgap ratio from every B = 0 spectrum, plotted against VSG.

## Topic 3: What "robust" means

**What the paper does.** Visual classification; red highlighting in waterfalls.
**What standard practice requires.** Stability of the peak shown over extended field and gate ranges, which [C-016] names as a feature still to be confirmed; reporting position, width and height is this reviewer's criterion.
**Assessment.** Partly sound. Raw data confirm positions within about 20 µV and contrast of field spans (69-198 mT strong, 22-44 mT weak, with a 25 µV window chosen by the reviewer). Widths of 55-130 µV change with field; splitting below that is not excluded. No criterion is stated.
**Claims affected.** B-02, B-05, B-08.
**What would close it.** A stated criterion applied to all scans.

## Topic 4: Controls and separation of variables

**What the paper does.** Compares low and high VSG, with VTG retuned to keep the barrier open; shows a second device at zero field.
**What standard practice requires.** Change one variable at a time, or calibrate the cross-talk [C-005].
**Assessment.** Gap. Coupling, µ, barrier and dot configuration all change together. The second device has a gap gate response but no robust ZBPs, so it does not repeat the link. The strong-coupling side is well sampled (several scans, three rotation planes, gate sweeps); the weak side has fewer informative scans, and 5 V data are noisy.
**Claims affected.** E-01, C-04, C-06.
**What would close it.** Dual-side gating or simulation-calibrated gate pairs; more devices with field data.

## Topic 5: Selection and replication

**What the paper does.** One device for the ZBP results, stated as such; a second for the gap.
**What standard practice requires.** Say how many devices were measured and how gate settings were chosen.
**Assessment.** The one-device limitation is stated. Total device count and selection are not.
**Claims affected.** E-01, E-04.
**What would close it.** Disclosure of all devices and their outcomes.

## Topic 6: Data and code availability

**What the paper does.** Zenodo deposit with raw data, settings and a notebook.
**Assessment.** Sound for data: files are complete enough to re-process and reproduced the zero-bias positions. Code is incomplete (py_analysis_toolkit missing).
**Claims affected.** E-08.
**What would close it.** Add the package.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs (code incomplete) | E-08; Topic 6 |
| P-2 | Uncertainties and extraction rules | departs | A-02, D-01 |
| P-3 | Instrument corrections stated | departs | Topic 1 |
| P-4 | Informative controls | departs | C-02, C-05, Topic 4 |
| P-5 | Alternatives tested by measurement | not enough detail to tell; stated as open by the paper | E-03 |
| P-6 | Conclusions match results | departs for the link and interlayer statements | E-01, E-04 |
| P-7 | Values agree across figures | departs (Δ) | A-02 |
| P-8 | Devices and settings disclosed | departs in part | Topic 5 |
| P-9 | Pinning quantified | departs; reviewer's re-analysis supports pinning | B-11, Topic 3 |
| P-10 | Dot-induced states considered | complies in part | B-07, B-13 |
| P-11 | Gap hardness quantified | departs | A-03 |
| P-12 | µ separated from coupling | departs | E-01, Topic 4 |

## Effect on verdicts

No verdict changed.
