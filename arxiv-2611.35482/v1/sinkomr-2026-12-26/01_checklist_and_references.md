# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: Bridgman growth, ICP-OES, XRD, Laue, Raman, VUV transmission, plane-wave DFT (defects, hybrid-functional gaps). Ad hoc items were written for growth/segregation, XRD, ICP, Raman, VUV transmission and defect DFT; none for Laue. Dropped core items: blinding and randomization (C-CONTROLS 2), image duplication beyond the two Laue panels.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are samples, numbers of boules and which sample gave which datum stated? | C-STATISTICS | §2.1, §3 |
| P-2 | Are the data behind headline claims shown or available? | C-AVAILABILITY | §3.3, data statement |
| P-3 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, §3, §4 |
| P-4 | Are ordinary alternatives tested? | C-CONTROLS | §3 |
| P-5 | Do measured quantities carry uncertainties, propagated to derived ones? | C-UNCERTAINTY | Tables 1, 2 |
| P-6 | Are calibration and processing of the spectra described? | C-PROCESSING, C-UNCERTAINTY | §2.1, Fig. 6 |
| P-7 | Can derived numbers be recomputed from the stated inputs? | C-CONSISTENCY | Tables 1–3 |
| P-8 | Do figures and labels show what the text says? | C-CONSISTENCY | Figs. 2, 3 |
| P-9 | Are growth conditions complete enough to repeat (charge, additive, atmosphere, gradient, seed)? | ad hoc (unverified judgement) | §2.1 |
| P-10 | Are lattice constants fitted with a stated method and uncertainty, and a detection limit for second phases given? | ad hoc (unverified judgement) | Fig. 2a, Table 2 |
| P-11 | Is the ICP sampling position, replicate number, calibration and unit conversion stated? | ad hoc (unverified judgement) | Table 1 |
| P-12 | Is k_eff obtained from the first-to-freeze material or a Scheil fit of several positions? | ad hoc (unverified judgement) | Table 1 |
| P-13 | Is the Raman shift calibrated? | ad hoc (unverified judgement) | §2.1 |
| P-14 | Do cited sources report what they are cited for? | C-EVIDENCE | §1, §3 |
| P-15 | Are chemical-potential limits set by all competing phases, including the dopant source? | ad hoc; benchmark Freysoldt et al., Rev. Mod. Phys. 86, 253 (2014), doi:10.1103/revmodphys.86.253 | §2.3 |
| P-16 | Are reference states and charged-supercell corrections stated? | ad hoc; same benchmark | §2.3 |
| P-17 | Are kinetic claims backed by barriers or dynamics? | C-EVIDENCE | §3.2.1 |
| P-18 | Is the computed gap benchmarked against experiment, with its error compared to the margin? | ad hoc (unverified judgement) | Fig. 3 |
| P-19 | Are relaxed defect structures compared for equivalence, and supercell size tested? | ad hoc (unverified judgement) | §3.2.2 |
| P-20 | Are doped and pure spectra measured and shown alike, with thickness and surface losses handled? | ad hoc (unverified judgement) | §3.3 |

## Part B: Reference triage

Record check: all 75 entries with DOIs were run through `verify_citations.py`: 73 match; [75] flagged for first-author form only (J. Barker against "Barker, B. J."); [21] (thesis DOI) not found in the registry. [27] carries a correction notice; no claim leans on it.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [28] | Th:SrF2 k_eff and transmission; comparison and method | §3.1, Fig. 6b, Table 3 | matches | high |
| [22] | Th:CaF2 spectra, weak negative trend | Fig. 6a, §3.3 | matches | high |
| [65] | CaF2 Raman value | §3.1 | matches | high |
| [69] | BaF2 oxygen band at 8.4 eV | §3.3 | matches | high |
| [45], [46], [47], [48] | Th aggregation and EFG centres | §1 | matches | medium |
| [51] | Aggregation in CaF2 | §1 | matches | medium |
| [12] | kHz broadening, GHz shift | §3.3 | matches | medium |
| [70] | Migration barriers | §3.3 | matches | medium |
| [71] | F depletion, Ca colloids | §3.3 | matches | medium |
| [29], [30] | LiF, BaLiF3 Th levels | Table 3 | matches | low |
| [66] | SrF2 Raman value | §3.1 | matches | low |
| [72] | melting points | §3.3 | matches | low |

All others ([1]–[11], [13]–[20], [21], [23]–[27], [31]–[44], [49], [50], [52]–[64], [67], [68], [73]–[75]) are background or method citations, low priority.

Citations that sit oddly with their sentence, by title: [13] (JEFF-3.3 nuclear data library) for the 148.4 nm transition; [47] (45Sc X-ray excitation) for Th aggregation; [54] (quasi-Newton optimizer) among the PBE references; [67] (adding-doubling method) for Eq. (10); [68] (Na2CeF6) in the BaF2 loss discussion.

Incomplete or placeholder citations: none. Uncited work: the thermal conductivities in §1 have no source. No search found earlier work on Th-doped BaF2 crystals.
