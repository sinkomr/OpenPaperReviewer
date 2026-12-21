# Review of "Pelletization pressure engineering of the superconducting properties of fluorine-doped PrFeAsO"

| | |
|---|---|
| Paper | arXiv:2611.10083v1 (journal DOI 10.1016/j.jallcom.2026.192424, J. Alloys Compd. 1087) |
| Notices on the paper | none found (arXiv abstract page and Crossref record checked) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 3f77e34), skill entry, unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplementary Information (Sections A and B, Tables ZT1-ZT3, Figs. Z1-Z14) was not supplied and arXiv lists no ancillary files; claims that rest on it are marked Cannot Evaluate. Citation verification is partial: seven outside sources were read in full or in abstract and confirmed, one abstract could not settle its point, and four were checked by bibliographic record only.

## 1. Summary

The paper presses PrFeAsO0.7F0.3 precursor powder at seven pressures (174 to 1131 MPa), releases the pressure and heats all samples with the same two-step schedule, then reports XRD, EDX, Raman, transport, magnetization and flux-flow data. It concludes that 870 MPa gives the best sample (onset Tc 44.2 K, the densest pellet, the best high-field Jc) and that pelletization pressure is "a relevant processing parameter". What holds: the measured values themselves (44.1 K against 39.6 K for the lowest pressure, a density maximum of about 54 % at S5, a Tc collapse to 37.7 K at the highest pressure) and the authors' own careful limits on interpretation. What does not: the claim is built on one sample per pressure with no replicate, the trends are irregular below 870 MPa, the lowest-pressure sample is nine times higher than the pressure the same group used earlier to obtain a higher onset Tc (48.3 K) for the same nominal composition, and the attribution to increased fluorine incorporation rests on a surface EDX measurement the authors themselves say cannot isolate the superconducting phase. The most important single reason is the lack of replication and of a low-pressure baseline.

**In plain language.** The authors squeezed the same powder into pellets at seven pressures before baking them identically, and measured how well each pellet superconducts. The pellet squeezed at 870 MPa had the best overall numbers and the one at the highest pressure was clearly worse. But there is only one pellet for each pressure, the numbers wander up and down at lower pressures, and an earlier paper from the same group got a higher transition temperature with a much gentler squeeze. So the data show that these seven pellets differ, not yet that pressure reliably controls the outcome.

## 2. What the paper establishes

- **The measurements are shown and mostly as described.** All samples are predominantly P4/nmm with weak FeAs and PrOF reflections (B-01, B-02); the relative density peaks at about 54 % for S5 (B-07); the onset Tc is 44.1 K for S5 and 39.6 K for S1 (D-01); S6 has the highest Jc at 0.5 T and S5 at 6 T (E-06); the Raman shifts are only about 1 cm-1 (C-03, C-06); the BSE phase assignments are standard (C-02); and the Bean method is a standard one, labelled as an effective Jc of porous samples (E-07).
- **The EDX-derived fluorine values rise with pressure** from about 0.12 to 0.20 (B-05), as a statement about the instrument's indicator.
- **The design is correctly described as processing, not high-pressure synthesis** (A-01, A-03), and the paper states clearly that density, microstructure, phase content and EDX fluorine co-vary and cannot be separated (F-03), and that the result is a correlation (F-04). These limits are accurate and are what the data support.
- **Practice done well:** one precursor batch, glove-box handling and sealed Ta tubes; long XRD scans with error bars; several Raman spots with low laser power; a stated caveat on every derived quantity (EDX, Jc, U0); the authors' own admission that the Hc2(0) cannot be derived from a 9 T range.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; each headline claim stands in a narrower form.

### 3.2 Major

**One sample per pressure, no baseline (D-02, F-02, F-01, B-04).** The non-monotonic dependence (D-02) is visible across seven single samples, with its clearest feature the Tc drop at S7. Below 870 MPa the trend is irregular (onset Tc: 39.6, 40.5, 42.3, 41.1 K; Tcmag flat within 1 K for S1-S4; a and V non-monotonic, B-04), so the scatter at fixed conditions may be about 1 K, comparable to the S5-S6 difference (0.7 K) on which "870 MPa is best" depends (F-01). The claim that pressure is "established" as a relevant processing parameter (F-02) goes beyond what one unreplicated series supports. The authors' earlier paper [6] (C-002, opened) pressed the same nominal composition at about 20 MPa and reports an onset Tc of 48.3 K, higher than any sample here, and the intro cites it as "~45 K" (A-04); the comparison is uncontrolled but means the missing low-pressure control could outperform the reported optimum. Evidence: Figs. 5c, 9b; C-002. Would resolve: replicate syntheses at 174, 870 and 1131 MPa in one furnace run, plus a sample at about 20 MPa; Fig. Z8 (S5 and S7), if it shows independent syntheses, would help.

