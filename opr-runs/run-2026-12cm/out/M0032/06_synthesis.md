# Review of "Water isotope and salt effects on the thermal stability of hen egg-white lysozyme"

| | |
|---|---|
| Paper | arXiv:2612.38918v1 |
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

The paper reports CD and DSC melting of hen egg-white lysozyme in H2O and D2O, with and without four salts at 10–20 mM. The melting temperature is higher in D2O by 1–3 K in every pair, and the Na2CO3 solution melts 12–15 K lower and irreversibly. The salt-specific conclusions are not established: no halide or calcium salt moves the melting temperature by more than the stated uncertainty, and the one large salt effect comes with a rise in pH from about 5.5 to 10.7. The trend with ion hydration free energy and the statements about surface desolvation rest on that confounded point.

**In plain language.** The study heats a well-known protein until it unfolds. Heavy water makes it unfold at a slightly higher temperature, which fits earlier work. The data do not show that different dissolved salts stabilise or destabilise it through how strongly they hold water. The one big effect could simply be because that salt makes the solution strongly alkaline.

## 2. What the paper establishes

- Tm is higher in D2O than in H2O for every pair measured by DSC, clearly for the salt-free protein (353.0 vs 350.6 K) (E-01, C-02 in part; F-01).
- The Na2CO3 solution melts far lower, seen by both CD and DSC, and does not refold on cooling (B-01, D-08 in part, A-05).
- Unfolding is endothermic with positive ΔS, and ΔG at 298 K is positive (C-05, C-06).
- The D2O result is consistent with a stronger hydrophobic effect, as one explanation (E-03).
- Sound practice shown: buffer-free solutions with pH and pD reported, two complementary techniques, flagging of the irreversible case as apparent, and ΔH values that agree with the areas of the plotted thermograms.

## 3. Main problems

### 3.1 Critical

#### I-1: Halide and calcium effects are not resolved (B-03, B-04, D-06, A-04, E-06)

Table 2 gives Tm (K) of 350.6±0.4 (H2O), 351±2 (NaCl), 351±2 (NaBr), 350.5±0.4 (CaCl2), and 353.0±0.4, 354±1, 353.5±0.5, 352±1 in D2O. No difference from the solvent exceeds its combined uncertainty. CD shows about +1.4 K for NaBr from one plotted curve each, with no replicates reported; no chloride curve is shown. All four NaCl and NaBr differences are nominally positive (0.4–1 K), but none is resolved, and CaCl2, also a chloride, is nominally lower. Published DSC of this protein at 2–10 mM finds sub-kelvin shifts for chloride (bromide was not tested) and no general Hofmeister order [C-013]. The exclusion mechanism offered has no measurement, and one of its two sources reports bromide binding [C-005]. The premise that 10 mM suffices to see ion-specific effects is asserted, not shown. Replicate DSC at matched pH with precision near 0.1 K, over a concentration series, would settle it.

![Figure 5 of the paper](figures/fig5.png)

*Note the vertical scales, the absence of error bars, and the salt-free solution placed at −430 and −1050 kJ/mol. The D2O cation points lie on a line, but their differences are within about 1.4 combined uncertainties. From Fig. 5 of Rajterič et al., arXiv:2612.38918v1 (the PDF states CC BY 4.0); cropped.*

#### I-2: The hydration-free-energy relationship and desolvation mechanism (D-01, D-02, E-02, E-07)

In the anion panel a line runs between one carbonate point and a cluster; in the cation panel there are two salts and the salt-free point, spanning 0.7 K in H2O. In D2O the three points do fall on a line (352, 353, 354 K), but adjacent differences are 1±1.1 K. The salt-free solution has no added ion, yet is given an x-value that the paper does not explain. Calcium shows no destabilisation (350.5 vs 350.6 K). No hydration or solvation is measured. Four or more salts per series at matched pH would test the relationship.

#### I-3: The isotope–salt interaction (E-08, D-04, D-10)

The drop in Tm caused by CaCl2 is 0.1±0.6 K (H2O) and 1.0±1.1 K (D2O). For carbonate it is 13.4±0.5 and 14.7±0.5 K, but at pH 10.7 and pD 11.3. The isotope shifts of the salts (1.1–3 K, errors 0.4–2.2 K) are not separated. The paper notes the large statistical error and asks for more measurements (§3.3), but its conclusion that the effect is stronger in D2O does not carry that caveat. Matched pH/pD controls and more replicates are needed.

