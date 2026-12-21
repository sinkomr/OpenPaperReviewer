# Verification log

Done in a fresh context: yes. This phase was done by a separate agent that had the phase files, the paper and the figure images, but not the reasoning that produced phases 0 to 6.
Web access: yes, restricted. arXiv, Crossref and OpenAlex could be reached; publisher sites, OSTI, Zenodo, NIST and the DiVA repository could not.

## 1. Sources

Every outside source named in phases 1 to 6 was collected by searching the files for citation ids, DOIs, arXiv identifiers, URLs and author-year strings. All thirteen have an entry in `citations.json`, and no source is used without one. The record lookup (`verify_citations.py`) returned 13 matches. The paper's other ten references ([1]–[5], [10], [12], [14], [16], [19]–[22]) were checked in Phase 1 as records only and no statement of the review rests on them; the one statement made about them, that ref. [1] is a Nature Energy item (doi:10.1038/s41560-025-01866-x), was confirmed at Crossref in this phase (Nature Energy 10, 1301–1302, 2025). The arXiv listing of the paper was opened again on 2026-12-21: v1 is the only version and it carries no comment, journal reference or withdrawal notice.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Schäfer and Weitzel, Mater. Today Phys. 5, 12 (2018); paper's ref. [23] | metadata | could not open | none | stays unverified; D-06 stays Cannot Evaluate |
| C-013 | Dobrovodský et al., Nucl. Instrum. Methods Phys. Res. B 575, 166118 (2026); paper's ref. [15] | metadata | could not open | none | stays unverified; no finding rests on it |

For C-012 and C-013 the OpenAlex and Crossref records carry no abstract, OpenAlex lists no open copy, and an arXiv title search found no version.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). Each was opened again in this phase: C-001 and C-009 as full text from arXiv (arXiv:1902.11158, arXiv:2601.15857), the other nine as abstracts through OpenAlex. Every recorded quotation was found verbatim, and every further statement the review attaches to a source was found in the text read:

- C-001: the recorded sentence is in the abstract; "predictions of the spatial width and microscopic structure of the interface will be left to future work" and "equilibrium open-circuit conditions" are in the body. No areal amount of interfacial lithium is given in the text. This supports A-01 and the use made of it in E-02.
- C-003: the abstract gives the depth resolutions (750, 1030, 310 and 510 ×10^15 atoms/cm² for the other methods; 120 ×10^15 for conventional TOF-ERDA with light primary ions at grazing incidence), the beam-damage sentence, and "Experimental results are compared in terms of the obtained Li concentration in the separator layer" (the use in D-07). The quotation recorded for it was the beam-damage sentence, while the Major findings A-05 and D-02 use the resolution; the recorded quotation was changed to the resolution sentence (correction 6).
- C-004 to C-008, on which the Contradicted verdicts of E-01 and A-03 rest: each quotation in the E-01 and A-03 blocks is in the abstract. C-006: "the depth profile of Li strongly depends on the state of charge", with about one-third of the lithium moving between the electrodes. C-004: "Experiments were performed while charging and discharging the stack." C-007: lithium transport observed "during battery operation" in all-solid-state thin-film batteries. C-005: potential "and the corresponding Li distributions" mapped in operating Si-LiPON-LiCoO2 cells, and correlated with impedance spectroscopy (the use in E-03). C-008: "the quantitative Li-ion distribution in the operando condition" in a LiCoO2 cathode during charge and discharge, with the inactive region "about 10-20 nm near" the interface (the use in D-04). One description was loose: the C-008 abstract does not call its cell thin-film and STEM-EELS is not depth profiling, so "depth-profiled … in solid-state thin-film cells" was reworded (correction 7).
- C-002, C-009, C-010, C-011: quotations verbatim.

## 2. Numbers

