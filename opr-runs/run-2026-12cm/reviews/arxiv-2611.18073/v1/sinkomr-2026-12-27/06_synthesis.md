# Review of "Vestiges of magnon fractionalization in the quasi-two-dimensional quantum magnet rouaite Cu2(NO3)(OH)3 with alternating ferro- and antiferromagnetic S=1/2 chains"

| | |
|---|---|
| Paper | arXiv:2611.18073v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification: partial | one source (Raman, C-003) read only as an abstract and left unverified; see Appendix C |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the first neutron spin-excitation data on rouaite that the reviewer is aware of from the sources read, with DFT+U and DMRG calculations. The measurements show two families of spin waves, a 0.2 meV gap, mixing between the families and a much broader feature near 4 meV; these stand. The reading of that feature as a vestige of spinons is not discriminated from magnon decay or overlapping modes. The quantitative modelling has a traceability problem: the tabulated couplings (Table I) do not reproduce the energies of Table S3, and the broadening stated in the Fig. 4 caption implies a J1b about twice the tabulated one, so the claim of agreement with no adjustable parameter beyond U cannot be checked.

**In plain language.** The neutron measurements are clear and interesting: one magnetic signal is noticeably blurred. The paper says the blur is a leftover of exotic "fractional" particles, but other ordinary causes were not ruled out. The numbers feeding the computer model do not match between tables and figures, so the claimed parameter-free agreement cannot be checked.

## 2. What the paper establishes

- Well-defined spin waves from both chain types with mixing (B-01), no strong continuum around the low-energy modes (B-02), a 0.2 meV gap (B-06), flat out-of-plane dispersion (B-11), dispersion along H that rules out a 1D description of the low modes (B-09), optical phonons above 7 meV (B-05).
- A feature near 4 meV about four times wider than the low modes at the same incident energy (C-01).
- Wide integration across H blurs the spectrum of this material, a useful caution (B-12).
- Order from the frustrated interchain couplings in a quantum calculation, with the discrepancy in moment and angle stated (A-01, A-06); lowering the interchain ratios lowers the diffuse feature in small clusters (D-05).

## 3. Main problems

### 3.1 Critical

None. Each affected headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The spinon-vestige interpretation is not discriminated (C-03, C-04, C-05, E-02)

The evidence is the width of the 4 meV feature, diffuse intensity in DDMRG at about 6 meV, and a visual resemblance to 1D continua. Broadened magnons also arise from two-magnon decay in noncollinear magnets [C-005, C-006, C-010], and the paper's own cited analogies are of that kind. Reviewer estimate: pairs of the low modes (about 0.2 to 3 meV each) span up to about 6 meV, so 4 meV is kinematically within reach (momentum conservation not solved). Overlap of several of the up to eight branches (Sec. S3) is also open. No integrated or momentum-resolved spectral weights are given for the "confinement" account (Sec. S7 shows only that the calculated feature weakens with interchain coupling), and no convergence study shows the calculated dome is a continuum. Resolving it needs a harmonic spin-wave plus decay calculation and a lineshape fit, ideally with temperature or field dependence.

#### I-2: Couplings, energy scale and the parameter-free agreement (A-03, D-01, D-02, D-03)

- Table I values give -128.0 K for the first row of Table S3, printed -168.60 K. A least-squares solve of the 48 printed rows returns J1a = -29.5, J1b = 42.2, J1e = 27.3, J1f = 17.0, Jnnn = 23.8 K. No single convention factor reconciles the two sets.
- The Fig. 4 caption (0.05 J1b ≃ 0.22 meV) implies J1b ≃ 4.4 meV = 51 K; Table I has 23.1 K, Table S3 42 K.
- Supporting only: with Table I values no harmonic (linear spin-wave) mode can exceed 10.6 meV, while Fig. 4c traces points to 12 meV. DDMRG contains quantum effects and continua the bound does not cover.
- Sec. S7 says the energy scale of the Fig. S8 comparison "is adjusted to reproduce the experimental bandwidth"; it does not say this for Fig. 4.

Table I may simply be in error and nothing tuned, but the paper does not allow this to be checked: "no adjustable parameters" and "fixes U" are not shown. The qualitative agreement (two families, periodicities, diffuse weight) remains. Publishing the input couplings and spectra at other U would resolve it.

