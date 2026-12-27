# Verification log

Done in a fresh context: no. This run had no sub-agent tool, so the whole method, including Phase 7, was run in one agent that had the reasoning behind the review in its context. The checks below were made against the files and the sources, and part of them (quotations, consistency, citation records) were done by script, which does not share that bias. A person or a separate checker should repeat the defence pass.
Web access: yes

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Wang et al., arXiv:2603.21924 | full text | quotation did not match the source (two-column layout interleaved the words) | other (review's own quotation) | quotation replaced by a contiguous sentence from the abstract; the order-of-magnitude statement is described in the note and in ref_32 |
| C-012 | Beaurepaire et al., Appl. Phys. Lett. 84, 3465 (2004) | metadata | not opened | none | stays unverified; used only for "titles concern ferromagnets" in B-12 |
| C-013 | Lan et al., Chin. Phys. Lett. 41, 044203 (2024) | metadata | not opened | none | same as C-012 |
| C-014 | Seifert et al., Nat. Photonics 10, 483 (2016) | metadata | not opened | none | benchmark for ad hoc item P-41, marked unverified judgement |
| C-015 | Yordanov et al., Adv. Mater. 35, 2305622 (2023) | metadata | not opened | none | stays unverified; used in C-07 only to name a candidate |
| C-016 | Niida et al., J. Phys. Soc. Jpn. 52, 1512 (1983) | metadata | not opened | none | stays unverified; used in E-06 only to name a related study |
| C-017 | Pettine et al., Light Sci. Appl. 12, 133 (2023) | metadata | not opened | none | stays unverified; used in B-06 only as the paper's own citation |
| C-018 | Krén and Kádár, Solid State Commun. 8, 1653 (1970) | metadata | not opened | none | stays unverified; the Néel temperature in A-03 rests on C-002 and C-004 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (after the correction above), C-008, C-009, C-010, C-011 (11 sources). Record checks by `verify_citations.py` on `citations.json`: 18 of 18 records match. Quotations of the 11 opened sources were compared with the downloaded text by script: all 11 match after the correction (C-006 and C-011 are abstract quotations from OpenAlex, checked by eye).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | (02-20) near 38.5 deg, (0440) near 82 deg | 38.47 deg, 82.43 deg | Cu K-alpha 1.5406 angstrom, a = 5.40, c = 4.35 angstrom, 1/d^2 = (4/3)(h^2+hk+k^2)/a^2 + l^2/c^2 | yes (lattice values are typical, not from the paper) |
| B-10, ref_37 | 30 nm is 1.4 times 22 nm; 26% reaches back surface | 1.364; 0.256 | exp(-30/22) = 0.256 | yes |
| B-10, ref_35 | bulk window at 2.6 to 5.2 depths | 45/17.3 = 2.60; 90/17.3 = 5.20 | thickness over 17.3 nm | yes |
| B-11 | about eight times the Mn3Sn moment | 8.3 | 0.002 per Mn x 3 = 0.006 per formula unit; 0.05/0.006 | yes |
| A-01 | Mn2.86Ga is 74.1 at.% Mn | 74.09% | 2.86/3.86 (Mn2.8Ga: 73.68%) | yes |
| B-11 | fluence 250 against 52.5 microjoules per cm2 | 4.8 times | 0.25 mJ/cm2 = 250 microjoules per cm2 | yes |
| C-01 | 38% read, 32% from Fig. 3 | 0.378; 0.32 | 1.7/4.5; 1.6/5.0 | yes (readings are approximate) |
| D-01 | phase difference about 105 degrees | 105 | 215 - 110 | yes |
| D-05 | minima near -0.6 and -4.1 | -0.55; -4.05 | -2.3 + 1.75; -2.3 - 1.75 | yes |
| E-01 | 24% and 16%; 4 and 6 times | 24.4%; 16.4%; 4.1; 6.1 | 2.2/9.0; 0.95/5.8 | yes |
| C-05 | easy-plane slope 0.16/T; hard-axis 0.33/T | 0.16; 0.33 | (4.5 - 3.7)/5 T; 2.3/7 T | yes (read from plots) |

## 3. Quotations

All 38 claim texts in `claims.json` were compared with `paper.txt` by script (whitespace, line-break hyphens and combining marks ignored; ellipses split the text into parts that were each searched). All matched, with the hyphenation that the text layer drops at line breaks restored (for example "field-reversal", "zero-field", "right-circular"). Locations were checked by hand against the PDF pages. Quotations from sources were checked as stated in section 1.

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the scrutiny files, the synthesis table (Appendix A) and `claims.json` by script: 38 of 38 agree. `claims.json` and the synthesis table were generated from the same data file after the changes in section 6.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-11 (Major) | The weak moment is tiny, and the other signatures (cross-product geometry, azimuthal dependence, temperature trend) fit an ANE | yes, in B-11 and B-12: the moment is up to 0.05 muB per formula unit and the signatures are shared | none |
| B-12 (Major) | Magnetic-dipole emission scales with the second derivative of a very small moment | yes, in B-12 (plausibly small, not shown negligible; a prior Mn3Sn study found it) | none |
| C-05 (Major) | The hard-axis waveform differs from the easy-plane one, and the easy-plane high-field slope bounds any ordinary Nernst term | partly; added to C-05 (easy-plane slope about half the hard-axis slope, but at different delays and the ordinary effect may be anisotropic) | answered with evidence; the verdict stays Partially Supported |
| D-02 (Major) | The 0 T rotation pattern is explained by the octupole; the crystal-locked term is small in the easy-plane configuration | yes, in D-02 (the paper itself says it is comparable in another orientation; at 0 T the odd part is a third) | none |
| D-04 (Major) | The reference curves are guides and the data follow them | yes, in D-04 (Ex lacks the abrupt flip; curves not fitted) | none |
| D-06 (Major) | The point was to contrast with free ferromagnets | yes, in D-06 (the weak moment is lattice-locked) | none |
| D-07 (Major) | Dc work shows the octupole, not the moment, drives the ANE in Mn3X | yes, in D-07 and the strongest reading (a dc result in Mn3Sn, not in this experiment) | none |
| F-02 (Major) | Emission that follows the in-plane order and survives at zero field is an optical readout | yes, in F-02 (readout of that order at 10 K is accepted; octupole-specific and other-temperature readout is not shown) | none |
| A-03 (was Major) | "Can retain" is modal and [28] shows a Hall response to 10 K | no, not initially: the claim as written is supported by [28] for Mn2.4Ga | verdict kept Partially Supported; severity lowered to Minor in A-03; the film-specific concern stays in D-07, F-02 and E-06 |
| B-10 (was Major) | The preserved sign on flipping shows that the bulk-like gradient dominates, whatever the depth | partly | severity lowered to Minor; the sign observation is credited in the strongest reading |
| C-02 (was Major) | Field-driven reversal through the weak moment is the established Mn3X mechanism [9, 28] | no, not initially | severity lowered to Minor; the identity question is carried by D-07 |

No Critical finding exists, so no Critical verdict rests on an unverified source. Verdict Unsupported on B-12 rests partly on C-006 (abstract) and C-001, C-004 (full text); the unverified C-012 and C-013 are used only to say that the titles concern ferromagnets.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 quotation not contiguous in the source | replaced by an abstract sentence | citations.json, ref_32 | E-03, C-05 (support) | no |
| 2 | The moment ratio was written as "over ten times" | corrected to about eight times (0.05 against 0.006 per formula unit) | group_B, ref_28 | B-11, B-12 | no |
| 3 | The film-to-substrate signal ratio was written as "about eight times" | changed to "roughly an order of magnitude" | group_B | B-01 | no |
| 4 | Verdict counts in the Group B and D summaries were wrong | corrected (B: 9, 3, 1; D: 1, 5, 1) | group_B, group_D | none | no |
| 5 | Severities of A-03, B-10 and C-02 overstated after the defence pass | lowered to Minor, with the reason in each block | master data, group_A, group_B, group_C, claims.json, synthesis, ref_27, ref_28, ref_35, ref_37, ref_43, ref_9, 05_methods | A-03, B-10, C-02 | severity only; verdicts unchanged |
| 6 | D-05 and similar basis entries named citation ids inside a "paper:" string | moved into separate basis entries | claims.json | D-02, D-06, C-05, B-13 | no |
| 7 | The paper cites [27] for TN; [27] states no TN in the text read | review attributes TN to [28] and [43], and says so in A-03 and C-003 | group_A, citations.json | A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, and no remaining "over ten times" or "Major" for A-03, B-10 or C-02.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [38], [39] (B-12: only that their titles concern ferromagnetic films), [34] (P-41, benchmark), [41] (C-07, naming a candidate), [42] (E-06, naming a related study), [33] (B-06, the paper's own citation), [26] (A-03, a citation of the paper). No verdict rests on an unverified source.
