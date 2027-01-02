# Review of "Hourglass Dirac chains enable intrinsic topological superconductivity in nonsymmorphic silicides"

| | |
|---|---|
| Paper | arXiv:2602.22793v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports superconductivity and µSR measurements on polycrystalline TaPtSi, band calculations for TaPtSi, TaOsSi and NbOsSi, and a toy-model argument that a nonunitary triplet (INT) state makes these silicides intrinsically topological superconductors. The bulk, fully gapped superconductivity and the hourglass band features with Dirac rings hold. The time-reversal-symmetry (TRS) breaking is suggested by a rise in one fitted relaxation rate, but the longitudinal-field control shown was measured above Tc. The pairing state is a candidate, not a unique solution. Topology is shown only for a two-dimensional minimal model: its Chern number, computed in this review, is nonzero at weak pairing and zero at the gap size used for Fig. 5. The single most important problem is that TRS breaking, on which the pairing and topology arguments rest, lacks a longitudinal-field test below Tc.

**In plain language.** The material does superconduct. There is a hint that its superconductivity has an unusual magnetic signature, but a key check appears to have been done at the wrong temperature. The step from there to "topological superconductor" rests on a simplified model, not on a calculation for this material.

## 2. What the paper establishes

- TaPtSi has the reported Pnma structure and is a bulk type-II superconductor near 3.6 K (A-02, B-01).
- Heat capacity to low temperature and TF-µSR superfluid density both describe a nodeless gap, with Δ/kBTc = 1.71 from heat capacity (B-06, D-01).
- The McMillan estimate of weak coupling is arithmetically right (B-08).
- The calculated bands show hourglass connectivity and Dirac rings around S that reach the Fermi level region (E-01, E-02).
- No single symmetry-allowed instability of D2h is both fully gapped and TRS breaking (F-01).
- Within the toy model, the inter-sublattice channel is the only one of three antisymmetric choices that avoids gap zeros at small Δ0 (F-03), and its state is topological at weak pairing, with surface states (parts of F-05 and F-06). Checked here with a rebuilt model.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Topological nature is shown only for a minimal model (F-06)

The paper reports surface states of a two-dimensional, hand-parameterized model (Fig. 5(d)) and no invariant. Rebuilding it, this review finds Chern numbers of magnitude 4 in each of its two decoupled blocks for Δ0 ≤ 0.02t, so the model's state is topological at weak pairing. At the Δ0 ≈ 0.4t that matches Fig. 5(c) the Chern number is zero, so the figure's surface states were computed outside the topological regime. A 2D result does not by itself make a three-dimensional material topological [C-011]. **Resolved by** stating Δ0, showing weak-pairing spectra and computing an invariant for a DFT-derived BdG Hamiltonian.

#### I-2: TRS breaking is provisional (C-01, C-02)

Fitted Λ rises on cooling by (2.6 ± 0.5)×10⁻³ µs⁻¹ (low-T average minus high-T average), which is real within the plotted errors. But Δ was free and moves by a similar amount in the opposite sense between the end temperatures; the relaxation function with the 0.26 K and 5 K parameters differs by at most 0.015 in polarization. The LF spectrum offered to show that the extra relaxation is static is labelled "5 K, 5 mT LF" (Fig. 2(a)), above Tc = 3.64 K, where there is no extra relaxation. **Resolved by** a global fit with common Δ and an LF run at base temperature.

#### I-3: The pairing state is not unique, and its gap is not shown to fit the data (F-02, F-04)

Single D2h irreps are rightly excluded, but multiband s+is states also break TRS (with a first-order or second transition) [C-003]. No free energy is computed. The relatives' INT fit calls the state "most likely" and uses |q| = 0.03 [C-002]. The paper's model uses η with |q| = 0.71, which splits the nonunitary gaps by a factor of about 2.4; on its Fermi contour the lowest gap runs from about 0.13 to 0.54 Δ0 (5th to 95th percentile), against data fitted with one isotropic gap. **Resolved by** computing Cel(T) and λ(T) from the proposed state and comparing candidates.

#### I-4: Majorana modes are a toy-model result (F-05)

The surface states are reproducible, and the model has edge modes at weak pairing, but it is not fitted to the material's bands and Δ0 is not stated. **Resolved by** the same calculation on the material's Hamiltonian with perturbations.

#### I-5: Family-wide and causal statements outrun the evidence (G-01, G-02)

