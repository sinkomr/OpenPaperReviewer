# Review of "Effect of superplastic deformation on the intergranular corrosion resistance of austenitic steel 321 with different types of UFG structure: A case of homogeneous and heterogeneous microstructure obtained by ECAP"

| | |
|---|---|
| Paper | arXiv:2611.23183v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports tensile, hardness and corrosion measurements on 321 stainless steel refined by ECAP. It establishes that the refined steel is much stronger at room temperature and, after 150 °C ECAP, elongates to about 200-250 % at 750-800 °C (less after 450 °C ECAP), far more than the coarse-grained steel, and that the strained region gives a higher corrosion coefficient K than the unstrained grip. Several summary statements do not match the paper's own data. The clearest: the abstract says activation energy rises with ECAP temperature, while Fig. 28 shows it falls by about half. Flow stress, hardness after deformation, ductility of heterostructured steel, susceptibility after 600-900 °C tests and the novelty statement hold only in narrower forms. The measured rate sensitivity (m about 0.15-0.2) and elongation are those of warm ductility by dislocation creep, not superplasticity.

**In plain language.** Squeezing the steel repeatedly makes its grains very small, which makes it stronger and, when hot, more stretchable. Stretching it also makes it corrode somewhat more where it was stretched. Some of the headline statements say something different from, or more than, the paper's own graphs and tables. The explanations offered for why have not been tested.

## 2. What the paper establishes

- Strength and ductility at room temperature (B-01); sub-micrometre structure and recrystallization on annealing (A-02, A-03, A-05).
- A ductility minimum at 450-600 °C and a maximum of about 250 % at 800 °C (B-03, B-04).
- Ductility rises with ECAP passes from 2 to 4 and falls with higher ECAP temperature (B-05, B-07).
- At room temperature the strained zone of N = 3-4 specimens has lower K than that of coarse-grained steel, and N = 1-2 specimens have higher K than N = 3-4 (E-02, E-03, E-04, E-05); N = 2 is worst and N = 4 best.
- The strained zone has higher K than the grip zone at every condition plotted (E-01).
- Ductility after annealing rises with temperature for the homogeneous series (B-12); the strained coarse-grained zone hardens (D-03); Q is about twice as high for 150 °C ECAP (C-06).

The use of the grip and fracture zones of one specimen as matched states is a good design: both see the same temperature history.

## 3. Main problems

### 3.1 Critical

#### I-1: Activation energy against ECAP temperature is stated with the wrong sign (C-05)

The abstract says increasing ECAP temperature increases the activation energy. Fig. 28, Sec. 4.1, Sec. 4.2e and Conclusion 1 give 23.8-24.0 kTm (358-361 kJ/mol) after 150 °C ECAP and 10.2-14.1 kTm (153-212 kJ/mol) after 450 °C ECAP. Correcting the abstract would resolve it.

![Fig. 28 fits: the 150 °C series has about twice the slope of the 450 °C series](figures/fig28_Q.png)

*Upper two lines (150 °C ECAP) against the lower three (450 °C). From Fig. 28 of Nokhrin et al., arXiv:2611.23183v1; CC BY 4.0; cropped.*

### 3.2 Major

#### I-2: Superplasticity is not demonstrated (B-02)

Elongation reaches about 260 % at most, and the paper's n of 7.2 and 5.1 give m of 0.14 and 0.20. A current review takes superplasticity to mean at least 400 % with m close to 0.5 [C-002]; lower thresholds are in use, but m remains far below. "Enhanced warm ductility" is what the data show. Rate-jump tests would settle m.

#### I-3: Trends with processing hold only in part (B-06, B-08, B-09, B-11)

Flow stress falls from N = 2 to 3 but not from 3 to 4. Higher ECAP temperature raises flow stress at 750-800 °C (Fig. 30: about 255 against 210 MPa), with a slight fall only at 600 °C. Heterostructured steel is less ductile at 750-800 °C (one series) but more ductile than N = 3-4 at room temperature (Table 2). The 750 °C ductility minimum reported for annealed heterostructured steel is a dip of 3-8 points from single curves, within the scatter (Table 3).

#### I-4: Creep mechanism and activation-energy trends rest on thin data (C-01, C-03, C-04)

n comes from two rates at 800-900 °C only. One heterostructured series has a Q value (10.3 kTm), level with an N = 3 series (10.2 kTm) whose fit spans 450-900 °C. Over 600-800 °C a reviewer refit of that series gives about 13.5 kTm; in that window the heterostructured series is lowest and Q rises with N after 450 °C ECAP, but not after 150 °C ECAP. So the statements hold in part, and the published values do not show it. No uncertainties on Q are given.