**Fluorine incorporation is not shown (B-06, F-06, B-10).** The conclusion that increased F in the Pr1111 lattice "may have contributed" to the Tc rise rests on EDX x_act values (0.11 to 0.20) that the paper says cannot distinguish phases, on a lattice contraction of about 0.002 A, and on correlations that fail at S6-S7. On the WDS scale of [7] (C-001) the EDX range sits around optimal doping, and a continued rise of x_act from 0.18 to 0.20 would not explain a 6 K drop at S7. Alternatives (F loss that depends on density and pellet geometry, impurity content, batch scatter) are not tested. Would resolve: phase-resolved F quantification of S1, S5 and S7.

**The high-pressure deterioration is established only at S7 (D-06, B-03, B-10).** At 1044 MPa the response is close to 870 MPa and the lattice parameter is at its minimum; the lattice increase, the PrOF increase and the density loss coincide only at 1131 MPa, one sample. The secondary-phase evidence is in Supplementary Fig. Z1, not supplied (B-03, Cannot Evaluate); the proposed F transfer to PrOF (B-10) is untested.

**The Jc enhancement is overstated (E-05).** The text says S5's Jc is "approximately an order of magnitude higher" than S1 and S2. Figs. 8b and 9c give factors of about 1.5 (6 T) to 3 (0.5 T). S6 has the largest peak (about 1600 A/cm^2). Evidence: Fig. 8b, Fig. 9c, C-003. Would resolve: a table of Jc at fixed fields with uncertainties.

**"Most favorable overall" depends on the metric (F-01).** S5 leads on onset Tc, Tcmag, density, RRR and high-field Jc; S3 and S6 equal it in Delta T (2.5 K, D-04), S6 and S3 have sharper ZFC transitions (E-04, Contradicted as written) and S6 exceeds it in low-field Jc and in Hc2 at 0 T.

## 4. Minor and cosmetic points

- The stated Hc2 criterion (90 % of rho_55K) does not match Fig. 6a; the slope comparison with [6] (-6.3 T/K) is not like for like (D-07).
- The activation energy U0 compares only S5 and S6, over a fit window of 60 to 22 % of the normal-state resistivity, with no uncertainties; the high-field exponent rests on three points (D-08, D-09).
- Delta T falls as a step at S3, not progressively, and S5 is not narrower than S3 or S6 (D-04); RRR is flat to S4 and peaks only at S5 (D-05); Tcmag rises as a step at S5 (E-02); the offset between transport and magnetic Tc is 1.5-3.5 K, not 1-2 K (E-03); the two-step ZFC shape is present in S7 as well as S2 (E-01).
- The Raman shifts of the Fe and As modes are about 1 cm-1 and the As change rests on S1 alone (C-04, C-05).
- Pressure is applied twice (the second pelletization re-presses at the same pressure), which the abstract does not say (A-02).
- Citation form: [8] prints a wrong author list; [30] prints the wrong first author; [28] prints a title that does not match the record at PRL 61, 1662; the citation [38] (Maki 1966) at p. 21 is cited for porous-network current paths and its title does not suggest it (not opened); [31] and [8] are cited for density and connectivity effects that they do not report (B-08).
- The 60 K background subtraction in the Bean analysis is not needed for a loop width (E-07).
- The text says the best sample has Tc "5-6 K" above S1; the plotted difference is 4.5 K (D-01).

## 5. Concerns raised at intake

None: this was a standard review (the request stated that no questions would be answered).

## 6. References

