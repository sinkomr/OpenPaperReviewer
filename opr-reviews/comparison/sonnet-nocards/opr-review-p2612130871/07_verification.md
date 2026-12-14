# Verification log

Done in a fresh context: no (this tool session had no sub-agent tool, so the whole method, Phase 7 included, was run in one agent by the same model that wrote the review; the checks below were run as scripts and re-reads, not by an independent checker)
Web access: yes

## 1. Sources

No source was found to be in error. Three sources could only be confirmed at the level of the bibliographic record and are marked unverified.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Krén and Kádár, Solid State Commun. 8, 1653 (1970) | metadata | could not open beyond record | none | kept as unverified; used only for F-02 background, which is also supported by C-002 |
| C-017 | Ikhlas et al., Nat. Phys. 13, 1085 (2017) | metadata | could not open beyond record | none | kept as unverified; D-05 states that the point is recalled and unverified |
| C-018 | Pettine et al., Light Sci. Appl. 12, 133 (2023) | metadata | could not open beyond record | none | kept as unverified; used only in B-01 for the name of the photogalvanic effect |

Valid: C-001 to C-015 (15 sources: 4 opened in full text, 11 at abstract level). `verify_citations.py` on `citations.json` reported 17 matches and one lookup failure (C-005, a network failure); a repeat of C-005 alone returned a match. No retraction or correction notice was reported on any record.

Access caveats that bear on the text: C-001 and C-004 were read as arXiv preprints, not the published versions. C-005 ([27]) was read at abstract level; its abstract gives neither TN nor the net-moment size, so the review does not claim that it supports those points (the review attaches to it only the distortion below 100 K).

## 2. Numbers

The "assumed" values in row 1 are recalled constants, not sources opened in this run.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | substrate-side pulse about 2.3 ps earlier | about 2.3 ps; the figure shows about 2.4 ps | THz delay through 0.5 mm MgO: 0.5e-3 x (3.1 - 1)/3e8 = 3.5 ps (assumed n = 3.1); pump delay 0.5e-3 x (1.74 - 1)/3e8 = 1.2 ps (assumed n_g = 1.74); difference 2.3 ps | yes, as a plausibility check only |
| B-05 | 30 nm is 1.4 times 22 nm; about 74% absorbed | 1.36; 74.4% | 30/22 = 1.36; 1 - exp(-30/22) = 1 - 0.256 = 0.744 | yes |
| C-02 | remanence about 33% | 33% | 1.5/4.5 = 0.333 (values read from Fig. 2c) | yes (paper: 34%) |
| D-01 | phase difference about 100 degrees | 100 degrees | Ey maximum near 215 degrees minus Ex maximum near 115 degrees (read from Fig. 3a) | the paper's "about 90" is within the reading error of about 10 degrees; reported as about 100 |
| D-01 / methods Topic 7 | 0 T over 7 T amplitude about 31% | 31% | 1.6/5.1 = 0.31 (Fig. 3a and 3b) | consistent with 34% |
| E-02 | 24% and 17% | 24.4% and 17.2% | 2.2/9.0 = 0.244; 1.0/5.8 = 0.172 (read from Fig. 4b) | yes (paper: 24% and 16%) |
| E-03 | factors of about 4.1 and 6 | 4.1 and 5.8 | 1/0.244 = 4.1; 1/0.172 = 5.8 | yes |
| E-06 | 71.4 at.% Mn is about Mn2.5Ga; x = 0.14 is about 74 at.% Mn | x = 0.50; 74.1% | (3 - x)/(4 - x) = 0.714 gives x = 0.50; (3 - 0.14)/(4 - 0.14) = 0.741 | yes |
| C-04 | rise of about 20% from 2 T to 7 T; slopes +0.16 and -0.35 per T | 22%; +0.16 and -0.34 | (4.5 - 3.7)/3.7 = 0.22; 0.8/5 T = 0.16; hard axis 4.8/14 T = 0.34 (read from Figs. 2c,d) | yes |

## 3. Quotations

