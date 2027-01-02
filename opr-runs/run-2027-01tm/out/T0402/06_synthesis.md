# Review of "Point-contact enhanced superconductivity in trigonal PtBi2: quest for the origin of “high-Tc”"

| | |
|---|---|
| Paper | arXiv:2511.00920, v2 (published as Supercond. Sci. Technol. 39, 055004; published version not opened) |
| Notices on the paper | none found on the arXiv abstract page or the journal DOI record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports dV/dI measurements on point contacts to trigonal PtBi2: about 140 contacts with metal tips, 19 between two PtBi2 flakes and about ten silver-paint contacts. The central observation stands. Superconducting features usually vanish between 3 and 5 K, several times the ambient-pressure bulk value, reach 7-8 K in some contacts, need up to about 3 T to suppress, and are higher on average for contacts made at flake edges. The weaker part is the explanation. That pressure or strain is the primary cause is not shown: load is never varied, silver-paint contacts without applied load give 2.5-4.5 K, and surface superconductivity at about 3 K has been reported without any load. Ferromagnetic tips do not prevent the enhancement. The outlook toward topological superconductivity rests on other work.

**In plain language.** Touching a crystal of PtBi2 with a fine metal wire makes it superconduct at a much higher temperature than the crystal does on its own. The measurements show this many times over. Why it happens is less clear: the paper favours squeezing by the wire, but it did not test this by changing how hard the wire presses.

## 2. What the paper establishes

