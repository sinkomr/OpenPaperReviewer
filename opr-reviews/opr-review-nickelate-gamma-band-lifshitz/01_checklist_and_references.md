# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`, `core/processing.md`.

Technique and claim cards:

- `physics/condensed-matter/arpes.md` (T-ARPES): all headline claims rest on ARPES.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): R(T) and Hall coefficients.
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE films, strain, oxygen content.
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification, c-axis, RSM.
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the SLAO film is called superconducting.
- `physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): HAADF-STEM stacking.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): a Lifshitz transition is claimed.
- `physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT trends cited as consistent.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film per condition.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): MDC fits, slopes.
- `physics/methods/large-facilities.md` (T-LARGE-FACILITIES): synchrotron ARPES.

Techniques with no card: none of consequence (oxide MBE is covered by the thin-film card; the cryogenic vacuum suitcase by the thin-film and reproducibility cards).

Dropped items: CL-PHASE-TRANSITIONS items 1, 3, 4, 5, 6 (order parameter, bulk thermodynamics, order of transition, critical exponents, quantum criticality) do not apply to an electronic-topology (Lifshitz) claim made from ARPES; T-ARPES item 5 (space charge) kept but low weight; T-TRANSPORT item 5 (current homogeneity for magnetoresistance) dropped; T-THIN-FILM-GROWTH item 8 (ALD) dropped; T-XRD items 3, 5, 6, 7 (intensities, broadening, refinement, phase fractions) dropped; T-ELECTRON-MICROSCOPY items 4, 6 (diffraction, SEM) dropped; T-FIRST-PRINCIPLES items 5 (SOC/magnetism) kept only as a note; T-REPRODUCIBILITY items 6, 7 (interlaboratory, round robin) dropped; T-LARGE-FACILITIES items 5, 6 dropped; CL-SUPERCONDUCTIVITY items 2, 3, 6 dropped (no claim of bulk superconductivity or new superconductor is made; the onset is used only as a label).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis (MDC fitting, background subtraction, kz conversion) described well enough to repeat? | C-AVAILABILITY 2; C-PROCESSING 1 | Figs. 2–4, S6, S7 |
| P-3 | Does each reported quantity carry an uncertainty (kF, δk, γ-band top, slopes, R_H)? | C-UNCERTAINTY 1, 2 | Figs. 3e, 3f, S6, 4d |
| P-4 | Is a control comparison present where the effect should be absent (same film, other photon energy; same photon energy, other film)? | C-CONTROLS 1 | Figs. 2, 3 |
| P-5 | For each headline interpretation, is each ordinary alternative tested by a measurement (matrix elements, kz broadening, different reduced kz across films, oxygen variation)? | C-CONTROLS 3 | H3, H4, H5 |
| P-6 | Is the tier-3 claim (3D Lifshitz; reconciliation) supported by evidence that excludes ordinary explanations? | C-EVIDENCE 1 | H3, H7 |
| P-7 | Does more than one independent technique support each headline? | C-EVIDENCE 2 | H3–H5 |
| P-8 | Are abstract and conclusion statements matched in strength to results ("establish" vs "support"/"suggest")? | C-EVIDENCE 3 | Abstract, Intro end, Discussion |
| P-9 | Is each quantity consistent across text, captions and figures, and can derived numbers be recomputed (1.645 Å⁻¹ → 3.82 Å; strain values; kz from hν)? | C-CONSISTENCY 1, 2 | pp. 4–5; Fig. 1c; Fig. 2a |
| P-10 | Do figures show what the text says (crossing peaks, arrows)? Are panels presented as separate measurements different data? | C-CONSISTENCY 3, 4 | Figs. 3d, 3g, 4c |
| P-11 | How many independent films per condition, and how were the shown ones chosen? | C-STATISTICS 1, 3; T-REPRODUCIBILITY 1, 2 | all |
| P-12 | Is the scatter of MDCs and fits consistent with the noise, and are fitted features distinguishable from noise? | C-STATISTICS 4; T-MODEL-FITTING 1, 4 | Figs. 3g, 4c |
| P-13 | Is the effect of background subtraction on the SLAO 153 eV cut shown with the raw data, and is the result robust to the choice of background? | C-PROCESSING 2, 3; T-ARPES 6 | Fig. 3d, S6 |
| P-14 | How was EF determined, and how do the stated resolutions (10–20 meV, 0.2°) compare with the ~50 meV band-top claim and kF differences? | T-ARPES 1 | Fig. 3, S6 |
| P-15 | Is the measured surface of a 3-UC film representative of the film (surface vs bulk origin of γ)? | T-ARPES 2 | Figs. 2–4 |
| P-16 | How was kz assigned (V0, periodicity), is its uncertainty and intrinsic broadening accounted for when Fermi crossings of a 3D band are interpreted, and do equal photon energies map to equal reduced kz in films of different c? | T-ARPES 3 | Fig. 2a; all kz statements |
| P-17 | Where a claim rests on a band's absence or presence at one photon energy, is it checked with other photon energies, polarizations or zones? | T-ARPES 4 | SLAO at 153 vs 75 eV; O-def at 153 eV |
| P-18 | Is the dispersion/slope extraction procedure stated and tested? | T-ARPES 7; T-MODEL-FITTING 1, 6, 7 | Fig. 3f, S7 |
| P-19 | Is the Hall voltage separated from offsets (antisymmetrization), raw ρxy(B) shown, field range stated, and the multiband nature accounted for? | T-TRANSPORT 3, 4 | Fig. 4d, S8 |
| P-20 | Are contact geometry, excitation and conversion of R to R_H stated (film thickness used)? | T-TRANSPORT 1, 2, 6 | Methods; Fig. 4d |
| P-21 | Are growth and annealing conditions given in full? | T-THIN-FILM-GROWTH 1 | Methods |
| P-22 | How was the 3-UC thickness established on the measured films? | T-THIN-FILM-GROWTH 2 | Methods, Fig. 1 |
| P-23 | Was composition, especially oxygen content, measured on the films, or assumed from annealing conditions? | T-THIN-FILM-GROWTH 4 | all; O-def film |
| P-24 | Is the strain state measured (in-plane and out-of-plane) on the films on which strain claims rest, including the O-def film? | T-THIN-FILM-GROWTH 5 | Figs. 1c, 1d |
| P-25 | For a 3-UC film, is interface intermixing or a reconstructed first layer considered? | T-THIN-FILM-GROWTH 6 | Fig. 1f |
| P-26 | Is the RP n = 2 phase identification supported by more than a symmetric scan, and what level of n = 1/n = 3 intergrowth could go undetected? | T-XRD 1, 2, 8 | Fig. 1b, 1f |
| P-27 | Were peak positions (c-axis) calibrated (substrate peaks as reference)? | T-XRD 4 | Fig. 1c |
| P-28 | Does resistance reach zero within a stated resolution, and how is Tc onset defined? | CL-SUPERCONDUCTIVITY 1, 4, 5 | Fig. 1e |
| P-29 | Are STEM imaging conditions, dose and the representativeness of the imaged region stated? | T-ELECTRON-MICROSCOPY 1, 2, 3, 5 | Fig. 1f |
| P-30 | Is the claimed transition sharp (topology change between two tuning points) or a smooth evolution sampled at two points, and is inhomogeneity considered? | CL-PHASE-TRANSITIONS 2, 7 | H3 |
| P-31 | DFT: functional, U, magnetism, structural model and convergence; does the calculation test the interpretation or only illustrate a trend? | T-FIRST-PRINCIPLES 1–4, 6, 7 | Figs. S3, S4 |
| P-32 | Are sample history and time between growth, ARPES and transport stated? | T-REPRODUCIBILITY 5 | Methods |
| P-33 | Is beam damage / time evolution of the spectra under exposure (oxygen loss under the beam) tested? | T-LARGE-FACILITIES 1 | ARPES |
| P-34 | Is the instrument configuration (polarization, geometry, resolution per photon energy) given per data set? | T-LARGE-FACILITIES 3, 7 | Methods |
| P-35 | Where the paper compares with other laboratories' γ-band results, does it account for differences in samples and conditions? | T-REPRODUCIBILITY 6 | H7 |

