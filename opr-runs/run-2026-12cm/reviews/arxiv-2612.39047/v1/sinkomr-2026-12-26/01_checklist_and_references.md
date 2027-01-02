# Phase 1: Checklist and reference triage

Techniques central to the headline: Mn L3 RIXS with circular polarization (ad hoc items written); current-field chirality poling read by nonreciprocal transport (ad hoc); linear spin-wave modelling (ad hoc). XRD, VSM and XAS/XMCD are supporting characterisation (core cards only). No core card was dropped.

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, with a locator? | C-AVAILABILITY 1 | p. 9 |
| P-2 | Is code or analysis detail sufficient? | C-AVAILABILITY 2 | p. 9, SI |
| P-3 | Are uncertainties given for headline quantities? | C-UNCERTAINTY 1 | splitting, energies |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | splitting, CD area |
| P-5 | Are energy zero, resolution and polarization calibrated? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | racemic device, θ = 75°, high T |
| P-7 | Blinding or pre-fixed analysis? | C-CONTROLS 2 | RIXS |
| P-8 | Are ordinary alternatives for CD tested by measurement? | C-CONTROLS 3 | geometry, device differences |
| P-9 | Is each processing step described? | C-PROCESSING 1 | self-absorption, normalisation |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | ED Fig. 4 |
| P-11 | Robust to processing choices? | C-PROCESSING 3 | CD subtraction |
| P-12 | Evidence strength against size of claim? | C-EVIDENCE 1 | headline claims |
| P-13 | Independent lines of evidence? | C-EVIDENCE 2 | chirality, magnon origin |
| P-14 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-15 | Values beyond established limits? | C-EVIDENCE 4 | splitting, CD contrast |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Recomputable numbers? | C-CONSISTENCY 2 | q, L, J |
| P-18 | Do figures show what text says? | C-CONSISTENCY 3 | Fig. 3, ED Fig. 6 |
| P-19 | Separate measurements show separate data? | C-CONSISTENCY 4 | Fig. 3, ED Figs. 5, 6 |
| P-20 | Number of independent devices and repeats stated? | C-STATISTICS 1 | Fig. 3 |
| P-21 | Effect sizes with uncertainty? | C-STATISTICS 2 | CD |
| P-22 | Selection and exclusion disclosed? | C-STATISTICS 3 | θ points |
| P-23 | Scatter consistent with error bars? | C-STATISTICS 4 | Fig. 3 |
| P-24 | When CD is derivative-like and the splitting is below the linewidth, is the splitting extracted with a line-shape model rather than read from lobe separation? | ad hoc: prompted by the unresolved splitting in Biniskos et al. [C-001]; line-shape fit as in the CrSb neutron study [C-004] | p. 6 |
| P-25 | Is RIXS-CD assigned to magnon chirality only after non-chiral (symmetry) sources are excluded? | ad hoc: Furo, Hariki, Kuneš, arXiv:2508.04388 [C-010] | Fig. 3 |
| P-26 | Are magnon selection rules and polarization factors consistent with the RIXS spin-operator theory? | ad hoc: Haverkort, arXiv:0911.0706 [C-014] | Eq. 3, SI III |
| P-27 | Is chirality poling verified on the measured devices and states? | ad hoc: Masuda et al., arXiv:2205.13112 [C-009] | ED Fig. 3 |
| P-28 | Do model ordering wavevector and exchange values match the sample at the measurement temperature? | ad hoc: Glasbrenner et al., arXiv:1408.4719 [C-008] | p. 4, p. 9 |

## Part B: Reference triage

Record checks by `verify_citations.py` on identifiers (reference numbers as in the paper).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [48] Udvardi 2006 | source of exchange constants | pp. 4, 9 | matches | none found | high |
| [31] Herpin & Mériel 1961 | source of L = 0.28 / pitch | pp. 1, 4 | matches | none found | high |
| [38] Biniskos 2025 | RIXS-CD on altermagnet | p. 2 | matches | none found | high |
| [39] Liu 2024 | altermagnet splitting value | p. 6 | matches | none found | high |
| [40] Faure 2026 | altermagnet splitting value | p. 6 | cited as Science 394, 544 (2026); arXiv 2509.07087 record is the 2025 preprint | none found | high |
| [25] Luo 2026 | theoretical basis of symmetry claim | pp. 2, 6, SI | preprint title differs ("...for Odd-parity Magnets", arXiv:2510.05512) | none found | high |
| [36] Furo 2025 | theory of RIXS-CD | p. 2 | arXiv:2508.04388 | none found | medium |
| [41] Masuda 2024 | chirality control method | pp. 2, 8 | matches | none found | medium |
| [47] Glasbrenner 2014 | lattice constants | p. 3 | matches | none found | medium |
| [19] Hellenes | p-wave definition | p. 2 | year 2023 (cited 2024, later version) | none found | medium |
| [52] Haverkort 2010 | RIXS formula | p. 9 | matches | none found | medium |
| [22] Yamada 2025 | transport evidence (abstract) | p. 1 | matches | correction doi:10.1038/s41586-025-09861-8 | low (background sentence) |
| [20] Mayo 2025 | background | p. 1 | matches | correction doi:10.1073/pnas.2502291122 | low |

Background, low priority: [1]–[18], [21], [23], [24], [26]–[30], [32]–[35], [37], [42]–[46], [49]–[51]. Those checked by identifier match; [30] (Hall & Royan 1959) and several others without a DOI in the paper are not checked.

Incomplete citations: the Extended Data link is a placeholder "[url inserted by publisher]"; the Zenodo deposit has no identifier.

Relevant work not cited (a reader would expect it because it reports chirality of spin waves in helically ordered magnets): Loire et al., Phys. Rev. Lett. 106, 207201 (2011), arXiv:1010.2008 [C-005]; Weber et al., Phys. Rev. B 100, 060404 (2019), arXiv:1906.00221 [C-006]. Both concern non-centrosymmetric crystals.
