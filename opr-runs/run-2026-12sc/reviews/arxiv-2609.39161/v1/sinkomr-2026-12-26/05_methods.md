# Phase 5: Methods deep-dive

## Topic 1: Growth and samples

**What the paper does.** MBE FeTe on MnTe(111)/InP(111), "Te-rich"; details in Supplementary Note 1 (not available). One schematic thickness (20 UC).

**What standard practice requires.** Thickness and growth conditions for each measured film; a control when a template effect is claimed.

**Assessment.** Sound: RHEED, LEED and STEM agree on an ordered, oriented film. Gap: no control film, no sample list, and the imaged thickness (about 10 UC) differs from the schematic.

**Claims affected.** A-01, A-03, A-07.

**What would close it.** A sample table linking each figure to a film, with thickness.

## Topic 2: Stoichiometry by STEM

**What the paper does.** HAADF images and three line profiles (Fig. 2).

**What standard practice requires.** A quantified bound or count. ADF signal scales about as Z^1.7 [C-018]; interstitial Fe can be seen by ADF-STEM and counted by STM [C-002].

**Assessment.** Sound: atomically resolved images with no visible interstitials. Gap: no sensitivity, area, or composition measurement.

**Claims affected.** A-06, A-01.

**What would close it.** STM statistics or quantitative STEM with simulation.

## Topic 3: Transport

**What the paper does.** One R(T)/R(300 K) curve.

**What standard practice requires.** Zero resistance and a second signature, as in [C-002].

**Assessment.** The onset is clear. Gap: residual about 4% of the onset value; no field dependence in the main text.

**Claims affected.** A-04 (verdict unchanged, since only the onset is claimed).

**What would close it.** R in linear scale to lowest T, with field dependence.

## Topic 4: ARPES analysis

**What the paper does.** Synchrotron and laser ARPES, second derivatives in k, MDC and EDC peak markers, dashed guides (Figs. 3, 4).

**What standard practice requires.** Stated resolution, temperature and inner potential; fitted peaks on every branch claimed; full kz interval for a surface-state test [C-008], [C-017].

**Assessment.** Sound: raw spectra are shown with the second derivatives; β and γ are traced by peaks; K dosing is a useful test. Gap: the δ crossing is in guides only; kz window partial; no temperature, resolution or inner potential in the main text; no uncertainties.

**Claims affected.** B-03, B-04, C-01, C-02, C-03.

**What would close it.** Two-branch fits, a polarization or dichroism series, kz mapping.

## Topic 5: DFT and topology

**What the paper does.** Bulk bands, parity table, a surface panel (Fig. 4d,e, Table I).

**What standard practice requires.** Structure, functional, SOC, correlation treatment; surface spectrum from the same Hamiltonian; stated shifts. Parity criterion [C-016]; sensitivity to chalcogen height and correlation [C-005]; shift stated as in [C-001].

**Assessment.** Sound: the parity table is explicit and recomputes to Z2 = 1. Gap: the surface panel has unitless axes and cannot be matched to the bulk bands; no shift or renormalization is stated; inputs are in a missing supplement.

**Claims affected.** D-01 to D-04, E-01.

**What would close it.** Supplementary Note 5 and a surface calculation in eV.

## Topic 6: Data, code and uncertainty

**What the paper does.** No data or code statement; no error bars.

**What standard practice requires.** Deposited data or a stated reason; uncertainties on energies.

**Assessment.** Gap.

**Claims affected.** None changes verdict.

**What would close it.** A repository with ARPES data and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | repeatable description | not enough detail to tell | Topic 5 (supplement missing) |
| P-3 | uncertainties stated | departs | Topic 6 |
| P-4 | calibrations, constants | not enough detail to tell | Topic 4, claim C-01 |
| P-5 | control without effect | departs | Topics 1, 2; claim B-04 |
| P-6 | alternatives for δ | departs | claims B-06, C-03 |
| P-7 | processing and raw data | complies in part: raw shown, parameters not given | Topic 4 |
| P-8 | tier-3 evidence strength | departs | claims C-03, E-01 |
| P-9 | independent measurements | departs for stoichiometry and topology | claims A-06, E-01 |
| P-10 | conclusions match results | departs | claims E-01, E-03 |
| P-11 | consistency of values | departs | claims A-03, B-03, B-06, D-04 |
| P-12 | figures show what text says | departs | claims C-02, D-03 |
| P-13 | number of films and regions | departs | Topics 1, 2 |
| P-14 | STEM sensitivity | departs | Topic 2, claim A-06 |
| P-15 | kz coverage | departs | claim C-01 |
| P-16 | both cone branches, helicity | departs | claims C-02, C-03 |
| P-17 | DFT inputs and robustness | not enough detail to tell; panel 4e departs | Topic 5 |
| P-18 | zero resistance, second signature | departs | Topic 3 |

## Effect on verdicts

No verdict changed. Phase 7 lowered the confidence of D-03 and D-04 to Medium.
