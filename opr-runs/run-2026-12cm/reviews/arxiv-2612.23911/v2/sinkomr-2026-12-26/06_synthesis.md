# Review of "Laser-driven excursion through the phase diagram of FeRh: effective pressure transiently shifts transition temperatures"

| | |
|---|---|
| Paper | arXiv:2612.23911v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ultrafast x-ray diffraction on 12 nm FeRh films, bare and Pt-capped, and argues that lateral and inertial clamping act as an effective pressure that raises the laser-induced transition temperature by up to 18 K. The clamping pressure itself is sound elasticity, and the post-excitation data do lie above a model with no shift. The size of the shift and its split into terms are less secure. The latent heat used in every model curve is 2.6–3.7 times what Clausius–Clapeyron and calorimetry give; the bare-film acoustic term of 3 K does not follow from the paper's own Fig. 3(d); and the choice of reference temperature, comparable in effect to the result, is not tested. The 18 K is a sum of model terms, not a measured value with an uncertainty.

**In plain language.** A short laser pulse heats a very thin film faster than it can expand sideways, which squeezes it. The paper says this squeeze delays a magnetic-structural change. The squeeze is real, but the numbers for how much delay it causes rest on inputs that need checking.

## 2. What the paper establishes

- Heated thin films excited over a wide spot are clamped in-plane, giving a compressive stress relative to equilibrium heating; the formula recomputes (D-01, D-02, G-01, A-02).
- The static films are well described by a two-phase equilibrium expansion model (B-02, A-03, A-04).
- After excitation, the data sit at higher base temperature than a model with no threshold shift, so more energy is needed than that model predicts (C-01, F-06). The capped film shows that direct photoexcitation is not required (C-03).
- With the authors' inputs, shifted-threshold curves follow all four datasets to about 1 mÅ (F-02).
- No parameter is adjusted to ∆Ttr in the volume and shape terms, and they depend only weakly on the fitted latent heat (D-06).
- The shape coefficient b can be reconstructed from the data of ref [24] (D-04); the inertial times and overshoot are as stated (E-01, E-02); the pressure term can move a threshold and so be misread (G-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The latent heat is inconsistent with independent values and feeds the analysis (B-04)

Qtr = 2.3e8 J/m³ is read from a step of about 2 mÅ in Fig. 2(b). Clausius–Clapeyron with the paper's ∆V/V ≈ 0.97 % and 40 K/GPa gives 369 × 0.0097 / 40e-9 = 8.9e7 J/m³. Calorimetry gives ∆S = 17 ± 3 J/(kg K) [C-002], about 6.2e7 J/m³. An earlier paper by overlapping authors used 4.2 J/g, about 4.2e7 J/m³ [C-003]. If the data are held fixed and Qtr is lowered to 6.2e7 J/m³, a midpoint estimate raises the required shift by about 20 K (bare) and 6 K (capped). The model may be using Qtr to absorb another error. The volume and shape terms depend on Qtr only weakly (about 2 K for the bare film), so they remain free of parameters adjusted to ∆Ttr (D-06). The percentages of latent heat on p. 5 change accordingly (F-05). Resolution: measured latent heat for these films, or a demonstration of what else the fitted sink represents.

#### I-2: The acoustic terms do not follow as stated (E-03, E-04)

Applying Eq. (8) to the curves of Fig. 3(d) over t_c = 4.8 ps gives 0.1 K for the bare film and 10.5 K for the capped film, against 3 K and 12 K. For the bare film the segment from 1 to −0.63 averages 0.19 and that from −0.63 to 0.27 averages −0.18, so they cancel. The bare 10 mJ/cm² total would be about 15 K, not 18 K. The values also depend strongly on t_c: at 2.4 ps they are 9 and 23 K. Resolution: the averaging rule and code, and a sensitivity table.

#### I-3: The threshold reference and the mechanism are not isolated (A-05, C-02)

The state before excitation transforms at 355 K (bare) and 384 K, but the threshold after excitation is taken as the slow heating branch, 368 K and 396 K. The difference, 12–13 K, is close to the shift being explained. The heating branch is a reasonable first estimate, and the laser-on value would enlarge the required shift rather than remove it; but neither is measured for single-pulse heating. Finite-rate superheating at 50–250 ps would also move a threshold. No measurement separates these from clamping pressure. Resolution: a minor-loop measurement from the laser-on state, and delay- or substrate-dependent tests.

#### I-4: The shift and its tunability are model outputs without uncertainties (F-01, F-03, F-04)

No ∆Ttr is fitted to the data, so neither 18 K nor the difference between 10 and 18 K with fluence is shown to be required by them. In the capped film the calculated change with fluence is 1 K. A narrower statement stands: a shift of order 10–20 K describes the data within the authors' inputs. Resolution: independent fits of ∆Ttr with propagated uncertainties.

#### I-5: Generality and control are proposals (G-04)

The data cover one material and two stacks that differ in growth as well as cap. No strain-engineering control is demonstrated. The clamping consideration is general; the framework and control route remain to be tested.

## 4. Minor and cosmetic points

- A-07: the Pt cap is (111) here and (001) in ref [37] [C-001].
- A-08: Fig. 1 and Fig. 2 differ by about 2 mÅ at matching temperature and delay (bare 290 K at 50 ps; capped 370 K).
- B-03: Qabs values are not given; the capped film's low-T step barely changes with a 3.3-fold fluence change.
- D-03: the cited source gives 44–50 K/GPa, not 40 [C-006].
- F-05: the percentages of latent heat depend on the contested Qtr.
- G-02: "largely overlooked" is not testable as written.
- G-06: the VO2 sign argument covers the c-axis term only.
- G-07: the data DOI was not registered on 2026-12-26.

## 6. References

Refs [19], [24], [36], [47] and [48] support their use. Ref [37] supports the pathways but gives a different Pt orientation. Ref [35] gives a higher pressure coefficient than the paper uses. Ref [44] shows the residual phase for a surface, and ref [31] a sub-picosecond electronic timescale; ref [31] carries a correction that was not read. For ref [45] only the abstract was read; it gives a transition entropy that conflicts with the paper's latent heat. Ref [23] could not be opened. Ref [51] does not resolve.

## 7. Methods

The diffraction analysis, the footprint ratio and the static model are sound. Calibrated energies and uncertainties are not reported. The elastic algebra recomputes; the acoustic average does not. The capped film is a useful control against direct electronic excitation but not against kinetics. Data are not yet retrievable.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the main findings.

1. Release the data and scripts, with Qabs, δ and the averaging of δP_ac.
2. Recompute with an independently measured latent heat and fit ∆Ttr per dataset with uncertainties.
3. Measure the heating threshold from the laser-on steady state.
4. Test t_c with a different film or cap thickness.
5. Vary substrate thermal expansion to change δ at fixed kinetics.
6. Explain the offset between Fig. 1 and Fig. 2 and confirm the Pt orientation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: excitation exerts an effective pressure | established |
| F-01: elevation by up to 18 K | established in part |
| F-03: tunable by fluence and design | established in part |
| F-06: requires more energy than in equilibrium | established |
| G-03: motion along the pressure axis, can be mistaken for hidden phase | established |
| G-04: general framework and control route | established in part |
| C-01: onset above equilibrium expectation | established |
| D-06: fluence-dependent part without free parameter | established |
| F-02: model lines reproduce the experiment | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice constant from the peak centre | 1 | Supported | none | High |
| A-02 | Laterally homogeneous excitation | 1 | Supported | none | High |
| A-03 | Equilibrium transition temperatures | 1 | Supported | none | Medium |
| A-04 | Laser-on transition temperatures | 1 | Supported | none | Medium |
| A-05 | Heating branch as the laser threshold | 2 | Partially Supported | Major | Medium |
| A-06 | Nucleation timescales and saturation | 2 | Supported | none | Medium |
| A-07 | Sample structure | 1 | Partially Supported | Minor | Medium |
| A-08 | Figure 2 as the lattice-constant record | 2 | Partially Supported | Minor | Medium |
| B-02 | Equilibrium model reproduces the unexcited data | 1 | Supported | none | High |
| B-03 | Absorbed energy from low-temperature expansion | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | Latent heat fitted to the data | 2 | Contradicted | Major | High |
| C-01 | Transition sets in above the equilibrium expectation | 2 | Supported | none | Medium |
| C-02 | A temperature-only description fails | 2 | Partially Supported | Major | Medium |
| C-03 | Non-thermal mechanism in the capped film | 2 | Supported | none | Medium |
| D-01 | Effective pressure from lateral clamping | 2 | Supported | none | High |
| D-02 | Added tetragonality | 1 | Supported | none | High |
| D-03 | Pressure coefficient | 2 | Partially Supported | Minor | Medium |
| D-04 | Shape coefficient | 2 | Supported | none | Medium |
| D-06 | No free parameter in the fluence-dependent part | 2 | Supported | none | Medium |
| E-01 | Inertial clamping time | 1 | Supported | none | High |
| E-02 | Overshoot and its suppression by the cap | 1 | Supported | none | High |
| E-03 | Acoustic contributions | 2 | Contradicted | Major | High |
| E-04 | Difference between the films from the round-trip time | 2 | Partially Supported | Major | Medium |
| F-01 | Elevation of up to 18 K | 2 | Partially Supported | Major | Medium |
| F-02 | Model curves reproduce the experiment | 2 | Supported | none | Medium |
| F-03 | Tunable by fluence and heterostructure | 2 | Partially Supported | Major | Medium |
| F-04 | Fluence dependence as a signature | 2 | Unsupported | Major | Medium |
| F-05 | Energy cost as a share of latent heat | 2 | Partially Supported | Minor | High |
| F-06 | More energy than in equilibrium | 2 | Supported | none | Medium |
| G-01 | Excitation acts as an effective pressure | 1 | Supported | none | High |
| G-02 | Prior neglect of this pressure | 2 | Unsupported | Minor | Low |
| G-03 | Motion along the pressure axis | 2 | Supported | none | Medium |
| G-04 | General framework and control route | 2 | Partially Supported | Major | Medium |
| G-05 | VO2 static strain | 1 | Supported | none | Medium |
| G-06 | Orientation dependence in VO2 | 2 | Partially Supported | Minor | Low |
| G-07 | Data and code availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mattern et al. 2025, Commun. Phys. | full text | confirmed |
| C-002 | Cooke et al. 2012 | abstract | confirmed |
| C-003 | Mattern et al. 2024, APL Mater. | full text | confirmed |
| C-004 | Kim et al. 2016 | full text | confirmed |
| C-005 | Mattern et al. 2023, Photoacoustics | full text | confirmed |
| C-006 | Vinokurova et al. 1976 | abstract | confirmed |
| C-007 | Liu et al. 2016 | full text | confirmed |
| C-008 | Cherifi et al. 2014 | metadata | unverified |
| C-009 | Muraoka and Hiroi 2002 | abstract | confirmed |
| C-010 | Data DOI, ref [51] | none | unverified |
| C-011 | Pressacco et al. 2016 | full text | confirmed |
| C-012 | Pressacco et al. 2021 | full text | confirmed |
| C-013 | Guzman-Brambila et al. 2026, V2O3 preprint | abstract | confirmed |
| C-014 | Richardson et al. 1973 | none | unverified |
| C-015 | JCGM 100:2008 | none | unverified |

## Appendix C: Limits of this review

- Refs [23], [33], [34], [43] were not read; τ0, the expansion coefficients and α_MgO are unchecked.
- Refs [35], [45], [48] and the V2O3 preprint were read as abstracts; refs [19], [24], [31], [36], [37], [44], [47] as preprints.
- The data deposit could not be reached, so no model curve was rerun.
- Values from figures were digitised from rendered pages, to about ±0.3 mÅ and ±0.02 in δP_ac/(Bη_qs).
- The latent-heat sensitivity is a midpoint estimate, not a refit.
