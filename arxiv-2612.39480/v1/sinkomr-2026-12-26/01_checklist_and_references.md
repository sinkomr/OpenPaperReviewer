# Checklist and reference triage

## Part A: Checklist
Core cards: all seven apply. Card items are abbreviated; "where" gives the paper location.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | p.17 |
| P-2 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Table 2, Figs. 8, 10 |
| P-3 | Are uncertainties of calibrations and corrections carried through? | C-UNCERTAINTY | Table 2, Fig. 8a |
| P-4 | Are calibrations described (ND filters, EPR reference, fluence)? | C-UNCERTAINTY | §2.2, §2.6, §3.2 |
| P-5 | Is there a control in which the effect should be absent? | C-CONTROLS | baseline diamond |
| P-6 | Randomization or blinding stated? | C-CONTROLS | §2 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | §3.2, §3.4 |
| P-8 | Is each processing step described? | C-PROCESSING | §2.4, §2.6, Fig. 9c |
| P-9 | Are unprocessed data available for headline results? | C-PROCESSING | Figs. 8a, 12 |
| P-10 | Do features survive processing choices? | C-PROCESSING | EPR integration, Raman area |
| P-11 | Evidence in proportion to claim size? | C-EVIDENCE | all |
| P-12 | Independent lines of evidence? | C-EVIDENCE | PL, EPR |
| P-13 | Conclusions matched to results? | C-EVIDENCE | abstract, §4 |
| P-14 | Any value beyond established limits? | C-EVIDENCE | Fig. 8a low fluence |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables 1, 2 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-18 | Separate measurements show separate data? | C-CONSISTENCY | Figs. 11, 12 |
| P-19 | Sample size and unit of replication stated? | C-STATISTICS | §2.2 |
| P-20 | Effect sizes with intervals? | C-STATISTICS | §3.2 |
| P-21 | Analysis choices and exclusions disclosed? | C-STATISTICS | §3 |
| P-22 | Scatter consistent with the measurement? | C-STATISTICS | Figs. 8a, 10b |
| P-23 | EPR: are NV- spin counts referenced to a standard of known volume, with P1 normalization checked for consistency? (benchmark: C-005, C-008) | ad hoc, EPR | §2.6, Table 2 |
| P-24 | PL: is count rate converted to defect response with absorption, charge state and native NV addressed? (benchmark: C-005) | ad hoc, confocal PL | §3.2 |
| P-25 | ODMR: are optical and microwave powers fixed and line shape and contrast errors reported? (benchmark: C-011) | ad hoc, ODMR | §3.4 |
| P-26 | Damage dose: does the PL response agree with the number of vacancies the dose can create? (benchmark: C-005) | ad hoc, neutron damage | Table 1, Fig. 8a |

Techniques used: neutron activation-measured spectra, DPA folding, PHITS, confocal PL, ODMR, CW EPR, Raman, annealing. Ad hoc items written for EPR, PL, ODMR and damage dose.

## Part B: Reference triage
Record checks by identifier lookup (scripts/verify_citations.py) for the references listed here.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Nöbauer 2013 | prior neutron NV work | §1 | matches | none found | high |
| [34] Kollarics 2022 | prior neutron NV EPR work | §1 | matches | none found | high |
| [37] OSURR memo 2025 | source of the spectra | §2.2, Fig. 2 | not checked (internal memorandum, not public) | not checked | high |
| [38] Koike 1992 | threshold energies | §2.2 | matches | none found | medium |
| [39] Delgado 2011 | ~70 eV threshold | §2.2 | DOI found by search (10.1016/j.jnucmat.2011.08.035); record matches by OpenAlex title | none found | medium |
| [40] Konobeyev 2019 | DPA data basis | §2.2 | matches | none found | medium |
| [47] Deák 2014 | formation energies | §2.3 | matches | none found | medium |
| [53] Doherty 2013 | NV- EPR behaviour | §2.6 | matches | none found | medium |
| [57] Wang 2018 | H2 centre ZPL | §3.3 | matches | none found | medium |
| [59] Khomich 2020 | 1800 cm-1 band | §3.3 | matches | none found | medium |
| [60] Jensen 2013 | dipolar broadening | §3.4 | matches | none found | medium |
| [63] Olivares-Postigo 2022 | NV0 lowers contrast | §3.4 | matches | none found | medium |
| [64] Simanovskaia 2013 | 13C sidebands | §3.4 | matches | none found | medium |
| [32] Ishii 2022 | electron irradiation background | §1 | matches (online 2021, volume 2022) | none found | low |

Background, low priority: all other references. Records not checked (no identifier in the list) except: [3] lists four authors of an eight-author paper without "et al."; [19], [46], [54] match.

Incomplete or placeholder citations in the text: none found. The manuscript keeps journal-template placeholders ("Journal vv (yyyy)", "dd Month yyyy").

Relevant work not cited: Mittiga et al., Phys. Rev. Lett. 121, 246402 (2018), on zero-field ODMR splitting from local charges (C-009), which bears on the splitting explanation in §3.4. Edmonds et al., arXiv:1112.5757, on CW EPR NV- sensitivity (C-008), which bears on the sensitivity remark in §3.5.
