# Verification log

Done in a fresh context: yes
Web access: yes (several publisher and repository hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Mathayan et al., J. Appl. Phys. 2021 | abstract | error | unsupported | The abstract reports the higher beam damage for TOF-ERDA with He and other light ions, not for heavy ions. Reworded in D-01 and the synthesis |
| C-007 | Park et al., ECS meeting abstract 2023 | abstract | error | unsupported | The abstract reports a LiCoO2 / LAGP / Li coin cell; the review had said nothing read addressed LiCoO2. Corrected in A-03, the reference file and the synthesis |
| C-011 | Tsuchiya et al., Adv. Mater. Interfaces 2019 | abstract | error | unsupported | The abstract reports voltage-dependent migration for hydrogen, not for the Li-deficient region. Reworded; removed as support for C-01 |
| C-017, C-027 | [1], [23] | metadata | could not open | | Kept as unverified |
| C-018, C-019, C-021, C-023, C-024, C-025, C-026 | [4], [5], [10], [12], [14], [15], [16] | metadata | could not open | | Kept as unverified |

Valid: C-001, C-002, C-004, C-005, C-006, C-008, C-009, C-010, C-012, C-013, C-014, C-015, C-016, C-020, C-022, C-028, C-029, C-030 (18 sources).

Record lookup (`verify_citations.py`): 28 matches, 2 mismatches, both explained. C-023 differs by accented characters lost in text extraction; the registry record of C-030 has an affiliation string as first author.

Sources behind Critical, Major and Contradicted findings were reopened: C-002, C-009 and C-013 in the stored full texts; C-003, C-010, C-011, C-012, C-014, C-022 and C-030 as abstract records (C-010 to C-012, C-014, C-022 and C-030 fetched again). Full texts at sciencedirect.com, aip.scitation.org and lidsen.com were refused by the session's network policy. The other quotations were matched against the stored records. The supporting quotation of C-030 was replaced by one that shows what the source is cited for.

## 2. Numbers

Figures were digitised again from the images embedded in the PDF (`pdfimages`, native resolution), with a separate script: Fig. 3 by colour class and column mean, Fig. 2 by distance to the legend colours.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-11, I-1 | excess from 3350e15; 3.1e16 of 5.8e16 /cm2 beyond 4500e15 | 3370e15; 3.1e16 of 5.7e16 | sum of positive (+1 V minus 0 V 1st) times depth step, 1000 to 6400e15 | yes |
| A-04, I-5 | Fig. 3 total 5.1e17 (0 V 1st); Fig. 2 3.3e17 | 5.09e17; 3.25e17 | sum of at.%/100 times depth step | yes |
| A-04 | 15 to 23 times NDP | 14.9, 23 | 3.3e17 / 2.21e16; 5.1e17 / 2.21e16 | yes |
| A-04, I-5 | 6Li hypothesis 2.9e17 | 2.91e17 | 2.21e16 / 0.076 | yes |
| A-04 | NDP value is about 7 nm of LiCoO2 | 7.1 nm | 2.21e16 / 3.11e22 cm^-3 | yes |
| C-03 | +2.6% (1000 to 6400e15), -6% (1000 to 4200) | +2.3%, -6.3% | +1 V total / 0 V 1st total | yes, within 0.3 points |
| C-05 | loss area 9 to 12%; about 4% between repeats | 8.9 to 10.8%; 4.1 and 4.8% | area of negative difference / total | yes |
| C-09 | -1 V 4.5% gain, 6.9% loss | 4.5%, 7.2% | same | yes |
| C-01, C-13, I-3 | tail fit 0.85 at.% rms; repeat 1.1 | 0.89; 1.21 | least-squares fit of fraction (0.30) and length (1100e15) | yes |
| C-13 | (not stated) symmetric broadening | 1.23 (partial), 1.54 (whole) | Gaussian kernel, same fit | added to the review |
| C-02 | (not stated) rigid shift | 2.0 at.% rms | best shift of 0 V 1st | added to the review |
| C-01 | "rms 2.2 against 1.1" given for 2000 to 2500e15 | 3.1 against 1.2 there; 2.2 against 1.2 overall | rms of difference | no: range mislabelled, corrected |
| C-06 | 2.06e15 /cm2, 1.03e14, 1.65e-5 C; 7.6 mC/cm2 | same | 0.093 x 2.21e16; x 0.05 cm2; x 1.602e-19 C; 0.093 x 5.1e17 x 1.602e-19 | yes |
| D-02, I-1 | 3.3 C/m2; 37 V across 1 nm at permittivity 10 | 3.30; 37.3 V | E = sigma / (eps0 eps_r) | yes |
| A-06 | top Cu edge 80 to 100 nm | about 900e15 wide (90 nm) | 90% to 10% of the plateau at 0.1 nm per 1e15 | yes |

Physical validity. The size argument of D-02 holds for uncompensated charge. The further step, that compensation through the circuit means a faradaic process and not polarization, does not follow: a double layer also draws current. The wording was corrected. The exponential-tail fit is a curve-shape test, not a model of depth resolution; the review now says so.

## 3. Quotations

All 35 claim texts were compared with `paper_raw.txt` by `build_claims.py`: 30 exact, 2 matching as words only (A-04, C-06; powers and unit symbols, checked by hand), 3 not found by the match and checked by hand against the layout text (C-11 and E-03 are split by a page break with a figure caption or footnote; E-05 by line-end hyphenation). All are verbatim. The abstract was located on p. 1 in the extraction file; it is on p. 2 (corrected).

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agreed before the changes. `claims.json` was rebuilt with `build_claims.py` after them; it reports no problem. The new severities of C-06 and B-01 match in all three places.

Not changed: D-06 (interphase, same abstract sentence as D-03) and E-06 (same sentence as E-05) are not marked headline, although the Phase 0 list of headline claims (H5, H9) includes their content. The reasons given in their blocks were accepted; a reader who counts them as headline claims would rate both Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-11 | Within Fig. 3 the excess begins where the cathode signal falls, which is the electrolyte side; Fig. 2 is a different profile and cannot place the interface in Fig. 3; the far tail is depth broadening | partly | verdict lowered (Contradicted to Unsupported); severity stays Critical | Fig. 3, p. 6, and Fig. 2, p. 5: no layer markers in Fig. 3, and the two 0 V profiles differ. Accumulation at the interface is still not shown |
| D-02 | A change appears at +1 V and disappears at 0 V with the total conserved | yes, in the block and I-1, I-3 | none; wording of the size argument corrected | — |
| E-05 | "Can behave" is hedged and earlier work shows interfaces do redistribute Li | yes: the sentence says these results demonstrate it | none | — |
| E-01 | The authors mean non-faradaic polarization of this amorphous LCO/LAGP pair (abstract; pp. 3, 8) | yes: the p. 3 sentence is not so limited | answered with evidence; stays Critical | — |
| A-04 | NDP counts 6Li and the value may be for that isotope | yes | none (the paper calls it total Li) | — |
| A-06 | The sentence describes the technique in general, with references | yes | none | — |
| B-01 | "At the interface" loosely means the cathode side of it | no | severity lowered (Major to Minor) | pp. 5 and 8 already take the cathode as the source of the moved Li, so the conclusions stand once the sentence says "in the cathode" |
| C-01 | The decrease is several times the repeat scatter and reverses | yes | none | — |
| C-02 | The change is indeed not a rigid shift | no | claim split: C-02 Supported, C-13 Unsupported, Major | p. 5, Fig. 3 |
| C-13 | Lower shallow and higher deep is a local transfer | yes | none | — |
| C-03 | Conserved over the whole plot | yes | none | — |
| C-04 | The deep tail is depth broadening, so no Li is in the collector | yes, as an alternative | answered: the verdict takes the profiles at face value, as the paper does | — |
| C-05 | The figure can be reproduced from the curves | yes | none | — |
| C-06 | The arithmetic is right and the 9.3% does not use NDP | yes | severity lowered (Major to Minor) | p. 5 states the fraction without NDP; p. 8 quotes only the percentage and "a small but measurable amount of ionic charge" |
| C-08 | -1 V keeps the restored state | yes | none | — |
| C-09 | "Completely reversed" means back to the original | yes | none | — |
| C-10 | The abstract summarises a measured difference | yes | none | — |
| C-12 | NDP fixes the pristine inventory for the whole cell | yes | none | — |
| D-01 | Recovery argues against beam damage | yes | none | — |
| D-06 | p. 7: the measurements do not require an interphase | yes | none | — |
| E-06 | Profiles under bias are microscopic information on the low-voltage response | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-11 Contradicted relied on Fig. 2's depth scale, which the review itself says does not match Fig. 3 | Unsupported, block rewritten; synthesis summary, I-1 and sections 9 and Appendix A updated | group_C, synthesis | C-11 | yes |
| 2 | C-02 judged two statements at once; its first half (not a uniform shift) holds | Split into C-02 (Supported) and C-13 (Unsupported, Major) | registry, group_C, synthesis, methods | C-02, C-13 | yes |
| 3 | B-01 severity above what the rubric's test gives | Minor | group_B, synthesis | B-01 | severity |
| 4 | C-06 severity above what the rubric's test gives | Minor | group_C, synthesis | C-06 | severity |
| 5 | "Heavy-ion ERDA" damage attributed to C-003 | "TOF-ERDA (studied with light ions)" | group_D, synthesis, citations | D-01 | no |
| 6 | Voltage dependence attributed to C-011 | Li-deficient layer measured in situ; dropped from C-01 | checklist, ref_U1, group_C, group_E, synthesis, citations | C-01, E-01 | no |
| 7 | "Nothing read addresses compatibility with LiCoO2" | [21] reports an LCO cell; the interface itself is untested | group_A, ref_19, synthesis, citations | A-03 | no |
| 8 | Size argument equated compensation through the circuit with a faradaic process | Both faradaic and double-layer compensation named | group_D, synthesis, methods | D-02 | no |
| 9 | "As worse depth resolution would" for a one-sided tail | Stated as a curve-shape test; Gaussian comparison added | group_C, synthesis, methods | C-01, C-13 | no |
| 10 | C-01 rms values given for the wrong range | Both ranges stated | group_C | C-01 | no |
| 11 | Smaller slips: abstract page; Cretu quotation is from the abstract, not the introduction; D-03 tier note; ref_U1 said C-009 bears on D-03 | Corrected | extraction, ref_19, citations, registry, ref_U1 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: [1], [4], [5] (part of E-04, a Cosmetic finding, which rests on the abstracts of [2] and [3]); [10], [12] (part of the paper's support for A-05, judged on other sources); [14] to [16] (part of the paper's support for A-06, judged on Fig. 2 and [13]); [23] (the paper's support for D-04, judged on the paper's own evidence). No Contradicted verdict or Critical severity rests on an unverified source.