## Part B: Reference triage

Record checks: 48 of 49 references were looked up (Crossref for DOIs found by bibliographic search or known from the citation; arXiv API for arXiv identifiers) and run through `scripts/verify_citations.py` (work files kept outside the repository). Result: 47 matches, 1 mismatch (ref. 32, year). Ref. 36's PRL record was not located by the bibliographic search; its arXiv preprint (arXiv:2508.15284, same title and first author) was found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Li Y. et al., PRX 16, 031016 (2026) | Main outside support for γ kz dispersion (H2); defines γ periodicity | p. 2; implicitly pp. 4–5 | matches (doi:10.1103/466c-8sl4) | none | high |
| [30] Wang B. Y. et al., PRX 16, 031008 (2026) | Comparison/benchmark: γ top 50–75 meV below EF in compressively strained films; matrix-element modulation; "comparable" value | pp. 3, 5, 6 | matches (doi:10.1103/4h5x-btvx) | Crossref lists a correction dated 2026-10-07 attached to the same DOI | high |
| [31] Sun W. et al., Nat. Phys. 22, 1409 (2026) | Comparison: γ top below EF | pp. 3, 6 | matches (doi:10.1038/s41567-026-03396-z) | none | high |
| [15] Li P. et al., Natl. Sci. Rev. 12, nwaf205 (2025) | Comparison: γ crossing EF in (La,Pr)3Ni2O7/SLAO | p. 3 | matches (doi:10.1093/nsr/nwaf205) | none | high |
| [32] Miao Y. et al., arXiv:2502.18068 | Oxygen sensitivity; insulating O-deficient films | pp. 3, 7 | mismatch: year cited 2026, arXiv record 2025 | none | high (O-tuning headline) |
| [21] Ryee S. et al., PRL 135, 236003 (2025) | Theoretical basis for the significance of a near-Lifshitz γ | p. 9 | matches (doi:10.1103/ncbf-9b8m) | none | medium |
| [41] Le C. et al., arXiv:2501.14665 | Theory: tensile strain nesting suppresses pairing | p. 9 | matches | none | medium |
| [11] Bhatt L. et al., Nature 653, 76 (2026) | Source of strain values and c-axis comparison; octahedral changes | pp. 3, 4, 8 | matches (doi:10.1038/s41586-026-10446-2) | none | medium |
| [6] Ko E. K. et al., Nature 638, 935 (2025) | Strain values; SC associated with compressive strain | pp. 3, 4 | matches (doi:10.1038/s41586-024-08525-3) | Author Correction (doi:10.1038/s41586-026-10335-8, 2026-03-31) | medium |
| [29] Nie Z. et al., Nature 652, 628 (2026) | γ crossing EF in films; γ′ | pp. 3, 5 | matches | none | medium |
| [34] Moser, JESRP 214, 29 (2017); [35] Moreschini et al., PRB 89, 201114 (2014) | Basis of the bilayer matrix-element interpretation | p. 5 | matches | none | medium |
| [36] Wang M. et al., PRL 136, 066002 (2026) | O-deficient films insulating | p. 7 | not checked (PRL record not found; preprint arXiv:2508.15284 found) | none found | low |
| [38] Dong Z. et al., Nature 630, 847 (2024); [39] Liu Y. B. et al., PRL 131, 236002 (2023); [40] Sui X. et al., PRB 109, 205156 (2024) | Possible mechanism (inner-apical vacancies) | p. 8 | matches | [39] and [40]: Crossref lists a correction attached to the same DOI (2024) | low |
| [13], [14] | Bulk γ below EF | p. 3 | matches | none | low |
| [7], [33] | Oxygen content affects SC | pp. 3, 7 | matches | none | low |

Background, low priority (records checked, all match unless named): [1]–[5], [8]–[10], [12], [17]–[20], [22]–[28], [37], [42]–[49]. Notices: none besides those listed above.

Incomplete citations: [28], [33], [37] give journal and year but no volume or article number (the DOIs exist: 10.1038/s42005-026-02865-4, 10.1038/s41563-026-02750-z, 10.1038/s42005-026-02757-7). [32] is dated 2026 but the arXiv record is 2025. No "[ref]" placeholders.

Relevant work not cited: none identified with confidence beyond the citing list; the most relevant comparison sources (refs. 16, 30) are cited, but the paper does not engage with what [30] reports about photon-energy (kz) dependence of the γ band (see Phase 4).
