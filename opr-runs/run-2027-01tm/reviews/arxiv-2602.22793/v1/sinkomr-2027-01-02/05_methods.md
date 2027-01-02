# Phase 5: Methods

## Topic 1: Sample and structure

**What the paper does.** One arc-melted, annealed polycrystalline TaPtSi sample; Rietveld-refined powder XRD (Fig. 1(b)).
**What standard practice requires.** Refinement statistics and an impurity limit.
**Assessment.** Sound for the structure; gap in impurity limits and R factors. This matters mostly because dilute magnetic impurities are an alternative for the ZF signal.
**Claims affected.** A-02, C-01.
**What would close it.** R factors, impurity limit, magnetic-impurity estimate from normal-state susceptibility.

## Topic 2: Transport and thermodynamics

**What the paper does.** Zero-field and in-field ρ(T), M(T,H), heat capacity to about 0.1 K, GL extrapolations.
**What standard practice requires.** Demagnetization correction, stated transition criteria, errors that include model choice [JCGM guide, as listed in the checklist card].
**Assessment.** Sound in that three probes agree on bulk superconductivity and heat capacity reaches low temperature. Gaps: uncorrected M(T) (4πχ ≈ −2), unstated Hc2 criterion, errors from single fits, intercept of the plotted Debye fit.
**Claims affected.** B-02 to B-07.
**What would close it.** Corrected susceptibility, criteria, propagated errors.

## Topic 3: Zero-field and longitudinal-field µSR

**What the paper does.** Gaussian Kubo–Toyabe times exponential; eight temperatures; one LF spectrum at 5 K.
**What standard practice requires.** Extra relaxation shown to be quasistatic by longitudinal-field decoupling in the superconducting state [C-010]; stated parameter constraints.
**Assessment.** Sound in active field compensation and in the spread of temperatures; the rise in fitted Λ exceeds its point errors. Gaps: Δ free, no LF below Tc, δΛ taken from extreme points.
**Claims affected.** C-01 to C-04.
**What would close it.** Global fit with common Δ; LF at base temperature; raw asymmetry data.

## Topic 4: Transverse-field µSR

**What the paper does.** Gaussian-damped oscillations, background subtraction in quadrature, Brandt formula, superfluid-density fit; four fields.
**What standard practice requires.** Stated Tc and Hc2(T) used, errors propagated.
**Assessment.** Sound: λ⁻² saturates at low T and Fig. S2(b) follows the Brandt form at four fields. Gap: the gap ratio does not follow from the gap and Tc quoted.
**Claims affected.** D-01 to D-03.
**What would close it.** The Tc and Hc2(T) used.

## Topic 5: First-principles electronic structure

**What the paper does.** PBE+SOC, Wannier tight binding, surface Green's functions, on experimental structures.
**What standard practice requires.** Atomic positions and source of structures for each compound; invariants shown where claimed.
**Assessment.** Band features are consistent with the space group. Gaps: no Z2 calculation, no spin texture, no chain, wrong compound name, atomic positions not given. The calculation was not repeated.
**Claims affected.** E-01 to E-08.
**What would close it.** The input structures and the missing calculations.

## Topic 6: Minimal BdG model

**What the paper does.** 16-band hand-parameterized 2D model with inter-sublattice nonunitary pairing; surface Green's function.
**What standard practice requires.** Parameters tied to the material, full-zone gap and an invariant [C-011].
**Assessment.** The model can be rebuilt from Eqs. 3 and 14: Fig. 5(a), Fig. 5(c) at Δ0 ≈ 0.4t and zero-energy surface states are reproduced, and the sublattice channel alone avoids zeros among the three antisymmetric channels at small Δ0. This review finds a nonzero Chern number at Δ0 ≤ 0.02t and zero at Δ0 ≥ 0.04t. Gaps: Eqs. 4 and 15 as printed do not give Fig. 5, Δ0 unstated, no invariant reported, strong gap anisotropy.
**Claims affected.** F-03 to F-07.
**What would close it.** DFT-derived BdG Hamiltonian, computed Cel and λ(T), invariant.

Reviewer's calculations (numpy, not part of the folder): Eq. 3 ky dependence with the kz terms and constant of Eq. 14, minus µ = 3t, Δ = κ0 ⊗ (η·s)(isy) ⊗ iσy ⊗ τ0 Δ0, η = (1, e^{iπ/4}, 0)/√2; Fermi contour of 880 points from a 241 × 241 scan; Chern number in each κz block by adaptive Wilson loops and by the link-variable method; slab of 80 layers.

## Topic 7: Availability

**What the paper does.** No data or code statement; a beamtime DOI.
**Assessment.** Gap: ZF asymmetry data and model code would allow the two main open points to be checked directly.
**Claims affected.** C-01, F-05.
**What would close it.** Deposit the spectra and the code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Propagated uncertainties | departs | B-03, B-05, C-03, D-02; Topic 2 |
| P-3 | Controls and nulls | departs | C-02; Topic 3 |
| P-4 | Fits and corrections | departs | B-02, C-01; Topics 2, 3 |
| P-5 | Evidence matches conclusions | departs | F-02, F-06, G-01, G-02 |
| P-6 | Internal consistency | departs | B-07, D-02, E-08, F-07 |
| P-7 | Sample number and scatter | not enough detail to tell | one sample; C-01 |
| P-8 | ZF-µSR practice | departs | C-01, C-02; Topic 3 |
| P-9 | Topological invariant | departs | F-06; Topic 6 |
| P-10 | Pairing alternatives and thermodynamics | departs | F-01, F-02, F-04 |

## Effect on verdicts

No verdict changed.
