# Checklist and reference triage

## Part A: checklist

Techniques: He strain doping and lab XRD; nanobeam XRD; SQUID magnetometry; MFM; DFT; finite-element strain and MFM forward simulation. Ad hoc items are written for SQUID magnetometry and MFM, which carry the headline, and for nanobeam XRD. Core cards used: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped: the blinding/randomisation part of the controls card (single-film physics measurements) and the significance-test part of the statistics card.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data and code available in a usable form? | C-AVAILABILITY | p. 10 |
| P-2 | Uncertainties stated and carried through? | C-UNCERTAINTY | Figs. 2-5 |
| P-3 | Calibration and normalisation described (area, volume)? | C-UNCERTAINTY | Methods C |
| P-4 | A control in which the effect should be absent, differing only in the claimed cause? | C-CONTROLS | Fig. 4 |
| P-5 | Ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 4, 5 |
| P-6 | Processing described and features robust to it? | C-PROCESSING | Figs. 3-5 |
| P-7 | Tier-3 claims supported in proportion, by independent methods? | C-EVIDENCE | Abstract, summary |
| P-8 | Values within established limits? | C-EVIDENCE | Figs. 4, Eq. 12 |
| P-9 | Same values and samples everywhere; numbers recomputable; figures show what the text says? | C-CONSISTENCY | throughout |
| P-10 | Number of independent samples stated? | C-STATISTICS | Figs. 3-5 |
| P-11 | Is M/H in a paramagnetic range consistent with the Curie law for the known ion? Benchmark: C-015 | ad hoc | Fig. 4 |
| P-12 | Are weak ferromagnetic-like signals in thin films separated from contamination and substrate subtraction? Benchmark: C-016 | ad hoc | Fig. 4 |
| P-13 | Are MFM artefacts (topography, electrostatics, tip state) excluded? Benchmark: C-017 | ad hoc | Fig. 5 |
| P-14 | Does the quoted strain gradient follow from the beam's spatial resolution, or from mixing two phases? | ad hoc (unverified judgement) | Fig. 3 |
| P-15 | Are magnetic and structural maps registered on the same area? | ad hoc (unverified judgement) | Figs. 3, 5 |

## Part B: reference triage

Record checks were made by DOI/arXiv lookup (verify_citations.py). Reference numbers are v1's.

| Ref | Role and where cited | Record | Notices | Priority |
|---|---|---|---|---|
| 10 | comparison (prior flexomagnetism), gradient values; intro, p. 4 | matches | correction (acknowledgements only, doi:10.1038/s41467-024-48325-x) | high |
| 18 | comparison, film growth; intro, p. 4, Methods | matches | none found | high |
| 26 | GdAuGe ground state; p. 2 | matches | none found | high |
| 27 | GdAuGe ground state; p. 2 | matches (preprint year) | none found | medium |
| 24 | basis of He strain doping; p. 2, Methods | matches | none found | high |
| 29, 30 | gradient benchmark values; p. 4 | matches | none found | high |
| 31 | "hundreds of kelvin" RKKY shifts; p. 4 | matches | none found | high |
| 36, 37 | MFM comparison; p. 6 | matches | none found | medium |
| 38, 39, 40 | phenomenology and symmetry; p. 6 | matches | none found | medium |
| 41 | He damage; Methods | matches | none found | low |
| 25 | He strain doping; p. 2 | DOI not identified (v1 lists no DOI); not checked | not checked | low |

Background, low priority, record matches where checked: 1, 2, 4, 5, 6, 23, 35 (and 3, 7-9, 11-17, 19-22, 28, 32-34, 42, 43 not checked: no identifier in the list or not looked up).

- Incomplete citations: "Fig.??" and "Supplemental Fig. ??" several times (pp. 2-4); "Supplementary Note B" (p. 6) with no supplement in v1.
- Uncited work: none that the review relies on.
