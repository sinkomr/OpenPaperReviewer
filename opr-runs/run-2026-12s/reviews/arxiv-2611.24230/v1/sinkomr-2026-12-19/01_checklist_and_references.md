# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: sealed-container flux growth of single crystals; back-reflection Laue; X-ray diffraction (lattice constant c); EDX composition; Seebeck coefficient and electrical resistivity (300–473 K commercial instrument, 5–300 K homemade); comparison with polycrystal data from an earlier paper; power-factor calculation. Ad hoc items were written for flux growth, EDX, transport measurement, the single-crystal/polycrystal comparison and the thermoelectric conclusion. None were written for Laue or XRD beyond the core cards, because the paper's use of them is limited to a symmetry check and one lattice constant.

### Core cards (all seven cards in `checklists/INDEX.md`)

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–2 and the quoted values available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (PF calculation, RRR, EDX quantification)? | C-AVAILABILITY 2 | p. 1–2 |
| P-3 | Does each reported quantity (S, ρ, PF, RRR, EDX ratios, c) carry an uncertainty, and is the way it was obtained stated? | C-UNCERTAINTY 1 | Fig. 2, p. 1–2 |
| P-4 | Are uncertainties carried into PF and RRR? | C-UNCERTAINTY 2 | p. 2 |
| P-5 | Is the calibration of each instrument described (RZ-2001i, homemade system, EDX, XRD)? | C-UNCERTAINTY 3 | p. 1 |
| P-6 | Is there a comparison in which the claimed effect should be absent? (Here: the Cd-flux growth against the Cd2As-flux growth, and the polycrystal against the crystal.) | C-CONTROLS 1 | p. 1–2 |
| P-7 | Were randomization, blinding or a prefixed analysis used? | C-CONTROLS 2 | not applicable (no comparison of subjects) |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | p. 1–2 |
| P-9 | Is each step from raw data to the plotted or quoted result described (resistivity geometry factor, PF, RRR)? | C-PROCESSING 1 | p. 1–2 |
| P-10 | Is the evidence strong enough for each claim of exceptional size? | C-EVIDENCE 1 | no tier-3 claim; applied to the "high-performance" statement |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | p. 1–2 |
| P-12 | Does each conclusion in the abstract and the final paragraph correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, last paragraph |
| P-13 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | Fig. 2 (resistivity, S, PF) |
| P-14 | Are the same samples and values named and numbered the same way in the abstract, text, figures and conclusion? | C-CONSISTENCY 1 | whole paper |
| P-15 | Can the quoted numbers (PF, ratios, RRR, sizes) be recomputed from the values given? | C-CONSISTENCY 2 | p. 1–2 |
| P-16 | Does each figure show what the text says, with labelled axes, units and scale? | C-CONSISTENCY 3 | Figs. 1, 2 |
| P-17 | Where two panels present separate measurements, do they show different data? (Fig. 2b main panel and inset.) | C-CONSISTENCY 4 | Fig. 2b |
| P-18 | Is the number of independent samples behind each result stated? | C-STATISTICS 1 | whole paper |
| P-19 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | p. 2 |
| P-20 | Are choices that affect the result (which crystal, which compositions, which runs) disclosed? | C-STATISTICS 3 | p. 1 |
| P-21 | Does the scatter fit the measurement? | C-STATISTICS 4 | Fig. 2 (five points per curve) |

Dropped core-card items: the C-PROCESSING items on unprocessed data (2) and robustness to processing choices (3), because the figures show measured values with no fitting, smoothing or background subtraction; the card item 1 is kept as P-9.

### Ad hoc items

