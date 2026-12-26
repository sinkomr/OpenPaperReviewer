# Review of "Temperature Evolution of Magnon-Polarons in the van der Waals Antiferromagnet FePS3"

| | |
|---|---|
| Paper | arXiv:2610.40968, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures magneto-Raman spectra of FePS3 from 4 to 125 K up to 9 T and fits a magnon–magnon–phonon model. The avoided crossing seen at 75 K, the magnon softening and the low-temperature coupling of about 2.7 cm−1 hold. The central new result, a decrease of the coupling with temperature, appears within the authors' model and is reproduced by this review's refit of the published maps, including with linewidths. It carries no uncertainties, and its shape changes if the neighbouring P1 and P2 phonons are included. The main reason for caution is this dependence on model choices that the paper does not test.

**In plain language.** Heating this magnet moves a spin wave closer in energy to a lattice vibration, so a smaller magnetic field brings them into resonance. That part is solid. The paper also says the two interact more weakly when warm. That may be true, but the evidence so far depends on how the data are modelled.

## 2. What the paper establishes

- Magnon softening with nearly constant P3 energy (A-04, A-05), and loss of resolvable branches above 85 K (A-06).
- A directly observed avoided crossing at 75 K (B-01), with the model numbers there reproducible (B-04).
- A low-temperature coupling consistent with independent work (D-01).
- Magnon softening that a simple power law does not describe, and empirical tanh fits that do (D-04, D-05, D-06).
- The magnetisation explanation, where offered only as a possibility (E-01).
- Methods done well: a dense temperature series with full field maps, including maps above the range used for fitting.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Temperature dependence of λ (D-02, D-03)

No uncertainties are given for λ. This review's refit of the published color maps (not raw data) gives 2.84 ± 0.24, 2.68 ± 0.06, 2.40 ± 0.05, 2.17 ± 0.09 and 1.98 ± 0.31 cm−1 at 4, 50, 75, 80 and 85 K, so the drop is reproducible inside the model. Adding linewidths gives 2.85, 2.70, 2.52, 2.28, 1.99: the step from 50 to 75 K is smaller, the overall drop is not. Holding P1 and P2 couplings at low-temperature literature values gives 2.53, 2.20, 2.47, 2.16, 2.02: the values are no longer monotonic, though they still end lower, and 50 and 75 K fit less well. A later preprint finds the coupling flat to about 70 K and lower at 80–90 K [C-005]. λ and the magnon energy fall by about 18% and 6%, as p. 6 notes qualitatively, so "similar trend" holds at most for the shape, which depends on the model; a shared two-parameter formula does not show a shared origin (E-04). Resolution: fits with damping and all coupled phonons, with uncertainties, on data reaching the crossing; then comparison with measured M(T).

#### I-2: Crossing field and resolution at 80–85 K (B-02, B-05)

13 T at 4 K is an extrapolation beyond 9 T; p. 3 says the crossing is out of range there, the abstract does not. At 85 K the spectra near 6 T show one broad peak (Fig. 3), and linewidths exceed 2λ. The later preprint places the minimum separation near 7.5 T at 80 K and 7.0 T at 90 K [C-005]. The abstract and conclusion should say the values are model-derived and that the split is resolved up to about 75 K, marginally at 80 K.

## 4. Minor and cosmetic points

- The Introduction says the model reproduces the zero-field splitting and its temperature evolution, but the components are unresolved here and no measurement is compared. The 4 K value does match an earlier measurement of about 1 cm−1 [C-001] (C-04).
- The results section says the similarity of the trends suggests a magnetisation origin; the abstract and conclusion correctly call it a possibility needing theory (E-04).
- Fig. 5b has Δ1 = Δ2 exactly, as in a 3×3 rotating-wave model; Eq. 1 with the G block gives values differing by about 0.1 cm−1 (C-01).
- The 124 T spin-flop estimate conflicts with measured transitions near 38 T [C-004]; lab-field conclusions are unaffected (B-07).
- The growth of mode repulsion is a fit output, not visible in raw positions (C-05).
- 30 and 70 K spectra are not shown, and the 85 K fit is poorer (C-03).
- The heating check is not shown and is insensitive at low temperature (A-02); 0.5 cm−1 per pixel is not a resolution (A-01).
- The 13.5 T literature value could not be checked (B-03).
- The dynamics recommendation inherits I-1 for the coupling part (E-03).
- P1 and P2 are omitted from the model without discussion.

## 6. References

[12], [21], [36] support their use. [14] supports the model form in part, since it couples three phonons. [13] was read only as an abstract. Wildes et al. (not cited) contradicts the 124 T estimate; its 2026 erratum was not opened [C-009]. [20] supports a low-temperature crossing near 13 T [C-011]. References [5], [24], [25] were not read.

