# Review of "Terahertz second harmonic generation by transient thermoelectric currents in centrosymmetric Cd3As2"

| | |
|---|---|
| Paper | arXiv:2612.04011v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second-harmonic emission at 1.4 THz from a Cd3As2 film pumped at 0.7 THz, attributes it to thermoelectric currents driven by a thickness gradient, and reports a Nernst contribution in a magnetic field. The emission itself is well shown, with a substrate control, a sublinear intensity dependence and a phase step under rotation. The attribution is weaker than stated. The published field-dependence curves contain two constant offsets that are not in the paper's equations (found in its own data deposit), and with such offsets free the ordinary Nernst coefficient cannot be determined, and the extra term assigned to the anomalous Nernst effect is not uniquely identified. The conclusion that THz pumping is more than ten times as efficient as infrared pumping runs opposite to the only comparison in the text. Both can be checked from the paper and its deposit.

**In plain language.** A thin crystal film was shone on with far-infrared light and gave back light at twice the frequency, which its crystal structure alone should not allow. That part looks sound. The explanation in terms of heat-driven currents is plausible but not proven, and one of the named effects is not actually shown by the data. One closing statement appears to be the wrong way round, and nothing in the main text shows it.

## 2. What the paper establishes

- The film emits a second harmonic and the mica substrate does not (B-01). The crystal is centrosymmetric (A-01), so something other than bulk symmetry is involved.
- The second harmonic hardly changes between linear and 0.77-ellipticity pumping, while the third harmonic drops several-fold (B-02, B-03).
- It grows sublinearly with pump intensity (B-04). Its phase shows two regions under rotation while the third harmonic does not (B-07, B-08).
- No threefold surface-like pattern dominates (B-10).
- A magnetic field creates a y-polarized component that reverses with the field (E-02).
- The quoted penetration depth and cooling time are in order (A-02, C-07).
- The data and plotting scripts are openly deposited, which made several checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The Nernst contribution is not established by the fit (F-03)

The abstract says the Nernst effect "significantly contributes". The evidence is the fit in Fig. 3a. With n = N/S, the field-even factor in Eqs. 8 is n/µ + (1 − n/µ)/(1 + µ²B²) and the field-odd part is proportional to B/(1 + µ²B²) for any n. The published fit has free constant offsets (I-3), which absorb n/µ: a refit of the deposited points gives the same χ² (10.6, 36 points) with N free and with N = 0.

The authors could reply that the anomalous Nernst term S^a tanh(B/B0), which is in Eqs. 8, is needed. It does help: removing it raises χ² to 20 with offsets and from 53 to 64 without, and removing every Nernst term without offsets gives 96. But the form is not selected by the data. A different second field-odd function fits as well (9.4), a two-channel Hall rotation with no Nernst gives 16, and with offsets even a single-channel Seebeck and Hall fit is acceptable (20 for 31 degrees of freedom). The paper shows no fit without these terms and reports neither N nor S^a. A Nernst contribution is physically plausible (reference [32] reports a large one under infrared pumping), but these data do not establish it. An independent µ, N and S^a for this film would resolve it.

#### I-2: The THz-versus-infrared efficiency statement contradicts the body (D-02)

Page 4 evaluates "the difference in excitation efficiency in THz and IR ranges" by temperature gradients, finds the THz gradient about 0.05 times that of [32], and discusses causes of "such a large difference". The conclusion says THz efficiency "is shown to exceed that of IR pumping by more than an order of magnitude". The authors might mean yield per unit gradient (1/0.05 = 20), but that needs the emitted signals of the two experiments compared, which the main text never does; [32] measures neither a second harmonic nor THz pumping. Supplementary Notes 3 and 5 were not available and could define efficiency differently. A corrected statement, or both pumps measured on one film, would resolve it.

### 3.2 Major

#### I-3: The plotted curves are not Eqs. 8, and agreement depends on constants (E-04, E-05, F-04)

The Fig. 3 caption says the lines are fits "according to Eqs. 8a and 8b". The deposited script adds c_x = 0.455 and c_y = −0.070 (figure units). At zero field the x offset is 71% of the plotted curve. Neither is mentioned. The split is not unique: the x offset largely cancels the model's own high-field Nernst constant, so the net field-independent part is −0.04 in x and −0.41 in y. With the same parameters and no offsets, χ² rises from 16 to 101. A refit of Eqs. 8 alone follows the trend (χ² = 53 for 30 degrees of freedom, p ≈ 0.006, rough because n = 2). Eqs. 8 require J_x² + J_y² to be even in the field, while the data give 1.55 at +4 T and 0.31 at −4 T (2.5σ). The field sweep also ran from +10 T to −10 T with pump power falling by about a quarter, uncorrected, which is too small to explain the asymmetry. The model also does not reproduce the polarization independence, as the paper itself notes. What survives is qualitative compatibility with a field-rotated current.