#### I-3: Failure of classical calculations is not shown (A-02)

No noncollinear classical minimization of the model appears; the only classical energies are collinear, and the lowest of them is described as very similar to the observed state.

#### I-4: "Weakly coupled" chains (B-08, E-01)

Table I has interchain J of 21.5 and 12.6 K against intrachain 26.7 and 23.1 K, not an order of magnitude weaker (the paper itself calls J1e comparable to |J1a|, p.2; the Table S3 set gives 27.3 and 17.0 against 29.5 and 42.2 K). The AFM chain also carries Jnnn = 20.0 K, which the spinon discussion does not address. A small dispersion across chains can follow from frustration and does not measure the coupling.

## 4. Minor and cosmetic points

- No resolution or width fits behind "resolution limited" (B-03); form-factor agreement not shown (B-04).
- Bandwidth ratio of 10 compares different branches; the same low modes give about 2.5 (B-07).
- The 1.8 meV branch endpoint is an extrapolation (B-10).
- The doubt cast on the Br-botallackite continuum omits that the source also shows it with a restricted H window (B-13).
- Eight-term completeness not tested (A-04); order shown for one structural input (A-05).
- Calculated upper branch carries little weight (D-04); anisotropy explanation untested (D-07); hybridization "must" (C-02).
- The Raman link could not be judged (C-06).
- The likeness of the calculated dome to 1D spinon continua is visual and does not identify its origin (D-06).
- Title says "magnon fractionalization"; the abstract argues spinon fractionalization. T1 is 4.7 K on p.2 and 4.8 K in S1. Broadening is 0.22 meV in the Fig. 4 caption and 0.2 meV in S6.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs [6], [8] support their use. [5] supports in part (restricted-H data omitted). [20] supports in part (different kind of chain). [24], [25] concern magnon decay, not spinons. [7] could not be read beyond its abstract.

## 7. Methods

The mosaic measurement and the L-dispersion check are sound, and a quantum calculation of the 2D lattice goes beyond harmonic theory. Gaps: no stated resolution or integration ranges, Table I / Table S3 mismatch, untraceable energy scale, no convergence or spin-wave comparison, no code.

## 8. What would settle the open questions