- Onset temperatures mostly of 3-5 K, with some above 5 K and a few near 8 K (C-01, C-03, C-04), several times the ambient-pressure bulk Tc (C-02), more than twice the earlier point-contact values for this phase (C-05) and above what hydrostatic pressure gives (D-07).
- Critical fields of up to about 3 T (C-06).
- Higher mean onset for edge than for plane contacts, 4.6 against 3.7 K for heterocontacts and 5.1 against 3.9 K for homocontacts (C-09, C-11; C-10 weaker), and homocontacts above heterocontacts (C-12). The histogram means were recomputed from the bars and agree.
- Enhancement with both normal and ferromagnetic tips (D-01, D-03), and between two PtBi2 flakes with no foreign metal (B-05, B-06).
- The spectra are treated correctly as non-spectroscopic: no gap is extracted, only onset temperature and field (B-01, B-02, B-03, B-07).
- A Sharvin lower bound of about 45-150 nm on contact size (A-04), XRD and EDX of the crystals (A-03), and correctly cited background on bulk Tc, Fermi arcs, pressure response and an ARPES null result (E-01, E-03, E-04, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Pressure or strain as the origin is not demonstrated (D-05, D-06)

The abstract says the common reason "may be related to pressure/strain"; Conclusion 1 says pressure/strain "is the primary origin". The evidence is analogy with other point-contact work, the edge-plane difference and the weak silver-paint signals. No load, strain or deformation is measured or varied. The abstract's "may" and the call on p. 7 for a more sophisticated origin soften this, but Conclusion 1 states it without a hedge, and the values of most contacts are close to those reported without load. Hydrostatic pressure gives only about 2 K [C-003], which the paper acknowledges, adding that a more sophisticated origin must be considered (p. 7).

Alternatives remain open. Tunnelling reports surface superconductivity at about 3 K, surviving about 2 T, on crystals with no contact load [C-006, C-007], and ARPES reports superconducting Fermi arcs near 10 K [C-012], although another ARPES study finds none down to 3 K [C-014]. The authors' earlier work favoured an interface electronic effect without ruling out pressure [C-001]. Edge contacts differ from plane contacts in exposed surface and damage as well as in load direction (D-08, minor). About five superconducting silver-paint contacts cannot discriminate (D-11, minor): if they followed the hard-contact frequency of onsets above 5 K (16 of 140), none of five would exceed 5 K with probability about 0.55.

What stands: how a contact is made affects its onset temperature, and pressure or strain is a candidate contributor. What would resolve it: force-controlled contacts on one spot, on edge and plane, with Tc against load; a larger silver-paint set.

#### I-2: Topological superconductivity rests on other work (E-09)

The abstract says "Our findings besides suggest" that t-PtBi2 is a promising candidate. Nothing measured here probes topology or pairing symmetry. The sentence is hedged and candidacy is cited on p. 2, but what "our findings" add toward topological superconductivity is not shown. The candidacy comes from ARPES studies of the surface arcs [C-012, C-013]; this paper adds that contacts superconduct at several kelvin. Whether the contact-enhanced state is topological is open.

## 4. Minor and cosmetic points

- B-04: p. 8 says the PtBi2 work of [15] "was only measured with a nonmagnetic electrode". Its abstract reports both ferromagnetic Ni and paramagnetic Ag tips on trigonal PtBi2 [C-002]. If the sentence means that only the Ag tips gave double-minimum spectra, it should say so; the full text was not reachable (Cannot Evaluate). The paper should also state that [15] already found the enhancement compatible with ferromagnetism.
- D-02: "no effect" of ferromagnetism is stronger than the data: effects of several tenths of a kelvin, or on field dependence and line shape, are not excluded. No suppression is seen; the 0.6 K difference between class means comes from the Cu contacts.
- D-08: a geometry dependence does not show that in-plane deformation raises Tc.
- D-11: the silver-paint data are compatible with a pressure contribution but do not favour it.
- C-07: "above a few Tesla" (p. 9) against measured 0.5-3 T.
- C-08: Fig. 2a is captioned as all heterocontacts but its legend totals 91 (98 with Tc2) against 140 in Fig. 3a,b; the Cu legend says 8 and nine markers are plotted.
- C-14, C-15: only one silver-paint contact is shown. Its field series loses the dip between 0.2 and 0.4 T, below the stated 0.5-2 T; the other values are not listed.
- D-09: Conclusion 4 says "statistically the same" enhancement for homo- and heterocontacts; the Results say homocontacts are higher (4.5 against 3.9 K).
- D-10: homocontacts show tip-metal doping is not required, not that it is excluded.
- D-04, D-12: "complex nature" and "confirmation" of surface superconductivity do not follow.
- D-13: silver-paint contacts have no applied load but can carry strain.
- A-01, A-02: statements about surfaces and crystals are made without data.
- A-05: no criterion threshold or uncertainty for Tc and Bc; the 5.7 K of Fig. 4 rests on a marginal feature.
- B-08, B-10: explanations offered without test; 1.5 K is unlikely to be why Andreev structure is absent.
- B-09: ξ is about 5 and 13 nm in the cited surface studies, and about 200 nm for bulk superconductivity.
- E-02: 3.5 K is six to seven times bulk, not ten.
- E-06: pressure is one attribution among several.
- E-05 (cosmetic): "Si and Ga" should be "Si and Ge".
- A-06 (cosmetic): the methods list Au tips; the data show Pt.
- Not tied to a claim: the spectra figure is labelled S2 but cited as S1 in places; Fig. S2 has two panels "(d)"; "Ni Tc2" is undefined; the Russian-edition volume of Ref. [23] looks like a typo (not verified).
- E-08: the source for the ferromagnetic-tip argument [38] could not be read.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Supporting their use: [34] (abstract), [13] (preprint), [9] (preprint), [11] (preprint), [1], [2], [19]. In part: [3] (values agree; "ten times bulk" does not follow), [4] and [10] (coherence length). To be stated more fully: [15] on the tips used (abstract only). Not read: [38]. No retraction or correction notice was reported for the records looked up; the DOI tried for [16] was not found and was not pursued.

## 7. Methods

Sound: treating the spectra as non-spectroscopic and using only onsets; a large number of contacts with histograms that allow means to be recomputed; homocontacts as a check against tip-metal doping; crystal characterisation; a stated lower bound on contact size. Gaps: no criterion or uncertainty for Tc and Bc and an undefined "Tc2"; no metal-by-geometry breakdown, success fraction or test of claimed sameness; no control of load; no data statement; a few labelling and list inconsistencies.

## 8. What would settle the open questions

1. Force-controlled contacts at fixed spots, edge and plane, with Tc against load (smallest set for I-1, with item 2).
2. Many silver-paint contacts, with their Tc and Bc listed.
3. Geometry-matched normal and ferromagnetic contacts with uncertainties, and a fuller statement about [15].
4. A table of all contacts: metal, geometry, R, Tc, Bc, criterion, crystal.
5. A probe of the character of the contact-enhanced state, for I-2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Tc mostly 3-5 K | established |
| C-02: several times bulk | established |
| C-03: up to 8 K with both tip types | established |
| C-06: enhanced critical field | established |
| C-09: edge above plane, heterocontacts | established |
| C-11: edge above plane, homocontacts | established |
| D-03: compatible with ferromagnetic tip | established |
| D-05: pressure/strain as common reason | established in part |
| D-06: pressure/strain as primary origin | established in part |
| E-09: candidate for topological SC | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cleaved vs as-grown surfaces | 1 | Unsupported | Minor | Medium |
| A-02 | crystal quality | 1 | Unsupported | Minor | Medium |
| A-03 | crystal characterisation | 1 | Supported | none | Medium |
| A-04 | contact size | 1 | Supported | none | Medium |
| A-05 | Tc and Bc criterion | 1 | Partially Supported | Minor | High |
| A-06 | tip materials listed | 1 | Partially Supported | Cosmetic | High |
| A-07 | number of contacts | 1 | Supported | none | High |
| B-01 | shape differs from Andreev | 1 | Supported | none | High |
| B-02 | critical current or heating | 2 | Supported | none | Medium |
| B-03 | no Andreev double minimum | 1 | Supported | none | Medium |
| B-04 | Ref. 15 electrodes | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | partial superconductivity in homocontacts | 1 | Supported | none | High |
| B-06 | homocontact shape | 1 | Supported | none | High |
| B-07 | two minima vanish separately | 1 | Supported | none | High |
| B-08 | origin of double structure | 2 | Unsupported | Minor | Medium |
| B-09 | coherence length and size | 1 | Partially Supported | Minor | High |
| B-10 | temperature and Andreev features | 2 | Unsupported | Minor | Medium |
| C-01 | Tc mostly 3-5 K | 2 | Supported | none | High |
| C-02 | several times bulk | 2 | Supported | none | Medium |
| C-03 | up to 8 K with both tip types | 2 | Supported | none | Medium |
| C-04 | numerous above 5 K | 1 | Supported | none | High |
| C-05 | double previous values | 2 | Supported | none | Medium |
| C-06 | enhanced critical field | 2 | Supported | none | Medium |
| C-07 | field above a few tesla | 1 | Contradicted | Minor | High |
| C-08 | Fig. 2a completeness | 1 | Contradicted | Minor | High |
| C-09 | edge above plane, heterocontacts | 2 | Supported | none | High |
| C-10 | edge above plane, Ni | 1 | Supported | none | Medium |
| C-11 | edge above plane, homocontacts | 2 | Supported | none | Medium |
| C-12 | homo above hetero | 1 | Supported | none | Medium |
| C-13 | soft contacts weak features | 1 | Supported | none | Medium |
| C-14 | soft-contact Tc range | 1 | Cannot Evaluate | Minor | Medium |
| C-15 | soft-contact Bc range | 1 | Contradicted | Minor | Medium |
| D-01 | no essential normal/FM difference | 2 | Supported | none | Medium |
| D-02 | ferromagnetism has no effect | 2 | Partially Supported | Minor | Medium |
| D-03 | compatible with ferromagnetic tip | 2 | Supported | none | High |
| D-04 | complex nature | 2 | Unsupported | Minor | Medium |
| D-05 | pressure/strain as common reason | 2 | Partially Supported | Major | Medium |
| D-06 | pressure/strain as primary origin | 2 | Partially Supported | Major | Medium |
| D-07 | exceeds hydrostatic pressure | 2 | Supported | none | Medium |
| D-08 | edge implies non-hydrostatic pressure | 2 | Unsupported | Minor | Medium |
| D-09 | same enhancement homo and hetero | 1 | Contradicted | Minor | Medium |
| D-10 | doping eliminated | 2 | Partially Supported | Minor | Medium |
| D-11 | soft and hard align with pressure | 2 | Partially Supported | Minor | Medium |
| D-12 | soft contacts confirm surface SC | 2 | Partially Supported | Minor | Medium |
| D-13 | soft contacts unstressed | 1 | Partially Supported | Minor | Medium |
| E-01 | bulk Tc below 1 K | 1 | Supported | none | High |
| E-02 | ten times bulk | 1 | Partially Supported | Minor | High |
| E-03 | superconducting Fermi arcs | 1 | Supported | none | Medium |
| E-04 | no superconductivity in ARPES | 1 | Supported | none | High |
| E-05 | doped Si and Ga | 1 | Contradicted | Cosmetic | High |
| E-06 | enhancement attributed to pressure | 1 | Partially Supported | Minor | Medium |
| E-07 | bulk pressure response | 1 | Supported | none | Medium |
| E-08 | Fe tips on conventional superconductors | 1 | Cannot Evaluate | Minor | Low |
| E-09 | candidate for topological SC | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. L. Bashlakov et al., Electron-phonon interaction and point contact enhanced superconductivity in trigonal PtBi2, Low Temp. Phys. 48, 747 (2022) | full_text | confirmed |
| C-002 | X. Di et al., Interface superconductivity in the point contact between topological semimetals polymorphic PtBi2 and ferromagnetic tips, Quantum Front. 3, 18 (2024) | abstract | confirmed |
| C-003 | J. Wang et al., Pressure-induced superconductivity in trigonal layered PtBi2 with triply degenerate point fermions, Phys. Rev. B 103, 014507 (2021) | abstract | confirmed |
| C-004 | Yu. G. Naidyuk and K. Gloos, Anatomy of point-contact Andreev reflection spectroscopy from the experimental point of view, Low Temp. Phys. 44, 257 (2018) | full_text | confirmed |
| C-005 | S. Schimmel et al., Surface superconductivity in the topological Weyl semimetal t-PtBi2, Nat. Commun. 15, 9895 (2024) | full_text | confirmed |
| C-006 | J. A. Moreno et al., Robust two-dimensional surface superconductivity and vortex lattice in the Weyl semimetal γ-PtBi2, arXiv:2508.04867 (2025) | full_text | confirmed |
| C-007 | H. Zhang et al., Atomic Visualization of Bulk and Surface Superconductivity in Weyl Semimetal γ-PtBi2, Chin. Phys. Lett. 42, 120708 (2025) | full_text | confirmed |
| C-008 | J. Zabala et al., Enhanced weak superconductivity in trigonal γ-PtBi2, J. Phys. Condens. Matter 36, 285701 (2024) | abstract | confirmed |
| C-009 | N. V. Gamayunova et al., Superconductivity in hole-doped germanium point contacts, Low Temp. Phys. 48, 136 (2022) | full_text | confirmed |
| C-010 | G. Shipunov et al., Polymorphic PtBi2: Growth, structure, and superconducting properties, Phys. Rev. Materials 4, 124202 (2020) | full_text | confirmed |
| C-011 | A. Veyrat et al., Berezinskii-Kosterlitz-Thouless Transition in the Type-I Weyl Semimetal PtBi2, Nano Lett. 23, 1229 (2023) | full_text | confirmed |
| C-012 | A. Kuibarov et al., Evidence of superconducting Fermi arcs, Nature 626, 294 (2024) | abstract | confirmed |
| C-013 | S. Changdar et al., Topological nodal i-wave superconductivity in PtBi2, Nature 647, 613 (2025) | abstract | confirmed |
| C-014 | E. O'Leary et al., Topography of Fermi arcs in t-PtBi2 using high-resolution angle-resolved photoemission spectroscopy, Phys. Rev. B 112, 085154 (2025) | full_text | confirmed |
| C-016 | L. Yin et al., Strain-sensitive superconductivity in the kagome metals KV3Sb5 and CsV3Sb5 probed by point-contact spectroscopy, Phys. Rev. B 104, 174507 (2021) | full_text | confirmed |
| C-017 | G. Sheet, S. Mukhopadhyay and P. Raychaudhuri, Role of critical current on the point-contact Andreev reflection spectra between a normal metal and a superconductor, Phys. Rev. B 69, 134507 (2004) | abstract | confirmed |
| C-018 | E. Tuuli and K. Gloos, Spin Polarization and Suppression of Superconductivity at Nanoscale Ferromagnet-Superconductor Interfaces, J. Low Temp. Phys. 178, 367 (2015) | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version was not opened; v2 of the preprint was reviewed.
- [15], [34], [8], [5], [6] were read as abstracts; [38] was not read. [3], [13], [1], [2], [4], [9], [10], [11], [14], [19], [32] were read as preprints, some in the relevant passages only or the abstract only.
- The raw spectra and per-contact values are not available; counts and values from Figs. 2, 3 and 5 were read from the figures, and overlapping markers may hide points.
- Contacts not shown cannot be checked (spectral shapes, silver-paint values).
- The arXiv listing abstract was seen only in paraphrase.
