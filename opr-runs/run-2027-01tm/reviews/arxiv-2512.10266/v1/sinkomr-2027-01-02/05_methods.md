# Phase 5: Methods deep-dive

## Topic 1: Defect thermodynamics

**What the paper does.** Formation energies for Zr-rich and Te-rich limits (Figs. 2d, 4a), details in the SI.

**What standard practice requires.** Chemical potentials bounded by competing phases, charged-cell corrections, Fermi level from neutrality [C-001].

**Assessment.** Gap. The configuration list is broad (sound), but limits, corrections, E_F and concentrations are not in the main text, and Zr_i1+ is negative in the Zr-rich panel.

**Claims affected.** B-01, B-02, B-05, D-05.

**What would close it.** The stability region, E_F(μ, T) and concentrations.

## Topic 2: Topology assignment

**What the paper does.** PBE and HSE gap versus a-axis strain; labels STI/WTI (Fig. 3).

**What standard practice requires.** Z2 invariants, from parities for inversion-symmetric cells [C-002], for each structure; tests of functional and lattice constants.

**Assessment.** Gap. Showing PBE beside HSE is sound and informative. No invariants are shown; defective cells break symmetry in ways that are not discussed; the Fig. 3d boundary is taken at a sampled point with a finite gap.

**Claims affected.** C-04 to C-09.

**What would close it.** Invariants per cell, a finer strain grid near closure.

## Topic 3: Growth series

**What the paper does.** Te-flux growth at five ratios, one from Ref. [55].

**What standard practice requires.** Fixed purity and temperature programme, replicates; purity strongly affects carrier density [C-005].

**Assessment.** Gap. Growth temperatures, purity and number of crystals are unstated; the ratio changes the Te chemical potential by only a few meV (D-05).

**Claims affected.** D-01 to D-05, D-10.

**What would close it.** A documented, replicated series with one source batch.

## Topic 4: Transport measurement and processing

**What the paper does.** Normalized ρ(T) and ρ(2K)/ρ(300K) with a guide line whose construction is not stated (Fig. 4c,d).

**What standard practice requires.** Absolute resistivity, contact geometry, current direction, Hall data.

**Assessment.** Gap. Using a ratio removes geometric-factor errors (sound), but no absolute values, Hall data or uncertainties are given.

**Claims affected.** D-02 to D-04, D-07.

**What would close it.** Absolute ρ(T), Hall resistivity, composition.

## Topic 5: Consistency between theory and experiment

**What the paper does.** Takes a resistivity-ratio trend as confirmation of defect suppression and a WTI.

**What standard practice requires.** An observable the theory predicts quantitatively.

**Assessment.** Gap. No predicted resistivity, carrier density or defect density is compared with data. Calculated vacancy densities for the STI cells are 50 to 65 times the STM count for chain-site vacancies [C-003] and several times the bulk X-ray values for flux crystals, though comparable to those for Te-deficient CVT crystals [C-004].

**Claims affected.** C-07, D-04, D-10.

**What would close it.** Predicted and measured carrier densities per growth condition.

## Topic 6: Availability

**What the paper does.** No data or code statement; SI not posted with the preprint.

**What standard practice requires.** Data and settings sufficient to repeat.

**Assessment.** Gap.

**Claims affected.** B-01, B-02, C-02.

**What would close it.** Posting the SI, input files and transport data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | repeatable description | departs (SI absent) | Topic 6, B-01 |
| P-3 | uncertainties stated | departs | Topic 4 |
| P-4 | uncertainty in phases | departs | C-06 |
| P-5 | control comparison | departs | D-04 |
| P-6 | alternatives measured | departs | D-04 |
| P-7 | processing described | not enough detail to tell | Topic 4 |
| P-8 | unnormalized data | departs | D-02 |
| P-9 | evidence proportional | departs | D-04, D-10 |
| P-10 | independent evidence | departs | C-07, D-04 |
| P-11 | conclusions match results | departs | D-10 |
| P-12 | same samples everywhere | complies (reuse of S74 disclosed) | D-01 |
| P-13 | derived numbers recompute | complies | C-07, D-05 |
| P-14 | figures match text | departs | B-06, C-08, D-03 |
| P-15 | separate data distinct | complies | Fig. 4c curves differ |
| P-16 | samples per condition | departs | D-02 |
| P-17 | scatter and trend | departs | D-03 |
| P-18 | sample selection disclosed | not enough detail to tell | Topic 3 |
| P-19 | chemical-potential limits | not enough detail to tell | Topic 1, B-05 |
| P-20 | neutrality Fermi level | departs (not in main text) | B-02 |
| P-21 | size and charge corrections | not enough detail to tell | Topic 1 |
| P-22 | invariants shown | departs | C-04 |
| P-23 | functional robustness | departs | C-04 |
| P-24 | carrier sign measured | departs | D-04 |
| P-25 | defects measured | departs | D-04 |
| P-26 | purity and profile fixed | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed.