Values read off the figures were taken again in this phase with a separate script, from the embedded bitmaps (`emb-004.png` for Fig. 3, `emb-002.png` for Fig. 2), with the axes calibrated on the tick marks and each curve picked out by colour. Depths are in 10^15 at/cm², integrals in 10^15 Li/cm².

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04; synthesis 2: Fig. 3 Li integrals, depth 0–6300 (0 V, +1 V, 0 V, −1 V) | 512, 525, 511, 499 | 513, 526, 512, 500 | trapezoid sum of each re-digitized curve | yes |
| C-04: integrals over 800–4500 | 465, 448, 466, 455 | 466, 449, 467, 456 | same | yes |
| C-04: spread about the mean; +1 V deficit in the narrow window | ±2.6 %; 3.7 % | ±2.6 %; 3.7 % | 13.25/511.75; (465 − 448)/465 | yes |
| C-01, C-07: mean Li, depth 1700–3000 | 20.0, 17.2, 20.4, 20.5 at.% | 20.1, 17.2, 20.5, 20.5 at.% | mean of each curve | yes |
| C-02, C-05, C-07: mean Li, depth 4500–6000 | 2.4, 4.3, 2.3, 2.3 at.% | 2.4, 4.3, 2.2, 2.3 at.% | same | yes |
| C-01, C-02, C-08; I-1: +1 V minus 0 V (1st) | −43 (1400–3300); +23 (3300–4500); +31 (4500–6300); +54 beyond 3300 | −42.9; +23.4; +30.7; +54.1 | integral of the difference curve; the smoothed difference changes sign at 1425 and 3375 | yes |
| C-01, C-06; synthesis 2: lost fraction | 8.6 % | 8.4 % | 43/512 = 0.084; 44/512 = 0.086 | no: 43 gives 8.4 %. Corrected (correction 2) |
| C-06: gained fraction | 10.5–11 % | 10.5–11.1 % | 54/512; 57/512 | yes |
| C-10, D-03: −1 V minus 0 V (1st), depth 3300–4500 | −24, "some 5 %" | −23.8; 4.7 % | integral of the difference; 24/512 | yes |
| C-09, C-10: r.m.s. difference from 0 V (1st), depth 1000–4500 | 1.1 (0 V 2nd), 2.3 (+1 V), 1.7 (−1 V) at.% | 1.14, 2.34, 1.74 at.% | root mean square of each difference curve | yes |
| C-03: half-maximum of the rising edge, +1 V and 0 V (1st) | 1600 and 1600 | 1590 and 1585 | half of each curve's own peak | yes |
| C-02, C-03, `00_extraction.md`, `05_methods.md`: trailing half-maximum of 0 V (1st) | 3650 | 3780–3800 | peak 22.2 at.%, half 11.1 at.%; the black curve crosses it near 3790 for every smoothing width tried, and an enlarged crop of the edge shows the same. 3650 is where the green curve (0 V, 2nd) crosses its half-maximum | no: outside the stated ±30. Corrected to 3790 (correction 1) |
| C-03: trailing half-maximum at +1 V; peaks | 4050; 19.7 against 22.2 at.% | 4065–4110; 19.7 against 22.2 | same | yes, within about 50 |
| B-03; I-2: Fig. 2 Li integral | (3.0–3.5) ×10^17 Li/cm² | (3.2–3.5) ×10^17 | 320 over depth 800–4000, 347 over 0–6000 | yes |
| B-03, D-07; I-2: ERDA against NDP | 14 to 23 times | 13.6 to 23.2 | 3.0 ×10^17 / 2.21 ×10^16; 5.12 ×10^17 / 2.21 ×10^16 | yes |
| C-08: the paper's arithmetic | 2.06 ×10^15 cm⁻²; 1.03 ×10^14 atoms; 1.65 ×10^-5 C | 2.055 ×10^15; 1.03 ×10^14; 1.65 ×10^-5 | 0.093 × 2.21 ×10^16; × 0.05 cm²; × 1.602 ×10^-19 C | yes |
| C-08; I-2: displaced Li on the ERDA scale | (4.3–5.7) ×10^16 Li/cm²; 21 to 28 times; (2.2–2.9) ×10^15 atoms; (3.4–4.6) ×10^-4 C | same; 20.9 to 27.7; 2.15–2.85 ×10^15; 3.44–4.57 ×10^-4 | 4.3 ×10^16 / 2.06 ×10^15 and 5.7 ×10^16 / 2.06 ×10^15; × 0.05 cm²; × 1.602 ×10^-19 C | yes |
| D-01; I-1: interfacial capacitance and charge at 1 V | 8.9 to 295 µF/cm²; 5.5 ×10^13 to 1.8 ×10^15 ions/cm² | 8.85 to 295 µF/cm²; 5.53 ×10^13 to 1.84 ×10^15 | 8.854 ×10^-12 × 10 / 10^-9 = 0.0885 F/m²; 8.854 ×10^-12 × 100 / 3 ×10^-10 = 2.95 F/m²; divided by 1.602 ×10^-19 C | yes |
| D-01: ERDA-scale amount against that range | 25 to 1000 times | 23 to 1040 times | 4.3 ×10^16 / 1.84 ×10^15 = 23.4; 5.7 ×10^16 / 5.53 ×10^13 = 1030 | no: lower end is 23. Corrected (correction 3) |
| D-01: the paper's 2.06 ×10^15 against the range | above it | 1.12 times its upper end | 2.06 ×10^15 / 1.84 ×10^15 | yes |
| A-05, D-02; I-1: depth-to-thickness scale and lengths | 0.094 nm per unit; 180 nm; at least 280 nm; 11 nm | 0.094; 178; 284; 11.3 | 450/4800; 1900 × 0.094; (6375 − 3350) × 0.094; 120 × 0.094. The lower Cu peak of Fig. 2 falls to half near 4800 | yes |
| A-05; I-1: Fig. 2 Li edge widths (84 % to 16 % of peak) | falling 1090, rising 670; 100 nm and 60 nm | falling 1056 (2305 to 3361), rising 629 (936 to 1565); 99 nm and 59 nm | level crossings of the 5-point smoothed Li curve, peak 20.3 at.% | yes, within the reading uncertainty of about 40 on a width |
| B-05, C-02: Fig. 2 Li peak, half-maximum, Li/Co | 20.9 at.% at 1900; 1200–2750; 0.83–1.04 | 20.8 at.% at 1900; 1181–2751; 0.87–1.10 | re-digitized Li and Co curves, depth 1500–2200 | yes |
| B-05: Fig. 2 Li inside the Co layer | about 270 of 330 | 283 of 347 | integral to depth 2700 against the whole; both 82 % | yes |
| C-05: Fig. 2 positions of Fe and lower Cu | Fe 3675; Cu 4100 | Fe 3675; Cu 4175 | maxima of the smoothed curves | yes |
| C-02 (after correction 1): pristine half-maximum to depth 4500 | "over 1000 … roughly 100 nm" | 710, about 67 nm | 4500 − 3790; × 0.094 | no. Corrected to "at least 700 … roughly 65 nm" |