### 3.2 Major

#### I-4: The carbonate result is confounded with pH (D-08, E-04, E-05)

The carbonate solution is at pH 10.7 against 5.5–6.0 elsewhere. The paper itself says charge may contribute, but its conclusions treat the result as an ion effect. A carbonate-free control at pH 10.7 would separate the two. The same confound limits the abstract's statements that ion hydration is important and that ions influence the thermodynamics. ΔG shows no resolved dependence on solvent or salt, although ΔH at Tm differs for some solutions (in D2O, NaCl and NaBr are 40–50 kJ/mol below salt-free).

#### I-5: Heat capacity, 298 K values and their uncertainties (C-03, C-04, D-03)

Fitted ΔCp spans 1.1–4.9 kJ/(mol·K), below the 6.4–9.5 quoted for lysozyme [C-012]. The Table 3 errors on ΔH and ΔS are copies of those in Table 2, although ΔCp uncertainty alone adds about 16 kJ/mol for H2O; propagation gives ±17 to ±40 kJ/mol. With literature ΔCp, ΔG(298) for H2O would be 25–38 instead of 54 kJ/mol. The CaCl2 argument about fewer hydrogen bonds uses these differences, and pure D2O is lower still. A ΔH-versus-Tm determination of ΔCp would settle it.

#### I-6: Isotope stabilisation is shown by Tm only (E-01)

Tm is higher in D2O in all five pairs, but ΔG(298) is equal within error, so the thermodynamic parameters cited in the abstract are not evidence of greater stability. The paper's ref. [4] reports higher Tm with lower ΔH and nearly unchanged stability [C-001].

#### I-7: Concentration range and water structure (D-05, D-07)

The model cited for clathrates that are more stable in D2O contains no D2O [C-006]. The reference cited for the range of validity finds no Hofmeister ordering at 2–10 mM [C-013].

## 4. Minor and cosmetic points

- The net charge of −2 at pH 11 is not in the cited source [21], whose Table 1 gives +7 up to pH 10 and which quotes an isoelectric point of 11.35 [C-008]. No conclusion depends on the value (A-02).
- Of the references for stability at pH 11, [24] shows the fold persisting without heating [C-011]; [22] is about immunoglobulin production [C-009] and [23] was read only as an abstract [C-010]. Thermal stability there is not shown (A-03).
- The stronger hydrophobic effect is stated as the cause in §3 (B-06, C-07); the data allow it but do not single it out. The abstract's "consistent with" wording holds.
- Salt solutions sit 0.5–0.6 pH units above the salt-free control (A-01).
- "Approximately 15 degrees" is about 12 K in the H2O CD curves (B-01).
- "Consistently about 2 degrees" covers 1.1–3 K (C-02); CD does not resolve an isotope shift for carbonate (B-05).
- Reversibility of the other solutions is stated but not shown (A-06); NaCl and CaCl2 CD curves are not provided (B-02).
- Two runs; D2O + CaCl2 ΔS = 1.387 against ΔH/Tm = 1.391 at a quoted ±0.001 (C-01).
- Introductory citations: [5] and [8] are used for explanations their abstracts do not give (F-02, F-03); [16] concerns cloud points (F-04).
- §3.2 says "table 1" where Table 2 is meant. §1 calls the state with exposed nonpolar residues "native" where "unfolded" is meant. Ref. [7] is dated 2002 but its DOI record says 2022.
- Unchecked: the hydration free energies, novelty, and the CD-quality citation (D-09, E-09, B-07).

## 6. References

Full text: [14] supports chloride stabilisation at high concentration but not bromide exclusion; [15] has no D2O; [16] shows the correlation for cloud points; [21] contradicts the charge value; [22] does not support; [26] supports the relations and gives higher ΔCp; [30] supports concentration dependence only. Read as abstract: [4] supports the Tm statement; [13], [24] in part; [5], [8], [23] could not be judged from the abstract. Not read: [7], [31].

## 7. Methods