| Item | Question | Tag | Benchmark | Applies to |
|---|---|---|---|---|
| P-22 | Flux growth: is the attribution of crystal size and phase purity to the flux identity supported by comparable runs (same composition ratio, replicated), and is the by-product phase identified? | ad hoc | M. G. Kanatzidis, R. Pöttgen, W. Jeitschko, Angew. Chem. Int. Ed. 44, 6996 (2005), doi:10.1002/anie.200462170 (flux choice and reasons it works) | p. 1, Fig. 1a |
| P-23 | EDX: is a ±0.01 uncertainty on an atomic ratio near 1 : 4 : 3 realistic, and are overlapping lines (K Kα and Cd Lβ) resolved? | ad hoc | tabulated X-ray emission energies, A. C. Thompson et al., X-ray Data Booklet, Lawrence Berkeley National Laboratory (2009) — not opened in this run; unverified judgement | p. 1 |
| P-24 | Transport: for plate-like crystals 0.2–0.3 mm thick, is the geometric factor and its uncertainty stated, and do the two instruments (homemade <300 K; commercial >300 K) agree at the overlap? | ad hoc | K. A. Borup et al., Energy Environ. Sci. 8, 423 (2015), doi:10.1039/c4ee01320d (considerations in measuring thermoelectric transport properties) | p. 1–2, Fig. 2b |
| P-25 | Single crystal against polycrystal: is the expected ratio ρp/ρab justified from the conductivity anisotropy, and are the two samples comparable (carrier density, density of the pellet)? | ad hoc | calculation in Phase 3 (Voigt average of the conductivity tensor); no source opened; unverified judgement | p. 2, Fig. 2 |
| P-26 | Thermoelectric conclusion: does a "high-performance" claim rest on the figure of merit (S, ρ, κ) over a stated range, and is "maximum" measured over a range that includes the maximum? | ad hoc | Borup et al. (as P-24: the transport properties needed for zT; the abstract does not name κ, which follows from the paper's own definition of ZT) | p. 2 |

## Part B: Reference triage

References 1–14 were looked up in Crossref and OpenAlex with `verify_citations.py` (10 with DOIs given by me from a Crossref search) and by Crossref bibliographic search (4: refs 3, 4, 11, 12). The paper's list has no identifiers, so every record was found by author, volume and page. All 14 records exist as cited. No correction, expression of concern or retraction was shown on any record. Publisher pages (ACS, Elsevier) could not be opened, so only abstracts could be read.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 7 Ono et al., Acta Mater. 307, 121968 (2026) | source of the polycrystal data in Fig. 2; of ZT 0.43; of the effective-mass anisotropy (5–7); of Hall mobility; comparison for lattice constants | p. 1 (ZT, mobility, c); p. 2 (Fig. 2 caption, anisotropy) | matches (doi:10.1016/j.actamat.2026.121968) | none found | high |
| 14 He, Tyson, Bobev, Inorg. Chem. 50, 8375 (2011) | comparison for lattice constants | p. 1 | matches (doi:10.1021/ic2009418); the record covers both KCd4As3 and RbCd4As3 | none found | medium |
| 2 Ono et al., ACS Omega 8, 42900 (2023) | source of ZT 0.53 | p. 1 | matches (doi:10.1021/acsomega.3c06021) | none found | medium |
| 8 Wang et al., Phys. Rev. B 102, 115122 (2020) | NaCd4As3: topological; effective mass (twice RbCd4As3); Hall mobility; crystal growth | p. 1, p. 2 | matches (doi:10.1103/physrevb.102.115122) | none found | medium |
| 9 Yang et al., Appl. Phys. Lett. 125, 203101 (2024) | NaCd4As3 crystal growth; effective mass; Hall mobility | p. 1, p. 2 | matches (doi:10.1063/5.0233091) | none found | medium |
| 12 Sachdeva, Kumar, Singh, AIP Conf. Proc. 3044, 050006 (2024) | topological band inversion in RbCd4As3 | p. 1 | matches (doi:10.1063/5.0208631) | none found | low |
| 13 Kihou et al., J. Phys. Soc. Jpn. 79, 124713 (2010) | basis of the precursor (KAs) method | p. 1 | matches (doi:10.1143/jpsj.79.124713); the record is a KFe2As2 flux-growth paper | none found | low |
| 1, 3–6, 10, 11 | background (143 phases; NaZn4As3/NaCd4As3 crystals; theory on CsMn4As3, CsCd4As3, RbZn4P3, CsZn4P3) | p. 1 | all match | none found | low |

Refs 3–6 are first-principles studies (RbZn4P3, CsZn4P3/CsZn4As3, CsMn4As3, CsCd4As3 by record title), cited together with experimental work for "new class of high-performance thermoelectric materials"; they are background.

Incomplete or placeholder citations in the text: none. All citation numbers 1–14 have entries.

Relevant work the paper does not cite: no specific source that I could open and name.

Reading list for Phase 4: refs 7 (high), 2, 14, 8 (medium: each supplies a quoted number or a comparison for a claim). Refs 9 and 12 were read at abstract level during triage and are recorded in the citations table. The paper's reference list was not otherwise extended.
