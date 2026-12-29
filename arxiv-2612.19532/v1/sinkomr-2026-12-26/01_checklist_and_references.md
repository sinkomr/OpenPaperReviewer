# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: field-angle-resolved AC calorimetry (ad hoc items P-12 to P-16); zero-field and field-strength specific heat (covered by core items and P-16).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data available and is this stated? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY / C-PROCESSING | Figs. 2-4, S2 |
| P-3 | Do reported values carry uncertainties that reflect reproducibility? | C-UNCERTAINTY | A6, Tinv |
| P-4 | Is calibration (field alignment, axes, addenda) described? | C-UNCERTAINTY | p. 2, p. 9 |
| P-5 | Is there a null where the effect should be absent? | C-CONTROLS | Fig. 3(a), Fig. 4(b) |
| P-6 | Is every ordinary alternative tested by measurement or analysis? | C-CONTROLS | origin of A6 |
| P-7 | Do features survive other processing choices (fit form, subtraction)? | C-PROCESSING | fits, Schottky subtraction |
| P-8 | Do conclusions match results in strength? | C-EVIDENCE | abstract, summary |
| P-9 | Do independent measurements support the headline? | C-EVIDENCE | whole paper |
| P-10 | Do the same quantities agree across figures and text? | C-CONSISTENCY | A6, Hc2, C/T |
| P-11 | Number of samples and unit of replication; scatter in keeping with noise? | C-STATISTICS | one crystal |
| P-12 | Is the oscillation sign mapped to low enough T and H to identify the quasiclassical (Volovik) region? | ad hoc (C-003, C-005) | p. 4 |
| P-13 | Is the contribution of in-plane Hc2 anisotropy quantified and separated? | ad hoc (C-003, C-001) | SM p. 12 |
| P-14 | Is Fermi-velocity anisotropy separated from gap anisotropy? | ad hoc (C-006) | p. 3 |
| P-15 | Are nodes distinguished from a finite gap minimum (amplitude as H → 0, C(T) law)? | ad hoc (C-006) | p. 3, Fig. S1 |
| P-16 | Are Schottky and addenda terms subtracted and shown to be angle-independent? | ad hoc (C-005) | Fig. S2 |

No core card dropped.

## Part B: Reference triage

Record checks by `scripts/verify_citations.py` on DOIs located by Crossref title search (the paper prints none), in this run.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 39 Fukushima 2024 | method, axes, Hc2 anisotropy, two-component argument | pp. 2, 5, 9 | matches | none found | high |
| 7 Mine 2025 | basis for node direction and V-band attribution | pp. 2, 4, 5 | matches | none found | high |
| 44 Vorontsov 2006 | basis of sign-change argument | pp. 3, 4 | matches | none found | high |
| 45 Vorontsov 2007 | same | pp. 3, 4 | matches | none found | high |
| 3 An 2010 | same | pp. 1, 3, 4 | matches (Crossref search; script lookup rate-limited) | none found | high |
| 50 Shimizu 2016 | prior work in hexagonal superconductor | pp. 1, 3 | matches | none found | high |
| 14 Kittaka 2018 | contrast case for sign change | p. 3 | matches | none found | medium |
| 49 Kittaka 2013 | prior work | p. 3 | matches | none found | medium |
| 29 Mu 2021, 31 Zhao 2021, 32 Roppongi 2023, 33 Feng 2025, 34 Hossain 2025 | literature on gap structure; band-sensitivity argument | pp. 2, 4 | match | none found | medium |

Other references (1, 2, 4-6, 8, 9, 11-13, 15-28, 30, 35-38, 40-43, 46-48, 52-57): background, low priority; records match (12: Crossref search only, script lookup rate-limited). Ref. 23 (Neupert 2021) has a publisher correction (doi:10.1038/s41567-022-01528-9); it is cited as background. Ref. 10 (Volovik 1993): not checked (no DOI). Ref. 51 is a footnote. Ref. 31 is cited as an arXiv preprint.

Incomplete citations: none found.