Buffer-free preparation and two techniques are strengths. Gaps: unmatched pH and pD; no rescans shown for most solutions; weakly constrained ΔCp with unpropagated error; no CD midpoints or replicates; Fig. 5 without error bars and with an arbitrary solvent abscissa; no data deposited.

## 8. What would settle the open questions

Smallest set for the Critical findings (first three):

1. Solvent at pH 10.7 / matched pD without carbonate, and carbonate solution brought to pH 6.
2. Replicate DSC (n ≥ 3) of all solutions at matched pH with Tm precision near 0.1 K, with error bars in Fig. 5 and no solvent point on the ion axis.
3. A concentration series (10 mM to 1 M) with at least four anions and four cations.
4. ΔCp from ΔH versus Tm across pH; propagated uncertainties.
5. Rescans, deposited thermograms and CD data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Bromide and chloride stabilise HEWL | not established |
| D-01: Linear Tm–hydration free energy relation | not established |
| D-02: Strongly hydrated ions destabilise by dehydration | not established |
| D-08: Carbonate ion destabilises | established in part |
| E-01: D2O stabilises in all systems | established in part |
| E-02: Ion effects follow hydration free energy | not established |
| E-03: Consistent with stronger hydrophobic interactions | established |
| E-04: Isotope and ion hydration both important | established in part |
| E-05: Solvent and ions largely influence thermodynamics | established in part |
| E-06: Kosmotropes destabilise, chaotropes stabilise | not established |
| E-07: Kosmotropes desolvate the surface | not established |
| E-08: Effect stronger in D2O | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | pH unchanged by non-carbonate salts | 1 | Partially Supported | Minor | High |
| A-02 | Net charge −2 at pH 11 | 1 | Contradicted | Minor | High |
| A-03 | HEWL stable at pH 11 (refs 22–24) | 1 | Partially Supported | Minor | Medium |
| A-04 | Ionic strength sufficient for ion-specific effects | 2 | Unsupported | Major | Medium |
| A-05 | Na2CO3 unfolding is irreversible | 1 | Supported | — | High |
| A-06 | Other solutions unfold reversibly | 1 | Cannot Evaluate | Minor | High |
| B-01 | Carbonate solution unfolds about 15 K lower | 1 | Partially Supported | Minor | High |
| B-02 | Other salts' CD curves resemble NaBr | 1 | Cannot Evaluate | Minor | High |
| B-03 | Bromide and chloride stabilise HEWL | 2 | Unsupported | Critical | High |
| B-04 | Halide ions excluded from the surface | 2 | Unsupported | Major | Medium |
| B-05 | D2O raises the CD transition regardless of ions | 1 | Partially Supported | Minor | High |
| B-06 | Cause: stronger hydrophobic effect | 2 | Unsupported | Minor | Medium |
| B-07 | Salts can affect CD spectra quality | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Uncertainties from two independent runs | 1 | Partially Supported | Minor | High |
| C-02 | Tm about 2 K higher in D2O | 1 | Partially Supported | Minor | High |
| C-03 | Thermodynamic functions at 298 K | 2 | Partially Supported | Major | High |
| C-04 | ΔCp from the General model | 2 | Unsupported | Major | Medium |
| C-05 | ΔG positive at 298 K | 1 | Supported | — | High |
| C-06 | ΔH and ΔS positive on unfolding | 1 | Supported | — | High |
| C-07 | Cause of the D2O shift; agreement with [4,6,7] | 2 | Partially Supported | Minor | Medium |
| D-01 | Linear Tm–hydration free energy relation | 2 | Unsupported | Critical | High |
| D-02 | Strongly hydrated ions destabilise by dehydrating the surface | 2 | Unsupported | Critical | High |
| D-03 | CaCl2 lowers ΔH, ΔS: fewer bonds broken | 2 | Unsupported | Major | High |
| D-04 | Isotope shift larger with chaotropes | 2 | Unsupported | Major | High |
| D-05 | Clathrates around chaotropes, more stable in D2O | 2 | Unsupported | Major | Medium |
| D-06 | Chaotropes stabilise without contacting surface solvent | 2 | Unsupported | Major | High |
| D-07 | Mechanism valid at these concentrations | 2 | Unsupported | Major | High |
| D-08 | Carbonate ion destabilises HEWL | 2 | Partially Supported | Major | High |
| D-09 | Carbonate hydration free energy | 1 | Cannot Evaluate | Minor | Medium |
| D-10 | Isotope–salt interaction suggested | 2 | Unsupported | Major | High |
| E-01 | D2O stabilises in all systems | 1 | Partially Supported | Major | High |
| E-02 | Ion effects follow hydration free energy | 2 | Unsupported | Critical | High |
| E-03 | Consistent with stronger hydrophobic interactions | 1 | Supported | — | Medium |
| E-04 | Isotope and ion hydration both important | 2 | Partially Supported | Major | High |
| E-05 | Solvent and ions largely influence structure and thermodynamics | 2 | Partially Supported | Major | High |
| E-06 | Kosmotropes destabilise, chaotropes stabilise | 2 | Unsupported | Critical | High |
| E-07 | Kosmotropes partially desolvate the surface | 2 | Unsupported | Critical | High |
| E-08 | Effect stronger in D2O | 2 | Unsupported | Critical | High |
| E-09 | Comparative studies remain limited | 1 | Cannot Evaluate | Minor | Low |
| F-01 | D2O raises unfolding temperature | 1 | Supported | — | Medium |
| F-02 | Cause: reduced surface area | 2 | Unsupported | Minor | Medium |
| F-03 | Compensation and flexibility (ref 8) | 2 | Unsupported | Minor | Medium |
| F-04 | Hofmeister series and hydration free energy | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Makhatadze G. I. (doi:10.1038/nsb1095-852) | abstract | confirmed |
| C-002 | Cioni P. (doi:10.1016/S0006-3495(02)75666-X) | abstract | confirmed |
| C-003 | Efimova Y. M. (doi:10.1002/bip.20645) | abstract | confirmed |
| C-004 | Tadeo X. (doi:10.1021/bi0613426) | abstract | confirmed |
| C-005 | Francisco O. A. (doi:10.1039/c8ra10303h) | full_text | confirmed |
| C-006 | Hribar B. (doi:10.1021/ja026014h) | full_text | confirmed |
| C-007 | Janc T. (doi:10.5488/cmp.19.23601) | full_text | confirmed |
| C-008 | Brudar S. (doi:10.3390/biom9020065) | full_text | confirmed |
| C-009 | Murakami F. (doi:10.1023/A:1007936629501) | full_text | confirmed |
| C-010 | Bakshi K. (doi:10.1007/978-1-62703-673-3_17) | abstract | confirmed |
| C-011 | Hameed M. (doi:10.2174/092986609787049448) | abstract | confirmed |
| C-012 | Seelig J. (doi:10.1021/acs.jpcb.3c00882) | full_text | confirmed |
| C-013 | Bye J. W. (doi:10.1002/pro.2355) | full_text | confirmed |
| C-014 | Chakrabarti G. (doi:10.1021/bi982461r) | abstract | confirmed |
| C-015 | Blumlein A. (doi:10.1016/j.bbapap.2013.06.001) | abstract | confirmed |
| C-016 | Greenfield N. J. (doi:10.1038/nprot.2006.204) | abstract | confirmed |
| C-017 | Marcus Y. (doi:10.1039/FT9918702995) | metadata | unverified |
| C-018 | Chen C.-H. (doi:10.1007/978-3-031-08605-2) | metadata | unverified |

## Appendix C: Limits of this review

- Abstract only: refs 4, 5, 6, 8, 13, 23, 24, 29 and the CD protocol. Refs 7 and 31: record only. Ref. 25 (vendor note) was not reachable under the session network policy, nor was the repository copy of ref. 29.
- Ref. 2 was not record-checked (DOI not parsed by the script). Refs 1, 3, 9–12, 17–20, 27, 28 were record-checked only.
- No raw data, fits or supplement exist. Values from figures were digitised from the PDF's vector paths; CD half-rise temperatures depend on baseline choice (about ±1.5 K).
- The heat-capacity benchmark comes from one source at pH 2.5 and its quoted range; no near-neutral or alkaline-pH benchmark was obtained.
- The propagated uncertainties treat ΔH, ΔCp and Tm as independent.
- The arXiv abstract page was checked; the journal page was not.
