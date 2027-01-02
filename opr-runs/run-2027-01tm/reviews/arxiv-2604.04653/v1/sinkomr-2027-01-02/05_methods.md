# Methods deep-dive

## Topic 1: Sample and structural characterization

**What the paper does.** One polycrystalline composition (SM p. 10); XRD Rietveld (Fig. 1a), EDX (Fig. S1a).

**What standard practice requires.** Rietveld difference curve and agreement factors, impurity limit (unverified judgement).

**Assessment.** Gap, small. Using a polycrystal after finding Pb–Bi inclusions in crystals is stated openly, and the specific heat shows bulk superconductivity. No anisotropic property can be measured on it.

**Claims affected.** A-02, F-03.

**What would close it.** Agreement factors, Pb–Bi limit, number of batches, single crystals (an independent report grew them [C-001]).

## Topic 2: Thermodynamics and magnetometry

**What the paper does.** M(T), M(H), two-tau specific heat to dilution temperatures, α-model fit.

**What standard practice requires.** Demagnetization from shape or a consistent slope [C-009]; α-model jump consistent with α [C-006].

**Assessment.** Sound for bulk superconductivity and a nodeless gap: the low-temperature specific heat is a real strength. Gap in quantitative use: N is inconsistent with the plotted slope (B-05) and α with the jump (C-01).

**Claims affected.** B-05, B-07, C-01, C-05.

**What would close it.** Sample dimensions, raw M(H), alternative gap models with entropy balance.

## Topic 3: µSR

**What the paper does.** TF at 12.5–30 mT, two-component Gaussian fit, σN subtraction, Brandt fit, dirty-limit gap fit; ZF at 0.1 and 4 K.

**What standard practice requires.** Vortex-lattice formula applied with a stated HC2 and stated fixed parameters, inside its validity range [C-002].

**Assessment.** ZF comparison: sound as a null test. TF analysis: gap. The field dependence does not follow from Eq. 11 with the measured HC2 (C-03), σN is not quoted, the λ⁻²(T) curve has an unexplained baseline and onset (C-04), and λ disagrees with magnetometry (B-07). The total superconducting signal is small (σ ≤ 0.06 µs⁻¹, comparable with the nuclear width of about 0.045 µs⁻¹ seen in ZF), so the quadrature subtraction matters.

**Claims affected.** C-03, C-04, C-05, B-07, C-07.

**What would close it.** State σN and fit parameters, refit with HC2 fixed, measure more fields including higher ones, release the data.

## Topic 4: Transport

**What the paper does.** Four-probe ρ(T), ρ(T) in field, Hall at 25 K.

**What standard practice requires.** One stated geometry per data set, stated HC2 criterion (unverified judgement).

**Assessment.** Gap. Normal-state ρ is 0.87 mΩ cm in Fig. 1b and 0.62 mΩ cm in Fig. 1e, unexplained; le uses one and µ the other (D-02). n = 2.03(1)e28 m⁻³ carries 0.5% while RH = 3.07(9)e-8 carries 3%. The order-of-magnitude conclusions (dirty limit) are robust.

**Claims affected.** D-01, D-02, B-06, D-03.

**What would close it.** Specimen list, geometry, criterion, propagated errors.

## Topic 5: CDW identification

**What the paper does.** Warming/cooling ρ(T) only.

**What standard practice requires.** A direct probe of the modulation or gap (unverified judgement).

**Assessment.** Gap.

**Claims affected.** D-03, D-04, E-03.

**What would close it.** Variable-temperature diffraction, repeated cycling, specific heat.

## Topic 6: DFT and topology

**What the paper does.** GGA+SOC bands, Wannier tight binding, WCC on kz = 0, (010) surface spectrum (SM p. 10).

**What standard practice requires.** WCC tracking on time-reversal-invariant planes of a system gapped over the plane [C-010].

**Assessment.** Computational settings are stated. Gap in scope: plane-wide gap, other planes, anisotropy, susceptibility and the low-temperature structure are not addressed.

**Claims affected.** E-01 to E-04, F-04.

**What would close it.** See E-04 and E-01.

## Topic 7: Consistency across techniques

**What the paper does.** Three TC values (3.08, 3.01, 2.96 K) agree as expected for different probes. Other quantities differ: λ (535 vs about 930 nm), HC2 (1.43, 1.32, 0.92 T, and the about 0.09 T implied by Fig. 4b), Δ/kBTc (2.03, 2.27, and 1.89 from the jump), θD (127(8) in text, 128(1) in Table S1), ρ (0.87, 0.62).

**Assessment.** Gap. Several derived uncertainties are far smaller than these spreads.

**Claims affected.** B-05 to B-07, C-01, C-03, C-04, D-02.

**What would close it.** A single table naming the input and its uncertainty for each derived number.

## Topic 8: Availability

**What the paper does.** No data or code statement; the ISIS beamtime DOI is given [38], and its title names PtPb4.

**Assessment.** Gap: none of the fits can be repeated from deposited data.

**Claims affected.** C-03, C-04.

**What would close it.** Deposit µSR files and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail | departs | Topic 3 |
| P-3 | Same values everywhere | departs | Topic 7 |
| P-4 | Numbers recompute | departs | C-03, D-02 |
| P-5 | Figures match text | departs | C-07 |
| P-6 | Separate data differ | complies | Figs. 1, 4, S2 inspected |
| P-7 | Null controls | complies | C-06 |
| P-8 | Expectation bias | not enough detail to tell | fits |
| P-9 | Alternatives tested | departs | D-03, C-05 |
| P-10 | Evidence matches claim | departs | E-04, F-04 |
| P-11 | Independent lines | complies for superconductivity; departs for CDW, topology | B-02, D-03 |
| P-12 | Conclusions no stronger | departs | D-05, E-02 |
| P-13 | Established limits | departs | D-02 |
| P-14 | Processing described | departs | Topic 3 |
| P-15 | Raw data shown | complies in part | Figs. 4a, 4d |
| P-16 | Robust to choices | departs | B-06, C-04 |
| P-17 | Number of samples | not enough detail to tell | Topic 1 |
| P-18 | Realistic uncertainties | departs | Topic 7 |
| P-19 | Choices disclosed | departs | B-06 |
| P-20 | Scatter vs error bars | departs | C-04 |
| P-21 | Brandt consistency | departs | C-03 |
| P-22 | Jump vs gap | departs | C-01 |
| P-23 | Demagnetization | departs | B-05 |
| P-24 | Direct CDW probe | departs | D-03 |
| P-25 | Z2 well defined | not enough detail to tell | E-04 |

## Effect on verdicts

No verdict changed in Phase 5.
