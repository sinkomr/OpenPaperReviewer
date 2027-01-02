# Review of "Visualizing impurity-driven scattering phase textures in EuCd2As2"

| | |
|---|---|
| Paper | arXiv:2609.13398v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the spatial phase of the row-periodic part of the tunneling conductance around defects on EuCd2As2, finds 2π phase windings that move with bias, attributes them to spin-orbit scattering by Eu interstitials, and extracts a spin-orbit to scalar scattering ratio of about 0.8. The windings in the filtered maps and their bias dependence are shown. The attribution and the ratio are not. Scalar scattering and ordinary wave interference are known to produce windings of this kind; the model's spin-orbit term needs a spin-polarized impurity, an assumption the paper does not state; and the decay length behind 0.8 runs opposite to the claim in one of the paper's own model panels (Fig. ED7c; the other, ED7e, rises but not in proportion) and is not a property of a phase singularity, where the gradient diverges as 1/distance.

**In plain language.** The authors see tiny whirlpool-like points in a processed map of the electrons near surface defects. Seeing those points is reasonably well shown, although more checks are needed. The explanation that a spin-related effect causes them is not established, because simpler effects can make the same points. The number quoted for the strength of that effect does not follow from the analysis.

## 2. What the paper establishes

- A row modulation at Q1D is present in conductance maps (B-01, shown at zero bias).
- Demodulating it gives phase windings in the chosen filter setting, several near charge puddles (B-02, B-03 in narrowed form), whose positions change with bias (B-04).
- Two defect-free areas show smooth phase (B-05), and the filter dependence is disclosed (B-06).
- The surface shows a low density of states above the Fermi level (A-04), and the demodulation procedure is general (D-02).
- The multifractal widths quoted match the plots (D-03).

The 1 mV bias series at 0 T and 14 T is a rich data set, and the disclosure of the filter variation lets a reader judge its influence.

## 3. Main problems

### 3.1 Critical

#### I-1: The windings do not identify spin-orbit scattering (C-01, C-02, C-09)

The argument is that scalar scattering leaves the phase single-valued, band topology is absent, so spin-orbit scattering remains (p. 6). The first step is contradicted: dislocations arise generically when waves interfere (Nye and Berry 1974, abstract read), and a scalar point defect on graphene gives 2π dislocations through sublattice phase (Dutreix et al., ref. 71, preprint read). Multi-orbital bands, anisotropic or neighbouring defects, potential puddles, and noise at small amplitude are further untested routes. The data are, by the paper's account, more intricate than the model. The abstract's softer wording, "consistent with" contributions from spin-orbit coupling, holds only as a possibility (a model with an assumed spin-polarized impurity), not as an attribution. A scalar-only calculation with realistic orbitals, and an observable that differs between mechanisms, would resolve this.

#### I-2: The decay length and tSO/t0 ≈ 0.8 do not hold (C-06, C-07)

Fig. ED7c plots the inverse decay length and shows it rising from about 5.6 to 11 nm−1 as tSO/t0 goes from 0.6 to 1, so d0 falls; the text says d0 ∝ tSO/t0. Along the perpendicular cuts (ED7e), which are closer in direction to the experimental ones, d0 does rise, from 0.027 to 0.038 nm, but not in proportion, and these lengths are about ten times shorter than an exponential fit of the data gives. Near a simple zero of a complex field, |∇φ| = (b/a)/d along one axis: a power law, whose apparent exponential length follows the fit window. Refitting the points read from Fig. 4h (natural log assumed), the light cut is described better by d^−1.1 (rms 0.10) than by an exponential (rms 0.31), and its d0 moves from 0.31 to 0.79 nm with the window. No d0, window or uncertainty is reported. The dashed curve in Fig. 4h is, by its caption, the model calculation, but no other ratio or goodness of fit is shown against the data. In the model only π(tSO/t0)² times the spin asymmetry and a Bessel-function factor enters. A two-dimensional fit of the core anisotropy with an independently known polarization would be needed.

![Values read from Fig. 4h with exponential and power-law fits](figures/fig4h_refit.png)

*What to look at. Points redrawn from values read off Fig. 4h of Sánchez-Barquilla et al., arXiv:2609.13398v1 (reading uncertainty about ±0.05 in log units), assuming natural logarithm; fitted curves added by the reviewer.*

