# Review of "Role of antisite disorder in dictating the Ising anisotropy and ferromagnetic ground state of NdGaSi"

| | |
|---|---|
| Paper | arXiv:2611.27334v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that random Ga/Si mixing in NdGaSi raises the average Nd site symmetry to D2d, gives a 97 % pure |±7/2⟩ crystal-field doublet, and so selects a collinear ferromagnet instead of NdAlSi's incommensurate order. The ferromagnetism along c below about 11 K is well supported. The crystal-field result and the mechanism are not. The most important reason: the paper's own fitted parameters allow at most about 2.50 µB per Nd along c, while its magnetization shows 2.9 µB and its neutron refinement 3.03 µB. Calculated from the same parameters, the mean-field ordering temperature is 3.5 K, not 11 K, and the plotted susceptibility curves need offsets the paper does not report.

**In plain language.** The material really is a magnet with its moments pointing along one crystal axis. The paper's explanation of why rests on a model of each magnetic atom's surroundings. That model, with the numbers given, predicts a weaker magnet than the one measured. So the explanation has not been shown.

## 2. What the paper establishes

- A-01: the average structure is I41/amd with mixed Ga/Si sites (medium confidence; the refinement is in the missing SI).
- A-03: D2d symmetry forbids m = ±2 operators (a symmetry fact).
- A-05: Nd is trivalent in both compounds.
- B-01, B-02, B-06, B-07: a k = 0 ferromagnet along c below about 11 K, with 2.9 µB easy-axis magnetization and neutron intensity rising below TC. Magnetometry, specific heat and neutron diffraction agree.
- C-04, C-13: the calculated entropy follows the data above TC, and the model doublet's charge cloud has the plotted shape.
- D-01, D-03, D-08: NdAlSi's mixed ground state as reported in the cited work, the perturbative account of admixture in the model, and the cited result on DMI.
- E-02: the quoted anomalous Hall conductivity of about 1730 Ω⁻¹cm⁻¹ is the total value in [46] (C-001).

## 3. Main problems

### 3.1 Critical

#### I-1: The crystal-field scheme does not describe NdGaSi's own data (C-01, C-10; with them the Major findings C-02, C-05, C-09, C-11)

Table IV reproduces Table V, but the doublet carries 2.46 µB (2.50 µB with the fitted molecular field at 9 T), against 2.9 µB (Fig. 1a) and 3.031 µB (Table II). A |±7/2⟩ doublet cannot exceed 2.55 µB, and a field along c does not mix in the |9/2⟩ level at 33 K. The same parameters order at 3.5 K in mean field, not 11 K. Fig. 4b's black curves differ from Table IV with Eq. 3 by nearly constant offsets of about +1.7e-3 (c) and −0.5e-3 (a) emu/mol, with no χ0 reported. In Fig. 4d the easy-axis curve falls 0.2 µB below the data at 9 T. At 2 K the model gives no step along a. The deficit is put down to the point-charge model, but the parameters were fitted and no point-charge calculation enters. The anisotropy ratio of 19 is a property of this doublet. **Resolves it:** inelastic neutron excitations and a refit that reproduces moment, TC and both susceptibilities, with all parameters stated.

#### I-2: The selection mechanism is argued, not shown (D-04, D-05, D-06)

A fixed-length c-axis moment can still order at finite q by alternating in sign; NdAlSi's low-temperature state is up-down-down along c. The preprint of [20] reports only 0.14(5) µB in plane (C-003), while its published abstract describes a helical order (C-002). The only comparison changes the element (Al to Ga) together with the order. [15] computes that alloying Al and Si in SmAlSi favours ferromagnetism through exchange, with a finite-q peak remaining (C-004), and [46] proposes RKKY exchange as the origin of NdGaSi's ferromagnetism (C-001). Neither route is excluded, and the paper itself says the exchange question is unresolved. **Resolves it:** exchange constants for NdGaSi, and a comparison that changes site order at fixed composition.

### 3.2 Major

#### I-3: Average symmetry is treated as local symmetry (A-02, D-02)