![Fig. 3a data with the published curve, the same curve without its constant terms, and a refit of Eqs. 8 alone](figures/fig3a_constant_term.png)

*Compare the green line (as published) with the red dashed line (same parameters, constants removed), especially in x. Part of that x constant only cancels a constant inside the Nernst term, so the dotted refit is the fairer test. Redrawn from the data and fit parameters of Germanskiy et al., Zenodo 10.5281/zenodo.12582038 (CC BY 4.0), relating to Fig. 3a of arXiv:2612.04011; the dashed and dotted curves are this review's.*

#### I-4: Origin in a thickness-gradient Seebeck current is plausible, not isolated (F-01, F-02, C-05, F-05)

The sample-fixed, phase-reversing part of the signal points to an in-plane asymmetry of the film. No control isolates the thickness gradient: no uniform film, no second gradient, no beam-position scan. The transient model predicts a drive proportional to (1 − ε²)/(1 + ε²), about 0.26 at ellipticity 0.77, where Fig. 2c shows no drop. The model computes a local current and does not say how it maps to the detected field or describe the collection optics. The exponent n = 1.3 is read as a specific-heat law, which assumes temperature-independent S and σ; a degenerate-metal S ∝ T would give linear scaling. The mapped gradient (Fig. 1b) does lie within about 10° of x, where the zero-field signal mainly is, but the film's orientation in the field run is not stated and no quantitative comparison is made.

## 4. Minor and cosmetic points