### 3.2 Major

#### I-3: Robustness and location of the windings are not demonstrated (B-02, B-03)

No amplitude map or noise threshold is given although each dislocation must be an amplitude zero. The set of windings changes with filter radius (ED10); many marked points lie at image edges (ED4, ED5). "Systematically within charge puddles" has no count or random-position comparison and rests on one field of view per magnetic field.

#### I-4: The defects are not identified as Eu interstitials (A-02)

The identification is from bright contrast. Vacancies, Sn from the flux, other dopants or adsorbates are not excluded.

#### I-5: The model needs an unstated spin polarization (C-03)

Eq. 16 is a difference between spin channels. The Eu 4f moment could provide the asymmetry, but the paper does not say so. With a time-reversal symmetric impurity and the spin-independent band Green's function of Eq. 11 it vanishes, and so do the dislocations. Parameters for Fig. 4c,d are incomplete.

#### I-6: The band-topology argument does not exclude band-structure phase (A-05)

The absence of topological indices in a monolayer calculation (non-magnetic, with a remark that in-plane Eu spins give similar bands) does not exclude orbital or sublattice phase dislocations, which survive a gap in graphene theory.

#### I-7: The general route claimed is demonstrated only as a mapping (D-01)

Phase demodulation and real-space dislocations have precedents (refs. 15, 71). Access to spin-orbit scattering depends on I-1 and I-2.

## 4. Minor and cosmetic points

- The Eu termination rests on resemblance to one DFT image; the row period from Fig. 3a is about 12% above 0.78 nm (A-01).
- The 1.5 eV band shift reads as about 1.1 eV between lowest conduction bands; the cell is a periodic supercell (A-03).
- Q1D "at all bias voltages" is not quantified (B-01).
- At 14 T there are markedly fewer windings than "similar patterns" suggests (B-07).
- "tSO ∼ t0" is shown for one parameter set, not as a general requirement of the equations (C-08).
- The dislocation radius "∼2π/k" does not match Eq. 40; Eq. 39 lacks a factor 2 (C-04).
- Eq. 48 gives zero rotation at the dislocation radius (C-05).
- FFT scale bars in ED2 disagree with real-space scales; Fig. 4c–g lack scale bars; bias and field of 4e–h are unstated.
- TN is 9 K on p. 4 and 9.5 K on p. 15–16.
- π/0.44 nm is 7.14 nm−1, not 7.07; 127 × 0.707² = 63.5 meV, not 63.64.
- Ref. 29, as read in its preprint, does not treat Berry-phase dislocations; refs. 22 and 27 are duplicates; "Nye–Berry form" has no citation.
- SI §3 words "only accidental crossings" right after reporting two symmetry-enforced fourfold crossings.

## 6. References

Refs. 71, 73, 74 and 40 support their use in part; ref. 15 supports the method and also shows the topograph-based drift correction the paper does not report; ref. 28 (abstract) supports its use; ref. 29 (preprint) does not. Refs. 5 (0.77 eV gap) and 7 (56 meV activation gap) were checked in preprint and match the gap statements; ref. 9 (preprint) gives TN ≃ 9.2 K for its own antiferromagnetic sample and 9.5 K for earlier crystals. Most background references were not opened.

## 7. Methods

Sound: dense bias series, two magnetic fields, defect-free control, disclosed filter variation, analytic model written out. Gaps: acquisition settings, amplitude and noise analysis, topograph control, scale consistency, model parameters and spin symmetry, fit reporting, counts, and data not yet released (05_methods.md).

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. State the base of the logarithm and show d·|∇φ| against d for model and data; report the core anisotropy in place of d0.
2. A scalar-only, multi-orbital and multi-defect calculation processed like the data.
3. State what polarizes the impurity and test it (spin-polarized tip, or field-direction dependence).