Relevant work not cited:
- Duan et al., "Nodeless superconductivity in the kagome metal CsV3Sb5", arXiv:2103.11796 (C-015): penetration depth and specific heat described by two-gap s-wave; directly relevant to Fig. S1.
- Miranović et al., arXiv:cond-mat/0409371 (C-006): how field-angle specific heat separates nodes, finite gap minima and Fermi-velocity anisotropy.

## Citations table (outside sources)

| Id | Source | Identifier / URL read | Access | Supporting quotation |
|---|---|---|---|---|
| C-001 | Fukushima et al. (ref. 39), arXiv v1; published Nat. Commun. 15, 2888 not reachable | arXiv:2303.11072 https://arxiv.org/pdf/2303.11072v1 | full_text | "Note that −1 is multiplied so that the ratio becomes positive." |
| C-002 | Mine et al. (ref. 7) | arXiv:2404.18472 https://arxiv.org/pdf/2404.18472v3 | full_text | "the minimum SC gap is observed at the kF position along the GK direction" |
| C-003 | Vorontsov & Vekhter, PRL 96, 237001 (ref. 44) | arXiv:cond-mat/0601126 | full_text | "Below T0 , C(T, H) has a minimum when the field is applied along a nodal direction, while at higher T it has a maximum for this field orientation." |
| C-004 | Vorontsov & Vekhter, PRB 75, 224501 (ref. 45) | arXiv:cond-mat/0702225 | full_text | "At low fields and temperatures the minima in the heat capacity occur when the field is oriented along the nodal directions" |
| C-005 | An et al., PRL 104, 037002 (ref. 3) | arXiv:0911.3443 | full_text | "The sign reversal in A4 (T, H) is observed only at much lower temperatures (T ≤ 0.12Tc ) and lower fields (H ≤ 0.15Hc2)." |
| C-006 | Miranović, Ichioka, Machida, Nakai, "How to detect gap nodes of a superconductor by angle-resolved specific heat experiment?" | arXiv:cond-mat/0409371 | full_text | "extrapolation of maximum/minimum ratio R to B = 0 gives R = 1, i.e. disappearance of specific heat oscillation." |
| C-007 | Shimizu et al., PRL 117, 037001 (ref. 50) | doi:10.1103/PhysRevLett.117.037001 (abstract via https://api.openalex.org/works/doi:10.1103/PhysRevLett.117.037001) | abstract | "These behaviors in UPd2Al3 purely come from the superconducting nodal quasiparticle excitations, and can be successfully reproduced by theoretical calculations assuming the gap symmetry with a horizontal linear line node." |
| C-008 | Kittaka et al., JPSJ 87, 093703 (ref. 14) | arXiv:1807.08909 | abstract | "Except near Hc2, its fourfold specific-heat oscillation under an in-plane rotating magnetic field is unlikely to change its sign down to the lowest temperature of 0.06 K." |
| C-009 | Kittaka et al., JPSJ 82, 024707 (ref. 49) | arXiv:1212.3038 | abstract | "we did not observe any in-plane angular oscillation of C within the accuracy of dC/C~0.5%." |
| C-010 | Mu et al. (ref. 29) | arXiv:2104.06698 | abstract | "indicating that CsV3Sb5 is an s-wave superconductor." |
| C-011 | Feng et al. (ref. 33) | arXiv:2504.01763 | abstract | "This suggests the presence of two superconducting gaps with line nodes in the smaller one." |
| C-012 | Hossain et al. (ref. 34) | arXiv:2411.15333 | abstract | "the band with a gap opening at lower temperatures continues to host low-energy quasiparticles, possibly due to a nodal structure of the gap." |
| C-013 | Zhao et al. (ref. 31) | arXiv:2102.08356 | abstract | "A finite residual linear term of thermal conductivity at zero magnetic field and its rapid increase in fields suggest nodal superconductivity." |
| C-014 | Roppongi et al. (ref. 32) | arXiv:2206.02580 | abstract | "CsV3 Sb5 is a nonchiral, anisotropic s-wave superconductor with no sign change" |
| C-015 | Duan et al., "Nodeless superconductivity in the kagome metal CsV3Sb5" | arXiv:2103.11796 | abstract | "These results evidence nodeless superconductivity in CsV3Sb5 under ambient pressure" |