- A-03: thickness map is relative; its 90 nm baseline and absorption coefficient are assumed.
- B-05: Fig. 2d bars are three times the stored standard deviation, not the standard deviation.
- B-06: sublinearity excludes only a perturbative surface χ(2).
- B-09: a field normal to the film gives no orientation-independent in-plane second harmonic at normal incidence, so the offered interface-field explanation of the asymmetry does not work as stated (24% of the angular power is orientation-independent). The paper offers it only as a possibility.
- C-02: a non-uniform beam on a uniform film gives local currents, but no net dipole for a beam inside the sample.
- C-03: the powers of αd are right; the link to the measured efficiency is not quantified.
- C-04, D-01: efficiency and gradient ratio are only in absent supplementary notes (Cannot Evaluate).
- C-06: reference [15] does not give a 10 fs thermalization time.
- D-03: carrier number under THz pumping is argued, not measured.
- E-01: x exceeds y by about two in the raw traces, not by the large factor of Fig. 3a.
- E-03: "nearly zero at −3 T" has no data point; traces near it are not small, and Fig. 3c amplitudes do not match Fig. 3a.
- E-06: µ and B0 have no uncertainties.
- F-06: the symmetry-probe outlook is untested.
- Not stated anywhere in the paper: measurement temperature (the deposit's run notes give 130 to 140 K for the field data).

## 6. References

[32] supports what it is cited for and offers no THz-efficiency support. [15] does not give a thermalization time of 10 fs (read as preprint). [54] supports the anomalous Nernst form but concerns far cleaner bulk crystals. [33], [39], [44] and [45] support their use. [33] favours a centrosymmetric space group but calls the question unresolved. [55] was read as an abstract only, which does not give the mobility, so that comparison is unverified. [30], [31], [40]-[42], [46]-[48] and [50] were not opened.

## 7. Methods

Sound: source and output filtering, substrate control, open data. Gaps: reduction of traces to signed amplitudes is not described; fit function differs from the printed equations; parameters are degenerate and lack uncertainties; field order is confounded with pump-power drift; no uniform-film or beam-scan control.

## 8. What would settle the open questions

1. Refit Fig. 3a without free offsets, or measure and justify the background, and report all parameters with covariance. (Resolves I-1 and I-3.)
2. Correct or demonstrate the THz/IR statement. (Resolves I-2.)
3. Publish the trace-to-amplitude script and plot both quadratures.
4. Repeat the field sweep with alternated order and power normalization.
5. Measure a uniform film, and scan the beam across the thickness map.
6. Measure ellipticity dependence up to circular polarization.
7. Measure µ and Nernst coefficient of this film independently.

Items 1 and 2 are the smallest set for the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: second harmonic from the film, not mica | established |
| F-01: thickness gradient enables SHG | established in part |
| F-02: Seebeck origin | established in part |
| F-03: Nernst contributes significantly | not established |
| F-04: simple model explains observations | established in part |
| D-02: THz beats IR tenfold | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Centrosymmetric host | 1 | Supported | none | Medium |
| A-02 | Penetration depth | 1 | Supported | none | Medium |
| A-03 | Thickness variation | 1 | Partially Supported | Minor | Medium |
| B-01 | SHG from the film, not mica | 1 | Supported | none | High |
| B-02 | No change with ellipticity | 1 | Supported | none | Medium |
| B-03 | THG ellipticity dependence | 1 | Supported | none | High |
| B-04 | Sublinear intensity scaling | 1 | Supported | none | High |
| B-05 | Error bars of Fig. 2d | 1 | Contradicted | Minor | High |
| B-06 | Surface SHG excluded by scaling | 2 | Partially Supported | Minor | Medium |
| B-07 | THG isotropic | 1 | Supported | none | High |
| B-08 | Two phase regions | 2 | Supported | none | High |
| B-09 | Interface field explains the asymmetry | 2 | Unsupported | Minor | Medium |
| B-10 | No dominant surface threefold SHG | 2 | Supported | none | Medium |
| C-01 | Thickness term of Eq. 5 | 2 | Supported | none | Medium |
| C-02 | Beam asymmetry without a gradient | 2 | Partially Supported | Minor | Medium |
| C-03 | Scaling explains low efficiency | 2 | Partially Supported | Minor | Medium |
| C-04 | Conversion efficiency | 2 | Cannot Evaluate | Minor | High |
| C-05 | Exponent gives specific heat | 2 | Unsupported | Major | Medium |
| C-06 | Sub-cycle thermalization | 1 | Unsupported | Minor | High |
| C-07 | Cooling time | 1 | Supported | none | High |
| D-01 | Gradient ratio THz/IR | 2 | Cannot Evaluate | Minor | High |
| D-02 | THz beats IR tenfold | 3 | Contradicted | Critical | Medium |
| D-03 | Carrier constancy under THz | 1 | Partially Supported | Minor | Low |
| E-01 | Zero-field polarization | 1 | Partially Supported | Minor | Medium |
| E-02 | y component changes sign | 2 | Supported | none | Medium |
| E-03 | x nearly zero at −3 T | 2 | Unsupported | Minor | Medium |
| E-04 | Curves are Eqs. 8 | 1 | Contradicted | Major | High |
| E-05 | Agreement shows thermoelectric origin | 2 | Partially Supported | Major | Medium |
| E-06 | µ and B0 comparable to literature | 2 | Partially Supported | Minor | Medium |
| F-01 | Thickness gradient enables SHG | 2 | Partially Supported | Major | Medium |
| F-02 | Seebeck origin | 2 | Partially Supported | Major | Medium |
| F-03 | Nernst contribution | 2 | Unsupported | Critical | Medium |
| F-04 | Model explains observations | 2 | Partially Supported | Major | High |
| F-05 | Polarization set by the gradient | 2 | Partially Supported | Major | Medium |
| F-06 | Symmetry-probe outlook | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lu et al., doi:10.1038/s41467-022-29168-w | full_text | confirmed |
| C-002 | Kovalev et al., doi:10.1038/s41467-020-16133-8 | full_text | confirmed |
| C-003 | Ali et al., doi:10.1021/ic403163d | full_text | confirmed |
| C-004 | Liang et al., doi:10.1103/PhysRevLett.118.136601 | full_text | confirmed |
| C-005 | Crassee et al., doi:10.1103/PhysRevMaterials.2.120302 | full_text | corrected |
| C-006 | Germanskiy et al., doi:10.1103/PhysRevB.106.L081127 | full_text | confirmed |
| C-007 | Lu et al., doi:10.1103/PhysRevB.95.024303 | full_text | confirmed |
| C-008 | Ouyang et al., doi:10.1002/adma.202311644 | full_text | confirmed |
| C-009 | Germanskiy et al., doi:10.5281/zenodo.12582038 | full_text | confirmed |
| C-010 | Goyal et al., doi:10.1063/1.5016866 | abstract | unverified |
| C-011 | Hou et al., doi:10.1103/PhysRevB.108.115416 | metadata | unverified |
| C-012 | Dai et al., doi:10.1002/adfm.202011011 | metadata | unverified |
| C-013 | Tom, doi:10.1103/PhysRevLett.51.1983 | metadata | unverified |
| C-014 | Takahashi et al., doi:10.1002/adom.201400009 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Methods and Notes 1-7 were not available.
- Sources read as preprints: [15], [54], [33], [39], [44], [45], and the crystal-structure study.
- [30], [31], [40]-[42], [46]-[48], [50] not opened; [55] abstract only (unverified).
- Collection optics are not described, so arguments about which part of the modelled current reaches the detector are conditional.
- The deposited pickle files were parsed without executing their code; how the Fig. 3a values were computed could not be reconstructed.
- Refits use unweighted-by-covariance least squares with the deposited n = 2 spreads; χ² probabilities are indicative.
- The electron-temperature estimate uses the deposit's pump parameters and ignores cooling.
