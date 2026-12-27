# Verification log

Done in a fresh context: yes
Web access: yes

Record check: `verify_citations.py` on citations.json. Every DOI and arXiv record matched in at least one run of this phase; individual lookups that failed on other runs did so on the registry rate limit (HTTP 429). C-014 is an arXiv preprint cited under the title of Ref. [19].

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Holanda, Appl. Phys. A 131, 440 (2025) | metadata | could not open | n/a | kept, unverified; no verdict rests on what it says |
| C-025 | Paddison et al., Phys. Rev. B 108, 054423 (2023) | abstract | error | other: review said no record existed for the title of Ref. [38] | statement replaced by the record; status corrected |

Valid: C-001 to C-007, C-009 to C-012, C-014 to C-024, C-026 (23 sources). C-015 to C-024 and C-026 are new entries for reference-record statements in 01 and 06 that had no citation id. C-002: the recorded quotation had an extra article ("a direct current"); retranscribed, the source supports the statement. C-005: the annealing and as-deposited values used in E-08 were checked in the full text. C-004: the statement on disordered γ-IrMn3 was checked in the full text and a more specific quotation recorded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, synthesis 1 | Py period 4.3-4.4 kOe | 4.31, 4.19, 4.36 kOe | own digitization of Fig. 6(a)-(c), cubic background plus sinusoid or FFT, 3.26 px/kOe | yes, within 5% |
| D-01, C-04 | Py ripple about 0.04 Ω | 0.046-0.067 Ω | same traces, 37-45 px/Ω | yes, within the stated order of accuracy (30-50%) |
| D-05, C-09, synthesis 2 | Pt ripple 1-3 mΩ | about 2-5 mΩ | Fig. 6(d), 3650 px/Ω, and visual peak-to-peak | no; corrected |
| D-05, E-02 | Py/Pt ripple ratio about 30 | about 10-30 | 0.05 / (0.002-0.005) | no; now "more than ten times" |
| C-04, E-01, I-4 | 0.04 Ω about one pixel on Fig. 3(c) | about 2-3 pixels peak to peak | 24.7 px/Ω × 0.1 Ω | no; corrected |
| C-09 | Pt ripple a few pixels on Fig. 3(e) | up to about 20 pixels peak to peak | about 2.3 px/mΩ × up to 10 mΩ | no; corrected |
| B-08 | 1 - m = 1 at 100 K, 0.75 at 50 K, 0.19 at 10 K | same | 2T/TN - (T/TN)^2, TN = 100 K | yes |
| B-11 | bulk Permalloy 0.059 at 390 K | 0.0585 | 7.6e-6 × 390^1.5 | yes |
| B-06 | 168 Oe; H1 + H2 = -125 Oe | 168; -125 | (105+230)/2; -230+105 | yes |
| B-09 | 2.1e10 K; 1.3e7 erg/cm² | 2.08e10; 1.28e7 | 28.7e-7/1.38e-16; 28.7e-7/2.25e-13 | yes |
| C-13 | 2.2 and 0.8 Ω | 2.20, 0.83 | 40 × 0.055; 15 × 0.055 | yes |
| A-04 | about 40 nm | 40.1 nm | 0.154 nm / (0.22° in rad) | yes |
| A-01 | 0.375 nm | 0.3755 nm | 0.1542/sin 24.25° | yes |

## 3. Quotations

All 46 claim texts were matched mechanically: 45 exact. B-03 was not matched because the text layer splits the subscript in "TB"; checked by hand, it is verbatim and correctly located.

## 4. Consistency

No claim differed in verdict, severity or confidence between blocks, synthesis table and claims.json (build_claims.py: 0 problems).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 | p. 13: current dependence "as discussed in Fig. 4" (0.05 mA null, 0.1 mA ripple) | yes, D-08 | none | — |
| E-01 | nulls at 10 and 75 K, ripple at 300 K | partly | answered: pixel estimate corrected, Pt 10 K sweep acknowledged | — |
| E-03 | material choice and p. 13 argument for Py and Pt | yes, E-03 (no reversal test) | none | — |
| E-04 | p. 14 defines oscillation as a resistance variation | yes, D-07 and E-04: the conclusion claims magnetization dynamics | none | — |
| E-07 | same definition makes a DC sweep a method | yes, E-07: no validation | none | — |
| A-03 | cubic IrMn3 grown at 570 °C, refs [4]-[6] | yes, A-03 | none | — |
| B-07 | transition is cited to [31] | yes, B-07 | none | — |
| B-08 | fit is only "close to 100 K"; TN = 100 K is a Mn value | partly | answered: mismatch is at 100 K; α-Mn value noted | — |
| B-11 | quantity is interfacial Mn magnetization | no | answered with evidence: SQUID total moment is Py-dominated | — |
| B-13 | rise is visible in Fig. 2(c) | yes, B-13 | none | — |
| C-04 | Fig. 3(c) is smooth | yes, with corrected pixel estimate | none | — |
| C-07 | attribution cites [42] | yes, C-07 | none | — |
| C-09 | Fig. 3(e) shows no ripple | partly | answered: large ripple excluded, NMSHE contribution still not shown | — |
| C-11, C-13 | wording is hedged; p. 14 says Jc not determined | yes: the conclusion goes on to assert current scaling | none | — |
| D-06, D-07 | schematic (Fig. 5) and definition (p. 14) | yes | none | — |
| E-02 | Py and Pt differ strongly | yes, narrower form given | none | — |
| E-05, E-06 | p. 14 reports current and temperature onset | yes, E-05 | none | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Pixel size of the Py ripple on null plots understated | 1-3 pixels peak to peak | group_C, group_E, synthesis | C-04, E-01 | no |
| 2 | Pt ripple amplitude and Py/Pt ratio | 2-5 mΩ; more than ten times | group_C, group_D, group_E, synthesis | C-09, D-05, E-02 | no |
| 3 | Claimed the Pt 10 K null was not at adequate resolution | a large ripple would be marginally visible | group_C, group_E, synthesis | C-09, E-01 | no |
| 4 | Unopened references described as if read ([21]-[24], [37], [42]) | marked as not opened or judged by title | group_B, group_C | B-01, B-12, C-07 | no |
| 5 | "No record" for the title of Ref. [38] | Phys. Rev. B 108, 054423 (2023) | 01, synthesis, citations | references | no |
| 6 | Replies on B-08 and B-11 not addressed | added | group_B, ref_33, citations note | B-08, B-11 | no |
| 7 | Reference-record statements had no citation entries; [41] correction not in synthesis | entries C-015 to C-026 added | citations, synthesis | references | no |
| 8 | C-002 quotation not verbatim | retranscribed | citations | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Ref. [31]): what it says about TN = 100 K and interfacial antiferromagnetic order (B-07, B-08). B-07 is Unsupported because the paper shows no evidence of its own, and B-08 rests on arithmetic from the paper's formula. Also not opened, and not entered as sources because nothing is attributed to their content: Refs. [21]-[24], [37], [42].