One compound is measured; NbPtSi has no data. Nothing shows that the hourglass or glide symmetry selects INT pairing or TRS breaking, and isostructural germanides with hourglass Dirac chains are reported to be conventional, (Ti,Hf)IrGe with preserved TRS [C-005][C-006]. **Resolved by** a calculation showing what the hourglass changes, and data on NbPtSi.

#### I-6: "Dirac chains" are not shown (E-03)

The figures show one ring around S per compound, and one ring around Γ without SOC. No touching rings are displayed. The term is in the title. **Resolved by** the connected nodal network in an extended zone.

#### I-7: TaPtSi's superconductivity was apparently reported before (A-01)

Reference [37] of the paper is titled "Superconductivity of the new intermetallic compound TaPtSi" (2000). The text calls TaPtSi a new superconductor. Only the record of [37] was reached [C-001], so this rests on its title. **Resolved by** stating what was known and what is new.

#### I-8: Surface states with helical spin textures are not shown (E-06)

No spin-resolved result appears in the main text or supplement, and the plotted features near EF overlap the bulk continuum. **Resolved by** a spin-resolved surface spectrum.

## 4. Minor and cosmetic points

- B-02: the M(T) value implies 4πχ ≈ −2 before demagnetization correction; "∼100%" is not derived.
- B-03, B-05: errors of ±0.01 T and ±0.01 nm reflect single fits; ξ uses the 0.90 T value only (1.18 T gives 16.7 nm).
- B-04: measured Hc2(0) exceeds the paper's orbital limit of 0.67 T, without comment.
- B-07: the plotted Debye fit meets T² = 0 near 6.8, against γn = 6.30(4).
- C-03: δΛ = 0.0036 is the largest point minus the smallest; averages give about 0.043 ± 0.008 G instead of 0.060(2) G.
- C-04: the "BCS" band in Fig. 2(b) has no stated fit.
- D-02: 0.59 meV with Tc = 3.64 K gives Δ/kBTc = 1.88, not 2.08(2); the printed gap function has (T/Tc − 1) where (Tc/T − 1) is needed.
- D-03: thermodynamics do not determine "s-wave pairing symmetry".
- D-04: the Uemura-plot mechanism statement conflicts with the paper's own Tc/TF = 0.0021.
- E-04: Gy as written is not an operation of Pnma (the plane normal to b is a mirror).
- E-05: the Z2 calculation said to be in the SM is not there.
- E-07: drumhead states are not traced to the projected ring.
- E-08: methods name an "SrPd2As2" slab; the SM speaks of "quintuple layers".
- F-07: Fig. 5(a) follows Eq. 3 with the constant of Eq. 14; Eqs. 4 and 15 as printed do not give it.
- G-03: for UTe2, broken TRS is inferred [C-007]; a µSR study could not determine it [C-008].
- Reference [30] prints the year as "(1979)".

## 6. References

[32] supports TRS-breaking signals in TaOsSi and NbOsSi. [56] supports the INT idea in a two-gap material. [21] describes loop-current order, which requires a multidimensional irrep and so supports, rather than undermines, the single-band exclusion. The germanide papers [38], [59] support hourglass bands but not a link to unconventional pairing. [31] supports the UTe2 statement only in part. [37] and the full text of [40] could not be read.

## 7. Methods

Bulk characterization with three probes and low-temperature heat capacity is sound, as is the TF-µSR superfluid-density analysis apart from the quoted ratio. The ZF-µSR lacks a low-temperature LF control and a stated constraint on Δ. The DFT features fit the space group, but the spin textures and chain are missing. The toy model is reproducible from Eqs. 3 and 14; no invariant is reported. No data or code are offered.

## 8. What would settle the open questions

