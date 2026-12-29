# Review of "Coupled structural and electronic evolution under pressure in CuIr2Se4, CuRh2S4, and CuRh2Se4"

| | |
|---|---|
| Paper | arXiv:2609.07106v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The paper was published in Phys. Rev. B 114, 314104 (8 December 2026) [C-013]. This review covers arXiv v1 only; of the published version only the abstract was read, which differs from v1 mainly in wording, including its closing sentence (competition "between superconductivity and the pressure-induced monoclinic states").

## 1. Summary

The paper reports pressure-induced monoclinic supercells and insulating-like transport in three Cu spinels, and superconductivity at 0.29 K in CuIr2Se4. The new superconductivity, the appearance of related monoclinic cells and the carefully limited "compatible with Phase-IV-type" structure statements hold up. The comparative story is weaker than written. The paper's own phase diagrams do not show that CuIr2Se4 transforms over the narrowest pressure interval. An omitted point in Fig. 7(c) shows an abrupt drop of Tc in CuRh2Se4, which the text calls gradual. The Rh transport stops too soon to show a broader transition, and the paper cites, but does not discuss, an earlier CuRh2S4 study that found an insulator at much lower pressure.

**In plain language.** Squeezing these materials changes their crystal structure and makes them conduct less like metals, and one of them superconducts at very low temperature. Those basic observations look sound. Some statements comparing how sharply the three materials change are not borne out by the data shown, and an older result that disagrees is not addressed.

## 2. What the paper establishes

