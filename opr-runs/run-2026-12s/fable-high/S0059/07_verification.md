# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced the review)
Web access: yes (arxiv.org, api.crossref.org, www.nature.com, api.openalex.org; the sites of APS, AIP and Science refuse connections)

Mechanical checks run first: `verify_citations.py` on `citations.json` (11 records, 11 match; for C-005 and C-008 the script could not compare the title because the Crossref title contains MathML, and the titles were compared by hand and agree); `build_claims.py --paper … --write` (43 claims, 0 problems, 6 warnings, all about claim texts that cross a page break or a hyphenated line; see section 3).

## 1. Sources

Outside sources cited anywhere in phases 1 to 6 were collected by searching the files for citation ids, identifiers and URLs: eleven, C-001 to C-011, all in the citations table. The paper's Refs. [34], [35] and [37] appear in Phase 1 as record checks only; the review attaches no statement of its own to them, so they have no entry.

Opened again in this phase, from the copies downloaded earlier in this run at the URLs in the citations table: C-001, C-002, C-003, C-004, C-006, C-008 and C-010 (the sources that Major findings rest on), and C-005, C-007 and C-009. Every quotation the review attributes to them was searched for in the source text; all were found. Two could not be matched mechanically and were read by hand: the Discussion sentence of C-004 (the two-column extraction interleaves it) and the Fig. 2 caption of C-010 (symbols). The numbers the review takes from the sources were also found: in C-001, 0.28% at 150 K, 0.0078%, 0.25% and 0.002% at 200 K, 0.15% at 275 K, "approximately 0.32 %" for 3.7 to 5.5 nm and 0.22% at 3.2 nm (series at 150 K), spin flop at 7.5-9 T; in C-002, about 0.5ħ and an orbital Hall conductivity above 10⁴ (ħ/e)(Ω cm)⁻¹; in C-003, the 16-fold enhancement; in C-004, the negligible torque in SiN(6)/Cu(7)/Co(5) and SiN(6)/CoO(2)/Co(3); in C-005, the spin flop at 8 T and 200 K; in C-006, 27%; in C-007, p = 0.8, 40 µΩ cm, 10 nm, 0.2526.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Gall, J. Appl. Phys. 119, 085101 (2016) | abstract | could not open | none | The publisher refuses connections and OpenAlex lists no open copy. The abstract was read in the OpenAlex record; it does not give the 39 nm the paper cites, so the source stays unverified. Its access level was raised from metadata to abstract in `ref_38.md`, the C-03 block and the synthesis. No verdict depends on it. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). C-001 was read as its arXiv preprint (v1), which differs in title and author list from the published record; the journal version could not be opened. C-009 was read as an abstract only, which contains the statement it is used for.

## 2. Numbers

Scripts: `recompute.py` and `read_fig3.py` in the work folder (`verify/`). Inputs are the SI-3 values of the paper (ρ0 1.68 and 10.6 × 10⁻⁸ Ωm, ℓ 39 and 10 nm, ρ(d) = ρ0(1 + 3ℓ/8d)) and the Fig. 3 readings.

Figure check. Fig. 3 was cropped again at 600 dpi and the marker centroids measured against the tick marks. Hysteretic: 0.00 (−0.007), 0.33, 0.45, 0.91, 0.99, 2.57, 1.88. Sinusoidal: 0.05, −0.02, −0.28, −7.11, −5.27 at 2, 3, 4, 6, 25 nm. The review's values agree within 0.01 × 10⁻³. The sinusoidal discs at 0 and 1 nm are partly hidden by the squares and could not be measured again; no finding rests on them beyond their being small.

