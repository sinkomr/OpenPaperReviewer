# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the output folder, not the reasoning that wrote the review)
Web access: yes (Crossref, arXiv and the open-access Nature Communications article were reached; science.org, ebi.ac.uk and pmc.ncbi.nlm.nih.gov were refused by the proxy)

## 1. Sources

All six sources have an entry in `citations.json` (C-001 to C-006); a search of phases 1 to 6 found no other outside source on which a statement of the review rests (the 39 other reference-list entries are only matched by record and are not cited as support). `verify_citations.py` matched all six records (first author, year and title agree).

Access levels were re-established in this phase, not copied: C-001 to C-004 were re-opened as full texts (C-001 in two versions, see below); C-005 and C-006 were not opened beyond what the Crossref record serves.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 10, 3633 (2019) | full_text (arXiv v1 and the published open-access article) | error | unsupported | The review had read only the preprint and stated that the source "attributes the anomaly to superconducting fluctuations and rejects SOI", so that the paper's "attributed to strong SOI" was Contradicted (F-01, Major). The published text, which is what the paper cites, reads "originates from the superconducting fluctuations in ultrathin Pb films with pronounced spin-orbit interaction", "the superconducting fluctuation with strong SOI gives rise to remarkable influence on the conductivity", and describes the SOI-modified (triplet-channel) Cooperon, which is the mechanism the paper describes on p. 11. F-01 corrected to Partially Supported, Minor; E-02, F-06 and the synthesis reworded; see section 6 |
| C-005 | Wang et al., Sci. Adv. 10, eadp1402 (2024) | abstract (publisher abstract in the Crossref record; the page returned 403, no preprint exists) | valid for F-04; F-02 not checkable | none | Was "metadata, unverified". The abstract confirms the anomalous boundary at LAO/KTO (110) in perpendicular field (F-04), names "controllable quantum fluctuations and conductivity corrections" and does not mention SOI. F-02 stays Cannot Evaluate |
| C-006 | Xing et al., Science 350, 542 (2015) | abstract (only the Science editor's summary, via Crossref) | could not open (the summary is silent on the cited statement) | none | Stays unverified; F-03 rests on the description of earlier QGS systems in C-001 (full text, both versions) and says so |

Valid: C-002, C-003, C-004 (3 sources); for C-002 the quotations and the numbers (Js(0) ≈ 8 K at 23 nm and ≈ 32 K at 55 nm, Fig. 5b; "~11 nm" insulating crossover; "36 – 9 nm" grain size; negative temperature coefficient "below 13 nm"; EDS x = 2.5) were re-checked against the text and the rendered figure; for C-003 ν = 1.9(2), ψ = 0.53(6), quasi-1D wire; for C-004 ν = 1.24(2), ψ = 0.48(2), νψ = 0.60(6), 2D.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, I-4: B for ξ = 4 nm | 20.6 T | 20.57 T | Φ0/(2πξ²) = 2.0678×10⁻¹⁵ / (2π × 1.6×10⁻¹⁷) | yes |
| A-03: ξ from 3 T, 2.46 T | 10.5 nm, 11.6 nm | 10.47 nm, 11.57 nm | √(Φ0/(2πB)) | yes |
| A-03 (added in this phase): ξ from 2 T and 9 T | 12.8 nm; 6.05 nm | same | same formula | new, in the block |
| A-03 (added): ξ from [32] Fig. 4d, 22 nm film, Hc2⊥ ≈ 2.2 T at T/Tc = 0.8, linear extrapolation 11 T | ξ ≈ 5.5 nm | 5.47 nm (38 nm film, 35 T: 3.07 nm) | √(Φ0/(2π·11 T)) | reading of a plot, ± 0.4 nm |
| D-03: R_Q | 6.45 kΩ; 21 kΩ = 3.3 R_Q | R_Q = h/4e² = 6453.2 Ω; 21 kΩ = 3.25 R_Q | 6.626×10⁻³⁴ / (4 × (1.602×10⁻¹⁹)²) | yes |
| D-03: fall of the 11 nm film | 18 % (25.5 to 21 kΩ) | 17.6 % | (25.5 − 21)/25.5 | yes; values re-read from Fig. 4e (max ≈ 25.5 kΩ near 3 K, 21 kΩ at 0.4 K, 45 kΩ at 200 mT) |
| D-04: ratio of Bc* | 1.4×10³ | 1367 | 2.46 T / 1.8 mT | yes |
| C-05: rise of zν | factor about 15 | 15.1 | 10.6 / 0.7 | yes |
| B-02: falls of the crossing locus | 24 %, 79 %, 90 % | 23.8 %, 78.6 %, 89.8 % | (2.23−1.70)/2.23; (4.68−1.0)/4.68; (13.7−1.4)/13.7 | yes (Figs. 3a, 4c, 4g re-read) |
| A-06: re-entrant rise, 12 nm | 3.7 % (text "~3 %") | 3.67 % | (15.55 − 15.0)/15.0 | yes (Fig. 1b re-read) |
| B-05: rise at 9 T in Fig. 2c | about 70 % | 73 % | 26/15 − 1 | yes |
| E-06: Js/Δ at 23 nm | ≈ 0.6 | 0.60 | Δ = 1.764 × 7.5 K = 13.2 K; 8/13.2 | yes (BCS assumed) |
| Methods: resistivity | 1.2×10⁻² and 2.0×10⁻² Ω·cm | 1.235×10⁻² and 2.04×10⁻² | 9.5 kΩ × 13 nm; 17 kΩ × 12 nm | yes (for the 11 nm film, 25.5 kΩ × 11 nm = 2.8×10⁻², above the stated range; the synthesis says "≈ 1×10⁻² to 2×10⁻²", which is the 12 and 13 nm films) |
| Q-1: spread of Rsq of the 13 nm film between figures | up to 60 % | 15.2/9.5 = 1.60 | Figs. 1a (9.5), 2a (10.7), 2c (15.2 kΩ) | yes |

Values read off plots that Major findings rest on were re-rendered at 300 dpi and re-read by this agent: Fig. 3a (peak 2.23 T at 1.0 K, 1.70 T at 0.4 K); Fig. 3b (9 points, largest zν ≈ 2.1 at 2.18 T; curve diverges at 2.46 T); Fig. 3c (3 points: 8.8 at 1.81 T, 2.7 at 2.09 T, 2.1 at 2.17 T; Bc* = 1.70 T); Fig. 4d (7 points: 10.6 at 1.35 T, then 2.4, 1.9, 1.4, 1.0, 0.8, 0.7 to 4.6 T; Bc* = 1.25 T); Fig. 4h (7 points, 2.4 at 2.2 mT to 0.3 at 13.7 mT; Bc* = 1.8 mT); Fig. 4e (R(0 mT) minimum 21 kΩ at 0.4 K). All agree with the review within the stated reading uncertainty.

## 3. Quotations

All 36 claim texts were matched against the paper's text by `build_claims.py`: 35 exact, 1 not found (E-02). E-02 was checked by hand against the PDF text: "Our results demonstrate that anomalous QGS in off-stoichiometric nanocrystalline Nb2.5Sn thin films (11-13 nm thick) is driven by enhanced superconducting fluctuations rather than spin-orbit coupling." is verbatim; the hyphen in "spin-orbit" falls at a line break and a page-layout break. In addition every double-quoted passage of 25 or more characters in the phase files (scrutiny blocks, references, methods, synthesis) was matched mechanically against the paper's text and the four source texts. Not matched, and checked by hand: quotations of the Crossref abstracts of C-005 and C-006 (they are not in a text file; they were read from the Crossref record and are as quoted); the arXiv listing abstract quoted in `00_extraction.md`; two-column abstract of C-003 (layout interleaves the columns; verbatim in the PDF); "Two characteristic temperatures … can be identified" (the registry joins words separated by a typeset symbol); "Js(0) value of approximately 8 K" (extraction spacing "Js (0)value"); "saturating at a value of approximately 20 kΩ" (the extraction drops the Ω). Two paraphrases presented in quotation marks were corrected: "attributed to the strong SOI" in F-01 (now the full wording of p. 2) and "perpendicular to the film" in B-05 (it is the review's own wording, no longer in quotation marks); the heading of I-4 no longer quotes a phrase that is not in the paper. No mislocated quotation was found.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` after the corrections below, so verdict, severity and confidence agree with the blocks by construction. The synthesis table (Appendix A) was compared with `claims.json` by search and corrected for B-03, C-01, E-03 and F-01 (the table had the old values until this phase). Group summary counts in `03_scrutiny/group_F.md` corrected (F-01 is no longer Contradicted). Contradicted verdicts left: A-07 and B-05, both on locations in the paper (Fig. 1a, Fig. 2c, p. 6, p. 13). Re-render of Fig. 1a confirms a 9 nm maximum near 12 K (≈ 49 kΩ) and a minimum at about 8 K (≈ 46 kΩ), so "Rsq increases monotonically" fails (A-07). Verdict totals now: 9 Supported, 16 Partially Supported, 6 Unsupported, 3 Cannot Evaluate, 2 Contradicted; severities: 8 Major, 19 Minor, 9 none, no Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (headline) | ξ ≈ 3 to 4 nm comes from the Hc2 analysis of ref. [32]; the crossing field is not Bc2, so a ξ from 2.5 T proves nothing; the paper itself says the regime is "effective 2D" | partly (the review noted the caveat but not the reply) | answered with evidence; Major kept | [32] Fig. 4 (C-002) already has ξ ≈ 5.5 nm for a 22 nm film, with 3 to 4 nm only for 38 and 55 nm; the paper's own Fig. 2c (p. 7) shows the resistive downturn on cooling gone at ≈ 2 T and above, so ξ ≳ 12 nm by the same formula. The paper concedes "an effective 2D regime" (Summary, p. 13) but the abstract says "relatively thick ... > coherence length ~ 4 nm"; the headline framing is narrowed, not the data |
| C-02 (headline) | The Pb work uses the same fixed-exponent activated fit on a similar number of points; zν visibly rises in four data sets in three films; the claim says "divergent", i.e. a fit to the singular form | yes (I-1, Strongest reading; Pb source quotes uncertainties and more points) | none; Major kept | Figs. 3b, 3c, 4d, 4h (pp. 9 to 10): largest measured zν is below the singular value in 3 of 4 panels, one point per panel carries the divergence; the narrower statement "zν grows toward 1.25 to 2.46 T and 1.8 mT" is what stands |
| C-05 | The 10.6 point at 1.35 T is itself the divergence and the curve passes through all 7 points | yes (block C-05) | none; Major kept | Fig. 4d (p. 10): one point within 1.1 T of Bc*, six on a smooth decay; two free parameters, no uncertainty |
| D-03 | A field-tuned SIT in granular films is defined by the sign change of dR/dT at a crossing, and crossings above R_Q are common; p. 11 itself reports the plateau at about 20 kΩ | yes (block D-03: 3.3 R_Q, 18 % fall, 45 kΩ at 200 mT, field offset) | none; Major kept | p. 11 states the plateau and Summary p. 13 then speaks of "the thinnest film exhibiting SMT": the paper reports the limitation and its conclusions go on to ignore it; Fig. 4e (p. 10): R(0, 0.4 K) ≈ 21 kΩ |
| D-04 | Bc* falls from 2.46 T (13 nm) to 1.8 mT (11 nm) in the same perpendicular orientation, over three orders of magnitude, with thickness the only nominal difference | yes (block D-04 names exactly this pair and the missing replicates, thickness uncertainty and the 60 % spread between figures for one nominal film) | none; Major kept | Figs. 3b, 4h; Methods p. 14 (thickness by profilometer, no uncertainty) |
| E-01 (headline) | Ref. [32] measured a pronounced Js suppression in this series and the text hedges ("may become comparable") | yes (block E-01, I-2) | none; Major kept | p. 12: Js given only for a 23 nm film; Abstract states the attribution without the hedge |
| E-02 | SOI is expected to be moderate in A15 Nb2.5Sn and the paper hedges this on p. 11; Pb and LAO/KTO have strong SOI | yes (block E-02, now also noting the Pb source's use of SOI) | none; Major kept | p. 11 hedge versus Summary p. 13 "demonstrate ... rather than spin-orbit coupling": no measurement either way |
| F-06 (headline) | A new material that shows the anomalous boundary and growing zν is a new platform whatever the final mechanism | yes (block F-06, I-3) | none; Major kept | Abstract: "establish ... as a new platform ... and reveal an anomalous manifestation of quantum criticality" needs the divergence and the critical character, which C-02 and E-01 do not establish |
| B-03 (was Major) | "suggests" is hedged and the scaling analysis of p. 8 is the test | no | severity lowered Major to Minor; verdict (Unsupported) unchanged | p. 7 "suggests that rare-region effects dominate"; p. 8 "To test whether the anomalous crossing originates from a QGS, we carried out a finite-size scaling (FSS) analysis": the rare-region remark is hedged and tested next; the weakness of the test is rated in C-02 and C-05 |
| C-01 (was Major) | The collapses are in Figs. S2 and S3, cited on p. 8; their absence is the reader's, not the paper's | no | severity lowered Major to Minor; verdict (Cannot Evaluate) unchanged | p. 8 "Figure S2 and S3 of supplementary information": the paper supplies them; what the main text shows (zν without uncertainties) is rated under C-02 |
| E-03 (was Major) | The sentence is hedged ("expected to be moderate and may not be") | partly (the review noted the hedge but rated the sentence Major) | severity lowered Major to Minor; verdict (Unsupported) unchanged | p. 11 hedge; the unhedged conclusion is E-02, which carries the Major rating and is blocked by E-03 |
| F-01 (was Contradicted, Major) | The published Pb paper attributes the anomaly to fluctuations with strong SOI and describes the triplet-channel Cooperon, as the paper says on p. 11 | no: the review's own limits section flagged the preprint-versus-journal risk but treated the preprint as the source | verdict changed Contradicted to Partially Supported; severity Major to Minor | Nat. Commun. text, Abstract and Discussion (C-001); the paper's p. 2 wording puts SOI first, which is looser than the source |

Severity re-rating of the remaining Major findings by the rubric's tests: each still requires a headline claim or a substantial conclusion to be narrowed (A-03, C-02, E-01, F-06 are headline claims whose narrower forms stand; C-05, D-03, D-04, E-02 narrow substantial conclusions of the Summary). None makes a headline claim fail in every form its evidence supports, so there is no Critical finding.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 and the review's account of C-001 rested on the arXiv preprint only; the published article (the cited version) attributes the Pb anomaly to fluctuations with strong SOI | F-01 reworked; ref_28 record, access and verdict rewritten; synthesis summary, I-3 (retitled "A new platform ... outrun the evidence", now about F-06), section 2, section 4, section 6, Appendices A to C; E-01, E-02, F-06, C-02 blocks reworded where they said the source "rejects SOI" or "fluctuation theory alone" | `03_scrutiny/group_F.md`, `group_E.md`, `group_C.md`, `04_references/ref_28.md`, `06_synthesis.md`, `citations.json` | F-01, E-02, F-06 (reasoning), E-01 | yes: F-01 Contradicted → Partially Supported; severity Major → Minor |
| 2 | C-005 and C-006 recorded as metadata only although a publisher abstract/summary was reachable | access raised to abstract; F-02 block and F-04 block updated (LAO/KTO half of F-04 now supported at abstract level); F-03 block states that C-006 is silent | `03_scrutiny/group_F.md`, `04_references/ref_29.md`, `ref_17.md`, `06_synthesis.md`, `citations.json` | F-02, F-03, F-04 | no (F-04 stays Partially Supported because of "only two") |
| 3 | B-03 rated Major for a hedged remark whose test is C-02 | severity Minor | `group_B.md`, `06_synthesis.md` | B-03 | severity only |
| 4 | C-01 rated Major although the collapses are supplied by the paper (not by the reviewer's access) | severity Minor | `group_C.md`, `06_synthesis.md` | C-01 | severity only |
| 5 | E-03 rated Major for a hedged sentence whose consequence is carried by E-02 | severity Minor | `group_E.md`, `06_synthesis.md` | E-03 | severity only |
| 6 | A-03 block did not answer the authors' reply on ξ | defence-pass paragraph and further evidence (from [32] Fig. 4 and the paper's Fig. 2c) added to the block and to I-4 | `group_A.md`, `06_synthesis.md` | A-03 | no |
| 7 | Quotations that were not verbatim | F-01 wording quoted in full; B-05 and I-4 no longer quote non-paper phrases; F-03 list of systems no longer in quotation marks | `group_F.md`, `group_B.md`, `06_synthesis.md` | F-01, B-05, F-03 | no |
| 8 | `claims.json` and `citations.json` were missing | written (claims.json by `build_claims.py --write` after the corrections; citations.json for C-001 to C-006) | `claims.json`, `citations.json` | all | no |
| 9 | `05_methods.md` said "No verdict changed" | note added that Phase 7 changed F-01 and some severities | `05_methods.md` | none | no |

Final sweep: after corrections, a search of every phase file (`Contradicted`, `reverse`, `misdescribed`, `rejects SOI`, `record only`, `C-001`, `C-005`, `C-006`) found no remaining statement that the Pb source does not attribute its anomaly to SOI-affected fluctuations, no remaining "Contradicted" for F-01, and no remaining description of C-005 or C-006 as record-only. The two uses of C-006 left (F-03 basis, Appendix B) are marked unverified.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Xing et al., ref. [17]) for F-03 ("In most systems exhibiting QGP, Bc increases with decreasing temperature"), which rests on the description of earlier QGS systems in C-001 and not on [17] to [21] themselves; and the attribution of the LAO/KTO anomaly to strong SOI (F-02, Cannot Evaluate), because only the abstract of C-005 was read and the abstract is silent on SOI. C-001 is corrected, not removed. C-001, C-002, C-003, C-004 were opened in full, C-005 at abstract level.