- Smooth ambient-pressure behaviour down to low temperature, with the stated purity (A-01, A-02, A-03).
- Peak splitting under pressure indexed on related C-centred monoclinic cells, with anisotropic lattice changes and coexistence (B-01, B-02, B-03, B-04, B-10); onset at lower pressure in CuIr2Se4 (B-11).
- Fixed-coordinate fits compatible with a bond-disproportionated model for two compounds, and an explicit refusal to assign one to CuRh2Se4 (B-05, B-09). The half-of-sites and two-per-tetrahedron properties were reproduced from Tables VI and VII (B-06, E-07).
- Pressure-induced insulating-like transport, reaching 300 K only in CuIr2Se4 (C-01, C-03, C-04, C-06, C-07, C-08, C-11).
- Zero resistance at 0.29 K with shielding comparable to a Pb reference in CuIr2Se4, and superconductivity of the Rh spinels (D-01, D-02, D-03, D-04, D-05).
- DOS values and the hedged remarks drawn from them (D-06, D-08), composition tuning of the pressure scales (E-02, E-04), the hedged stabilization statement (E-06), and the correlation between monoclinic formation and insulating-like transport (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The comparison of transition widths is not established (B-12, C-02)

Onset-to-completion widths read from the guide curves of Fig. 4 near 0 K are 4.4 GPa for CuIr2Se4, 3.8 GPa for CuRh2S4 and 3.6 GPa for CuRh2Se4 (about ±0.3 GPa per curve). The text says the Ir compound transforms over the narrower interval; the XRD points do not rank the three either (at 200 K CuIr2Se4 completes within 2 GPa, with no comparable Rh sweep). In transport, CuIr2Se4 develops over several GPa up to 9.1 GPa, while the Rh data end 1-2 GPa past onset (12.7 and 10.6 GPa), so a "broader pressure range" cannot be seen. What stands: onset at lower pressure, a higher temperature scale and a steeper low-temperature resistivity rise in CuIr2Se4 than in CuRh2S4. Resolving it needs wm(P) with uncertainties at one temperature, and Rh transport to higher pressure.

#### I-2: CuRh2Se4 Tc is not gradual at the top of the range (C-10)

The inset of Fig. 7(c) shows the 10.6 GPa curve reaching zero near 2.05 K, after 4.05 K at 9.3 GPa. This is about 1.5 K/GPa against about 0.15 K/GPa below 7.6 GPa. Neither Fig. 7(d) nor Fig. 4(c) plots the point.

![Inset of Fig. 7(c): the pink 10.6 GPa trace reaches zero near 2 K](figures/fig7c_inset.png)

*Compare the pink trace (10.6 GPa) with the others (up to 9.3 GPa). From Fig. 7(c) of Emi et al., arXiv:2609.07106v1; cropped and enlarged, reproduced for comment.*

#### I-3: The CuRh2S4 competition picture omits a conflicting earlier result (C-09)

Ref. [38], read here as its arXiv version, reports that superconductivity in CuRh2S4 disappears abruptly between 5.0 and 5.6 GPa, with an insulator above [C-001]. The present sample is metallic and superconducting at 8.9 GPa and still superconducts at 11.6 GPa. The paper cites [38] for its 8.0 GPa maximum and for pressure-induced insulating behaviour, but not for this. Sample preparation and pressure conditions differ, so neither result is shown to be wrong. The contrast "abrupt in CuIr2Se4, broad in CuRh2S4" then holds only for these specimens and cells.

#### I-4: Superconductivity does not track the monoclinic fraction as stated (E-03)

CuIr2Se4 Tc still rises from 2.2 to 3.7 GPa while monoclinic content grows. CuRh2S4 Tc falls from 4 GPa, well inside the cubic region of Fig. 4(b). What stands is that superconductivity is lost or sharply reduced once the transformation is well advanced.

## 4. Minor and cosmetic points

- B-07: Table VII gives two thirds of kagome-layer Rh sites (half of all Rh sites) in short bonds, not half of the kagome sites.
- D-07: Fig. 6(d) shows a small pocket at Γ for CuIr2Se4, against "absent".
- B-08: features of CuIr2S4 Phase IV stated in the published ref. [22] match the model; the bond-by-bond topology could not be compared [C-005].
- C-05: for CuIr2Se4, a cited study states work up to 10 GPa [C-002], so "beyond" may not hold.
- E-01 (Supported): the structure-transport link compares separate experiments (different media and specimens) that agree to 1-2 GPa; ref. [38] found no Raman sign of a structural change at 300 K in CuRh2S4 [C-001].
- E-05: no bandwidths support "narrower Rh bands". E-08: the Summary drops the "plausible" of Sec. III D.
- Figure labels: "Tortal" in Fig. 6; temperatures of Figs. 2(b-e) and 3(e-h) not given in the captions; N(EF) normalization not stated.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Ref. [38] supports what it is cited for but conflicts with the new CuRh2S4 data [C-001]. Ref. [31] (abstract) supports pressure-induced insulating behaviour [C-002]. Ref. [30] supports the absence of superconductivity to 0.5 K, not the 0.4 K quoted (D-04) [C-008]. Ref. [21] supports the phase labels [C-004]. The main text of ref. [22], now published, supports the Phase-IV reference structure [C-005]. Refs. [34] and [40] could not be read [C-003, C-007].

## 7. Methods

Sound: declared constraints, restraint on CuRh2Se4, two-probe evidence for superconductivity (resistance and magnetization), tabulated models. Gaps: no alternative structural models; no uncertainties on pressure, wm or boundaries; two different pressure environments; unplotted data points; no data statement.

## 8. What would settle the open questions

No finding is Critical. In order:

1. Plot the CuRh2Se4 10.6 GPa and CuRh2S4 11.6 GPa points and revise the Tc statement (resolves I-2).
2. Give wm(P) with uncertainties at a common temperature (I-1, I-4).
3. Discuss ref. [38], and repeat CuRh2S4 near 5-9 GPa (I-3).
4. Extend Rh transport several GPa past onset in one medium (I-1).
5. Measure resistance and diffraction on one specimen or medium (E-01).
6. Fit alternative structural models and add specific heat below 0.3 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: related monoclinic supercells in all three | established |
| B-05: two compounds compatible with Phase-IV-type models | established |
| B-09: CuRh2Se4 ordering unresolved | established |
| C-02: abrupt in Ir, gradual and broad in Rh | established in part |
| D-01: zero resistance at 0.29 K | established |
| D-02: shielding near 100 % | established |
| D-03: bulk superconductivity, not reported before | established |
| E-01: close structure-transport relationship | established |
| E-02: substitution tunes pressure scales and competition | established |
| E-03: superconductivity progressively suppressed with monoclinic phase | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | phase purity | 1 | Supported |  | Medium |
| A-02 | no ambient transition, CuIr2Se4 | 1 | Supported |  | High |
| A-03 | no ambient transition, Rh spinels | 1 | Supported |  | High |
| B-01 | monoclinic supercells | 2 | Supported |  | Medium |
| B-02 | space group from absences | 1 | Supported |  | Medium |
| B-03 | T dependence of onset | 1 | Supported |  | High |
| B-04 | anisotropic lattice response | 1 | Supported |  | High |
| B-05 | Phase-IV compatibility | 2 | Supported |  | Medium |
| B-06 | half of Ir sites short-bonded | 1 | Supported |  | High |
| B-07 | share of kagome Rh sites | 1 | Contradicted | Minor | High |
| B-08 | same topology as CuIr2S4 Phase IV | 1 | Cannot Evaluate | Minor | Medium |
| B-09 | CuRh2Se4 ordering unresolved | 1 | Supported |  | High |
| B-10 | coexistence and first order | 1 | Supported |  | High |
| B-11 | lower transition pressure in CuIr2Se4 | 2 | Supported |  | High |
| B-12 | narrower transition interval | 2 | Unsupported | Major | Medium |
| C-01 | metallic to insulating-like in all three | 1 | Supported |  | High |
| C-02 | abrupt in Ir, broader in Rh | 2 | Partially Supported | Major | Medium |
| C-03 | insulating to 300 K only in CuIr2Se4 | 1 | Supported |  | High |
| C-04 | CuRh2Se4 upturn partial | 1 | Supported |  | High |
| C-05 | pressure range beyond earlier work | 1 | Partially Supported | Minor | Medium |
| C-06 | T* rises faster in CuIr2Se4 | 1 | Supported |  | Medium |
| C-07 | Tc of CuIr2Se4 under pressure | 1 | Supported |  | High |
| C-08 | superconductivity coexists with T* in CuRh2S4 | 2 | Supported |  | Medium |
| C-09 | competition and its sharpness | 2 | Partially Supported | Major | Medium |
| C-10 | Tc of CuRh2Se4 gradual | 2 | Contradicted | Major | High |
| C-11 | broad crossover from phase coexistence | 2 | Supported |  | Low |
| D-01 | zero resistance at 0.29 K | 2 | Supported |  | High |
| D-02 | shielding near 100 % | 1 | Supported |  | Medium |
| D-03 | bulk superconductivity | 2 | Supported |  | Medium |
| D-04 | no earlier report | 1 | Supported |  | Medium |
| D-05 | superconductivity of Rh spinels | 1 | Supported |  | High |
| D-06 | N(EF) values | 1 | Supported |  | Medium |
| D-07 | no Gamma sheet in CuIr2Se4 | 1 | Contradicted | Minor | High |
| D-08 | N(EF) and low Tc | 1 | Supported |  | Medium |
| E-01 | structure and transport coupled | 2 | Supported |  | Medium |
| E-02 | substitution tunes pressure scales | 2 | Supported |  | Medium |
| E-03 | superconductivity suppressed as monoclinic develops | 2 | Partially Supported | Major | Medium |
| E-04 | S to Se raises pressure in Rh pair | 2 | Supported |  | Low |
| E-05 | narrower Rh bands | 1 | Unsupported | Minor | Medium |
| E-06 | larger stabilization in CuIr2Se4 | 1 | Supported |  | Medium |
| E-07 | Anderson condition | 1 | Supported |  | High |
| E-08 | material dependence explained | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Ito et al., doi:10.1103/PhysRevLett.91.077001 | full_text | confirmed |
| C-002 | J. Tang et al., doi:10.4131/jshpreview.7.496 | abstract | confirmed |
| C-003 | T. Furubayashi et al., doi:10.1143/JPSJ.66.1563 | metadata | unverified |
| C-004 | B. Chen et al., arXiv:2411.04407 | full_text | confirmed |
| C-005 | M. Emi et al., doi:10.1038/s42004-026-02240-y | full_text | corrected |
| C-006 | L. B. McCusker et al., doi:10.1107/S0021889898009856 | abstract | confirmed |
| C-007 | M. Ito et al., doi:10.1016/j.physb.2005.01.344 | metadata | unverified |
| C-008 | H. Luo et al., doi:10.1103/PhysRevB.87.214510 | full_text | confirmed |
| C-009 | Physical properties of spinel-type superconductors CuRh2S4 and CuRh2Se4: A DFT study, arXiv:1809.08202 | full_text | confirmed |
| C-010 | Joint Committee for Guides in Metrology, doi:10.59161/JCGM100-2008E | full_text | confirmed |
| C-011 | S. Klotz et al., doi:10.1088/0022-3727/42/7/075413 | abstract | confirmed |
| C-012 | M. D. Wilkinson et al., doi:10.1038/sdata.2016.18 | full_text | confirmed |
| C-013 | M. Emi et al. (the paper, published), doi:10.1103/6648-9kcj | abstract | confirmed |

## Appendix C: Limits of this review

- The publisher versions of the paper and of refs. [38] and [30] were not read.
- The figures and supplement of ref. [22] and the J-STAGE full text of ref. [31] were on hosts blocked by the network policy. Refs. [34] and [40] had no readable copy. Refs. [16] and [29] were not read.
- CIFs at CCDC were not retrieved; distances were computed from Tables VI and VII.
- Values read from plots carry the stated reading uncertainties. No raw data were available.
- No search was made for supplementary files beyond the arXiv listing; the paper refers to none.
