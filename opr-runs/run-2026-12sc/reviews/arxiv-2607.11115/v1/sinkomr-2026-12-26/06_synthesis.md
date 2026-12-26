# Review of "Strain-Tuned Nodal Superconductivity in the Charge-Ordered Kagome Metal CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2607.11115v1 (published as Phys. Rev. Lett. 137, 096003; published version not opened) |
| Notices on the paper | none found (arXiv listing and Crossref, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper applies uniaxial strain to one CsV3Sb5 crystal and follows superconductivity with ac susceptibility and 121Sb NQR. The data show that tension raises the superconducting onset from 3.0 to 3.6 K, that the coherence peak is lost by +0.68%, and that at a nominal +0.90% the relaxation falls from 3.6 K without a peak and changes slope near 3.0 K. They do not show a nodal gap, the headline of the title. The measurements stop at 1.6 K (0.44 Tc) with no settled power law, and in the reviewer's re-fit of the paper's model (with an assumed gap temperature dependence and broadening) two gaps with no nodes describe the data about as well as s + d (χ² 12.0 and 11.4 on 13 points). The further picture of two degenerate states of different symmetry that split under strain rests on this and on one strain value. Strain inhomogeneity is not excluded, and no measurement follows the CDW transition.

**In plain language.** The authors stretched a crystal and saw superconductivity begin at a higher temperature. The size of that rise is mostly in where superconductivity first appears; the middle of the magnetic transition moves much less. The data do not tell what kind of superconducting gap appears, so the claims about its special symmetry are not established.

## 2. What the paper establishes

- Tensile strain raises Tc (B-02, F-10). Onset Tc, followed finely against strain in both directions, rises from 3.0 K to 3.6 K at +0.90% and falls slightly under compression (B-01), with the transition broadening under tension (B-03). This agrees with earlier resistivity work (B-04). The quoted size is an onset value (section 4).
- NQR frequencies at 3.8 K and normal-state 1/T1T between about 4 and 6.5 K do not change with the applied strain (C-01, C-03).
- A coherence peak in 1/T1T at zero strain (D-01), unchanged by −0.46% compression (D-02), weakened or gone under tension (D-03); at +0.90% no peak below 3.6 K (D-05). These are the most informative results.
- The spectra show no change below Tc at +0.90%, offering no support for a static pair density wave, as the paper words it (F-06).
- Method strengths: in-situ strain tuning in an NQR coil, raw susceptibility traces overlaid at many strains, and dense T1 points through the transition with error bars. The T1 analysis is standard (A-04), and the ambient-pressure literature values are quoted correctly (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: A nodal gap is not shown (D-08)

The evidence is the missing coherence peak below 3.6 K, a "power-law-like" fall and an s + d fit. Between 3.6 and 3.0 K the slope d ln(1/T1)/d ln T is 2.5, and between 2.0 and 1.6 K it is 3.8. Ref. [19], the source of the model, identifies line nodes from a T³ law below about 0.4 Tc [C-001], lower than any point here. A highly anisotropic nodeless gap can remove the peak, as the paper says on p. 4. In the reviewer's re-fit, s + s (no nodes) and s + nodeless anisotropic fit nearly as well as s + nodal (χ² 12.0, 12.5, 11.4), and the near-tie survives two other modelling choices. The nodeless fits have a small peak (about 4%) near 3.55 K, which falls between data points and within the error bars. The authors can point to the nodal component reported at ambient pressure [C-001], but that does not fix the gap of the new upper state. The gap functions below Tc are therefore undetermined. What stands is D-05: relaxation falls from 3.6 K without a peak. T1 well below 0.4 Tc under strain, or another node-sensitive probe, would settle it.

![1/T1T at +0.90% with the printed curve and two re-fits](figures/refit_090.png)

*What to look at: the nodal (orange) and node-free (green dashed) re-fits stay close over the data, differing most in the node-free fit's small peak just below 3.6 K, and the printed curve (blue) rises above the points at 2.6 and 2.8 K. Data points and blue curve are redrawn from the vector content of Figs. 2b and 4 of Takeuchi et al., arXiv:2607.11115v1; the two other curves are the reviewer's calculation (05_methods, Topic 3).*

#### I-2: Degenerate states of different symmetry that split under strain are not shown (F-01, F-02, F-04)

No splitting is followed as strain changes: the two temperature scales are analysed at +0.90% only. In Fig. 5 the Tc2 line has one point under tension, and the line-nodal boundary is extended into compression, where no second transition was observed (F-04). That the s-wave state is insensitive to strain (F-02) is seen under compression but rests on one assigned temperature under tension; the two gap ratios the paper quotes for it (4.0 from Ref. [19], 2.81 here) come from different analyses. The symmetry assignment depends on I-1. Two thermodynamic anomalies tracked continuously from zero strain, with a symmetry-sensitive probe, would test the picture.

### 3.2 Major

#### I-3: The second transition and its coherence peak (D-06, D-07, D-09)

"1/T1 shows a distinct coherence peak" is contradicted by Fig. 4: 1/T1 is 1.64 s⁻¹ at 3.0 K, 1.64 at 2.8 K, 1.57 at 2.6 K. In 1/T1T there is a local maximum of 0.619 at 2.4 K against 0.547 at 3.0 K, still 13% below the normal value. With the plotted bars this rise is 1.3σ, and six points from 2.2 to 3.15 K fit a constant (χ² 2.5). The bars may overstate random error, since normal-state points scatter by only 0.005. The printed curve predicts a larger peak and misses by 3.4σ and 3.9σ. A single gap with one Tc fits much worse (χ² 59 or more) than two components, so a second temperature scale is favoured. Whether it is a second transition of the same volume or a region of different strain is open, so "unambiguously demonstrates" is too strong. Heat capacity or thermal expansion under strain, or a repeat on a second crystal, would decide.

#### I-4: The fit parameters and what is drawn from them (E-02, E-03, E-04, E-05)

The parameters have no uncertainties and the model's gap temperature dependence and d-wave broadening are not stated. The reviewer's optimisation finds a much lower χ² (about 11) than the printed curve (33), at w about 0.4–0.5 and 2Δd/kBTc about 6–6.6, although 7.95 is still acceptable if the other parameters are refitted (13.8). The "evolution" from 1.26 to 7.95 compares another study's ambient fit, whose nodal part is seen only below 0.4 Tc [C-001], with a fit that stops near 0.5 Tc; this paper does not fit its own zero-strain data. The conclusion that the d-channel pairing interaction is strengthened therefore does not follow. The multi-gap statement stands on prior work [C-001, C-007]; its nodal part is not an independent result here.

#### I-5: Strain in the crystal is not established (A-02)

The capacitor measures the cell gap. No transfer factor, uncertainty or homogeneity test is given, and a 1.00 mm crystal across a 1.00 mm gap leaves the glued overlap unexplained. Ref. [35] estimated a factor 0.9 for its own mounting [C-002]. Quoted strains are nominal, and a spread of strain would affect I-3 and the size of the onset rise.

#### I-6: "The CDW remains unchanged" goes beyond the measurement (C-04, C-05, C-06)

What is shown is unchanged NQR frequencies and Sb(2) widths at 3.8 K and unchanged Sb-site 1/T1T at a few kelvin. The CDW transition is at 94 K and is not measured in the main text. Ref. [35] finds T_CDW falling by about 10% over a similar strain range and attributes the Tc change to it [C-002]; Ref. [39] finds the CDW gap changing threefold [C-004]. Independence of superconductivity from charge order needs T_CDW and Tc on the same crystal under verified strain.

#### I-7: The argument against a chiral state (F-05)

Uniaxial stress applies a symmetric strain component as well as the symmetry-breaking one. A linear symmetric response [C-002] can hide the cusp expected from a split two-component state. The absence of a minimum at zero strain bounds the splitting term but does not exclude the state.

#### I-8: The V–V bond mechanism is not established (F-08)

The paper infers from direction independence that V–V bond modulation tunes the M-point states. Refs. [35] and [36] assign the strain response of Tc to the c axis [C-002, C-003], which explains direction independence through Poisson contraction. Ref. [42] (preprint version), which the paper cites in this passage, studies c-axis strain acting on apical Sb bonds, finds the saddle points below EF nearly unchanged and proposes fully gapped s-type states [C-005]. The inference is the authors' own and no measurement separates the two routes.

## 4. Minor and cosmetic points

- B-02, F-10 (supported, with a caveat): read from Fig. 1, from 0 to +0.68% the onset moves 0.47 K but the 50% point only 0.11 K (2.28 to 2.39 K); no +0.90% trace is shown. Midpoint values should be quoted beside onsets.
- A-01: the capacitance loop shows reversible cell motion, not an elastic crystal.
- A-03: the narrowing of one Sb(1) line is consistent with detwinning but not proof.
- B-05: the cuprate comparison holds for Bi2201 at 13 T.
- B-06: the tension–compression "asymmetry" needs no special explanation; the midpoint is nearly antisymmetric.
- B-07, C-02: rest on the supplement, which was not available.
- C-07: the explanation of the earlier T_CDW shift is untested.
- D-04: curvature alone does not show a nodeless component.
- F-03: inhomogeneity explains the broadening at least as well.
- F-07: the vHs values quoted (−80 to −40 meV) differ from the preprint figure of Ref. [39] (about −74 to −48 meV over ±0.6%).
- F-09: enhanced inter-valley scattering is speculation on an unestablished premise.
- "d-wave volume fraction" is a density-of-states weight in the model used.
- Ref. [37] is a placeholder URL; no data statement; onset criterion not stated; zero-strain onset (3.0 K) differs from the ∼2.5 K quoted on p. 1 without comment.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Ref. [19] supports the values quoted from it, but its nodal evidence lies at temperatures not reached here (C-001). Ref. [35] supports the Tc rise (50% resistive criterion); the paper calls its T_CDW change slight and omits its mechanism (C-002). Ref. [36], abstract only, supports strain tuning along two directions and a c-axis origin (C-003). Ref. [39] supports the direction of the vHs shift and reports a large CDW-gap change (C-004). Ref. [42] does not support the V–V bond account (C-005). Ref. [33] supports the cuprate statement in part (C-006). Ref. [27] supports the introduction's wording (C-007). Refs. [40], [41] and [43] were not opened; no verdict rests on them.

## 7. Methods

- Strain calibration: cell displacement measured; transfer and homogeneity not.
- Susceptibility: raw traces are helpful; onset-only reporting hides the smaller midpoint shift.
- Relaxation and model: good point density; recovery curves, heating test, fit uncertainties and nodeless alternatives missing.
- NQR spectra: precise at low temperature; not a measurement of T_CDW.
- One crystal; no data or code statement.

## 8. What would settle the open questions

The smallest set for the two Critical findings is items 1 and 2.

1. T1 at strain down to well below 0.4 Tc (dilution refrigerator, with a heating test), or another node-sensitive probe under strain.
2. T1 or a thermodynamic probe at several tensile strains from 0 to 0.9% to follow both temperature scales, on a second crystal.
3. A strain-transfer estimate and homogeneity check; ac-χ at +0.90% with midpoint values.
4. Release of recovery curves and fit code; fit uncertainties.
5. T_CDW against strain on the same mounting.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: tensile strain significantly enhances Tc | established |
| C-05: the CDW remains unchanged | established in part |
| C-06: superconductivity tuned independently of charge order | established in part |
| D-07: double transition with two gap symmetries | established in part |
| D-08: upper state has a nodal gap | not established |
| D-09: lower transition has a nodeless gap | established in part |
| F-01: degenerate states of different symmetry split by strain | not established |
| F-10: high tunability by uniaxial pressure | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Elastic, reversible strain confirmed in situ | 1 | Partially Supported | Minor | High |
| A-02 | +0.90% faithfully transferred to the crystal | 2 | Unsupported | Major | High |
| A-03 | Sb(1) narrowing is evidence of CDW detwinning | 2 | Partially Supported | Minor | Medium |
| A-04 | T1 from I = 5/2 recovery fit | 1 | Supported | none | Medium |
| B-01 | Onset Tc 3.0 K to 3.6 K at +0.90% | 1 | Supported | none | Medium |
| B-02 | Tensile strain significantly enhances Tc | 2 | Supported | none | Medium |
| B-03 | Transition broadens under tension | 1 | Supported | none | High |
| B-04 | Consistent with resistivity studies | 1 | Supported | none | Medium |
| B-05 | Cuprate d-wave Tc suppressed symmetrically | 1 | Partially Supported | Minor | High |
| B-06 | Asymmetry from inequivalence of tension and compression | 2 | Unsupported | Minor | Medium |
| B-07 | Tc enhancement independent of strain direction | 2 | Cannot Evaluate | Minor | High |
| C-01 | NQR frequencies independent of strain | 1 | Supported | none | High |
| C-02 | Sb(1) frequency against T unchanged at +0.90% | 2 | Cannot Evaluate | Minor | High |
| C-03 | Normal-state 1/T1T unaffected | 1 | Supported | none | High |
| C-04 | Total DOS and bulk CDW robust | 2 | Partially Supported | Major | Medium |
| C-05 | The CDW remains unchanged | 2 | Partially Supported | Major | Medium |
| C-06 | Superconductivity tuned independently of CDW | 3 | Partially Supported | Major | Medium |
| C-07 | Earlier T_CDW shift is a scattering effect | 2 | Unsupported | Minor | Medium |
| D-01 | Coherence peak at zero strain | 1 | Supported | none | High |
| D-02 | Peak unaffected by compression | 1 | Supported | none | High |
| D-03 | Peak suppressed, gone by +0.68% | 2 | Supported | none | Medium |
| D-04 | Convex curvature implies nodeless part governs | 2 | Unsupported | Minor | Medium |
| D-05 | No peak below 3.6 K at +0.90% | 2 | Supported | none | High |
| D-06 | Distinct coherence peak in 1/T1 at Tc2 | 2 | Contradicted | Major | Medium |
| D-07 | Double transition with two gap symmetries | 3 | Partially Supported | Major | Medium |
| D-08 | Upper state has a nodal gap | 3 | Unsupported | Critical | High |
| D-09 | Lower transition has a nodeless gap | 2 | Partially Supported | Major | Medium |
| E-01 | Ambient s + nodal, 9:1 (Ref. 19) | 1 | Supported | none | High |
| E-02 | Best fit 7.95, 2.81, w 0.26 | 2 | Unsupported | Major | Medium |
| E-03 | d-wave ratio 1.26→7.95, weight 10→26% | 3 | Unsupported | Major | High |
| E-04 | Pairing in d channel directly strengthened | 3 | Unsupported | Major | High |
| E-05 | Multi-gap with nodeless and nodal parts | 2 | Partially Supported | Major | Medium |
| F-01 | Degenerate states of different symmetry split by strain | 3 | Unsupported | Critical | Medium |
| F-02 | s-wave state insensitive to strain | 2 | Partially Supported | Major | Medium |
| F-03 | Splitting explains the broadening | 2 | Unsupported | Minor | Medium |
| F-04 | Phase boundaries of the two states | 3 | Unsupported | Major | High |
| F-05 | Data contradict a chiral state | 2 | Partially Supported | Major | Medium |
| F-06 | No support for static PDW | 2 | Supported | none | Medium |
| F-07 | vHs position tracks Tc1 | 2 | Partially Supported | Minor | Medium |
| F-08 | V–V bond modulation, not in-plane anisotropy, tunes M-point states | 3 | Unsupported | Major | Medium |
| F-09 | Strain enhances inter-valley scattering | 3 | Unsupported | Minor | Medium |
| F-10 | High tunability by uniaxial pressure | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Feng et al., Nat. Commun. 16, 3643 (2025) | full_text | confirmed |
| C-002 | Qian et al., Phys. Rev. B 104, 144506 (2021) | full_text | confirmed |
| C-003 | Yang et al., Chin. Phys. B 32, 127101 (2023) | abstract | confirmed |
| C-004 | Lin et al., Nat. Commun. 15, 10466 (2024) | full_text | confirmed |
| C-005 | Ritz et al., Phys. Rev. B 108, L100510 (2023) | full_text | confirmed |
| C-006 | Kawasaki et al., Nat. Commun. 15, 5082 (2024) | full_text | confirmed |
| C-007 | Hossain et al., Nat. Phys. 21, 556 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not available (not on arXiv; publisher page returned HTTP 403). B-07 and C-02 could not be evaluated, and the authors' model details (Sec. 4) were not seen.
- The published PRL version was not opened; changes between arXiv v1 and publication are not covered.
- Refs. [35], [39], [42] and [27] were read as arXiv versions; Ref. [36] as abstract only. F-07 and F-08 rest partly or wholly on preprint versions.
- The publisher correction to Ref. [39] could not be read.
- The re-fit is the reviewer's, with an assumed gap temperature dependence and broadening; it does not reproduce the printed curve exactly, and no formal confidence intervals were computed.
- Data values were read from the vector content of the figures, not from raw data.
- Statements about standard practice marked unverified judgement in the Methods file are not backed by an opened source.
