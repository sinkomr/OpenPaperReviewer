# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No entry in the citations table ended as "error" or "could not open". Records of the 15 drafted entries matched (`verify_citations.py`). Refs. 16, 17 and 18 of the paper were used by the synthesis without entries; they were opened as abstracts and added (C-017 to C-019).

Valid: C-001 to C-013, C-015 to C-019 (18 sources).

Supporting quotations of C-005 and C-006 were generic and were replaced by ones that state the point. Abstract-level quotations were re-read against Crossref or OpenAlex; full-text ones against the downloaded arXiv text. The publisher PDF for C-010, on which the Contradicted verdict rests, was refused by the session's network settings (HTTP 403); the abstract states the point.

Statements attached to sources that were wrong or stronger than the source (the sources stay in use): C-005 (range of the B^1.5 law), C-009 (D-02 and ref_8), C-015 ("Hall-derived" is not in its abstract). See section 6.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-2 | d001 4.5% shorter | 4.53% | 1 − 16.672/17.463 | yes |
| D-06 | vF,z about nine times larger | 9.2 | 5.4×10³/5.9×10² | yes |
| D-06, B-01 | anisotropy about 20 times lower | 22 | 1000/(1.15/0.025 = 46) | yes |
| D-06 | anion lengths 4.6 and 5.8 Å | 4.56, 5.84 | 2×2.28; 2×2.92 (bond lengths recalled, not checked) | arithmetic yes |
| D-01, Topic 3 | exponents at 10, 15, 20, 30 K: 0.6, 0.6, 0.7, 1.0 | 0.63, 0.58, 0.69, 0.99 | three-field fits; endpoints ln(Δ90/Δ25)/ln 3.6 | yes |
| D-01, I-1 | two-field exponents at 20, 30 K | 0.77, 1.08 | ln(0.65/0.38)/ln 2; ln(0.38/0.18)/ln 2 | new |
| D-01 | n = 1 level about 33 K at 2.5 T | 33 K | √(2eħv²B)/k, v = 5×10⁴ m/s | yes |
| Topic 3 | 1/B would fall 3.6-fold against 1.9 observed | 1.8 observed | 0.20/0.11 | no, corrected |
| B-04 | 14-fold at 2 K | 14 | 0.90/0.064 | yes |
| D-05 | v²/vz² about 1.4×10² and 1.3×10⁴ | 136; 1.34×10⁴ | mean in-plane v² over vz² | yes |
| A-05 | ta2 +15%, tb4 −34% | +15%, −34% | 18.9/16.4; 12.3/18.6 | yes |
| A-02 | Dcalc 2.870 g/cm³ | 2.870 | 2×1412.35/(1634.49 Å³ × N_A) | yes |
| C-01 | rms about 5 meV | 5.6 | seven bonds of Fig. 3(d) | yes |

Fig. 2 was looked at once more; the values read for D-01 and B-07 agree.

## 3. Quotations

All 35 registry claim texts were matched against the paper's text: 30 exact, 3 as words only (A-05, B-03, C-07), 2 not found (C-08, E-04). All five were checked by hand against the layout text and are verbatim; the misses come from line, column and page breaks and reference superscripts. Quotations in the synthesis were checked against the same text.

## 4. Consistency

`claims.json` was built from the registry and blocks. Verdict, severity and confidence agree with the synthesis appendix for all claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The wording is "indicate" and "Dirac-like"; two magnetoresistance signatures and a calculation agree; p. 4 calls for field and angle studies. | partly | answered with evidence: D-01 block now notes the p. 4 caveat, which concerns the low-temperature upturn and does not temper "strongly indicate". Major kept | — |
| D-02 | Transport plus first-principles calculation are two lines of evidence; p. 4 states the single-particle limit. | yes, I-1 (no quantity links them) | none; Major kept | — |
| D-06 | The orientation difference is observed (Fig. 1) and p. 2 argues it implies closer packing. | yes, I-2 and D-06 | none; Major kept: the attribution to alignment needs evidence it lacks, while stronger coupling survives | — |
| D-07 | A platform for exploring needs only a good candidate. | yes: rests on D-02, narrower form is "candidate platform" | none; Major kept as a headline claim that stands only in narrower form | — |
| E-01 (Contradicted, Minor) | "Systematic" and "being pursued" may exclude a 2020 study of a disordered salt. | partly | none: the abstract of C-010 reports transport, susceptibility, optics and x-ray work at 1 bar testing for Dirac cones | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The in-plane exponents (0.6–1.0 at 10–30 K) were set against a B^1.5 law that C-005 states for T ≥ 17 K and below a field which most of these points exceed at 10–15 K. | Comparison limited to 25 and 50 kOe at 20–30 K (0.8–1.1); range stated. | 03 group_B, group_D; 05; 06 | B-06, D-01 | no |
| 2 | D-02 said the I3 salt was predicted Dirac-like "yet turns insulating"; C-009 attributes the insulating state to that gap. | Rewritten; correlation account cited to C-019. | 03 group_D | D-02 | no |
| 3 | ref_8 gave a limitation opposite to what C-009 says about the gap and the crossover. | Replaced. | 04 ref_8 | E-03 | no |
| 4 | "Hall-derived" attributed to C-015, whose abstract does not say it. | Attributed to C-006's introduction. | 03 group_D; citations | D-01 | no |
| 5 | 1/B comparison gave 1.9 observed. | 1.8. | 05 | D-01 | no |
| 6 | Refs. 16–18 used without citation entries. | C-017 to C-019 added; synthesis wording and appendix updated. | 06; citations | D-02 | no |
| 7 | Generic quotations for C-005 and C-006; C-001 use in methods not listed. | Fixed. | citations | — | no |
| 8 | Verification line "partial". | "all". | 06; run.json | — | no |

Final sweep: no source is marked as an error; the superseded statements in corrections 1–5 were searched for and replaced where found.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources. Several were read only as abstracts or arXiv versions (see `citations.json`). The anion bond lengths (D-06) and the remark on PBE meV accuracy (C-05) are the review's own recollection, marked as such. The paper's data repository and CCDC file were not opened.
