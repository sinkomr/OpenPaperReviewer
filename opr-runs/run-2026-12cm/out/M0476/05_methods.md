# Phase 5: Methods deep-dive

## Topic 1: RHEED intensity cycles

**What the paper does.** One heating and cooling cycle of one preparation is shown, 30 to 210 K at 0.07 K/s, for one (8×2) and one (0 ½) spot (p.2–3).

**What standard practice requires.** Repeat cycles, a drift check, and a statement of the number of preparations (unverified judgement).

**Assessment.** Sound: the hysteretic step is large and clear, and both spots agree. Gap: no repeat or isothermal control, no thermometer calibration, no statement on beam heating, background subtraction or intensity integration.

**Claims affected.** B-01, B-04, C-01, C-02.

**What would close it.** A second cycle, an isothermal time trace, the calibration and the integration procedure.

## Topic 2: Debye–Waller analysis

**What the paper does.** Eqs. (3)–(4) with M of In; "several" spots, intensity-weighted (p.3).

**What standard practice requires.** Per-spot results with Δk and fit window; a systematic error that covers spot-to-spot and branch-to-branch spread (unverified judgement).

**Assessment.** Sound: Eqs. (3)–(4) are the usual three-dimensional Debye–Waller expressions and reproduce the plotted slopes. Gap: only two of the spots are shown; heating and cooling differ by 27 K and 15 K against fit errors of 1–2 K; the two phases are fitted in different temperature windows and with different Δk; the (8×2) branch order is opposite to that expected from adsorption loss.

**Claims affected.** C-01, C-02, C-05, B-04, E-03.

**What would close it.** A table of all spots and branches and the averaging rule.

## Topic 3: Thermodynamic model

**What the paper does.** 2D Debye model, Eq. (5), with the two ΘD; Sconf = kB ln 4; Tc = 125 K (p.4).

**What standard practice requires.** A model consistent with the way its input was extracted, stated mode counting, and a model-uncertainty budget (unverified judgement).

**Assessment.** Sound: the arithmetic reproduces exactly (ΔUth 51.0 meV, ΔSvib 1.631 meV/K, ΔE0 137.9 meV, Tc without Sconf 115.8 K, range 86.4–192.9 meV). Gap:

- ΘD comes from a 3D displacement formula and is used as a 2D cut-off. In a strictly 2D Debye model the mean square displacement diverges logarithmically, so Eq. (4) does not belong to Eq. (5) (calculation).
- Two modes per In atom (inferred: N = 16) and no Si modes. Three modes per atom with a 3D Debye model gives ΔE0 = 204 meV.
- The model implies ΔUZP = −67 meV, hence ΔEPES = 205 meV against the quoted 96 meV.
- The electronic entropy of the metallic phase is left out. With an assumed D(EF) = 8 states/eV per (8×2) cell it is about 3 meV in T·S, small against the rest (estimate).

**Claims affected.** D-02, D-03, E-01, E-04, E-06.

**What would close it.** Phonon densities of states for both phases, from calculation or experiment, put through the same balance.

## Topic 4: Configurational entropy

**What the paper does.** Takes the ceiling kB ln 4 as the working value (p.4).

**What standard practice requires.** An estimate tied to correlation lengths (unverified judgement).

**Assessment.** The limiting case Sconf = 0 is shown, which is good practice. Gap: the headline number uses the ceiling, which is the low end of ΔE0 for this term (138 against 153 meV).

**Claims affected.** D-04, D-05, E-01.

**What would close it.** Correlation lengths near Tc, or quoting 138–153 meV.

## Topic 5: Reporting and availability

**What the paper does.** No data or code statement; N undefined; one number in the text disagrees with its figure (D-06); on p.2 the sentences from "However, neither approach determines" to "vibrational thermodynamics" appear twice in slightly different words.

**What standard practice requires.** Data availability and enough detail to repeat the analysis (C-AVAILABILITY card).

**Assessment.** Gap.

**Claims affected.** D-06.

**What would close it.** Deposit the intensity traces and fits; correct the text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and inputs available | departs | Topic 5 |
| P-2 | Analysis repeatable as described | departs | Topic 2 |
| P-3 | Uncertainties and their origin | departs | C-01, C-02 |
| P-4 | Model uncertainty propagated | departs | E-01; Topic 3 |
| P-5 | Temperature calibration | departs | Topic 1 |
| P-6 | Drift and adsorption control | departs | B-04 |
| P-7 | Alternatives tested by measurement | departs | B-04, C-05 |
| P-8 | Spot selection and weighting | departs | C-01 |
| P-9 | Robust to processing choices | not enough detail to tell | Topic 2 |
| P-10 | Conclusions match results | departs | E-04, E-06 |
| P-11 | Independent evidence for ΔE0 | departs | E-04 |
| P-12 | Comparison with established values | departs | E-01, C-04 |
| P-13 | Values consistent and recomputable | departs | D-06; all others recompute |
| P-14 | Figures show what text says | complies | B-01, B-06 |
| P-15 | Number of preparations and cycles | departs | Topic 1 |
| P-16 | Spot and branch spread in Debye–Waller fit | departs | C-01, C-02 |
| P-17 | Same dimensionality throughout | departs | Topic 3 |
| P-18 | Atoms and modes per cell stated | departs | Topic 3 |
| P-19 | Zero-point term quantified | departs | E-01 |

## Effect on verdicts

No verdict changed.
