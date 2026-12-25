# Review of "Chemical-Potential-Dependent Superconducting Spectroscopy on Bi2Te3/NbSe2 Heterostructures"

| | |
|---|---|
| Paper | arXiv:2610.14627v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 40 mK tunnelling spectra of 5 and 7 quintuple-layer Bi2Te3 films on NbSe2 with a second, inner feature inside the coherence peaks, whose weight varies between regions with different band positions. It attributes the two features to bulk and surface states paired with a single isotropic gap. The inner features are clearly observed and a bulk/surface model reproduces their energies. The conclusion that only an isotropic gap is inherited is not established: the simulation used to reject the anisotropic alternative takes gap amplitudes 1.55 times those given by the paper's own formulas, and its "anisotropic" term has almost no angular dependence on the relevant Fermi pockets.

**In plain language.** The authors see two bumps where a simple superconductor would show one. That observation looks solid. Their explanation is possible, but the calculation meant to rule out the main competing explanation does not do so.

## 2. What the paper establishes

- Inner peaks or kinks appear inside the coherence peaks in both film thicknesses (B-01), at both bias signs.
- The band positions differ between two regions of the 5QL film (C-02), and the two regions' spectra differ (C-03); on the 7QL film two features sit at about 0.27 and 0.65 mV at both positions with opposite relative heights (C-05).
- The slab model, fully parameterised in its normal state, yields two features whose inner weight falls as the chemical potential rises (D-03). This review reimplemented it and reproduced the trend.
- The MBE growth is described (A-01). Line cuts, not only single spectra, are shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The test that rejects an inherited anisotropic gap is not valid (E-03, E-04)

The paper's formulas give Δ0 = 0.945 and Δ1 = 0.341 meV from the NbSe2 fit; the simulations of Fig. 6 use 1.47 and 0.53. In this review's reimplementation Fig. 6 is reproduced only with the larger pair. With the smaller pair the outer peak is near 0.80 at the paper's decay lengths and 0.66-0.72 with shorter ones, against 0.60-0.65 measured (for 7QL at 29 meV, 0.66 and 0.28 against 0.65 and 0.27). In addition, f(kx,ky) in Eq. (15) is isotropic through fourth order (1 - π²k²/4 + O(k⁴)), so on pockets around Γ it mainly adds a radial gap rather than a cos6θ variation. The statement that the film inherits only Δ0, also in the abstract, therefore lacks support. Resolution: redo Fig. 6 with consistent amplitudes and a true angular term, refitting Ld.

### 3.2 Major

#### I-2: The simulated chemical potentials are not the measured ones (E-01; see also C-04)

On the 7QL film E_C is quoted as -80 and -29 meV, but the sharp features in the same two spectra move by only 15-19 meV (C-04). The overlays then use μ-E_C = 50, 80, 20 and 46 meV where the measured values are 38, 60, 29 and 80 (E-01). At 80 meV the reimplemented model shows only a kink where the data show an inner peak. The agreement is one of peak energies with parameters chosen per panel.

#### I-3: Dependence and origin are consistent with the data but not isolated (C-06, E-02, E-06)

Each film offers two representative spectra and a line cut. Domain orientation, interface coupling and disorder are not separated from chemical potential, and no measurement distinguishes surface from bulk pairing. "Two intrinsic gaps" further depends on I-1.

#### I-4: The two-channel mechanism is not new (F-01)

Two-channel bulk and surface proximity pairing was proposed for this system from a kink in gap versus thickness (arXiv version of ref. 20), reported as a second gap in NbSe2/Bi2Se3 (ref. 39), and observed by ARPES (ref. 19; Flötotto et al. 2018, uncited). Using local chemical potential as the variable may be new, and the claim holds in that narrower form only.

## 4. Minor and cosmetic points

- The 7QL values E_C = -80 and -29 meV are not secured: the direction of the difference is shown, its size is not (C-04).
- Eq. (11) prints H_norm in the hole block; as written no gap opens (D-01).
- Bi2Te3 does not have a single Fermi pocket when bulk and surface states coexist (E-05).
- Energy resolution is not quantified; kB Teff is exactly 40 mK (A-02). NbSe2 fit values lack uncertainties (A-03).
- Ld differs between thicknesses without a rule; Δ0 in meV and η are not stated (D-02).
- Rotation-domain character of the 5QL boundary is not shown (C-01).
- "Single broad peak actually consists of fine structures" is not shown by a temperature series (B-02).
- The arXiv version of ref. 20 gives 0.4 K, not 300 mK, and describes non-BCS line shapes (F-02).
- Natural inhomogeneity is not a means of control (F-03).
- A Bi interlayer mentioned in the arXiv version of ref. 20 is not discussed (A-01).
- Cosmetic: "proximitized to the SC Bi2Te3" should read NbSe2; Fig. 1(a) labelled "Bi2Te"; Fig. 1(c) model curve is solid, caption says dashed; Eq. (14) prefactor should be 1/(√(2π) η).