#### I-5: Causes are asserted without the test that would isolate them (A-04, A-06, B-10, E-11)

σ-phase identity is not shown, and the preprint of [35] says EDS analysis of these particles failed [C-001]; the published article was not opened. No σ-phase is examined after deformation. The area argument for pores does not work as written: K is Sr/Sa, so a uniform increase in real area cancels. δ-ferrite refinement is not separated from other changes with N. The homogeneous and heterogeneous classes have no quantitative definition.

#### I-6: Hardness after deformation is summarised two incompatible ways (D-01, D-02)

The abstract says equal to annealed, Conclusion 4 says 0.2-0.4 GPa lower, Sec. 3.4 says close or slightly higher. Table 4 differences run from -0.81 to +0.44 GPa against ±0.05 GPa uncertainty; at 800 °C every UFG series is harder after deformation.

#### I-7: Susceptibility after hot tests is stated more broadly than the K data show (E-09, E-10)

After tests up to 800 °C every K is below the paper's criterion of 0.11; the boiling-test statement of high susceptibility is illustrated at 900 °C only. After 900 °C, two of four series exceed 0.11 (one marginally), one reads about 0.095 and #450-4 about 0.04. The narrower statement that strained zones have higher K is supported (E-01).

![Fig. 24: K against test temperature for the 450 series](figures/fig24_K_vs_T.png)

*Solid lines (strained zone) stay below the dashed criterion except near 900 °C. From Fig. 24 of Nokhrin et al., arXiv:2611.23183v1; CC BY 4.0; cropped.*

#### I-8: Part of what is announced as new was reported before (F-01)

The preprint of [35] reports tension tests of this steel at 450-900 °C, the microstructure after them and Zone I/II hardness values that match Table 4 [C-001]. The published [35] was not opened. The novelty sentence should be limited, and the reused data identified.

## 4. Minor and cosmetic points

- E-06: the sentence cites Table 2, which shows no increase of K with ECAP; it holds for the values of [35] [C-001]. Unstrained K in Table 2 (3e-3 to 9e-3) is 14 to 100 times the values quoted from [35] (about 1e-4). The two should be reconciled; the Zone I/Zone II comparisons within this paper do not depend on it.
- E-07: the room-temperature points of Fig. 24, labelled #450-1 to -4, read the same as the #150-1 to -4 values of Fig. 22c; Table 2 gives #450-2 and -4 other values and no value for -1 and -3. The trend is much the same either way, but the figure needs checking.
- E-08: deformed-zone K does not rise up to 800 °C (Fig. 24, Sec. 3.5), although Sec. 4.3 says susceptibility increases.
- A-01: 0.1 % Ti with 0.08 % C looks low for grade 321 and 0.08 % C is not "L" grade (unverified judgement).
- B-13: strain ageing is untested. B-14: the σ-particle origin of pores is not shown.
- C-02: Conclusion 1 gives 3.3e-3 to 3.3e-2 1/s; the tests used 3.3e-4 and 3.3e-3 1/s. C-07: d* agreement is obtained by adjusting the energy.
- D-04: coarse-grained grain size grows (33 to 41 µm), so refinement cannot be the cause. D-05: the HV-UTS relation is not validated for prediction. E-12: martensite is inferred from hardness.
- F-02: priority of the corrosion results was not checked.
- Fig. 13a and b labels and colours for the 150 series do not match; Fig. 28's ordinate label should be n·ln σ; p. 13 quotes 3.3 GPa against 3.65-3.7 in Table 2; Tm = 1810 K is, to the reviewer's recollection, that of iron rather than of this steel.

## 6. References

[35] was read as a preprint: it supports the quoted as-processed K values, not the statement that EDS identified the particles, and it already reports hot-tension microstructure and hardness. [54] and [57] could not be read. The record check of 84 references found four field mismatches ([35], [36], [44], [55]) and two identifiers with no registry record ([27], [46]).

## 7. Methods

Matched Zone I and Zone II measurements and a broad set of curves are strengths. Gaps: no replicate counts or uncertainties for elongation, K and Q; two strain rates; no heterogeneity metric; σ-phase not demonstrated; unreconciled corrosion baselines; data only on request.

## 8. What would settle the open questions

