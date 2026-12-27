# Phase 5: Methods

The recomputations below used the paper's Eqs. (1)–(4), (7), (8), (10)–(13) with its parameters, Vtop = −1, Vbottom = +1, and were written independently (NumPy/SciPy). Green's-function solves were checked against dense inversion.

## Topic 1: Model and surface states

**What the paper does.** Sec. II, Appendix A: Fu's model with t'1 = 2.3, surface potentials and mLz on outer bilayers.

**What standard practice requires.** State all parameters; verify the gap and surface spectrum [C-001].

**Assessment.** Sound. Bulk gap ±0.495, side gap 0.21, β = 0.497, |α| = 0.050 all reproduce. The exact potentials behind "≃ ∓1" are not given; exactly ∓1 leaves the nodes at ∓0.015, and ∓1.0151 aligns them.

**Claims affected.** A-01 to A-07.

**What would close it.** State V to the precision used.

## Topic 2: Layer Chern marker

**What the paper does.** Eq. (7), Fig. 2a on a 31×31 grid; Fig. 6b,c on a 60-layer periodic slab.

**What standard practice requires.** Sum rule and convergence.

**Assessment.** Sound at EF = 0 and 0.3: C(0) = 0.832 and sum 1.0000, stable against grid and thickness. In the bulk bands (EF = 0.6) the recomputed total is 0.795 against the paper's 0.76 with potentials of ∓1, and closer with ∓1.0151 (0.779 against 0.804 on a 40-layer, 31-point grid); no grid or broadening is stated there. The periodic slab has no side facets (D-07).

**Claims affected.** B-01, D-07, D-09.

**What would close it.** Grid and broadening for Fig. 6; a ribbon calculation for the side-facet question.

## Topic 3: Local current and decay length

**What the paper does.** Eq. (8) with η = 0.02, Lx = 40, Lz = 30.

**What standard practice requires.** Dependence on η and size.

**Assessment.** Gap (minor). ξ = 7.29 reproduces exactly at the stated η, but is 8.27 at η = 0.005 and 7.68 at Lz = 60. The integrated current recomputes to 0.90 (paper about 0.97), and ranges 0.87–1.01 across E, η and Lz tried.

**Claims affected.** B-04, B-05.

**What would close it.** ξ and Iy against η, Lz and ky sampling.

## Topic 4: Coherent four-terminal transport and controls

**What the paper does.** ΔT for four mass configurations and three thicknesses.

**What standard practice requires.** A null and a sign reversal.

**Assessment.** Sound. (+m,−m) is a built-in null and (−m,0) a sign reversal. All four values reproduce on smaller devices.

**Claims affected.** C-01, C-02, D-01.

**What would close it.** Nothing needed.

## Topic 5: Dephased six-terminal transport and conversion to conductivity

**What the paper does.** Virtual probes on bottom and sides; σ from ρ with Weff = Ly + 2(Lz − 1) − 1 (Sec. IV).

**What standard practice requires.** Geometry stated, ρ and σ both shown, plateau tested against size [C-002, C-003].

**Assessment.** Gap (minor). L, probe positions and widths, and the unit of a virtual probe are not stated; ρxx and ρxy are not shown; size is varied only in Lz. The reviewer's calculation (L = Lx/3, two-cell full-height voltage probes, one virtual probe per cell; E = 0.3, Γϕ = 1) gave:

| Lx×Ly×Lz | σxy (Weff) | σxx (Weff) | σxy (Ly) |
|---|---|---|---|
| 48×24×7 | 0.815 | 1.40 | 1.35 |
| 96×24×7 | 0.921 | 1.30 | 1.42 |
| 144×24×7 | 0.937 | 1.28 | 1.43 |
| 192×24×7 | 0.942 | 1.28 | 1.43 |
| 144×48×7 | 0.948 | 1.33 | 1.22 |

Short or square bars gave less (0.69 for 48×48×7). On 96×24×7, σxy was 1.04, 0.92, 0.85 and 0.81 at Γϕ = 0.7, 1, 2, 4; on 144×48×7 it was 0.95 and 0.92 at Γϕ = 1, 2. At E = 0.05 on 144×24 bars, σxy was 0.93 (Lz = 7) and 0.88 (Lz = 11) with Weff, and 1.22 and 1.35 with Ly. At width 24 these small bars still depend on Lz (at E = 0.3 and length 144: 0.94 for Lz = 7, 0.87 for Lz = 11), which is not a test of the Lz independence reported for Ly = 80. So the approach to 1 needs a long and wide bar, and in narrow bars σxy passes through 1 without a plateau. The trend with size supports the paper's result; the paper's 240×80×11 device was not reachable with the memory available.

**Claims affected.** C-03, C-05, D-02, D-03.

**What would close it.** Geometry, ρxx and ρxy, and σxy against Γϕ (beyond 1) and in-plane size.

## Topic 6: Robustness tests

**What the paper does.** Thickness, probe density, bottom-only probes, detuning, disorder (10 realizations with spread).

**What standard practice requires.** Show the quantities the conclusion names.

**Assessment.** Sound for σxy. σxx is asserted finite for the probe-density, detuning and disorder tests but not shown (D-04). Disorder acts on the bottom surface only, and the text says so.

**Claims affected.** D-01 to D-06, D-10.

**What would close it.** σxx curves.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Code, or a description sufficient to rewrite it.

**Assessment.** Gap (minor) for the six-terminal calculation; the other calculations could be rewritten from the text.

**Claims affected.** C-05.

**What would close it.** Code or the missing geometry.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Code, data or full specification | departs | Topic 7 |
| P-2 | Uncertainty of derived numbers | departs | B-05, D-09 |
| P-3 | Null configuration | complies | Topic 4 |
| P-4 | Fitting steps stated | not enough detail to tell | B-05 |
| P-5 | Robustness to numerical choices | departs | Topics 2, 3 |
| P-6 | Conclusions match results | departs | D-04 |
| P-7 | Independent methods agree | complies | B-06, E-01 |
| P-8 | Values consistent and recomputable | departs | A-03 |
| P-9 | Test contains what it tests | departs | D-07 |
| P-10 | Disorder ensemble and spread | complies | D-06 |
| P-11 | ρxx and ρxy shown | departs | C-05 |
| P-12 | Conversion geometry stated | departs | C-05 |
| P-13 | Plateau over dephasing and size | not enough detail to tell | Topic 5 |
| P-14 | Current and marker checked | complies | B-01, B-04 |

## Effect on verdicts

No verdict changed.
