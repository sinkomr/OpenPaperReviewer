# Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-CONSISTENCY, C-CONTROLS, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY. No user concerns.

Techniques: conventional and atomic-resolution (S)TEM with image simulation and symmetry averaging; EDS; DFT total energies and HSE06 bands; diffuse-reflectance Tauc analysis; ion implantation and annealing. Ad hoc items were written for (S)TEM defect analysis, DFT and optics.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, images, structure files and DFT inputs available, and is every cited supplementary item supplied? | C-AVAILABILITY | p. 15–22, SI |
| P-2 | Are the same samples and values used in abstract, text, figures and conclusion, and do all listed anneal temperatures carry data? | C-CONSISTENCY | whole paper |
| P-3 | Can numbers (spacing, stoichiometry, energies, orientation angles) be recomputed, and do they agree? | C-CONSISTENCY | §2.2–2.5 |
| P-4 | Do figures show what the text says, with legible labels and scales? | C-CONSISTENCY | Figs. 1–4 |
| P-5 | Is there a comparison in which the claimed effect should be absent (un-implanted β by the same optics; disordered γ gap)? | C-CONTROLS | Fig. 2h,i |
| P-6 | Is each alternative (ordered nanodomains, β precipitates, oxygen-sublattice orientation relation, substrate or sample-form optics) tested by a measurement? | C-CONTROLS | §2.1–2.4 |
| P-7 | Does more than one independent measurement support each headline claim, and do conclusions match results? | C-EVIDENCE | abstract, §3 |
| P-8 | Do values lie beyond established limits or far from prior values without comment? | C-EVIDENCE | gaps, energies |
| P-9 | Are processing steps (averaging, FFT, Kubelka–Munk, Tauc window) described and robust, with raw data shown? | C-PROCESSING | Figs. 1, 2, 4 |
| P-10 | Is the number of lamellae, regions and β grains stated, and are representative images chosen by a stated rule? | C-STATISTICS | §2.1–2.5 |
| P-11 | Do reported gaps and energy differences carry uncertainties, propagated into comparisons? | C-UNCERTAINTY | Fig. 2f,i |
| P-12 | Is the boundary plane fixed by the images used, separately from the displacement vector (tilt series, edge-on imaging or g·R dark field)? | ad hoc (S)TEM; unverified judgement | §2.1 |
| P-13 | Are image-simulation matches quantitative and tested over thickness and defocus against all competing models? | ad hoc (S)TEM; unverified judgement | Figs. 1e, 2e, 3 |
| P-14 | Is the vacancy-configuration sampling large enough to claim a structure is favoured, with energies compared on a common reference? | ad hoc DFT; benchmark ref. 31 | §2.3 |
| P-15 | Were cell shape and volume relaxed if lattice distortion is claimed? | ad hoc DFT; unverified judgement | §2.3, §3 |
| P-16 | Is the optical gap compared with reference phases measured in the same sample form and by the same method? | ad hoc optics; benchmark ref. 37 | §2.3 |

## Part B: Reference triage

Record check: `scripts/verify_citations.py` on refs. 1–41 and 43–50 (48 match, 1 flagged: ref. 40 year, because the identifier given is the 2024 arXiv preprint of a 2026 journal citation). Ref. 42 (software web page) not checked. Ref. 47 carries a published correction (doi:10.1063/1.2204597); it is the HSE functional paper and no claim is affected by the existence of the notice. No retraction or expression of concern was returned for any record. The script matches first author and year; comparing titles by hand against Crossref/OpenAlex records found that the titles printed for refs. 5, 8, 11, 12, 15 and 27 are not the titles of the works at the cited DOIs.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 5 | one of several supports: Ga₂O₃ polymorph structures | p. 2 | title differs (record: "Non-volatile optoelectronic memory based on a photosensitive dielectric") | none | medium |
| 11 | APBs reported in implanted γ-Ga₂O₃; their atomic structure said not revealed | p. 3, 4 | title differs (record: "…structural damage and recovery in Sn ion-implanted β-Ga2O3") | none | high |
| 15 | γ-Ga₂O₃ radiation-hard Schottky diodes | p. 2 | title differs (record: "Proton damage effects in double polymorph γ/β-Ga2O3 diodes") | none | medium |
| 28 | prior orientation relationship | p. 3, 4, 11 | matches | none | medium |
| 30 | anisotropic strain, consistency with model | p. 13 | matches | none | medium |
| 31 | energies of γ configurations, comparison | p. 10 | matches | none | high |
| 36 | optical fingerprint: α, β, κ gaps | p. 10 | matches (authors after the first differ from those printed) | none | medium |
| 37 | β reference gap in Fig. 2i; fingerprint comparison | p. 8, 10 | matches | none | high |
| 40 | strain sensitivity of the gap | p. 10 | year differs (preprint identifier) | none | low |
| 8 | one of several supports: polymorphs | p. 2 | title differs (record: "Demonstration of Bixbyite-Structured δ-Ga2O3 Thin Films…") | none | low |
| 12 | background: β/γ transformation | p. 3, 4 | title differs (record: "…phase transformation in Si implanted β-Ga2O3") | none | low |
| 27 | background: APBs in implanted γ | p. 3, 4 | title differs (record: "Mg and Al-induced phase transformation and stabilization of Ga2O3-based γ-phase spinels") | none | low |
| 32–35 | β gap 4.8–5.0 eV | p. 10 | match | none | low |
| 41 | NiGa₂O₄ gap | p. 11 | matches | none | low |

Background, low priority, record matching: 1–4, 6, 7, 9, 10, 13, 14, 16–26, 29, 38, 39, 43–50 (42 not checked).

Incomplete or placeholder citations: two broken cross-references, "Hiba! A hivatkozási forrás nem található." (Hungarian for "Error! Reference source not found."), p. 13 and p. 15.

Relevant work not cited: none named.
