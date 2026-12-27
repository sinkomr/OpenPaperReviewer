# Review of "Pressure-induced superconductivity in 2H-TaS2 with dilute magnetic Mn intercalation"

| | |
|---|---|
| Paper | arXiv:2612.11181, v1 (7 Dec 2026); the arXiv listing gives Phys. Rev. B 114, L320503 (2026) |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the published version (10.1103/k29y-h6km); the publisher page could not be opened |
| Review | standard; 2026-12-18 to 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: four sources were opened (two in full text, two as abstracts, C-005 to C-008), and thirteen more (C-001 to C-004 and C-009 to C-017) were confirmed only as records or at abstract level and are marked unverified; no verdict rests on any of them. The Supplemental Material (Figs. S1 to S3) was not supplied and could not be found, so the claims that rest on it are not evaluated.

## 1. Summary

The paper reports resistance, Hall and powder-XRD measurements on 2H-Mn0.089TaS2 crystals in a diamond anvil cell with a solid c-BN medium, to 147.2 GPa. It claims (i) no superconducting transition at low and intermediate pressure, unlike pristine 2H-TaS2, (ii) superconductivity from about 100 GPa with Tc rising to 3.25 K at 147.2 GPa, (iii) no resolvable structural transition to 132.7 GPa, and (iv) that dilute magnetic Mn intercalation therefore "reshapes" the superconducting phase diagram. The measurements are consistent and the central observations hold: no transition above 1.8 K to 91.6 GPa where pristine crystals superconduct at several kelvin, and a resistive transition with zero resistance and a field-dependent shift at 147.2 GPa. What does not hold as written is the causal reading in the abstract and conclusion: no control separates the effect of Mn's magnetic moments from strong disorder (ρ(2 K) ≈ 74 μΩ·cm), charge transfer, the 2% c-axis expansion and the loss of the CDW, and the pristine comparison uses other groups' crystals in other media. The most important reason is that missing control.

**In plain language.** The authors squeezed a tantalum-sulfide crystal with a little manganese in it to extreme pressure and watched its electrical resistance. Unlike the plain material, it does not become superconducting at modest pressure; it does so only above about 100 GPa, and then at a much lower temperature. The measurements look sound. The authors attribute the change to the magnetism of manganese, but they did not test a version without magnetism, so that explanation is a reasonable idea and not a result.

## 2. What the paper establishes

- The crystals are mostly 2H-type with a c-axis about 2% longer than pristine, and no crystal-wide ordered Mn superlattice (A-01 to A-05; confidence Medium for the structural assignment, whose ambient-pressure powder figure was not supplied).
- The ambient-pressure CDW kink of pristine 2H-TaS2 is absent in ρ(T), and the ac susceptibility shows glassy freezing near 14 K (A-06, A-07, A-08, A-09).
- Under pressure the resistance stays metallic and shows no transition above 1.8 K from 5.3 to 91.6 GPa, where pristine 2H-TaS2 has Tc of several kelvin in the literature opened here (B-01, B-02; C-007 full text, C-005 abstract).
- A resistive superconducting transition grows from 106.4 GPa; at 147.2 GPa the resistance reaches zero below ≈ 1.6 K and the transition moves with field; Tc (90% criterion) rises from ≈ 1.9 K at 115 GPa to ≈ 3.2 K at 147 GPa; Hc2(0) ≈ 2.7 T and ξ ≈ 11.0 nm recompute (B-03 to B-06).
- The Hall slope at 10 K changes sign between 9.9 and 14.2 GPa (B-07), and R_10K has a minimum near 14–19 GPa and a maximum near 85–90 GPa (B-10).
- No new Bragg peak appears in the laboratory XRD patterns to 132.7 GPa, a single P63/mmc cell describes them, and the Birch–Murnaghan parameters reproduce V(P) (C-01, C-02, C-04, C-05).
- The absence of low-pressure superconductivity is compatible with magnetic pair breaking, as the abstract's "consistent with" says (D-01).
- The statements imported from the literature check out at the level read (E-01, E-02, E-03).

Practice done well: the paper states its own limitations (solid-medium gradients, unmeasured magnetic state at megabar pressure, unmeasured volume fraction, lower sensitivity of the laboratory XRD); the numbers it quotes recompute (ξ, V0, B–M at 132.7 GPa, c-axis expansion) and Fig. 2(d) and Fig. 4 give the same Hall slopes.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Magnetic pair breaking and "demonstrate" are stated as results, but no control isolates the Mn moments (D-03, D-04)