Every claim text in `claims.json` was compared with the paper text by a script that ignores whitespace and line-wrap hyphens. All were found, except two that read as verbatim in the paper's reading order but are interrupted in the PDF text extraction: A-01 (a page break and a figure fall inside the sentence) and E-04 (the references block falls inside the sentence, which ends on the next column "the Lorentz-driven current"). Both were checked by eye against the page images. Quotations from outside sources were taken from the text or abstract opened in this run; the mathematical symbols were normalized (for example the minus sign). The locations of all claims were checked against pages 1 to 4.

## 4. Consistency

Verdict, severity and confidence were compared for all 39 claims between the scrutiny blocks, `claims.json`, and Appendix A of the synthesis (generated from `claims.json`). No difference. Group summary counts were rechecked: 18 Supported, 15 Partially Supported, 6 Unsupported.

## 5. Defence pass

There are no Critical findings. The nine Major findings were checked as follows.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-09 | The flip test was combined with a thick film, with the near-zero net moment of the antiferromagnet making dipole emission negligible, and the zero-field emission is large. | yes: B-07 and the B-09 block say the dipole term is dismissed without a measurement, and the cited benchmark names the pump-direction reversal; the verdict is already the narrower form (Partially Supported, Major) | none |
| B-07 | A weak net moment is the accepted property of Mn3X; [28] gives a small value. | yes: the review accepts "small relative to a ferromagnet" as the strongest reading and notes that the cited work shows a nonzero, composition- and temperature-dependent moment | none |
| D-05 | The weak moment is a by-product of the octupole and, in the established dc work, the Nernst response is set by the octupole. A field-aligned moment cannot give Ex. | yes: the D-05 block states that Fig. 3 excludes a field-aligned moment and that the octupole premise is, as recalled, the dc view [9] (unverified); the verdict is narrower, not Contradicted | text in D-05 changed to mark the [9] statement as recalled and unverified |
| D-01 | At φ = 0 the field-even term vanishes, so the zero-field signal there is magnetic, and the pattern is sinusoidal. | partly: added the point to the D-01 block; at intermediate angles the two terms still cannot be separated | D-01 strongest reading amended; verdict unchanged |
| D-06 | Opposite remanent signs in Fig. 2c show a readout of the remanent state. | yes, in the D-06 block | none |
| A-05 | The film shows hysteresis and remanence at 10 K, which shows magnetic order at 10 K, and [28, 29] support the order. | yes: the review accepts magnetic order, and says the nature of the order (octupole versus a distorted state with net moment) is not shown | none |
| C-06 | The sign and waveform differ between the two geometries, which argues against an isotropic ordinary Nernst term; canting is established in Mn3Sn [40]. | yes: both points are in the C-06 block | none |
| F-04 | No earlier demonstration exists in the cited work. | yes: F-04 accepts this with confidence Low and ties it to B-09 and D-05 | none |
| F-05 | The abstract's wording "single-layer antiferromagnetic THz generation" is supported. | yes: the review accepts the narrower statement | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry said 36 claims; there are 39 | Corrected the count | 02_claims_registry.md | none | no |
| 2 | D-05 stated the octupole-set-ANE view as established with [9], which was only a bibliographic record | Marked as recalled and unverified | 03_scrutiny/group_D.md | D-05 | no |
| 3 | D-01 left out that the field-even term vanishes at φ = 0 | Added | 03_scrutiny/group_D.md | D-01 | no |
| 4 | Phase 1 said the keyword search returned [22], [23], [24]; it returned [23] and [24] | Corrected | 01_checklist_and_references.md, 03_scrutiny/group_F.md | F-04 | no |
| 5 | D-05 described [17] and [34] as treating ferromagnetic emitters without having opened them | Reworded to say they were not opened | 03_scrutiny/group_D.md | D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found to be in error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 ([26], Krén and Kádár) for the TN of Mn3Ga in F-02 (also given by C-002); C-017 ([9], Ikhlas et al.) for the recalled octupole-versus-moment premise in D-05 and the background in C-03; C-018 ([33], Pettine et al.) for the photogalvanic effect in B-01. No Contradicted verdict or Critical severity exists, so none rests on an unverified source.