A further calculation was added in this phase, as part of the defence pass on B-03: 2.21 ×10^16 / 0.076 = 2.9 ×10^17, see section 5.

## 3. Quotations

All 31 claim texts were compared with the paper's text by `build_claims.py`, against both `paper.txt` and `paper_plain.txt`: 26 match exactly, 4 match as words only, 1 is not found. The five were checked by hand against the text and the page images:

- B-01, B-03, B-06, C-08: verbatim. The text extraction prints subscripts and superscripts as separate characters ("Fe2 O3", "1016", "cm−2"), which defeats the exact match.
- E-02: verbatim. The abstract breaks "solid-electrolyte" at a line end and the extraction drops the hyphen.

The quotations from the paper inside the blocks of every Major finding and every Contradicted verdict (A-03, A-05, B-03, B-05, C-02, C-05, C-07, C-08, C-10, D-01, D-02, D-07, E-01, E-02) and those in sections 1 and 3 of the synthesis were checked by hand. All are verbatim, and the page numbers are right (the PDF's own page numbers: abstract on p. 2, the NDP value on p. 4, the 9.3 % passage on p. 5, the polarity passage on p. 6, the complementarity passage on pp. 7–8). Quotations inside Minor-only blocks were checked for D-04, D-05 and E-03 and found verbatim; the others were not checked beyond the mechanical match of their claim texts.

## 4. Consistency

`claims.json` was built by `build_claims.py` from the registry and the blocks, and rebuilt after the corrections below. No claim differs in verdict, severity or confidence between its scrutiny block, Appendix A of the synthesis and `claims.json`. Counts after the corrections: 11 Supported, 11 Partially Supported, 3 Unsupported, 5 Contradicted, 1 Cannot Evaluate; 12 Major, 8 Minor. All eight headline claims are either Supported or Partially Supported with severity Major, as the headline rule requires.

## 5. Defence pass

There are no Critical findings. Each Major finding was re-rated on the rubric's tests. For the six headline claims rated Partially Supported the rubric fixes the severity at Major, since a narrower form of each stands.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Nanometre-scale resolution is a property of the technique, documented in refs. [13]–[16]; the wide edges in Fig. 2 come from the roughness of a polished ceramic substrate and from intermixing, not from the instrument. | yes: the block calls the edge widths upper limits for that reason, and notes that ref. [15] could not be opened. What stays unanswered by the paper is the resolution at the interface depth, which the interfacial reading needs. | none | — |
| B-03 | NDP averages over the whole cell and ERDA over 5 mm², so the two need not agree; NDP is the calibrated method. | yes, in the block (Alternatives): a factor of 14 to 23 from lateral non-uniformity would itself undo the scaling in C-08. Added in this phase: the NDP reaction counts 6Li only, and 2.21 ×10^16 / 0.076 = 2.9 ×10^17, close to the Fig. 2 integral of (3.0–3.5) ×10^17. If that is the explanation, the stated value is not a total lithium areal density and the finding stands. The abundance is a recollection, not a source opened in this run, and is marked so. | answered with evidence (one sentence added to I-2) | — |
| C-02 | The caption of Fig. 3 says the migration is "between the cathode and the electrolyte"; the gain begins directly behind the cathode edge, and the long tail is the loss of depth resolution at depth. | yes, in the block (Alternatives): if the tail is instrumental, the resolution there is too coarse to place the lithium at the interface. | none; one position corrected (correction 1) | — |
| C-05 | The sentence follows from the conservation of the integral, which the review itself confirms in C-04; half of the sentence is therefore established. | no: the block granted the first half and still gave Unsupported. | verdict lowered to Partially Supported; severity stays Major, because the interfacial reading (D-01) needs the second half | p. 5, "Integration of the lithium signal across the LCO and LAGP layers shows that the total lithium content remains constant within experimental uncertainty", with Fig. 3, whose four profiles integrate to 499–525 (500–526 on re-reading). The statement that the field "does not extract lithium from the analyzed structure" survives; that none reaches the depths of the collector or substrate is still not shown |
| C-07 | "±1 V" names the bias range of the experiment, and the body gives the fraction correctly as part of the total. | yes, in the block: only +1 V changes the profile, and the abstract's "in the interface region" differs from the body. | none | — |
| C-08 | The arithmetic is correct and uses the absolute method; ERDA concentrations are less accurate than NDP. | yes: the block grants the arithmetic; the area between two curves of Fig. 3 is 21 to 28 times the stated amount, and an ERDA error of that size would undo the 9.3 % as well. | none | — |
| C-10 | After the −1 V step the profile is back at the pristine one, so the sentence is literally true, and "completely" means within the experimental uncertainty. | yes, in the block: the profile had already returned at 0 V before −1 V was applied, as the paper says on p. 6, and the residual is about half the effect. | none | — |
| D-01 | The redistribution is reversible and conserves lithium, which is what distinguishes polarization from degradation; the paper leaves the microscopic origin open on p. 7. | yes, in the block: reversibility and conservation are granted; the direction, the amount and the one-polarity response are the answer on "interfacial" and "polarization". The sign argument was checked: with the anode positive, the force on Li+ points to the cathode, and Fig. 3 shows lithium leaving it. | none; one number corrected (correction 3) | — |
| D-02 | "Nanometer-scale" means tens to hundreds of nanometres in a 450 nm stack, and the rest of the sentence (a limited amount, total unchanged) is confirmed by the review's own C-04 and C-06. | in part: the block answers the loose reading of "nanometer-scale", but gave Unsupported to a sentence two of whose three statements the review confirms elsewhere. C-02, a sentence of the same build, was rated Partially Supported. | verdict lowered to Partially Supported; severity stays Major, because the scale is what the interfacial reading rests on | p. 5, the conservation sentence quoted for C-05 and "approximately 9.3% of the total lithium content in the system", with Fig. 3. That a limited fraction is redistributed with the total unchanged survives; "over a nanometer-scale region" does not, since the changes span about 180 nm and at least 280 nm |
| D-07 | Scaling the ERDA fraction by the NDP inventory is the link the sentence describes. | yes, in the block: NDP was measured once, before biasing, and its value disagrees with the ERDA integral. | none | — |
| E-01 | The earlier studies followed lithium during charging and discharging at several volts; none showed a reversible, lithium-conserving response of a buried interface to a weak field. | yes, in the block (Alternatives): the sentence does not make that distinction, and the paper's data do not separate the two (D-01). All five sources were opened again as abstracts and say what is quoted. Novelty is part of the paper's stated contribution, so narrowing it is Major; the verdict keeps confidence Medium because only abstracts were read. | none; wording of the source description tightened (correction 7) | — |
| E-02 | "Can behave" is a statement of existence, for which one example is enough. | yes, in the block: as a statement that a buried stack can respond reversibly to a small bias the claim stands; "interfaces", "intrinsic" and the link to space charge have no evidence of their own. | none | — |

The same question, whether an Unsupported verdict sits on a sentence part of which the review confirms, was not examined for the Minor findings (B-02, D-05, E-03), which are outside this pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The trailing half-maximum of the "0 V, 1st" profile of Fig. 3 was given as 3650; re-reading gives about 3790. The sentence built on it ("over 1000 ×10^15 at/cm² (roughly 100 nm)" beyond that point) was too large. | 3650 changed to 3790; the sentence now reads "at least 700 ×10^15 at/cm² (roughly 65 nm)"; the C-02 summary reworded to match | `00_extraction.md`, `03_scrutiny/group_C.md`, `05_methods.md` | C-02, C-03 | no: the leading edges still coincide and the trailing edge still moves out, by about 260 instead of 400 |
| 2 | 43 ×10^15 of 512 was given as 8.6 %; it is 8.4 % | "8.4 %" in C-01 and the extraction, "8.4–8.6 %" in C-06, "about 8.5 %" in the C-06 summary and the synthesis | `00_extraction.md`, `03_scrutiny/group_C.md`, `06_synthesis.md` | C-01, C-06 | no |
| 3 | "exceeds it 25 to 1000 times": the lower end is 23 | "23 to 1000 times" | `03_scrutiny/group_D.md` | D-01 | no |
| 4 | C-05 was Unsupported although its block states that the first half of the sentence follows from C-04 | verdict Partially Supported, with the narrower statement written into the Strongest reading and the summary; severity and confidence unchanged | `03_scrutiny/group_C.md`, `06_synthesis.md` (Appendix A), `claims.json` | C-05 | yes: Unsupported to Partially Supported |
| 5 | D-02 was Unsupported although two of the three statements in the sentence are confirmed in C-04 and C-06 | verdict Partially Supported, with the narrower statement written into the Strongest reading and the summary; severity and confidence unchanged | `03_scrutiny/group_D.md`, `06_synthesis.md` (Appendix A), `claims.json` | D-02 | yes: Unsupported to Partially Supported |
| 6 | The quotation recorded for C-003 was the beam-damage sentence, not the depth-resolution sentence the Major findings use | quotation replaced by the resolution sentence; the note now carries the beam-damage sentence and says that the figures are ideal achievable resolutions for light primary ions | `citations.json` | A-05, D-02, D-03 | no |
| 7 | The earlier studies were described as depth profiling in thin-film cells; the C-008 abstract describes STEM-EELS mapping and does not call its cell thin-film | "Spatially resolved measurements … inside solid-state cells, most of them thin-film" in I-4; E-01 summary reworded | `03_scrutiny/group_E.md`, `06_synthesis.md` | E-01 | no |
| 8 | The defence of B-03 by a 6Li-only NDP value was not addressed | one sentence added to I-2, marked as resting on a recollected abundance | `06_synthesis.md` | B-03 | no |
| 9 | Bookkeeping | group summaries of C and D recounted, with a line naming the Phase 7 changes; header rows and Appendix C of the synthesis updated; `run.json` completed; notes in `citations.json` record the second reading | `03_scrutiny/group_C.md`, `03_scrutiny/group_D.md`, `06_synthesis.md`, `run.json`, `citations.json` | none | no |

Final sweep: no source was marked as an error. After the corrections, a search of every phase file found no remaining use of 3650 as the half-maximum of the "0 V, 1st" profile, of 8.6 % for the lost fraction, or of "25 to 1000".

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-012 (the paper's ref. [23]): D-06, which is Cannot Evaluate for that reason. No other statement rests on it.
- C-013 (the paper's ref. [15]): none. A-05 names it as the description of the ToF-ERDA set-up whose stated depth resolution the review could not read; the verdict on A-05 rests on Fig. 2 and on C-003.

No Contradicted verdict and no severity rests on an unverified source. The five Contradicted verdicts rest on the paper's own figures (B-03, B-05, C-08) or on abstracts opened in this run (A-03, E-01); for E-01 and A-03 the full texts were not read, as Appendix C of the synthesis says.

Not checked in this phase: the NIST certificate of SRM 2137; the full texts behind the nine abstract-level sources; quotations inside the blocks of claims that are Supported or Minor, beyond the mechanical match of their claim texts; and the natural abundance of 6Li, which is used once, in I-2, from recollection.