The abstract says the results "demonstrate that dilute magnetic Mn intercalation substantially reshapes the pressure-dependent superconducting behavior of 2H-TaS2", and the conclusion says that, compared with pristine, "dilute magnetic Mn intercalation suppresses the native superconductivity and gives rise to a distinct high-pressure superconducting regime." What the data show is a large difference between this crystal and the pristine behavior reported by others (Fig. 2, Fig. 4; C-005, C-007): no transition above 1.8 K up to 91.6 GPa against a pristine Tc near 6 K at 5.3 GPa, and a Tc of 1.9–3.2 K at 115–147 GPa against SC-I of about 5–7 K and SC-II of 9.6–16.4 K. That much stands, and I rate the narrower statement Supported. The word "magnetic" and the word "demonstrate" are not supported:

- Mn intercalation changes several things at once. ρ(2 K) ≈ 74 μΩ·cm and ρ(300 K)/ρ(2 K) ≈ 1.4 in Fig. 1(b) show strong disorder scattering; c is 2% longer; the CDW kink is gone; Mn presumably transfers charge. The paper says "the magnetic and nonmagnetic disorder contributions cannot be quantitatively separated from the present transport data" (p. 11).
- The comparison crystals are other groups' crystals in other media (a quasi-hydrostatic mixture in C-007; solid c-BN here), and the pristine curve in Fig. 1(b) has no stated source. No pristine run in the same cell and no nonmagnetic dilute intercalant is shown.
- The magnetic state at megabar pressure is unmeasured (p. 12), and the Mn density of about 1.5×10²¹ cm⁻³ is the same there while superconductivity appears, so any pair-breaking account must also explain why the moments stop breaking pairs above about 100 GPa (speculation; it depends on the exchange coupling assumed).
- "Distinct" regime is also open: the Tc of the new state is 2–3 times below SC-I in the schematic of [9] (≈ 5–7 K at 115–147 GPa; 1.9–3.2 K here), so it could be a suppressed SC-I. The paper itself writes that "superconductivity re-emerges under further compression" (p. 11) while the Conclusion calls it "distinct", and no Hc2 or Hall comparison with pristine SC-I is given.

**Reply the authors could make, and why it does not lower the rating.** (1) "Magnetic" names the intercalant, and the mechanism is hedged where it is discussed: the abstract says "consistent with" and "potentially" (Abstract, sentence 4), p. 11 says the contributions "cannot be quantitatively separated", and p. 12 calls the pressure dependence of magnetic pair breaking "plausible but remains unverified"; a limitation the paper states is at most Minor. (2) The contrast with pristine is large and agrees across two independent reports [9], [11]. The second point is conceded: it is the narrower statement rated Supported above. The first does not apply, because the rubric caps a stated limitation at Minor only "unless the paper's conclusions go on to ignore it", and they do: the last abstract sentence ("These results demonstrate that dilute magnetic Mn intercalation substantially reshapes…") and the Conclusion (pp. 12–13: "suppresses the native superconductivity and gives rise to a distinct high-pressure superconducting regime") restate the causal reading without the hedge and with "demonstrate". The finding therefore stays Major (a headline claim judged Partially Supported).

What would resolve it: the same measurement on pristine crystals from the same growth in the same cell and medium, and on a nonmagnetic dilute intercalant at similar x (or the Mn series of [37] under pressure).

## 4. Minor and cosmetic points

