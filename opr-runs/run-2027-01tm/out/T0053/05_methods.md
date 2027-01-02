# Phase 5: Methods deep-dive

## Topic 1: Crystals and structure

**What the paper does.** Sn-flux growth, SCXRD at 295 and 30 K, surface XRD, HRTEM/SAED (Sec. II A, App. A).

**What standard practice requires.** Structure, orientation and a purity measure.

**Assessment.** Sound. RRR 467 is a strong purity measure. The number of crystals and which crystal was used for which measurement are not stated.

**Claims affected.** A-03, C-06.

**What would close it.** A sample table linking crystals to figures.

## Topic 2: Magnetometry and XMCD

**What the paper does.** M(T), M(H) along [101] and [010]; XAS/XMCD in total electron yield with sum rules.

**What standard practice requires.** Stated d-hole number, dipole term and surface preparation for sum rules [C-012].

**Assessment.** Magnetometry sound. XMCD: gap (surface state, n_h, uncertainties).

**Claims affected.** B-04, B-05.

**What would close it.** Bulk-sensitive or clean-surface XAS and an uncertainty budget.

## Topic 3: Magnetotransport

**What the paper does.** ρ(T) at 0, 2, 5 T; MR to 15 T with I∥[010], H∥[101].

**What standard practice requires.** Field history, symmetrisation, contact geometry and alignment stated; the same quantity agreeing between sweeps.

**Assessment.** The high-field MR is clean and linear. Gap: Fig. 5a and Fig. 6a disagree by about a factor of 2 at 2 T; history, symmetrisation and alignment are unstated. "[101]" may mean the face normal (41.6° from a) or the lattice direction (48.4° from a).

**Claims affected.** C-06, C-07.

**What would close it.** One protocol, stated, with ρ(T, H) overlaid from both kinds of run.

## Topic 4: Hall analysis

**What the paper does.** Antisymmetrisation (stated), single-carrier R0, AHE scaling (Eq. 5), residual "THE" (Eq. 6).

**What standard practice requires.** Normalise by M when M varies; separate impurity and phonon terms by changing ρ0 [C-002]; test the ordinary term against multiband behaviour.

**Assessment.** Gap: M(T) omitted from scaling; one crystal; no two-band test; R0 and fit windows not listed.

**Claims affected.** D-01 to D-06.

**What would close it.** R0(T), S_H(T) and fit windows tabulated; ρ_AHE/M scaling; crystals of different ρ0; two-band test.

## Topic 5: Electronic structure

**What the paper does.** VASP noncollinear GGA, 600 eV, 9×9×3, supercells (App. B); linear and quadratic fits (App. C).

**What standard practice requires.** SOC statement, convergence at the energy scale quoted, both bands and fit parameters. This is judgement without a verified benchmark.

**Assessment.** Gap.

**Claims affected.** E-01, E-02, E-03, E-05, E-06.

**What would close it.** Convergence tables, SOC, 3D Fermi surfaces, unfolded bands.

## Topic 6: Quantum-limit estimate

**What the paper does.** Eq. 10 with DFT inputs and a γ said to be that of CrAs.

**What standard practice requires.** A pocket identified by measurement; range of γ carried through [C-001].

**Assessment.** Gap: no quantum oscillations analysed (the 4 K trace in Fig. 6a has visible high-field structure that is not discussed), no density, γ free.

**Claims affected.** F-04 to F-07.

**What would close it.** dρ/dB against 1/B at several temperatures; Lifshitz-Kosevich fit.

## Topic 7: Data availability and uncertainty

**What the paper does.** No data or code statement; no uncertainties on Tables II-IV or fit parameters.

**What standard practice requires.** Data access and uncertainties.

**Assessment.** Gap.

**Claims affected.** D-03, E-03, F-04.

**What would close it.** Deposit raw transport and magnetisation data; add uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties stated and carried | departs | Topic 7; D-03, F-04 |
| P-3 | Alignment and calibration | not enough detail to tell | Topic 3 |
| P-4 | Control without the effect | not enough detail to tell | Topic 4; no reference crystal |
| P-5 | Alternatives tested | departs | D-02, D-05, F-02, F-07 |
| P-6 | Processing described | departs | Topic 3, Topic 4 |
| P-7 | Robust to processing choices | departs | D-05, D-06 |
| P-8 | Evidence in proportion | departs | F-06, F-07, G-02 |
| P-9 | Conclusions match results | departs | Topic 6 |
| P-10 | Same quantity everywhere | departs | C-06 |
| P-11 | Derived numbers recompute | complies | A-02, F-04 |
| P-12 | Figures show what is said | departs | C-04, E-01 |
| P-13 | Number of crystals | not enough detail to tell | Topic 1 |
| P-14 | AHE scaling with M | departs | D-02 |
| P-15 | THE baseline | departs | D-05, D-06 |
| P-16 | Quantum-limit conditions | departs | F-04, F-06 |
| P-17 | Classical MR addressed | departs | F-01 complies; F-02, F-07 do not |
| P-18 | meV-scale DFT support | departs | E-01, E-02 |
| P-19 | Sum-rule inputs | departs | B-04, B-05 |

## Effect on verdicts

No verdict changed.
