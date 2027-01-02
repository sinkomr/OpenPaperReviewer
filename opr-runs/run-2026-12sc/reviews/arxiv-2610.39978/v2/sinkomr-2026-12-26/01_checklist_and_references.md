# Phase 1: Checklist and reference triage

## Part A: Checklist

| P | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do T_S, T_S′, T_C, T*, E_C, zν and ρ⊥ carry uncertainties and a stated way of obtaining them? | C-UNCERTAINTY | Figs 2–5 |
| P-3 | Is the geometry (W/L, contact positions, mixing of ρ∥ into ρ⊥) calibrated? | C-UNCERTAINTY | Methods, Figs 2–3 |
| P-4 | Is there a control where the anisotropy should be absent, and does the control discriminate? | C-CONTROLS | ED 3, ED 4 |
| P-5 | Are heating, contacts and inhomogeneity tested by measurement? | C-CONTROLS | Figs 2–4, ED 3–6 |
| P-6 | Are ρ⊥ symmetrization, integration of dV/dI, ρ0 subtraction and scaling fits described and robust? | C-PROCESSING | Methods, Figs 4–5 |
| P-7 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations, with more than one independent kind of measurement? | C-EVIDENCE | H1–H6 |
| P-8 | Do abstract and conclusion match the results in scope? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values and ranges agree between text, figures and captions? | C-CONSISTENCY | whole paper |
| P-10 | How many devices support each result, and were data selected? | C-STATISTICS | Figs 2–5, ED 7–8 |
| P-11 | Do measurement pairs related by reciprocity (swapped current and voltage leads) agree, and does the 90° test separate anisotropy from inhomogeneity? | ad hoc (transverse-resistance anisotropy); benchmark: Büttiker reciprocity as given by Texier & Montambaux, arXiv:1506.08224, Eq. (10) | ED 3 |
| P-12 | Is transverse resistance from non-uniform current paths excluded where ρ∥ changes fast? | ad hoc (same); benchmark: Sengupta et al., arXiv:2407.16662 | Figs 2–4 |
| P-13 | Is electron overheating excluded as the origin of non-ohmic I–V (power or temperature dependence of threshold)? | ad hoc (nonlinear transport); benchmark: Altshuler et al., arXiv:0810.4312 | Fig. 4, ED 5–8 |
| P-14 | Is the scaling collapse tested over a stated range with E_C fixed independently and an uncertainty on zν? | ad hoc (finite-size/temperature scaling); no benchmark opened: unverified judgement | Fig. 5d |

Techniques listed: DC/lock-in magnetotransport, transverse-resistance anisotropy, nonlinear (dV/dI) transport, scaling analysis. Ad hoc items were written for the last three. No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` against the identifiers found or recalled for each entry; refs 19, 20, 21 and 30 were matched by search.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Wietek 2022 | theoretical basis for stripes from doping | intro, p. 4 | matches | none found | high |
| [19] Xia 2026 | device method; comparison for Fermi surfaces | p. 2–4 | matches (preprint title differs: "Simulating high-temperature superconductivity in moiré WSe2") | none found | high |
| [17] Xia 2025 | device method, scaling method | p. 2, 6 | matches | none found | high |
| [12] Jin 2021 | prior moiré stripe domains | p. 4 | matches | none found | medium |
| [55] Walmsley & Fisher 2017 | basis of anisotropy method | Methods | matches | none found | medium |
| [56] Sengupta 2025 | alternative (inhomogeneity) | Methods | record found as arXiv:2407.16662 (2024); journal version not opened | none found | high |
| [50] Fernandes & Venderbos 2020 | strain pins direction | p. 4 | matches | none found | medium |
| [51] Taillefer 2009 | cuprate analogy | p. 4 | matches | none found | medium |
| [33] Cao 2021 | basis of transverse method | p. 3 | matches | none found | medium |
| [41] Zhang 2025 | validity of non-topological mapping | p. 2 | matches (DOI 10.1038/s41567-025-02876-y) | none found | low |
| [53] Grüner 1988 | sliding density-wave behaviour | p. 5 | matches | none found | medium; no open copy found |

Background, low priority: [1]–[11], [13], [14], [16], [18], [20]–[32], [34]–[40], [42]–[49], [52], [54]. Records with a DOI matched, except [52] (the DOI record is a 2018 reissue of the 1994 book). [30] (Mak & Shan, National Science Review 13, nwag069) was not checked. In the reference list [21] prints its authors in a garbled order ("Erekle Jmukhadze, S. O., …").

Incomplete or placeholder citations: none.

Relevant work not cited: none added. [19] itself is relevant to the Hall-density claim in a way the paper does not discuss (it attributes a similar reconstruction to antiferromagnetic order).