- A-10: the cluster-glass label rests on τ0 and on [37]. zν′ = 4.04 does not discriminate (the source gives 4–12 for spin glasses generally), and δTf from the paper's own fit is 0.012, close to the canonical range of C-008 (0.005–0.01) and below its 0.03–0.08 cluster range. Uncertainties on T_SG, τ0 and zν′ are not given (A-09).
- B-08, B-09: the Hall sign change is shown; the inference "electron-like to hole-like" and "electronic reconstruction" rests on one slope in a multiband metal measured at 10 K, below the ambient T_f of ≈ 14 K for the first two pressures.
- B-05: the abstract's Tc = 3.25 K is the 90% R_N point; the 50% point at 147.2 GPa is ≈ 2.5 K and zero resistance is below ≈ 1.6 K. The criterion is in the figure captions, not in the abstract. The pressure at "near 100 GPa" is extrapolated (the first Tc by the criterion is at ≈ 115 GPa); the pressure uncertainty is not given.
- B-02: the null result is a bound of Tc < 1.8 K, stated in the Fig. 4 caption but not at the claim.
- B-11, C-06: the c/a upturn near 75 GPa is linked to an "electronic reconstruction" or an ETT only as a possibility, with no calculation.
- C-03: "differs from the structural modification" of pristine rests on a less sensitive laboratory source (the paper says so), data that stop at 132.7 GPa, and a c/a change at ≈ 75 GPa close to the pristine modification "near 80 GPa" (p. 10), which the paper does not discuss.
- D-02, D-05, E-04: the weight of magnetic against disorder scattering, "reconstructs" (against a shift plus suppression) and "establishing … as a promising route" go beyond one composition in one cell.
- A-11, C-07: evidence in Figs. S2 and S3 was not supplied (Cannot Evaluate).
- Single crystal, single cell as far as the paper says; no replicate; the PPMS (to 139.1 GPa) and ³He (147.2 GPa) data may come from different runs (Q-5).
- Cosmetic: the Fig. 3 caption and text say panels (b) and (c) are 1.6 and 132.7 GPa, but the panel labels read 132.7 and 1.6 GPa (Q-7); (12.32 − 12.06)/12.06 = 2.16%, written "approximately 2.1%"; "structural transition" (p. 3) against [9]'s "structural modification"; the supplement link is a placeholder.

## 5. Concerns raised at intake

Not applicable: this was a standard review, and the intake question was not asked because the run was automated.

## 6. References

- [9] (abstract only, C-005): supports the SC-II numbers (86.1 GPa, 9.6 K, 16.4 K at 157.4 GPa), the SC-I recession near 10 GPa and recovery above 100 GPa, and "a structural modification" with enhanced hole density. The XRD detail ("additional Bragg reflections", "near 80 GPa") was not reached.
- [37] (abstract only, C-006): supports the cluster-glass, soft-FM and AFM sequence and puts x = 0.089 in the cluster-glass range. Its TEM and dc data were not reached.
- [11] (full text, C-007): supports the pristine low-pressure behavior (Tc to 8.5 K at 9.5 GPa); in a quasi-hydrostatic medium.
- [44] (full text, C-008): supports the τ0 range for cluster glasses; its zν range does not separate cluster from canonical glass; its δTf criterion, applied to the paper's fit, falls near its canonical range, not in its cluster range.
- Records of eleven further references ([8], [10], [12], [15], [16], [31], [38], [39], [40], [43], [48]; C-001, C-003, C-004, C-010 to C-017) matched by identifier lookup but were not opened (unverified); [34], [42] and the other references were not opened. [41] (supplement) is a placeholder.

## 7. Methods

- DAC transport with a solid medium: clean data, but no pressure uncertainty, no stated pressure at low T, no sample thickness (R only), and a single cell as far as stated.
- Evidence of superconductivity: zero resistance and field dependence at 147.2 GPa; volume fraction unknown, as the paper says.
- Hall: sound measurement; interpretation not identified in a multiband metal.
- XRD: standard analysis with the sensitivity limit stated; no error bars on lattice parameters.
- Sample: composition and homogeneity are in [37], not here; the polytype is supported by the main-text refinement.
- Magnetism: the fit reproduces the plotted shift; cluster against canonical glass not separated here.
- The largest methods gap is the absence of a control for the claimed cause (Topic 7 of `05_methods.md`).

## 8. What would settle the open questions

1. (Resolves I-1.) Pristine 2H-TaS2 from the same growth and a nonmagnetic dilute intercalant at similar x, in the same cell and medium, to 150 GPa. Or the x series of [37] under pressure.
2. Magnetic state at 100+ GPa (magnetization or muon), which would show whether Mn moments persist where superconductivity appears.
3. Susceptibility or ac shielding under pressure for the volume fraction of the 147.2 GPa state.
4. Synchrotron XRD to above 140 GPa, with error bars on a, c and c/a, to settle C-03 and the c/a upturn.
5. Hall at several temperatures with a two-band fit, to settle B-08 and B-09.
6. The Supplemental Material (Figs. S1 to S3) and the dc, memory and aging data for the glass state (A-10).
7. Pressure uncertainty, number of cells and crystals, and Tc by more than one criterion.