1. State the couplings used in DMRG/DDMRG and reconcile Table I with Table S3 (smallest step for I-2).
2. Linear spin-wave plus magnon-decay calculation and fitted lineshape of the 4 meV feature (I-1).
3. Temperature or field dependence of its width.
4. Classical noncollinear minimization (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: order from frustrated interchain couplings | established |
| B-01: spin waves of both chains with hybridization | established |
| B-02: no conventional spinon continuum | established |
| C-01: broadening near zone center | established |
| C-03: broadening is a spinon vestige | established in part |
| C-04: broad peak distinguishes from classical magnet | established in part |
| D-02: isotropic model captures order and dynamics | established in part |
| E-01: model realization of weakly coupled chains | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Order from frustrated interchain couplings | 2 | Supported | - | Medium |
| A-02 | Failure of classical calculations | 2 | Unsupported | Major | High |
| A-03 | Table S3 energies do not follow from Table I | 1 | Contradicted | Major | High |
| A-04 | Completeness of the eight-coupling model | 1 | Unsupported | Minor | High |
| A-05 | Robustness over U | 2 | Partially Supported | Minor | Medium |
| A-06 | Static quantities versus experiment | 1 | Supported | - | Medium |
| B-01 | Spin waves from both chain types | 2 | Supported | - | High |
| B-02 | No conventional spinon continuum | 2 | Supported | - | Medium |
| B-03 | Resolution-limited low modes | 1 | Partially Supported | Minor | Medium |
| B-04 | Form-factor dependence | 1 | Partially Supported | Minor | Medium |
| B-05 | Optical phonons above 7 meV | 1 | Supported | - | Medium |
| B-06 | Anisotropy gap | 1 | Supported | - | High |
| B-07 | Bandwidth anisotropy | 1 | Partially Supported | Minor | High |
| B-08 | Interchain an order of magnitude weaker | 2 | Contradicted | Major | High |
| B-09 | Low-energy dispersion is not 1D | 1 | Supported | - | High |
| B-10 | Third branch at 1.8 meV | 2 | Partially Supported | Minor | Medium |
| B-11 | Out-of-plane dispersion | 1 | Supported | - | Medium |
| B-12 | H integration mimics a continuum | 1 | Supported | - | Medium |
| B-13 | Doubt about the Br-botallackite continuum | 2 | Partially Supported | Minor | Medium |
| C-01 | Broad 4-meV feature | 2 | Supported | - | Medium |
| C-02 | Origin in hybridization | 2 | Partially Supported | Minor | Medium |
| C-03 | Spinon-vestige attribution | 2 | Partially Supported | Major | Medium |
| C-04 | Distinction from a classical magnet | 2 | Partially Supported | Major | Medium |
| C-05 | Momentum-dependent confinement | 2 | Unsupported | Major | Medium |
| C-06 | Link to the Raman background | 2 | Cannot Evaluate | Minor | Low |
| D-01 | U fixed by bandwidths | 2 | Unsupported | Major | High |
| D-02 | Isotropic model captures order and dynamics | 2 | Partially Supported | Major | Medium |
| D-03 | Parameter-free agreement | 2 | Unsupported | Major | High |
| D-04 | Two families of modes reproduced | 1 | Partially Supported | Minor | Medium |
| D-05 | Smaller interchain ratios | 2 | Supported | - | Medium |
| D-06 | Resemblance to 1D spinon continua | 2 | Partially Supported | Minor | Medium |
| D-07 | Zone-boundary weight and anisotropy | 2 | Unsupported | Minor | Medium |
| E-01 | Weakly coupled chains as model system | 1 | Partially Supported | Major | Medium |
| E-02 | Gradual dimensional crossover | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Zhang et al., Coexistence and interaction of spinons and magnons in an antiferromagnet with alternating antiferromagnetic and ferromagnetic quantum spin chains, Phys. Rev. Lett. 125, 037204 (2020) | full_text | confirmed |
| C-002 | A. Mannathanath Chakkingal et al., Magnetic phase diagram of rouaite Cu2(OH)3NO3, Phys. Rev. B 110, 054442 (2024) | full_text | confirmed |
| C-003 | D. Wulferding et al., Field- and temperature-driven magnetic excitations in rouaite Cu2(OH)3NO3, Phys. Rev. B 111, 064409 (2025) | abstract | unverified |
| C-004 | A. K. Bera et al., Spinon confinement in a quasi-one-dimensional anisotropic Heisenberg magnet, Phys. Rev. B 96, 054423 (2017) | full_text | confirmed |
| C-005 | M. E. Zhitomirsky and A. L. Chernyshev, Colloquium: Spontaneous magnon decays, Rev. Mod. Phys. 85, 219 (2013) | full_text | confirmed |
| C-006 | J. Oh et al., Magnon breakdown in a two dimensional triangular lattice Heisenberg antiferromagnet of multiferroic LuMnO3, Phys. Rev. Lett. 111, 257202 (2013) | full_text | confirmed |
| C-007 | H. J. Schulz, Dynamics of coupled quantum spin chains, Phys. Rev. Lett. 77, 2790 (1996) | full_text | confirmed |
| C-008 | M. Raczkowski and F. F. Assaad, Spinon confinement: dynamics of weakly coupled Hubbard chains, Phys. Rev. B 88, 085120 (2013) | full_text | confirmed |
| C-009 | I. Niwata et al., NMR determination of the low-field magnetic structure of the Cu-based mineral rouaite, Cu2(OH)3NO3, J. Phys. Soc. Jpn. 95, 044710 (2026) | full_text | confirmed |
| C-010 | P. Park et al., Momentum-dependent magnon lifetime in the metallic noncollinear triangular antiferromagnet CrB2, Phys. Rev. Lett. 125, 027202 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref [7] read only as an abstract (repository host refused by the network policy; no arXiv copy found). It stays unverified, and with it the Raman mode at 1.8 meV (B-10) and the Raman continuum onset (C-06), which rest on this paper's account.
- Published versions of the cited works were not opened; preprints were read.
- The ISIS raw-data DOI was not resolved; raw data were not reanalysed.
- Widths and energies read from colour images carry about ±0.2 to 0.5 meV uncertainty.
- The spin-wave bound (harmonic one-magnon energies only) and two-magnon range are reviewer estimates, not a spin-wave calculation.
- References 3, 4, 9-13, 16-19, 27-30 were not checked.