Numbers behind Major findings:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, C-07, D-02, I-2: Cu current share at 3, 4, 6 nm | 82%, 89%, 94% | 82.2%, 88.6%, 94.1% | Rs,Pt = 3.047 × 10⁻⁷/2 nm = 152.4 Ω; Rs,Cu = 32.9, 19.56, 9.62 Ω; share = Rs,Pt/(Rs,Pt + Rs,Cu) | yes |
| Group C header: Cu sheet resistance and share at 1, 2, 5, 25 nm | 262, 70, 13.2, 1.07 Ω; 37%, 69%, 92%, 99% | 262.5, 69.8, 13.19, 1.07 Ω; 36.7%, 68.6%, 92.0%, 99.3% | same formula | yes |
| C-06, D-02, I-2: 4 nm amplitude as a fraction of 6 nm | 39% and 4% | 38.5% and 4.1% | 0.99/2.57; 0.29/7.12 | yes |
| C-06: expected fraction if amplitude followed share | about 94% | 94.2% | 88.6/94.1 | yes |
| C-06, C-07: hysteretic amplitude per unit Cu share | 0.90, 0.66, 1.11, 1.12, 2.73, 1.89; factor 2.4 | 0.90, 0.66, 1.11, 1.12, 2.73, 1.89; 2.45 | amplitude/share at 1, 2, 3, 4, 6, 25 nm | yes |
| C-06, D-08, I-2: rise from 4 to 6 nm | 2.6-fold (hysteretic); factor 25 (sinusoidal) | 2.60; 24.6 | 2.57/0.99; 7.12/0.29 | yes |
| C-06, I-2: difference between 6 and 25 nm | "about a quarter", "about 26%", "within about 27%" | 26.8% (hysteretic), 26.0% (sinusoidal) | 1 − 1.88/2.57; 1 − 5.27/7.12 | yes |
| D-04, D-08, E-03, I-1: 25 nm signal relative to 6 nm; Pt current share at 25 nm | 73%; 0.7% | 73.2% and 74.0%; 0.69% | 1.88/2.57, 5.27/7.12; 1.07/(152.4 + 1.07) | yes |
| D-08, I-2: growth of the model's sheet conductance from 6 to 25 nm | 8.6-fold | 8.56 | (1/1.07 + 1/152.4)/(1/9.62 + 1/152.4) | yes |
| C-06, I-2: Pt-capped 3-4 nm against Cu* | about a third | 0.28 to 0.31 | 0.091% and 0.099% against 0.32% (C-001, 150 K) | yes; the temperatures differ (200 K here), now stated |
| D-04: ordinary magnetoresistance estimate of the Cu | 2 × 10⁻⁴ at 6 nm, about 10⁻³ at 25 nm | 1.97 × 10⁻⁴; 9.3 × 10⁻⁴ | (μB)², μ = 1/(neρ), n = 8.47 × 10²⁸ m⁻³, ρ = 5.78 and 2.66 × 10⁻⁸ Ωm, B = 11 T | yes |

Five others, chosen across the files:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03: shares with the measured Pt resistivity | 78% and 92% | 78.1% and 92.4% | Rs,Pt = 23.5 × 10⁻⁸/2 nm = 117.5 Ω against 32.9 and 9.62 Ω | yes |
| C-05: share at 6 nm with measured Pt and Cu | 93.5% | 93.5% | 117.5/(117.5 + 8.17) | yes |
| C-04: measured against model resistivity | 23% and 15% below | 22.9% and 15.2% | 23.5/30.47; 4.9/5.775 | yes |
| A-05, A-06, methods: misfit and dislocation spacing | −14.2%; 1.28 nm | −14.2%; 1.28 nm | (0.3615 − 0.4212)/0.4212; d200 spacings 0.18075 × 0.2106/0.02985 (lattice constants as recalled by the review, see Appendix C) | yes |
| B-10, synthesis section 2: amplitude ratios | 2.3 here, 2.2 in C-001, 2.8 from Fig. 3 | 2.27, 2.21, 2.77 | (22.3 + 17.5)/17.5; 36.5/16.5; 7.12/2.57 | yes; the synthesis gave 2.3 without saying that Fig. 3 itself gives 2.8 (correction 7) |

No number failed to reproduce.

## 3. Quotations

Claim texts: all 43 were matched against the paper's text by `build_claims.py`: 37 exact, 4 as words only (A-08, B-03, B-11, E-06) and 2 not found (B-09, E-05). None of the six belongs to a Major finding. All six were nevertheless read against the text and are verbatim; each crosses a page number, a figure or a hyphenated line end (pp. 3-4, 6-7, 7-8, 9-10, 16-17), as the registry's note says.

Other quotations: every double-quoted string in the registry, the scrutiny blocks, the reference files, the methods file and the synthesis (169 strings) was matched against the paper's text and the source texts by `check_quotes.py`. 149 were found. The 20 not found are: the B-09 claim text (above); three quotations of C-004 and C-010 checked by hand (section 1); the quotation in the D-10 block from SI-4, which runs across Fig. S2 and a page break (pp. 19-20) and is verbatim; six strings that are the review's own wording in quotation marks ("oxygen enhances", "no oxide layer resolved at about 1.3 nm", "after exposure to air" and similar); and nine fragments of running text that the matching script cut out between two real quotations.

Not verbatim or mislocated: none.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Appendix A of the synthesis was compared with it by script (`check_consistency.py`): all 43 rows agree in tier, verdict, severity and confidence, before and after the corrections. The group summaries agree with the blocks. Counts after the corrections: 21 Supported, 17 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate; 0 Critical, 10 Major, 12 Minor; 8 headline claims. Before this phase the synthesis stated 11 Major and 11 Minor, which matched the blocks as they then were.