Opened in full: [6] (the group's earlier phase-diagram paper) supports the Hc2 and Hirr slope values it is cited for, the lattice-contraction trend and the recipe, but reports a higher onset Tc than the "~45 K" cited (A-04); [7] supports the F-dependence of lattice and Tc and supplies WDS-measured fluorine as a scale; [41] reports Jc of order 10^3 A/cm^2 only at fields below 0.7 T; [9] supports the weak-link context. [8] and [31], cited together for density and connectivity effects, do not report them (Does not support). Abstract only: [13] supports its use; [30] supports use of EDS on this class but emphasizes F depth and surface effects; [21] could not be settled. Record only: [22], [27], [28], [38].

## 7. Methods

Sound: the single batch, glove-box handling, long XRD scans, full resistivity curves, several Raman spots, and honest caveats on EDX, Jc and U0. Gaps: no replicates, no baseline, no stated uncertainty on density, undocumented furnace and tube geometry, EDX not validated for F, fit windows and criteria for Tc, Hc2 and U0 not stated, and the unsupplied Supplement. Details in `05_methods.md` (ten topics; all 31 checklist items answered).

## 8. What would settle the open questions

1. Replicate syntheses at 174, 870 and 1131 MPa in a single furnace run, with a sample at about 20 MPa (smallest set that resolves D-02, F-01, F-02).
2. Phase-resolved F quantification (WDS on grains or an F-sensitive probe) of S1, S5 and S7 (B-06, F-06, B-10).
3. The Supplement: Fig. Z1 and Table ZT2 (B-03), Fig. Z3 (B-09), Table ZT3 (B-07), Fig. Z6 (C-01), Fig. Z7 (criteria), Fig. Z8 (reproducibility).
4. A table of Jc at 0.5, 2 and 6 T for all samples with uncertainties and dimensions (E-05, E-06).
5. The normal-state reference used for Hc2 and a like-for-like slope comparison with [6] (D-07); fit windows and uncertainties for U0 and eta (D-08, D-09).
6. A test of whether first-step or second-step pressure matters (A-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: a and V decrease with pressure to about 900 MPa, then increase | established in part |
| B-06: pressure influences F incorporation and phase formation | established in part |
| D-01: onset Tc 44.2 K, about 5 K above the lowest-pressure sample | established |
| D-02: non-monotonic dependence of the superconducting response | established in part |
| D-06: deterioration at higher pressure with larger lattice, more secondary phase, lower density | established in part |
| F-01: S5 (870 MPa) has the most favorable overall properties | established in part |
| F-02: pelletization pressure is a relevant processing parameter | established in part |
| F-06: F incorporation may have contributed to the Tc enhancement | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same precursor batch | 1 | Supported | none | Medium |
| A-02 | Identical two-step process | 1 | Partially Supported | Minor | Medium |
| A-03 | Pressure is pelletization only | 1 | Supported | none | High |
| A-04 | Optimal region and Tc in [6] | 1 | Partially Supported | Minor | High |
| A-05 | Pressure dependence of Tc varies with F content [13] | 1 | Supported | none | Medium |
| A-06 | Pelletization-only approach [21, 22] | 1 | Supported | none | Low |
| B-01 | Tetragonal P4/nmm main phase | 1 | Supported | none | High |
| B-02 | Weak FeAs and PrOF reflections | 1 | Supported | none | High |
| B-03 | PrOF constant to S6, higher in S7 | 2 | Cannot Evaluate | Major | Medium |
| B-04 | Lattice parameter a and V versus pressure | 2 | Partially Supported | Major | Medium |
| B-05 | EDX-derived fluorine content rises with pressure | 2 | Supported | none | Medium |
| B-06 | Pressure influences F incorporation and phase formation | 2 | Partially Supported | Major | Medium |
| B-07 | Relative density peaks at S5 | 1 | Supported | none | Medium |
| B-08 | Density and connectivity may contribute [31, 8] | 2 | Partially Supported | Minor | High |
| B-09 | Trend of a and V with x_act follows [6] | 2 | Cannot Evaluate | Minor | Medium |
| B-10 | F may reside in PrOF at higher pressure | 2 | Unsupported | Minor | Medium |
| C-01 | S5 has the most compact microstructure | 1 | Partially Supported | Minor | Medium |
| C-02 | BSE contrast assignments | 1 | Supported | none | Medium |
| C-03 | Three Raman modes | 1 | Supported | none | High |
| C-04 | Slight rise of Fe and As mode frequencies | 1 | Partially Supported | Minor | Medium |
| C-05 | Raman as complementary evidence of local change | 2 | Partially Supported | Minor | Medium |
| C-06 | Only modest Raman variations | 1 | Supported | none | High |
| D-01 | Onset Tc 44.2 K, about 5 K above the lowest-pressure sample | 1 | Supported | none | Medium |
| D-02 | Non-monotonic dependence of the superconducting response | 2 | Partially Supported | Major | Medium |
| D-03 | Non-monotonic normal-state resistivity | 1 | Supported | none | Medium |
| D-04 | Transition narrows toward S5 | 1 | Partially Supported | Minor | High |
| D-05 | RRR increases toward S5 | 1 | Partially Supported | Minor | High |
| D-06 | Deterioration at higher pressures with larger lattice, more secondary phase, lower density | 2 | Partially Supported | Major | Medium |
| D-07 | Hc2 slopes versus [6] | 1 | Partially Supported | Minor | Medium |
| D-08 | Relatively large effective activation energy | 2 | Partially Supported | Minor | Low |
| D-09 | Two field regimes in U0(H) | 1 | Partially Supported | Minor | Medium |
| E-01 | Two-step transition in S1, S2 and absent in S3-S7 | 1 | Partially Supported | Minor | Medium |
| E-02 | Magnetic Tc rises to S5 | 1 | Partially Supported | Minor | High |
| E-03 | Magnetic Tc is 1-2 K below transport Tc | 1 | Partially Supported | Minor | High |
| E-04 | S5 has the more clearly defined magnetic transition | 1 | Contradicted | Minor | Medium |
| E-05 | S5 Jc about an order of magnitude above S1 and S2 | 2 | Contradicted | Major | High |
| E-06 | S6 highest at 0.5 T, S5 at 6 T | 1 | Supported | none | High |
| E-07 | Jc from the Bean model | 1 | Supported | none | Medium |
| F-01 | S5 has the most favorable overall properties | 2 | Partially Supported | Major | Medium |
| F-02 | Pelletization pressure is a relevant processing parameter | 2 | Partially Supported | Major | Medium |
| F-03 | Contributions cannot be separated | 2 | Supported | none | High |
| F-04 | A processing-structure-composition-property correlation | 2 | Supported | none | Medium |
| F-05 | Relevance to other iron-based superconductors | 2 | Unsupported | Minor | High |
| F-06 | F incorporation may have contributed to the Tc enhancement | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. R. Rotundu, D. T. Keane, B. Freelon, S. D. Wilson, A. Kim, P. N. Valdivia, E. Bourret-Courchesne, R. J. ... | full_text | confirmed |
| C-002 | P. Singh, K. Kwatek, T. Zajarniuk, T. Palasyuk, C. Jastrzebski, A. Szewczyk, S. J. Singh, Electronic phase ... | full_text | confirmed |
| C-003 | R. S. Meena, A. Pal, K. V. R. Rao, H. Kishan, V. P. S. Awana, Electrical and Magnetic Behaviour of PrFeAsO0... | full_text | confirmed |
| C-004 | J. Zhao, Q. Huang, C. de la Cruz, J. W. Lynn, M. D. Lumsden, Z. A. Ren, J. Yang, X. Shen, X. Dong, Z. Zhao,... | full_text | confirmed |
| C-005 | D. Bhoi, P. Mandal, P. Choudhury, Normal-state transport properties of PrFeAsO1-xFy superconductor, Physica... | full_text | confirmed |
| C-006 | K. Iida, J. Hanisch, A. Yamamoto, Grain boundary characteristics of Fe-based superconductors, Supercond. Sc... | full_text | confirmed |
| C-007 | S. Arumugam et al., Effect of pressure on normal and superconducting state properties of iron based superco... | abstract | confirmed |
| C-008 | S. Kaciulis, A. Mezzi, et al., Chemical composition of superconducting SmFeAsO doped with fluorine, Surf. I... | abstract | confirmed |
| C-009 | C. Dong, Q. Xu, Y. Ma, Towards high-field applications: high-performance, low-cost iron-based superconducto... | abstract | unverified |
| C-010 | D. Marconi et al., The influence of pelletization pressure on normal and superconducting properties of (Bi,... | metadata | unverified |
| C-011 | C. P. Bean, Magnetization of high-field superconductors, Rev. Mod. Phys. 36, 31 (1964) | metadata | unverified |
| C-012 | T. T. M. Palstra, B. Batlogg, R. B. van Dover, L. F. Schneemeyer, J. V. Waszczak, Thermally activated dissi... | metadata | unverified |
| C-013 | K. Maki, Effect of Pauli paramagnetism on magnetic properties of high-field superconductors, Phys. Rev. 148... | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information (Sections A and B, Tables ZT1-ZT3, Figs. Z1-Z14) was not available; arXiv lists no ancillary files. B-03 and B-09 are Cannot Evaluate for that reason; B-04, B-07, C-01 and E-07 were judged without the tables and figures the main text points to.
- Sources checked by bibliographic record only: [22] (C-010), [27] Bean (C-011), [28] Palstra (C-012) and [38] Maki (C-013). [21] (C-009) was read in abstract only and the abstract does not settle its use. No verdict rests on these; the TAFF window comment in D-08 is an unverified judgement for an expert to check.
- Values read from plots (Figs. 1, 2, 4, 5, 8, 9) carry reading errors of about 0.2 K, 0.0001 A, 0.3 percentage points or 15 % (Jc), as stated in `00_extraction.md`.
- The review of [6] and [7] used the arXiv copies, not the journal versions.
- The whole method ran in a single agent with no fresh-context verification pass.
- The review does not judge the authors; no information about them was sought.
