# Verification log

Done in a fresh context: no (this run had no tool for spawning sub-agents, so every phase, including this one, was done by the single main agent; the checks below were done by re-opening the sources and the paper rather than from memory).
Web access: yes

Run notes: not a resumed run (the output folder did not exist at start). No sub-agents were used.

## 1. Sources

All 20 sources in `citations.json` were re-checked with `scripts/verify_citations.py citations.json` on 2026-12-13: 20 records match; one notice (erratum doi:10.1038/nmat3541 on C-020, paper reference [42], which the review uses only as a record). The quotations of C-001 to C-007 were compared by script with the text fetched in this run; all are verbatim (C-001's quotation contains one ellipsis, both parts found).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Zhou et al., Nature 638, 645 (2025) [21] | abstract | valid for what the review attributes to it (canting, spontaneous AHE); the paper's further statements about [21] could not be checked | none | kept; A-07 and A-08 at Medium confidence; T_N checked instead against C-006 |
| C-008 to C-020 | paper references [6], [8], [13], [14], [24], [25], [30], [35], [38]–[42] | metadata | could not open beyond record (not attempted; mentioned only as the paper's citations) | none | kept as unverified; no verdict, Contradicted or Critical rests on them |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources opened, 6 in full text, 1 abstract).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Group D header | ξ_singlet = 2.95 nm | 2.947 nm | sqrt(1.0546e-34 × 0.01 / (4π × 1.3806e-23 × 700)) | yes |
| D-02 | ξ at 740 K | 2.87 nm | same with T = 740 K | yes (not quoted in text; checked) |
| D-03 | 156 nm (4π), 221 nm (2π) at 0.25 K | 155.9 nm, 220.5 nm | sqrt(ħD/(4πk_B·0.25)), sqrt(ħD/(2πk_B·0.25)) | yes |
| D-04 | 150/2.95 = 51, 1.7 orders | 50.9; log10 = 1.71 | division | yes |
| D-04 | Thouless energy ≈ 290 µeV; IcRn ≈ 11 µV | 293 µeV; 11.3 µV | ħD/L² with L = 150 nm; 42 µA × 0.27 Ω | yes |
| A-04 | d = 0.2784 and 0.2851 nm; ratio 1.024 | 0.27836, 0.28511; 1.0242 | 0.15406/(2 sin θ) at 2θ = 32.13°, 31.35° | yes |
| A-04 | bulk (0002) at 2θ ≈ 32.7°; pristine +1.8%, strained +4.2% | 32.72°; 0.2784/0.2735 = 1.018; 0.2851/0.2735 = 1.042 | 2 asin(λ/(2 × 0.2735 nm)) | yes |
| B-03 | ρ ≈ 2 µΩ cm (strained), ≈ 65 µΩ cm (pristine) | 1.98, 66 µΩ cm | ρ = R W t / L, W = 1.1 µm, t = 10 nm, L = 150 nm | yes (W is a reviewer estimate) |
| B-01 | gaps ≈ 0.12–0.14 µm, W ≈ 1.1 µm | 40–45 px and 368 px against 165 px per 0.5 µm | pixel ratio in the 400-dpi crop | yes (reading uncertainty ≈ 10%) |
| C-03 | Φ0/(W L) ≈ 12.5 mT | 12.5 mT | 2.07e-15 / (1.1e-6 × 1.5e-7) | yes |
| Group C header | lobe edges −3.9, +4.8, −11.3, +12.3 mT; Ic 7.0 and 4.6 µA | (490−569)/20.45, (668−569)/20.45, (338−569)/20.45, (820−569)/20.45; (400−143)/36.6, (400−232)/36.6 | pixel readings in the crop | yes |
| C-02 | width ratio ≈ 1.2; height ratio ≈ 0.66; Fraunhofer 2 and ≈ 0.22 | 8.7/7.45 = 1.17; 4.6/7.0 = 0.66; first side-lobe maximum of |sin x/x| = 0.217 | | yes |
| B-05, F-01 | R_N ratio ≈ 30 | 9/0.27 = 33 | | yes |
| C-05 | Ic ratio ≈ 6; resistance ratio 40–90 | 42/7 = 6; 12/0.3 = 40, 25/0.27 = 93 | | yes |

## 3. Quotations

All 33 claim texts in `02_claims_registry.md` were compared by script with the pdftotext output of the paper after whitespace normalization. 29 matched directly. The other four (B-06, C-03, D-04, F-01) were checked by eye against the rendered pages: in B-06, C-03 and D-04 the extracted text is interrupted by figure text or a page break, and the quoted words are continuous in the PDF; F-01 is the title, whose line break pdftotext rendered without a space-hyphen. The PDF title has "CrSb based Josephson junction" (no hyphen); an earlier draft of this review copied the arXiv metadata spelling "based-Josephson" and was corrected (Section 6). Locations were rechecked for every full-form block. Quotations from sources: see Section 1.

## 4. Consistency

Verdict, severity and confidence of every claim were generated into `claims.json` by a script reading the Phase 3 blocks, and compared with Appendix A of the synthesis by eye: no difference. Counts agree (10 Supported, 9 Partially Supported, 12 Unsupported, 2 Contradicted, 0 Cannot Evaluate).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-01, D-02, D-04 | CrSb's spin splitting is large (hundreds of meV), so singlets must be strongly depaired in any regime; Eq. (1) is a conventional order-of-magnitude estimate used in [10]. | yes, in D-02: the paper offers no theory for a compensated, momentum-dependent splitting; published diffusive theory says no net exchange field depairs singlets [C-002]; the lattice study [C-007] is acknowledged as a counterpoint, hence Medium confidence | none |
| E-01 | The pristine device, with the same magnetism but no strain, shows no supercurrent; triplet conversion via strain-induced SOC is the difference. | yes, in B-05 and E-01: the control differs ≈ 30× in R_N and in unstated growth, and shows a step at the same temperature | none |
| F-01 | Same geometry, same substrate; strain is the only intended difference. | yes, in A-05 and F-01: growth conditions are not given and the R_N difference shows the devices differ in more than strain | none |
| C-05 | Fig. 4 was measured on another strained device, or in a two-terminal configuration including lead resistance. | partly: the text identifies Fig. 4 as "the strained CrSb junction", the only one described; a series resistance would not reduce Ic six-fold; confidence already Medium because another device is possible | none |
| C-03 | "Period" meant the spacing between the two first nodes. | yes, in C-03: under Eq. (2) that spacing is 2ΔB, so an 8 mT spacing implies ΔB ≈ 4 mT, not 8 mT | none |
| B-03 | The CrSb channel is wider than the drawn region, so the film resistivity is higher than 2 µΩ cm. | partly: the width is the reviewer's estimate (stated in Appendix C); the coincident step in the control and the Fig. 4 mismatch stand independently | none |
| B-05 | Pinholes would appear in both devices if they were a fabrication artefact. | yes: pinholes and parallel paths are device-specific; one device per condition cannot exclude them | none |
| C-02 | Lobed Ic(B) is the textbook proof of Josephson coupling whatever the lobe shape. | yes: the review accepts Josephson coupling in some junction (Partially Supported) and limits the claim only on "well-defined"/Fraunhofer and on device identity | none |
| A-07, A-05 | [21] established that only lateral distortion permits AHE in CrSb. | partly: [21] was reached only as an abstract, which does not state this; in-plane strain remains unmeasured in this paper | none (Medium confidence) |
| F-02, F-03, E-02 | Stray-field-free operation follows from altermagnetism by definition. | yes: the strained film shows a hysteretic AHE, and [21] associates this with canting; no stray-field measurement is given | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Title copied from arXiv metadata ("based-Josephson") rather than the PDF ("based Josephson") | Replaced with the PDF title everywhere; extraction notes the arXiv spelling | run.json, prompt.md, 00_extraction.md, 02_claims_registry.md, 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-01 | no |
| 2 | Synthesis Appendix B labelled unverified sources "C-008 to C-021"; there are 13 (C-008 to C-020) | Label corrected | 06_synthesis.md | none | no |
| 3 | Phase 1 record check of [11] used a mistyped DOI and reported "not found" | Found by title search (doi:10.1038/s41565-023-01336-z), title matches; recorded in Phase 1 | 01_checklist_and_references.md | none | no |
| 4 | "Blocked by" listed on B-03 (C-05) and E-02 (E-01), although both claims fail on their own evidence as well | Removed (done at the end of Phase 3) | 03_scrutiny/group_B.md, group_E.md | B-03, E-02 | no |

No tier, verdict or severity was changed to satisfy the validator. Headline flags of A-04, A-06, B-05, C-03, E-02 and F-03 were set to "no" in Phase 2, before any verdict was given, because they are supporting checks rather than claims the title and abstract depend on; the Phase 0 headline list records this for H4 and H7.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-008 to C-020 (paper references opened only as records). They are mentioned as the paper's own citations in A-07 ([35]), C-02 and C-04 ([38]–[42]), D-02 ([30]), E-01 ([6], [14]), E-02 ([13]), E-04 ([24], [25]) and checklist item P-32 ([8]). No verdict, and no Contradicted or Critical finding, rests on any of them. C-004 ([21]) was confirmed only at abstract level.