Individual Nd ions see particular Ga/Si cages, mostly without the S4 axis, so local m = ±2 terms are allowed. Site mixing producing a distribution of crystal-field parameters is documented in another material (C-008). D2d was imposed on the fit, which therefore cannot confirm it.

#### I-4: EXAFS does not show a narrow distance distribution (A-06, A-07)

The quoted 0.045 Å spread is below the roughly 0.2 Å resolution of a 2-10 Å⁻¹ window, and the σ² values imply rms widths of 0.10-0.14 Å. No split Ga/Si model is tried. XAS supports more local spread than in NdAlSi; the average structure rests on diffraction.

#### I-5: The two compounds do not differ only in ordering (A-08)

Ordering is the main difference, but the element differs too, and Table III shows different distances. The pair is therefore not a one-variable test.

## 4. Minor and cosmetic points

- A-04, C-07, C-08: cannot be evaluated (SI or θ values missing).
- B-03: Fig. 1a shows a kink near 5.3 T in the NdAlSi hard-axis curve the text calls featureless.
- B-04, B-05: the 7.9 T step is not shown to be first order, and does not by itself measure a barrier.
- B-08, B-09, B-10: no model comparison, no moment uncertainty, in-plane moment fixed by symmetry.
- C-03, C-06, C-12: phonon subtraction goes negative above about 90 K; B6 terms set to zero untested.
- D-07, D-09: centrosymmetry removes only uniform DMI; excluding DMI does not single out the CEF.
- E-01: [15] finds PrAlSi ferromagnetic even without anisotropy.
- E-03: [37] is a quantitative CEF analysis, not only qualitative (C-006).
- E-04, E-05: extrapolation and novelty statements.
- Cosmetic: Fig. 3b's k axis is labelled "Energy (keV)".

## 6. References

[50] supports the NdAlSi numbers. [46] supports the structure, the magnetization and the total Hall value. [15] supports the DMI statements; the paper words its PrAlSi result inaccurately and does not mention its alloy calculation, an exchange-based alternative. [20] supports the ordering vectors; its preprint and published descriptions differ. [37] is described as qualitative but is not. [36] could not be read.

## 7. Methods

Sound: k = 0 determination, magnetization anisotropy, trivalency from XANES, low-temperature specific heat. Gaps: CEF fit validation and unreported parameters; EXAFS resolution; average-structure treatment of disorder; no uncertainties on fitted values; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Inelastic neutron scattering on NdGaSi for level energies and line widths.
2. A released refit (all parameters including χ0 and B6) reproducing the 2 K moment, TC and Fig. 4.
3. First-principles J(q) for NdGaSi with disorder, or a composition or order series separating Ga chemistry from site order.