## 6. References

Refs. 16, 30 and 36 support their use. Refs. 20, 35, 39 and 40 support theirs in part (arXiv versions read). Ref. 19 supports its background use. Ref. 18 supports a decaying gap as a modelling assumption, not the tanh form or Ld values. Ref. 33 (abstract) studies Bi2Te3/VSix/Si, not Bi2Te3/NbSe2. The NbSe2 references 1-10 were not opened and no finding rests on them.

## 7. Methods

The 40 mK measurements and line cuts are strengths. Gaps: unquantified resolution; no stated rule for E_C; no sampling information; a misprinted BdG equation and unstated parameters; an alternative model not implemented as described; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: item 1.

1. Fig. 6 redone with 0.945 and 0.341 meV (or Δ(θ) on each pocket), Ld refitted, compared with all four spectra.
2. Simulations at measured μ-E_C with one Ld.
3. A stated E_C criterion applied along the line cuts, and inner/outer weight plotted against it.
4. Temperature and field evolution of the two features; gating or doping at fixed position.
5. Data and simulation code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: inner kinks and peaks in 5QL and 7QL films | established |
| C-06: line shape depends on local chemical potential | established in part |
| E-01: simulations agree with the data | established in part |
| E-02: features arise from bulk and surface states | established in part |
| E-03: only a single isotropic gap is inherited | not established |
| E-06: intrinsic double-gap feature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MBE growth | 1 | Supported | none | Medium |
| A-02 | enhanced energy resolution | 1 | Partially Supported | Minor | Medium |
| A-03 | NbSe2 gap values | 1 | Partially Supported | Minor | Medium |
| B-01 | inner features observed | 2 | Supported | none | High |
| B-02 | old broad peak has fine structure | 2 | Partially Supported | Minor | Medium |
| C-01 | rotation domains | 1 | Partially Supported | Minor | Medium |
| C-02 | chemical potential differs | 1 | Supported | none | High |
| C-03 | 5QL line shapes differ | 2 | Supported | none | High |
| C-04 | E_C -80 and -29 meV | 2 | Partially Supported | Minor | Medium |
| C-05 | two peaks, weights swap | 2 | Supported | none | High |
| C-06 | dependence on chemical potential | 2 | Partially Supported | Major | Medium |
| D-01 | BdG equation | 1 | Contradicted | Minor | High |
| D-02 | decay lengths | 1 | Unsupported | Minor | High |
| D-03 | model trend | 2 | Supported | none | High |
| E-01 | simulation agrees with data | 2 | Partially Supported | Major | High |
| E-02 | bulk and surface origin | 2 | Partially Supported | Major | Medium |
| E-03 | single isotropic gap | 3 | Unsupported | Critical | High |
| E-04 | anisotropy makes gaps too large | 2 | Unsupported | Major | High |
| E-05 | single Fermi pocket | 2 | Contradicted | Minor | High |
| E-06 | intrinsic double gap | 2 | Partially Supported | Major | Medium |
| F-01 | unexplored mechanism | 3 | Partially Supported | Major | Medium |
| F-02 | what ref. 20 reported | 1 | Partially Supported | Minor | Medium |
| F-03 | means of control | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al. 2014 (ref. 20), arXiv:1312.3713 | full_text | confirmed |
| C-002 | Dai et al. 2017 (ref. 39), arXiv:1708.00998 | full_text | confirmed |
| C-003 | Xu et al. 2014 (ref. 19), arXiv:1410.5405 | full_text | confirmed |
| C-004 | Flötotto et al. 2018 | full_text | confirmed |
| C-005 | Chen et al. 2009 (ref. 30), arXiv:0904.1829 | full_text | confirmed |
| C-006 | Fu 2009 (ref. 36), arXiv:0908.1418 | full_text | confirmed |
| C-007 | Hosur et al. 2011 (ref. 16), arXiv:1012.0330 | full_text | confirmed |
| C-008 | Xu et al. 2015 (ref. 35), arXiv:1312.7110 | full_text | confirmed |
| C-009 | Banerjee et al. 2018 (ref. 40), arXiv:1911.07208 | full_text | confirmed |
| C-010 | Liu et al. 2025 (ref. 33) | abstract | confirmed |
| C-011 | Li et al. 2014 (ref. 18) | full_text | confirmed |

## Appendix C: Limits of this review

- Cited arXiv versions were read, not journal versions; where they differ (F-02) the finding may not apply.
- Full-text access means the arXiv or repository text was retrieved and the relevant passages searched, not that every page was studied.
- The paper's other references, including 1-15, were not opened (records only, and some records could not be looked up); no finding rests on them.
- The simulations here are a reimplementation with η and sampling chosen by the reviewer; the authors' code was not available.
- Data values were read from embedded figure images.