1. Deposit the per-specimen K values behind Table 2 and Figs. 22 and 24, and re-measure unstrained specimens under the conditions of [35] (E-06, E-07).
2. Correct the activation-energy sentence; this alone resolves the Critical finding.
3. Rate-jump tests at 600-900 °C for m, n and Q with replicates.
4. Post-DLEPR and GOST 6032 micrographs showing whether attack is intergranular.
5. Diffraction identification of particles in deformed zones, and an EBSD heterogeneity measure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: By increasing the number of the Equal Channel Angular Pressing (ECAP) cycles (N) and… | established in part |
| B-02: Regardless of the microstructural homogeneity degree, UFG steels demonstrated the possibility of realizing the… | established in part |
| B-03: The dependence of ductility of the UFG steel on the test temperature is non-monotonic… | established |
| B-04: The maximum elongation to failure (~250%) was achieved at a SP temperature of 800℃. | established |
| B-05: Increasing the number of ECAP cycles enhances the ductility of the UFG steel at… | established |
| B-06: An increase in the number of ECAP cycles leads to an increase in the… | established in part |
| B-07: Increasing the ECAP temperature results in a simultaneous decrease in ductility | established |
| B-08: Increasing the ECAP temperature results in a simultaneous decrease in ductility and flow stress. | established in part |
| B-09: Heterostructured steel have reduced ductility | established in part |
| C-01: The SP deformation of the UFG steel is controlled by the power law creep. | established in part |
| C-03: Heterostructured steel exhibits minimal values of the activation energy of SP deformation. | established in part |
| C-04: Increasing the number of ECAP cycles and increasing the ECAP temperature lead to an… | established in part |
| C-05: Increasing the number of ECAP cycles and increasing the ECAP temperature lead to an… | contradicted |
| D-01: It is shown that the hardness of UFG steel samples after SP is equal… | established in part |
| D-02: UFG steel subjected to SP deformation exhibits a microhardness that is 0.2–0.4 GPa lower… | established in part |
| E-01: It is also shown what SP leads to a decrease in the IGC resistance… | established |
| E-02: The minimum IGC resistance is ensured at N = 2 ECAP cycles, and the… | established |
| E-03: The IGC resistance of homogeneous UFG samples after tension testing exceeds the IGC resistance… | established |
| E-04: Heterostructured steel have reduced ductility, as well as lower resistance to IGC after tension… | established |
| E-05: Tension test at a RT has the greatest negative effect on the IGC resistance… | established |
| E-09: After SP tests at 900°C, UFG steel samples have low microhardness and a high… | established in part |
| E-10: The UFG steel exhibits a low resistance to intergranular corrosion following SP tests at… | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The commercial metastable austenitic steel AISI 321L (composition, in % wt.: Fe–0.08%С– 17.9%Cr–10.6%Ni–0.5%Si–0.1%Ti, Russian… | 1 | Partially Supported | Minor | Low |
| A-02 | The average austenite grain sizes of the UFG steels #150-4 and #450-4 were 0.3–0.4… | 1 | Supported | none | Medium |
| A-03 | The mass fractions of α′-martensite after four ECAP cycles at 150℃ and 450℃ were… | 1 | Supported | none | Medium |
| A-04 | The results of EDS analysis evidenced the nucleated particles to consist of Fe–Cr intermetallic… | 2 | Partially Supported | Major | Medium |
| A-05 | Grain growth in the UFG steel begins after heating to 750℃ (Fig. 7). | 1 | Supported | none | Medium |
| A-06 | By increasing the number of the Equal Channel Angular Pressing (ECAP) cycles (N) and… | 2 | Partially Supported | Major | Medium |
| B-01 | The formation of the UFG structure by ECAP (N = 4, 150℃) to result… | 1 | Supported | none | High |
| B-02 | Regardless of the microstructural homogeneity degree, UFG steels demonstrated the possibility of realizing the… | 2 | Partially Supported | Major | Medium |
| B-03 | The dependence of ductility of the UFG steel on the test temperature is non-monotonic… | 1 | Supported | none | Medium |
| B-04 | The maximum elongation to failure (~250%) was achieved at a SP temperature of 800℃. | 2 | Supported | none | Medium |
| B-05 | Increasing the number of ECAP cycles enhances the ductility of the UFG steel at… | 2 | Supported | none | Medium |
| B-06 | An increase in the number of ECAP cycles leads to an increase in the… | 2 | Partially Supported | Major | Medium |
| B-07 | Increasing the ECAP temperature results in a simultaneous decrease in ductility | 2 | Supported | none | Medium |
| B-08 | Increasing the ECAP temperature results in a simultaneous decrease in ductility and flow stress. | 2 | Partially Supported | Major | High |
| B-09 | Heterostructured steel have reduced ductility | 2 | Partially Supported | Major | High |
| B-10 | The reason for the increased ductility is the fragmentation of δ-ferrite particles, which prevent… | 2 | Unsupported | Major | Medium |
| B-11 | the plasticity of heterosrucutured steel exhibits a non-monotonic (with a minimum) dependence on the… | 2 | Partially Supported | Major | Medium |
| B-12 | Increasing the preliminary annealing temperature from 600 to 900℃ leads to a monotonous increase… | 2 | Supported | none | Medium |
| B-13 | The reduction in El at 450℃ is due to the effect of dynamic strain… | 2 | Unsupported | Minor | Medium |
| B-14 | The maximum El (δmax = 250%) in the UFG steels is limited by cavitation… | 2 | Partially Supported | Minor | Medium |
| C-01 | The SP deformation of the UFG steel is controlled by the power law creep. | 2 | Partially Supported | Major | Medium |
| C-02 | In specific temperature and strain rate conditions (600–900℃, 3.3·10–3 – 3.3·10–2 s–1), the plastic… | 1 | Contradicted | Minor | High |
| C-03 | Heterostructured steel exhibits minimal values of the activation energy of SP deformation. | 2 | Partially Supported | Major | Medium |
| C-04 | Increasing the number of ECAP cycles and increasing the ECAP temperature lead to an… | 2 | Partially Supported | Major | Medium |
| C-05 | Increasing the number of ECAP cycles and increasing the ECAP temperature lead to an… | 2 | Contradicted | Critical | High |
| C-06 | The creep activation energy of the UFG steels produced by ECAP at 150℃ is… | 2 | Supported | none | Medium |
| C-07 | A good agreement between the results of calculations and the experimental data (d* ~… | 2 | Unsupported | Minor | Medium |
| D-01 | It is shown that the hardness of UFG steel samples after SP is equal… | 2 | Partially Supported | Major | High |
| D-02 | UFG steel subjected to SP deformation exhibits a microhardness that is 0.2–0.4 GPa lower… | 2 | Partially Supported | Major | High |
| D-03 | Coarse-grained steel subjected to warm SP deformation (600–800°C) exhibits higher microhardness compared to CG… | 1 | Supported | none | High |
| D-04 | The increase in microhardness of CG steel is due to the intensive accumulation of… | 2 | Contradicted | Minor | Medium |
| D-05 | The average linear correlation coefficient is quite high (R2 ~ 0.92), allowing these dependencies… | 1 | Partially Supported | Minor | Medium |
| E-01 | It is also shown what SP leads to a decrease in the IGC resistance… | 2 | Supported | none | Medium |
| E-02 | The minimum IGC resistance is ensured at N = 2 ECAP cycles, and the… | 2 | Supported | none | Medium |
| E-03 | The IGC resistance of homogeneous UFG samples after tension testing exceeds the IGC resistance… | 2 | Supported | none | Medium |
| E-04 | Heterostructured steel have reduced ductility, as well as lower resistance to IGC after tension… | 2 | Supported | none | Medium |
| E-05 | Tension test at a RT has the greatest negative effect on the IGC resistance… | 2 | Supported | none | Medium |
| E-06 | It should be noted that ECAP leads to an increase in the K coefficient… | 2 | Partially Supported | Minor | Medium |
| E-07 | The KII value remains virtually unchanged as the SP temperature increases to 750℃. | 2 | Partially Supported | Minor | Medium |
| E-08 | Increasing the SP deformation temperature to 800°C increases the IGC susceptibility of austenitic steel | 2 | Contradicted | Minor | Medium |
| E-09 | After SP tests at 900°C, UFG steel samples have low microhardness and a high… | 2 | Partially Supported | Major | High |
| E-10 | The UFG steel exhibits a low resistance to intergranular corrosion following SP tests at… | 2 | Partially Supported | Major | Medium |
| E-11 | The decrease in IGC resistance of the UFG steel is due to the accelerated… | 2 | Unsupported | Major | High |
| E-12 | The increase in KII during the tensile testing of austenitic steel samples is caused… | 2 | Partially Supported | Minor | Medium |
| F-01 | The effects of superplasticity (SP) on the microstructure, microhardness, and intergranular corrosion (IGC) resistance… (microstructure, hardness) | 2 | Contradicted | Major | Medium |
| F-02 | The effects of superplasticity (SP) on the microstructure, microhardness, and intergranular corrosion (IGC) resistance… (IGC) | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kopylov et al., Metals 13, 45 (read as arXiv:2203.12102v1) | full_text | confirmed |
| C-002 | Langdon, J. Mater. Sci. 60, 18158 (2025) | full_text | confirmed |
| C-003 | Majidi and Streicher, Corrosion 40, 584 (1984) | metadata | unverified |
| C-004 | Frost and Ashby, Deformation-mechanism maps (1982) | none | unverified |

## Appendix C: Limits of this review

The published version of [35] was not opened. [54], [57], [42] and a grade specification for 321 were not reached; several publisher hosts were refused by the session's network settings. Plot readings carry about ±5 % on logarithmic K and ±10 points on elongation. No raw data were available. Literature priority was not searched.