Then: split-shell, temperature-dependent EXAFS; refinement statistics for all magnetic models; the SI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: disorder gives I41/amd | established |
| A-02: D2d site symmetry | established in part |
| A-03: D2d forbids m = ±2 | established |
| A-07: XAS establishes disorder | established in part |
| B-01: collinear Ising ferromagnet | established |
| C-01: 97 % pure ground state | contradicted |
| C-10: scheme accounts for moment and jump | contradicted (easy axis and most of the moment follow) |
| D-01: NdAlSi strongly mixed | established |
| D-04: purity makes the moment rigid | not established |
| D-05: selects the ferromagnet | not established |
| D-06: disorder selects ground states | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | average structure | 2 | Supported | none | Medium |
| A-02 | D2d site symmetry | 2 | Partially Supported | Major | High |
| A-03 | D2d forbids m = ±2 | 1 | Supported | none | High |
| A-04 | ordered model rejected | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Nd valence | 1 | Supported | none | High |
| A-06 | narrow distance distribution | 2 | Unsupported | Major | Medium |
| A-07 | XAS establishes disorder | 2 | Partially Supported | Major | Medium |
| A-08 | only structural difference | 2 | Partially Supported | Major | High |
| B-01 | collinear Ising ferromagnet | 2 | Supported | none | High |
| B-02 | easy-axis saturation | 1 | Supported | none | High |
| B-03 | NdAlSi hard axis | 1 | Contradicted | Minor | Medium |
| B-04 | first-order transition | 2 | Partially Supported | Minor | Medium |
| B-05 | Bc measures barrier | 2 | Partially Supported | Minor | Medium |
| B-06 | k = 0 | 1 | Supported | none | Medium |
| B-07 | magnetic intensity onset | 1 | Supported | none | High |
| B-08 | best magnetic model | 2 | Unsupported | Minor | Medium |
| B-09 | ordered moment | 2 | Partially Supported | Minor | Medium |
| B-10 | no canting | 2 | Partially Supported | Minor | High |
| C-01 | 97 % pure ground state | 2 | Contradicted | Critical | High |
| C-02 | susceptibility fit | 2 | Contradicted | Major | High |
| C-03 | specific-heat agreement | 1 | Partially Supported | Minor | Medium |
| C-04 | entropy agreement | 1 | Supported | none | Medium |
| C-05 | 15 K magnetization check | 2 | Contradicted | Major | High |
| C-06 | all levels within 90 K | 1 | Partially Supported | Minor | Medium |
| C-07 | B20 from Curie-Weiss | 1 | Cannot Evaluate | Minor | Medium |
| C-08 | second-crystal fit | 1 | Cannot Evaluate | Minor | Low |
| C-09 | anisotropy ratio | 2 | Partially Supported | Major | High |
| C-10 | accounts for moment and jump | 2 | Contradicted | Critical | High |
| C-11 | point-charge explanation | 2 | Contradicted | Major | High |
| C-12 | better constrained fit | 1 | Partially Supported | Minor | Medium |
| C-13 | charge-cloud shape | 1 | Supported | none | Medium |
| D-01 | NdAlSi mixed ground state | 1 | Supported | none | High |
| D-02 | fit confirms D2d | 2 | Unsupported | Major | High |
| D-03 | mixing from connectivity | 1 | Supported | none | High |
| D-04 | rigid ordered moment | 3 | Unsupported | Critical | High |
| D-05 | selects the ferromagnet | 3 | Unsupported | Critical | High |
| D-06 | disorder as a handle | 3 | Unsupported | Critical | High |
| D-07 | DMI absent | 2 | Partially Supported | Minor | Medium |
| D-08 | DMI sets only chirality | 1 | Supported | none | High |
| D-09 | difference not due to DMI | 2 | Partially Supported | Minor | Medium |
| E-01 | CEF decides FM or helix | 1 | Partially Supported | Minor | High |
| E-02 | Hall conductivity value | 1 | Supported | none | Medium |
| E-03 | only qualitative CEF work | 1 | Contradicted | Minor | High |
| E-04 | extension to other families | 2 | Unsupported | Minor | Medium |
| E-05 | little explored | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [46] Saraswati et al. (preprint) | full_text | corrected |
| C-002 | [20] Gaudet et al., published | abstract | confirmed |
| C-003 | [20] preprint arXiv:2012.12970v1 | full_text | confirmed |
| C-004 | [15] Bouaziz et al. (preprint) | full_text | corrected |
| C-005 | [50] Yang et al. (preprint) | full_text | confirmed |
| C-006 | [37] Ram et al. (preprint) | full_text | corrected |
| C-007 | [32] Wang et al. (preprint) | full_text | confirmed |
| C-008 | Li et al., YbMgGaO4 | abstract | confirmed |
| C-009 | Earlier NdGaSi preprint arXiv:2409.06250 | full_text | confirmed |
| C-010 | [36] Darone et al. | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary information was not attached and was not obtained.
- [36], [47], [88] and the background references were not read.
- Preprint versions of [46], [15], [50], [37], [32] were read, not the published ones.
- The EXAFS criteria rest on Fourier limits; no benchmark source was opened.
- The CEF recalculation is this review's own, from printed parameters with three decimals; the authors' code was not available. Plot readings carry the stated uncertainties.
- Raw data were not available.