`run.json` gave the finish date as 2026-12-20 while the synthesis header gave 2026-12-21; both now carry the date read from the clock at the end of this phase.

Not a consistency error, but noted: six blocks exceeded the rubric's word budget (A-04, C-03, C-06, D-04, D-06, D-08). They were over it before this phase, except that the additions made here lengthened C-06 and D-04. The verification pass did not rewrite them. After the pass, the reviewing context shortened the six blocks to the budget (correction 11 below); this step was not done in the fresh context.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | The claim is qualitative; and the amplitude need not follow the Cu share because the Pt (spin) contribution of opposite sign partly cancels it at intermediate thickness (p. 8); also SI-3 says the model underestimates the resistance of ultrathin films. | In part: the second point is alternative (a) and C-05; the cancellation was not addressed. | Answered with evidence: with all the current in the Pt (0 nm) the amplitudes are 0.00 and +0.12 × 10⁻³ (Fig. 3), far too small to account for a shortfall of about 1.4 and 6.4 × 10⁻³ at 4 nm. Added to the block and to I-2. Verdict and severity unchanged: the finding is what narrows the headline claim D-02. | — |
| C-07 | "In agreement with" is a statement of direction only, and the direction is right. | Yes: the block grants the direction and the 1-4 nm range, and notes that the paper itself calls the sinusoidal part unrelated to the Néel vector, so its growth cannot show coupling to the CoO. | none (cross-reference to the cancellation answer added) | — |
| D-02 | "Disentangle" means showing two regimes of opposite sign by tuning the current division (p. 8), which the end members and the sign change do show. | Yes: the strongest reading grants the two regimes; no contribution is separated at any thickness. | none | — |
| D-04 | The paper itself says the sinusoidal part is not the Néel-vector signal; "dominated by the OMR" is said of the competition between the Pt-related and the Cu-related contribution. | No. The block did not apply the rubric's rule on limitations the paper states. | Severity lowered from Major to Minor; verdict unchanged (Partially Supported). | p. 6: the sinusoidal background's origin "is not directly correlated with the Néel vector orientation in CoO"; p. 8: it is "the component unrelated to the Néel vector orientation". The conclusion survives because the assignment to orbital magnetoresistance rests on the hysteretic part (2.57 × 10⁻³ at 6 nm against 0.00 for CoO/Pt, equal to the 0.25% of CoO/Cu*), and the abstract and the Conclusion do not rest on the sinusoidal part being OMR. The sentences on p. 8 that do use both amplitudes are judged under C-07, which stays Major. |
| D-06 | The elimination is valid, "indicate" is hedged, and Cu on an epitaxial oxide necessarily sits next to oxygen (Fig. 1b). | Yes: the elimination omits candidates and has no control; adjacency is granted in the strongest reading and under D-10; bonds, size and mechanism are not measured. | none | — |
| D-08 | Capping and EELS exclude the surface; the Pt-free CoO/Cu* stack of Ref. [21] gives the same signal, so the Pt and the Cu/Pt interface are not needed; what the two stacks share is the CoO/Cu interface. | Yes for most (links 1-3, alternatives a to e). The cross-stack argument was in E-03 only. | Answered with evidence: what the two stacks share is the CoO/Cu interface and the Cu itself, and the Cu is set aside only by citation (D-05), while the thickness dependence does not have the form of a shunted interfacial source. Clause added to D-09 and to I-1. Verdict and severity unchanged. | — |
| D-09 | As for D-08; "solely" follows once the surface is excluded. | Yes: no stack isolates the interface; the Cu volume and a thickness-dependent efficiency remain. | none beyond the clause above | — |
| D-10 | HAADF-STEM shows Cu in direct epitaxial contact with CoO, which implies Cu-O bonding; "point to" is hedged. | Yes: contact is not a measurement of bonding, and the EELS data are offered for the absence of oxidation. | none | — |
| E-01 | "Reproducible and stable" contrasts a defined cap with uncontrolled oxidation; "ambient conditions" means stable in air, not measured at room temperature; eight samples evolve systematically. | In part: the alternative reading of "ambient conditions" and the thickness series as evidence of reproducibility were not addressed. | Answered with evidence: read as stability in air, the support is one EELS lamella with no stated time in air and no repeated transport measurement; the series shows control of growth, not repeatability of a device. Added to the block. Verdict unchanged; the severity is fixed by the headline rule. | — |
| E-02 | "Efficient" is shown by a signal more than a hundred times that of CoO/Pt in the same series. | In part. | Answered with evidence: each ratio is a product of generation and of coupling to the CoO (orbital against spin), so the comparison does not give a source efficiency; none is defined in the paper. Added to the block. Verdict and severity unchanged. | — |
| E-03 | The sign, the 25 nm sample and the Pt-free stack of Ref. [21] show the Pt is not needed. | Yes: the block grants this as an inference and notes that the paper itself writes that the Pt "could be substituted" (p. 10). | none | — |