Then: amplitude and signal-to-noise maps with edge exclusion; the same demodulation on the topograph; defect identification by simulated and measured spectra; singularity–defect distance statistics over several fields of view; corrected scale bars; raw data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: the defects are Eu interstitials | established in part |
| B-02: 2π phase dislocations around impurity sites | established in part |
| B-03: systematically within charge puddles | established in part |
| B-04: positions evolve with bias | established |
| C-01: scalar scattering keeps the phase single-valued | contradicted |
| C-02: spin-orbit scattering is the most likely mechanism | not established |
| C-03: the model reproduces dislocations | established in part |
| C-06: decay length proportional to tSO/t0 | contradicted |
| C-07: tSO/t0 ≈ 0.8 | not established |
| C-09: spin-orbit scattering is an important mechanism | not established |
| D-01: a route to scattering phase and spin-orbit physics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Eu 2×1 rows | 2 | Partially Supported | Minor | Medium |
| A-02 | Eu interstitials | 2 | Partially Supported | Major | High |
| A-03 | DFT band shift and metallization | 2 | Partially Supported | Minor | Medium |
| A-04 | Low empty-state DOS | 1 | Supported | none | Medium |
| A-05 | No topological features | 2 | Partially Supported | Major | Medium |
| B-01 | Q1D at all bias | 1 | Partially Supported | Minor | Medium |
| B-02 | 2π dislocations | 2 | Partially Supported | Major | Medium |
| B-03 | Systematic in puddles | 2 | Partially Supported | Major | High |
| B-04 | Bias evolution | 2 | Supported | none | Medium |
| B-05 | Defect-free control | 1 | Supported | none | Medium |
| B-06 | Filter dependence | 2 | Supported | none | High |
| B-07 | Similar under field | 1 | Partially Supported | Minor | High |
| C-01 | Scalar keeps phase single-valued | 3 | Contradicted | Critical | High |
| C-02 | Spin-orbit most likely | 3 | Unsupported | Critical | High |
| C-03 | Model reproduces dislocations | 2 | Partially Supported | Major | High |
| C-04 | Radius 2π/k | 2 | Partially Supported | Minor | High |
| C-05 | Rotation by extended impurity | 2 | Partially Supported | Minor | Medium |
| C-06 | d0 ∝ tSO/t0 | 3 | Contradicted | Critical | High |
| C-07 | tSO/t0 ≈ 0.8 | 3 | Unsupported | Critical | High |
| C-08 | Requires tSO ∼ t0 | 3 | Partially Supported | Minor | Medium |
| C-09 | Spin-orbit important | 3 | Unsupported | Critical | High |
| D-01 | Route to phase and spin-orbit | 3 | Partially Supported | Major | Medium |
| D-02 | Generality of demodulation | 1 | Supported | none | High |
| D-03 | Multifractal width | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dutreix et al. 2019, Nature (preprint) | full_text | confirmed |
| C-002 | Nye and Berry 1974 | abstract | confirmed |
| C-003 | Zhang et al. 2021 (preprint) | full_text | confirmed |
| C-004 | Kohsaka et al. 2017 (preprint) | full_text | confirmed |
| C-005 | Lawler et al. 2010 (preprint) | full_text | confirmed |
| C-006 | Valadkhani et al. 2023 (preprint) | full_text | confirmed |
| C-007 | González-Herrero et al. 2016 (preprint) | full_text | confirmed |
| C-008 | Dutreix et al. 2021, C. R. Physique | abstract | confirmed |
| C-009 | Santos-Cottin et al. 2023 (preprint) | full_text | confirmed |
| C-010 | Shi et al. 2024 (preprint) | full_text | confirmed |
| C-011 | Jo et al. 2020 (preprint) | full_text | confirmed |
| C-012 | Hÿtch et al. 1998 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data were available; amplitude, noise and fit questions could not be tested on the measurements. Values from figures were read from rendered images, and the Fourier estimates from them carry roughly 10–20% scale uncertainty.
- The Supplementary Video named in Figs. S5, S6 was not supplied.
- Sources read as preprints: refs. 5, 7, 9, 15, 29, 40, 71, 73, 74. Ref. 28 and Nye and Berry: abstract only. Hÿtch et al.: record only.
- The natural-log reading of Fig. 4h is an assumption; with base 10 the fitted lengths are about 2.3 times shorter, and the power law still fits better but with an exponent of 2.5–3.3 rather than about 1.
- The DFT calculations were not reproduced.
- Most background references were not opened or record-checked.
