# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns. No core item was dropped except C-CONSISTENCY-4 (no panel pair is presented as two measurements of the same quantity that could be duplicates) and C-CONTROLS-2 (randomization and blinding do not apply to magnetometry). Techniques: STM topography, DC magnetometry, critical-scaling analysis, magnetocaloric (Maxwell relation). Ad hoc items were written for the last two; none for STM or DC magnetometry beyond the core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the supplementary material available? | C-AVAILABILITY | Figs. S2-S4 |
| P-3 | Do values and units agree everywhere? | C-CONSISTENCY | Figs. 2-7, text |
| P-4 | Do derived numbers recompute from the inputs? | C-CONSISTENCY | Fig. 7, sec. 3.2-3.3 |
| P-5 | Do figures show what the text says, with usable axes? | C-CONSISTENCY | all figures |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | criticality, MCE |
| P-7 | Are ordinary alternatives tested? | C-CONTROLS | interpretations |
| P-8 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-9 | Is there more than one line of evidence? | C-EVIDENCE | exchange range |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, sec. 4 |
| P-11 | Are any values beyond established limits? | C-EVIDENCE | M, axes, exponents |
| P-12 | Is each processing step described? | C-PROCESSING | MAP fits, Maxwell sum, splines |
| P-13 | Are raw data shown for headline results? | C-PROCESSING | M(H) |
| P-14 | Do results survive other processing choices? | C-PROCESSING | fit windows |
| P-15 | Number of samples and unit of replication? | C-STATISTICS | both compounds |
| P-16 | Effect sizes with uncertainties? | C-STATISTICS | exponents, sigma |
| P-17 | Are analysis choices disclosed? | C-STATISTICS | fit ranges |
| P-18 | Does scatter match the measurement? | C-STATISTICS | Fig. 3(c) |
| P-19 | Are uncertainties stated and propagated? | C-UNCERTAINTY | exponents, dSM, sigma |
| P-20 | Is calibration (mass, field) described? | C-UNCERTAINTY | magnetometry |
| P-21 | Is the fitted magnetization the order parameter of the transition (for an antiferromagnet, does uniform susceptibility diverge)? | ad hoc: Fisher 1962 [C-005] | sec. 3.2-3.3 |
| P-22 | Are exponents fitted over a stated asymptotic reduced-temperature window, with the critical isotherm and Widom relation? | ad hoc: Kouvel and Fisher 1964 [C-010] | Figs. 3, 5 |
| P-23 | Is an exchange-range inference from the long-range expansion distinguishable from the short-range value? | ad hoc: Fisher, Ma and Nickel 1972 [C-006] | Eq. (12) |
| P-24 | Is Maxwell-relation entropy checked where a first-order transition gives phase coexistence? | ad hoc: Liu et al. 2007 [C-009] | Fig. 7 |
| P-25 | Do the entropy curves satisfy the integral identity of the Maxwell relation against the isotherms? | ad hoc: thermodynamic identity (no source needed beyond Eq. (14)) | Fig. 7(a, d) |

## Part B: Reference triage

Record checks used Crossref and OpenAlex lookups and the record script. "Not found" means no matching record in those lookups, and for [12], [27], [28], [34], [35], [45], [46] also no hit in one web search each by title.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] | source of tricritical point (11.9 K, 750 Oe) | secs. 1, 3.3 | matches | none found | high |
| [24] | sole support for 6 K cluster freezing; growth and STM | secs. 2, 3.3, 3.4 | matches | none found | high |
| [37] | theoretical basis of Eqs. (11)-(12); also cited for Kouvel-Fisher | secs. 1, 3.2 | matches (but is not a Kouvel-Fisher source) | none found | high |
| [26] | support that fluctuation behaviour is insufficiently explored | sec. 1 | matches | none found | high (neutron exponents bear on the headline) |
| [39], [52] | basis of the two-sided iterative method | sec. 3.2 | match | none found | medium |
| [10] | one of four supports, A-type AFM | sec. 1 | mismatch: title, authors, page (real work: Cui, Lei, Shi, Xiang et al., Nano Lett. 23, 1652) | none found | medium |
| [11] | same | sec. 1 | mismatch: title and authors (PRL 129, 107204 is Ge, Kim, Chan, Vanderbilt et al.) | none found | medium |
| [12] | same | sec. 1 | not found (DOI has no record) | not checked | medium |
| [25] | deviations from universality classes | sec. 1 | mismatch: compound is MnSb2Te4, not MnSb4Te7 | none found | medium |
| [9] | one of four supports, A-type AFM | sec. 1 | matches | none found | low |
| [53], [54] | Maxwell relation | sec. 3.4 | match | none found | low |

Background references, other problems: [7] author list as cited (Wang, Xu, Li) differs from the record (Ding, Hu, Ye, Feng, Ni, Cao), and the record carries a publisher correction (26 May 2020); [27] not found (PRMaterials 7, 074204 is a different paper); [28] not found; [32] article number 07B533 should be 07B503, and the work concerns hard/soft magnetic multilayers, not topological phenomena; [34] not found; [35] not found (PRB 108, 094423 is a different paper); [45] not found; [46] not found (APL 122, 112405 is a different paper). The other references are background, low priority.

Incomplete citations: [12] has no article number. No "[ref]" placeholders.

Relevant work not cited: J.-Q. Yan et al., Phys. Rev. Materials 3, 064202 (2019) [C-001], which measured magnetization, spin-flop field and the neutron order-parameter exponent of MnBi2Te4 single crystals; a reader would expect it next to the exponents. The neutron paper of Ding et al. [7] is cited but its exponents are not compared.