## 7. Methods

The field and temperature design is sound. Peak extraction, linewidths, uncertainties, parameter correlations and data availability are missing. The model is physically motivated and fits well up to 75 K.

## 8. What would settle the open questions

1. (Smallest set for I-1) Fit raw spectra at all temperatures with a damped model including P1, P2 and P3, and quote covariance.
2. Measure to 14 T or more so the crossing is observed at every temperature.
3. Compare λ(T)/λ(4 K) with measured M(T) and a microscopic calculation.
4. Higher-resolution low-field spectra for the zero-field splitting.
5. Deposit spectra and code; show a power series and a second flake.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: avoided crossing | established |
| B-02: crossing field 13 T to 5.6 T | established in part |
| B-05: branches traced up to 85 K | established in part |
| D-01: λ ≈ 2.7 cm−1 at low T | established |
| D-02: λ decreases significantly | established in part |
| D-03: trend similar to magnon softening | established in part |
| E-01: reduced sublattice magnetisation as a possibility | established |

For E-01, "established" means only that it may be an explanation, as the conclusion words it; it is not shown to be the cause.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dispersion quoted as resolution | 1 | Partially Supported | Minor | Medium |
| A-02 | anti-Stokes heating check | 1 | Unsupported | Minor | Medium |
| A-03 | broad resonance and zone folding | 1 | Supported | none | Medium |
| A-04 | magnon softening | 1 | Supported | none | High |
| A-05 | phonon energy nearly constant | 1 | Supported | none | High |
| A-06 | magnon unresolved above 85 K | 1 | Supported | none | High |
| B-01 | avoided crossing observed | 1 | Supported | none | High |
| B-02 | crossing field from 13 T to 5.6 T | 2 | Partially Supported | Major | High |
| B-03 | 13.5 T reported previously | 1 | Cannot Evaluate | Cosmetic | Low |
| B-04 | minimum separation and 2λ | 1 | Supported | none | High |
| B-05 | branches resolved and traced to 85 K | 1 | Partially Supported | Major | Medium |
| B-06 | field does not change order | 1 | Supported | none | High |
| B-07 | spin-flop near 124 T | 1 | Contradicted | Minor | Medium |
| C-01 | Bogoliubov diagonalisation versus Fig. 5b | 1 | Contradicted | Minor | Medium |
| C-02 | symmetric mode couples | 1 | Supported | none | High |
| C-03 | model reproduces the data | 1 | Partially Supported | Minor | Medium |
| C-04 | zero-field splitting reproduced | 2 | Unsupported | Minor | High |
| C-05 | enhanced repulsion seen in data | 1 | Partially Supported | Minor | Medium |
| D-01 | λ ≈ 2.7 cm−1 at low T | 1 | Supported | none | High |
| D-02 | λ decreases significantly with temperature | 2 | Partially Supported | Major | Medium |
| D-03 | trend similar to magnon softening | 2 | Partially Supported | Major | High |
| D-04 | power law fails | 1 | Supported | none | High |
| D-05 | Eq. 3 fits the magnon | 1 | Supported | none | High |
| D-06 | Eq. 3 fits λ | 1 | Supported | none | High |
| D-07 | E0P3 and g nearly constant | 1 | Supported | none | High |
| E-01 | sublattice magnetisation as a possibility | 2 | Supported | none | Medium |
| E-02 | prior work mostly at low T | 1 | Supported | none | Medium |
| E-03 | T dependence matters for dynamics | 1 | Partially Supported | Minor | Medium |
| E-04 | similarity suggests magnetisation origin | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vaclavkova et al. | full_text | confirmed |
| C-002 | Pawbake et al. | full_text | confirmed |
| C-003 | Panda et al. | full_text | confirmed |
| C-004 | Wildes et al. | full_text | confirmed |
| C-005 | Zhang et al. | full_text | confirmed |
| C-006 | McCreary et al. | full_text | confirmed |
| C-007 | Lee et al. | full_text | confirmed |
| C-008 | Liu et al. | abstract | confirmed |
| C-009 | Wildes et al., erratum | metadata | unverified |
| C-010 | Törmä and Barnes | full_text | confirmed |
| C-011 | Q. Zhang et al. | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; the reanalysis uses a digitised, interpolated color map and its errors are statistical only.
- Liu et al. read only as an abstract (publisher repository host blocked).
- References [5], [24], [25] and most background references were not read; record lookups for [17], [25] failed.
- The erratum to Wildes et al. could not be opened (publisher returned 403), so citation verification is partial and B-07 has Medium confidence.
- The reanalysis fits the 3×3 form of the model, seeded near the paper's parameters; its P1/P2 test holds literature couplings fixed.
- Number of flakes, peak-extraction method and fit weighting are not stated in the paper.
