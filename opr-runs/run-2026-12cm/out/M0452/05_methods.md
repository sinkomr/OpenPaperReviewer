# Phase 5: Methods

## Topic 1: Samples, magnetometry and the reference film

**What the paper does.** MBE Fe on STO with RHEED, XRD pole figure and SQUID-VSM (pp. 3, 16-17); a Si/STO/Fe film as magnetic reference (pp. 5-6).

**What standard practice requires.** A reference characterized like the sample and compared at equal temperature.

**Assessment.** Growth and magnetometry of the main film are sound. Gap: the reference has no structural or magnetometry data, its zero-field frequency implies a different anisotropy field, and its 300 K linewidth is set against low-temperature data.

**Claims affected.** B-04, C-02, C-03, A-04.

**What would close it.** XRD/VSM of the reference; linewidth of both films against temperature and frequency.

## Topic 2: Cavity identification and mode frequencies

**What the paper does.** Bare-STO spectrum and permittivity from mode spacing (Figs. 2a,d, S9, S10); Vendik-Zubko fit.

**What standard practice requires.** Predicted and measured frequencies compared for each configuration used.

**Assessment.** Sound for bare STO. Gap for the metal-backed configurations: measured spacings differ from the simple model (about 1.35 against 2.2 GHz at 5 K Fe-side; 1.50 against 2.2 GHz in the gated sample), and Eq. 9 is misprinted.

**Claims affected.** B-02, B-03, D-05, E-04, E-05.

**What would close it.** Electromagnetic simulation or a per-configuration effective permittivity, with mode numbers assigned.

## Topic 3: Coupled-mode analysis

**What the paper does.** Eqs. 3-4; gamma and g as half of an interval marked by eye at 50 K; widths partly from unshown data (pp. 9-10, 24).

**What standard practice requires.** A consistent matrix [C-002], fits of complex S21 or line positions with uncertainties, and measured-against-model frequencies.

**Assessment.** Gap: Eqs. 3 and 4 are inconsistent; no fit; no uncertainty; the input-output expression for simulated S21 is not given. g is robust in order of magnitude; gamma is not.

**Claims affected.** C-05, D-01, D-02, D-03, D-04.

**What would close it.** Global fits and the simulation code.

## Topic 4: Gate-voltage measurements and processing

**What the paper does.** 0 to ±40 V in 10 V steps, leakage monitored; average over voltages subtracted; dips joined by nearest neighbour (pp. 11-13).

**What standard practice requires.** Steps fine enough to follow a mode, sweep order stated, return to zero.

**Assessment.** The field effect is clearly seen, and the off-resonance 250 mT data give a useful control of the bare cavity. Gap: 10 V steps move modes by up to about half their spacing; no repeat sweep; Fig. S21a has a duplicated and a mislabelled trace.

**Claims affected.** E-03, E-04, E-08.

**What would close it.** Fine voltage steps, sweep protocol, corrected S21.

## Topic 5: Availability and consistency of the write-up

**What the paper does.** No data or code statement. The text cites supplementary items as S1-S15; the supplement numbers them S7-S21.

**What standard practice requires.** A data and code statement and matching cross-references.

**Assessment.** Gap.

**Claims affected.** D-01 (the code would show which matrix was used).

**What would close it.** Deposited S21 data and code; renumbering.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 5; B-02 |
| P-2 | Same values and units | departs | A-04, B-06, C-07 |
| P-3 | Figures match text, traces distinct | departs | E-08; A-03, C-06 comply |
| P-4 | Control with effect absent | complies | Topic 4; C-09; Si reference weak (Topic 1) |
| P-5 | Alternatives tested | departs | C-03, C-05, C-08, C-10 |
| P-6 | Conclusions no stronger than results | departs | E-05, E-07, F-01 |
| P-7 | Processing steps stated | departs | B-05, C-04 |
| P-8 | Replication and sweeps | not enough detail to tell | E-01, E-02 |
| P-9 | Uncertainties | departs | A-04, B-05, D-02, D-03 |
| P-10 | Matrix and eigenvalues | departs | D-01 |
| P-11 | Fits and mode positions | departs | D-02, D-05, E-04 |
| P-12 | Radiative damping separated | departs | C-03 |
| P-13 | Matched reference | departs | B-04, C-02 |
| P-14 | Voltage step size | departs | E-03, E-04 |

## Effect on verdicts

No verdict changed.