The smallest set that resolves the Major finding is item 1.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: the crystals predominantly retain the 2H framework | established |
| A-05: no ordered Mn superlattice | established (crystal-wide order excluded; local order untested) |
| B-02: no superconducting transition at low and intermediate pressure, unlike pristine | established (as Tc < 1.8 K) |
| B-04: zero resistance at 147.2 GPa | established (resistive; volume fraction unknown) |
| B-05: superconducting signatures near 100 GPa, Tc = 3.25 K at 147.2 GPa | established (Tc by the 90% criterion) |
| C-01: no resolvable structural transition to 132.7 GPa | established (laboratory sensitivity) |
| D-01: absence consistent with pair breaking by Mn moments | established as compatibility only |
| D-03: Mn magnetic intercalation "reshapes" the superconducting behavior (abstract) | established in part |
| D-04: Mn intercalation suppresses the native superconductivity and gives a distinct regime (conclusion) | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The single-crystal XRD pattern exhibits only sharp (00l) reflection… | 1 | Supported | none | High |
| A-02 | the c-axis lattice parameter increases from approximately 12.06 Å i… | 1 | Supported | none | High |
| A-03 | This lattice expansion is consistent with the accommodation of dilu… | 1 | Supported | none | Medium |
| A-04 | 2H-Mn0.089TaS2 predominantly retains the parent 2H framework | 2 | Supported | none | Medium |
| A-05 | without forming the ordered Mn superlattices typical of 1/3 or 1/4 … | 2 | Supported | none | Medium |
| A-06 | characteristic resistivity anomaly associated with the CDW transiti… | 1 | Supported | none | High |
| A-07 | suggesting that dilute Mn intercalation suppresses or strongly smea… | 2 | Supported | none | Medium |
| A-08 | The real part of the ac susceptibility exhibits a frequency (f)-dep… | 1 | Supported | none | High |
| A-09 | yields τ₀ = 3.044×10-9 s and zν’ = 4.036 [Fig. 1(d)] | 1 | Supported | none | Medium |
| A-10 | Both values fall within the typical range for cluster spin glass sy… | 2 | Partially Supported | Minor | Medium |
| A-11 | this field dependence suggests a contribution from magnetic scatter… | 1 | Cannot Evaluate | Minor | Low |
| B-01 | The temperature-dependent resistance remains metallic over the meas… | 1 | Supported | none | High |
| B-02 | No superconducting transition is detected in the low- and intermedi… | 2 | Supported | none | Medium |
| B-03 | Around 106.4 GPa, the low-temperature resistance shows a weak downt… | 1 | Supported | none | High |
| B-04 | Measurements performed in a 3He system at 147.2 GPa, however, revea… | 2 | Supported | none | High |
| B-05 | superconducting signatures emerge near 100 GPa and are progressivel… | 2 | Supported | none | Medium |
| B-06 | yielding μ0Hc2(0) ≈ 2.7 T. The corresponding superconducting cohere… | 1 | Supported | none | Medium |
| B-07 | α … changes sign and becomes positive at 14.2 GPa | 1 | Supported | none | High |
| B-08 | indicating that the dominant Hall response changes from electron-li… | 2 | Partially Supported | Minor | Medium |
| B-09 | The coincidence between the Hall sign reversal and the resistance m… | 2 | Partially Supported | Minor | Medium |
| B-10 | R10K increases steadily and forms a broad maximum between approxima… | 1 | Supported | none | High |
| B-11 | This correlation raises the possibility that a pressure-induced ele… | 2 | Unsupported | Minor | Medium |
| C-01 | no resolvable structural transition up to 132.7 GPa | 2 | Supported | none | Medium |
| C-02 | The diffraction profiles over the investigated pressure range can b… | 1 | Supported | none | Medium |
| C-03 | This differs from the structural modification reported alongside th… | 2 | Partially Supported | Minor | Medium |
| C-04 | The fit yields V0 = 117.93 ± 2.56 Å3, B0 = 36.04 ± 7.76 GPa, and B0… | 1 | Supported | none | Medium |
| C-05 | c/a becomes nearly pressure independent and then begins to increase… | 1 | Supported | none | Medium |
| C-06 | Such an anomaly may be related to changes in the electronic structu… | 2 | Unsupported | Minor | Medium |
| C-07 | the d002 value of 2H-Mn0.089TaS2 remains systematically larger than… | 1 | Cannot Evaluate | Minor | Low |
| D-01 | consistent with pair breaking by Mn-derived local moments, with add… | 2 | Supported | none | Medium |
| D-02 | magnetic pair breaking is … expected to play an important role in s… | 2 | Partially Supported | Minor | Medium |
| D-03 | These results demonstrate that dilute magnetic Mn intercalation sub… | 2 | Partially Supported | Major | Medium |
| D-04 | Compared with pristine 2H-TaS2, dilute magnetic Mn intercalation … … | 2 | Partially Supported | Major | Medium |
| D-05 | This contrast shows that dilute Mn intercalation does not simply sh… | 2 | Partially Supported | Minor | Medium |
| E-01 | In the high-pressure regime, 2H-TaS2 exhibits a second superconduct… | 1 | Supported | none | Medium |
| E-02 | from a cluster spin glass state at low Mn concentration to an in-pl… | 1 | Supported | none | Medium |
| E-03 | In the parent compound, the native low- and intermediate-pressure s… | 1 | Supported | none | Medium |
| E-04 | establishing nonstoichiometric magnetic intercalation as a promisin… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Akahama and Kawamura, J. Appl. Phys. 100, 043516 (2006) | metadata | unverified |
| C-002 | Klotz et al., J. Phys. D 42, 075413 (2009) | metadata | unverified |
| C-003 | Hohenberg and Halperin, Rev. Mod. Phys. 49, 435 (1977) | abstract | unverified |
| C-004 | Birch, Phys. Rev. 71, 809 (1947) | metadata | unverified |
| C-005 | Dong et al., Adv. Mater. 34, 2103168 (2022) | abstract | confirmed |
| C-006 | Li et al., J. Am. Chem. Soc. 148, 13644 (2026) | abstract | confirmed |
| C-007 | Freitas et al., Phys. Rev. B 93, 184512 (2016) (arXiv:1603.00425) | full_text | confirmed |
| C-008 | Kumar et al., Phys. Rev. B 102, 184414 (2020) (arXiv:2010.07141) | full_text | confirmed |
| C-009 | Anderson, J. Phys. Chem. Solids 11, 26 (1959) | metadata | unverified |
| C-010 | Zhao et al., Phys. Rev. B 101, 134506 (2020) | metadata | unverified |
| C-011 | Kvashnin et al., Phys. Rev. Lett. 125, 186401 (2020) | metadata | unverified |
| C-012 | Wang et al., Phys. Rev. B 97, 220504(R) (2018) | metadata | unverified |
| C-013 | Wang et al., Phys. Rev. Lett. 133, 056001 (2024) | metadata | unverified |
| C-014 | Xie et al., J. Am. Chem. Soc. 144, 9525 (2022) | metadata | unverified |
| C-015 | Miao et al., Phys. Rev. Lett. 136, 146501 (2026) | metadata | unverified |
| C-016 | Prescher and Prakapenka, High Pressure Res. 35, 223 (2015) | metadata | unverified |
| C-017 | Toby and Von Dreele, J. Appl. Cryst. 46, 544 (2013) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material (Figs. S1 to S3) was not supplied; the link in the paper is a placeholder and the publisher page returned HTTP 403. A-11 and C-07 are Cannot Evaluate, and A-04 is judged from the main-text refinement.
- [9] and [37] were read as abstracts only; the XRD detail of [9] and the TEM and dc-magnetization evidence of [37] were not reached.
- Thirteen sources (C-001 to C-004, C-009 to C-017) are unverified (records only, or an abstract that does not state the point); no verdict rests on them. [34], [42] and other references were not opened.
- Values read from plots (Tc, Hall slopes, c/a, lattice parameters, V) carry reading uncertainties given in `00_extraction.md`.
- The published version of the paper could not be opened; the review is of arXiv v1.
- The magnetic and nonmagnetic scattering contributions, the sample volume fraction and the sample dimensions are not in the paper and were not estimated.