1. LF-µSR at base temperature and a global ZF fit with common Δ (smallest set for TRS breaking).
2. Δ0 and weak-pairing spectra for the model, and an invariant for a DFT-based BdG Hamiltonian.
3. Cel(T) and λ(T) computed from the INT state, compared with Figs. 1(f) and 2(d), with s + is alternatives.
4. The nodal network showing a chain; spin-resolved surface spectra; the Z2 calculation.
5. ZF-µSR on NbPtSi.
6. Corrected susceptibility, gap ratio, uncertainties and text errors.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TaPtSi new superconductor | established in part |
| C-01: ZF-µSR establishes TRS breaking | established in part |
| D-01: No gap nodes | established |
| E-01: Hourglass dispersions | established |
| E-02: Dirac rings near EF | established |
| E-03: Dirac rings and chains | established in part |
| F-02: INT unique ground state | established in part |
| F-05: Majorana surface modes | established in part |
| F-06: Intrinsically topological | established in part |
| G-02: Nonsymmorphic route; platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TaPtSi as a new superconductor | 2 | Partially Supported | Major | Medium |
| A-02 | Single-phase Pnma structure | 1 | Supported | none | Medium |
| B-01 | Bulk type-II superconductivity | 1 | Supported | none | High |
| B-02 | Superconducting volume fraction | 1 | Partially Supported | Minor | High |
| B-03 | Critical fields | 1 | Partially Supported | Minor | High |
| B-04 | Orbital-limited upper critical field | 1 | Partially Supported | Minor | High |
| B-05 | Characteristic lengths | 1 | Partially Supported | Minor | High |
| B-06 | Single isotropic gap from heat capacity | 2 | Supported | none | Medium |
| B-07 | Sommerfeld coefficient | 1 | Partially Supported | Minor | Medium |
| B-08 | Weak-coupling electron–phonon estimate | 1 | Supported | none | High |
| C-01 | TRS breaking from zero-field µSR | 3 | Partially Supported | Major | Medium |
| C-02 | LF decoupling | 2 | Unsupported | Major | High |
| C-03 | Size of the spontaneous field | 2 | Partially Supported | Minor | High |
| C-04 | Temperature dependence of Λ | 2 | Unsupported | Minor | High |
| D-01 | No gap nodes | 2 | Supported | none | High |
| D-02 | TF-µSR gap ratio | 1 | Contradicted | Minor | High |
| D-03 | Isotropic s-wave gap | 2 | Partially Supported | Minor | Medium |
| D-04 | Unconventional origin from Uemura plot | 3 | Unsupported | Minor | High |
| E-01 | Hourglass dispersions | 2 | Supported | none | Medium |
| E-02 | Dirac rings near the Fermi level | 2 | Supported | none | Medium |
| E-03 | Dirac chains | 2 | Partially Supported | Major | High |
| E-04 | Two glide mirrors | 1 | Contradicted | Minor | Medium |
| E-05 | Z2 invariant | 2 | Cannot Evaluate | Minor | High |
| E-06 | Helical spin-textured surface states | 2 | Unsupported | Major | High |
| E-07 | Drumhead states | 2 | Partially Supported | Minor | Medium |
| E-08 | Slab compound named in methods | 1 | Contradicted | Minor | High |
| F-01 | Single-band instabilities excluded | 2 | Supported | none | Medium |
| F-02 | INT state as unique ground state | 3 | Partially Supported | Major | High |
| F-03 | Sublattice channel alone is gapped | 2 | Supported | none | Medium |
| F-04 | INT reconciles isotropy with TRS breaking | 3 | Unsupported | Major | High |
| F-05 | Majorana surface modes | 3 | Partially Supported | Major | Medium |
| F-06 | Intrinsic topological nature | 3 | Partially Supported | Major | Medium |
| F-07 | Minimal model reproduces hourglass | 1 | Partially Supported | Minor | High |
| G-01 | Family-wide TRS breaking | 3 | Unsupported | Major | High |
| G-02 | Nonsymmorphic route to topological pairing | 3 | Partially Supported | Major | High |
| G-03 | UTe2 and others as broken-TRS examples | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yashiro et al. 2000 | metadata | unverified |
| C-002 | Ghosh et al. 2022, (Ta,Nb)OsSi | full_text | confirmed |
| C-003 | Weng et al. 2016 | full_text | confirmed |
| C-004 | Ghosh, Annett, Quintanilla 2021 | full_text | corrected |
| C-005 | Meena et al., (Ti,Hf)IrGe | full_text | confirmed |
| C-006 | Meena et al., ZrIrGe | full_text | confirmed |
| C-007 | Ran et al. 2019 | full_text | confirmed |
| C-008 | Sundar et al. 2019 | full_text | confirmed |
| C-009 | Lei and Singh 2025 | abstract | confirmed |
| C-010 | Ghosh et al., TRSB review | full_text | confirmed |
| C-011 | Sato and Ando 2017 | full_text | confirmed |

## Appendix C: Limits of this review

- [37] was not read (no open copy found); A-01 rests on its title. Only the abstract of [40] was read.
- Sources marked full_text were read as arXiv versions, in the relevant passages; published versions were not opened.
- The DFT calculations were not repeated. The model calculations use the Eq. 3 dispersion with the kz terms of Eq. 14 and one parameter set; Δ0 was inferred from Fig. 5(c); the Chern numbers are this review's, for Δ0 down to 0.005t.
- Values read from plots carry the stated reading uncertainties; no raw data are available.
- Most references carry no identifier and their records were not checked.