Severities re-rated on the rubric's tests alone. D-02, D-08, D-09, E-01, E-02 and E-03 are headline claims of which a narrower form stands: Major by the headline rule. C-06 and C-07 carry the finding that narrows D-02 and weakens the paper's conclusion that the current division explains the evolution of the signal: Major. D-06 and D-10 carry the finding that narrows D-08 (mechanism and bonding not measured): Major. D-04: Minor, as above. None reaches Critical: each headline claim survives in a narrower form that its evidence supports.

Change of severity: D-04, Major to Minor. Reason: the limitation is stated by the paper itself (p. 6 and p. 8, quoted above) and the paper's abstract and Conclusion do not go on to ignore it.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major although the paper states the caveat itself and its conclusions do not rest on the sinusoidal part | Severity lowered to Minor; block gives the passages; I-2 heading no longer lists D-04, its paragraph is marked as a lesser point, and D-04 is added to the minor points; Appendix A and counts updated (10 Major, 12 Minor) | `03_scrutiny/group_D.md`, `06_synthesis.md`, `04_references/ref_21.md`, `claims.json` | D-04 | no (severity only) |
| 2 | D-04 block and summary said the sinusoidal part "is not OMR" and "is" a contribution of the Cu layer; C-001 says "likely" | Wording brought into line with the source | `03_scrutiny/group_D.md`, `claims.json` | D-04 | no |
| 3 | The objection that the Pt contribution cancels part of the signal was not answered | Answer added from Fig. 3 (0 nm amplitudes) | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-06, C-07 | no |
| 4 | The comparison with the Cu* series did not say in the synthesis that the series is at 150 K; "barely falls" for a fall of 26-27% | Temperature stated; wording changed to "falls by only about a quarter" | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-06 | no |
| 5 | The argument from the Pt-free CoO/Cu* stack against the Pt and the Cu/Pt interface was missing from D-09 and I-1 | Clause added | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-09 (D-08) | no |
| 6 | Two replies open to the authors were not answered (E-01: "ambient" read as "in air"; E-02: ratio against CoO/Pt) | Answers added to the blocks | `03_scrutiny/group_E.md` | E-01, E-02 | no |
| 7 | Synthesis section 2 gave the amplitude ratio 2.3 as if it were the paper's value | States that 2.3 is read from the raw scan and that Fig. 3 gives 2.8 | `06_synthesis.md` | B-10 | no |
| 8 | C-011 recorded as metadata only | Abstract read through OpenAlex; access set to abstract, status still unverified because the abstract lacks the value | `04_references/ref_38.md`, `03_scrutiny/group_C.md`, `06_synthesis.md`, `citations.json` | C-03 | no |
| 9 | Appendix B gave access levels with additions ("full_text (preprint)") and omitted two uses | Access column in the rubric's exact words, the version read moved to the "Read at" column; A-08 added to C-001 and methods to C-003 | `06_synthesis.md`, `citations.json` | none | no |
| 10 | `run.json` finish date (2026-12-20) differed from the synthesis header | Set to the output of `date -u +%F` read at the end of this phase | `run.json`, `06_synthesis.md` | none | no |
| 11 | Six scrutiny blocks were longer than the rubric's word budget (350 words; 600 for a headline claim) | Shortened by the reviewing context after the verification pass: wording condensed in the check paragraphs and "Would settle it" lines; no verdict, severity, confidence, basis or summary line changed, and the answers added in corrections 1 to 6 were kept | `03_scrutiny/group_A.md`, `03_scrutiny/group_C.md`, `03_scrutiny/group_D.md` | A-04, C-03, C-06, D-04, D-06, D-08 | no |

`claims.json` was rebuilt with `build_claims.py --write` after the blocks changed, and again after correction 11; `validate_review.py` passes on the final folder.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error; the one unverified source (C-011) is named as unverified wherever it appears (C-03 block, `ref_38.md`, synthesis sections 6, Appendix B and Appendix C).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the paper's Ref. [38]). Only the statement that the paper takes its Cu mean free path of 39 nm from this source rests on it; the review recomputed the SI-3 model from the paper's stated inputs, and no verdict depends on the value.
