# Verification log

Done in a fresh context: yes. Phase 7 was done by a separate agent in a fresh context that had the phase files 00–06, `prompt.md`, `run.json` and the draft `citations.json`, but not the reasoning that produced them.
Web access: yes (curl through the session proxy; nature.com, arxiv.org, export.arxiv.org, api.crossref.org and api.semanticscholar.org reached).

Mechanical checks, run first: `verify_citations.py` on `citations.json` (11 records match, 4 without identifier), then `build_claims.py --paper paper_raw.txt --write` (46 claim texts exact, 2 as words only, 1 not found; 0 problems). After the corrections below, `build_claims.py --write` was run again (0 problems).

## 1. Sources

All sources were collected by searching phases 1–6 for citation ids, DOIs, arXiv ids and author names. Six of the paper's references mentioned in the Phase 1 reference triage had no entry in the table ([23], [40]–[44]); they were added as C-016 to C-021 (records looked up by DOI except [43], whose DOI could not be established; no statement rests on any of them).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Baliga 1981 (ref [38]) | metadata | could not open | — | keep unverified; used only for E-06 (Cannot Evaluate, Minor) |
| C-010 | Mueller & Hilibrand 1958 (ref [18]) | metadata | could not open | — | keep unverified; textbook definition only (B-02, B-03); DOI added |
| C-011 | Blicher, Thyristor Physics (ref [19]) | metadata | could not open | — | keep unverified; textbook definition only |
| C-012 | Ramshaw 1973 (ref [35]) | metadata | could not open | — | keep unverified; textbook triggering only |
| C-013 | Hur et al. 1990 (ref [28]) | none | could not open | — | keep unverified; Crossref returned only a 1990 conference paper of similar title (doi:10.1109/MODSYM.1990.200976), noted |
| C-014 | Agamy et al. 2021 (ref [26]) | metadata | could not open | — | keep unverified; DOI added |
| C-015 | Miller 1957 (ref [39]) | metadata | could not open | — | keep unverified; background for C-05 only |
| C-016–C-021 | refs [23], [40]–[44] | metadata (C-020: none) | could not open | — | added as unverified, triage only |

Valid: C-001 (full text reopened: quotation, M = IDS/Isat, defect mediation, slew-rate and temperature statements confirmed; article number 23 added), C-002 (Crossref abstract reopened, quotation confirmed), C-003 (full text reopened; 31.2 ± 0.3 mV/°C and Vbd = 31.05 V confirmed; note added that Vbd is at −20 °C), C-004, C-005 (nature.com abstract reopened; both quotations confirmed), C-006, C-007, C-008 (abstracts reopened; quotations confirmed). 8 sources. C-001, C-002, C-003 and C-005 are those on which Major findings rest; each was opened in this phase. No source was found to be misattributed, unsupported or nonexistent.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | 183 V / 1 µm ≈ 1.8 MV/cm | 1.83 MV/cm | 183 V / 1×10⁻⁴ cm | yes |
| B-05 | 183 V / 1.2 nm = 1.5 × 10⁹ V/cm | 1.53 × 10⁹ V/cm | 183 / 1.2×10⁻⁷ cm | yes |
| B-05 | 68 V / 1 µm = 0.68 MV/cm | 0.68 MV/cm | 68 / 1×10⁻⁴ | yes |
| B-04, Topic 1 | ≈ 6.4 MV/cm across 285 nm SiO2 | 6.42 MV/cm | 183 / 2.85×10⁻⁵ cm | yes |
| B-04 | ΔV ≈ 178 V | 178 V | 183 − 5 (Fig. 1d re-read at 300 dpi: VBO just above 180 V, ON branch ≈ 5 V) | yes |
| C-04 | Fig. 1f spans 17–24 V, saturates ≈ 20 V | 17.3, 24.0, 19.7 V | e^2.85, e^3.18, e^2.98 (axis re-read from a 600 dpi crop: data from ln V ≈ 2.845 to 3.18, ln(1−1/M) → 0 near 2.98–3.0) | yes |
| C-04 | log10 reading gives 700–1500 V | 708–1514 V | 10^2.85, 10^3.18 | yes |
| C-03 | slope ≈ 32–35 | ≈ 32 | fit line read at 600 dpi from (2.845, −3.3) to (2.935, −0.4): 2.9 / 0.09 | yes |
| C-07 | 0.42 V/K, ≈ 1.5 %/K | 0.424 V/K, 1.46 %/K | (71 − 29) / 99 K; / 29 V (Fig. 1g re-read at 600 dpi: peaks ≈ 29.5 V at 21 °C, ≈ 71.5 V at 120 °C) | yes |
| C-07 | Si ≈ 0.10 %/K; ratio ≈ 14 | 0.100 %/K (0.097 %/K at 21 °C); ratio 14.6–15 | 31.2 mV/K / 31.05 V; Vbd(21 °C) ≈ 31.05 + 41 × 0.0312 = 32.3 V | yes |
| D-01, D-04, E-01, I-1, Topic 5 | ON branches agree within ≤ 0.15 V (blocks) / ≤ 0.16 V in all forty comparisons (synthesis, Topic 5) | max spread 0.21 V (curve 1 at 0.04 µA: 22.26 − 22.05); ≤ 0.16 V above 0.04 µA; 39 complete triplets + 1 pair | max − min of each cell of the Topic 5 table | no: corrected (#1) |
| B-06 | ≈ 40 MΩ | 38 MΩ | 19 V / 0.5 µA | yes |
| F-02 (random) | ≈ 76 %; ≈ 77 % | 75.7 %; 76.6 % | (70 − 17)/70; (32 − 7.5)/32 | yes |
| D-04 (random) | VH ≈ 30, 21, 21, 16, 12.5 V | 30, 21.5, 21, 16, 12.5 V | Fig. 2g medians − inset ΔV | yes |
| B-04 (random) | 2.7 mW at breakover | 2.75 mW | 183 V × 15 µA | yes |
| G-03 (random) | ≈ 1.4 µW | 1.38 µW | 60 V × 23 nA | yes |

The coincidence of ON branches in Figs. 2a, 2f and 3a (I-1) was re-examined visually on 150–300 dpi renders: the five ON branches of Figs. 2a and 2f sit at the same voltages (≈ 19, 16, 11, 7.5, 5.5 V) with the same knee shapes, and Fig. 3a's first five match them; the finding stands with the corrected spread.

## 3. Quotations

All 49 claim texts were matched mechanically against `paper_raw.txt`. 46 match exactly. B-09 and C-05 match as words only; F-01 was not found. Checked by hand: B-09 differs only by a hyphen lost at a line break ("reverse)sweep", p. 7); C-05 is split by the page number "10" between pp. 10 and 11; F-01 is split at a line break ("opengate", p. 9). All three are verbatim and correctly located. Quotations of the paper inside blocks behind Major findings (p. 4 "(maximum)", p. 5 ECritical sentence, p. 7 latching sentences, Fig. 1f and 1g captions, p. 10 conclusion) were checked against the text and are verbatim. Quotations from sources: C-001, C-002, C-003 and C-005 were checked against the sources opened in this phase and are verbatim (C-001's elides a reference number).

## 4. Consistency

Before corrections, the verdict, severity and confidence of every claim agreed between the blocks, Appendix A of the synthesis and `claims.json` (49 rows compared by script). The spread of the ON-branch coincidence was stated differently in the blocks (≤ 0.15 V) and the synthesis and Topic 5 (≤ 0.16 V), and both understated the table (#1). Section 8 said items 1–4 address every Major issue, while items 5–7 are needed for C-01, C-07 and G-02 (#5). After corrections the three agree again (`build_claims.py`: 0 problems).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | A current-source S-curve shows blocking and ON branches of positive slope over a common voltage range; that is what thyristor bistability means, and stability under voltage drive follows from the positive slopes | no: the block said the measurement "never shows two stable states at one bias", which is true in current but not in voltage | verdict lowered (Partially Supported, Major → Supported); voltage-driven switching kept as a note (rubric: a missing optional control is a note) | Fig. 2c, p. 6: blocking branch from 0 to ≈ 18.7 V at ≤ 0.1 µA and ON branch at ≈ 3.8 V up to 2 µA; also Fig. 1g. The claim "exhibits ... bistability" stands as written |
| B-03 | p. 7: IAK is increased until the device turns on and it "remains ON even after removing the CG", the textbook latching test | yes, in B-03: at a forced 0.2 µA, above the ≈ 0.1 µA breakover current of the CG = 0 curve, no blocking state exists, so the device must be on whether or not it latched | none | — |
| B-04 | p. 4 calls 183 V the "(maximum)"; Fig. 2d is CG = 0 V, not open gate, so it is not the same distribution | partly; answered in Phase 7: the paper gives no open-gate distribution, and the conclusion (p. 10) generalises "Such 2D LHS-based thyristors show VBO=183V", so the paper's conclusions do not carry the stated limitation | answered with evidence; Major kept | — |
| B-05 | The abstract's 1.2 nm is the film thickness; the field is computed on p. 5 from a lateral 1 µm width, and 1.8 MV/cm is "~1 MV/cm" | yes, in B-05: the abstract ties the voltage to the thickness, and W is unshown and from zero bias | none (headline, narrower form stands: Major) | — |
| B-06 | "Ultralow" is relative: VH ≈ 5 V against VBO ≈ 183 V in Fig. 1d | partly; the benchmark is missing, but no conclusion rests on the adjective | severity lowered (Major → Minor) | Fig. 1d, p. 4 (VH ≈ 5 V vs VBO ≈ 183 V); dropping the adjective leaves every switching result standing, and the application claims are judged separately (G-02, G-03) |
| B-07 | Regenerative switching needs three junctions; a single diode only rectifies (p. 3), and diode data are in the supplement | yes, in B-07: no control swept the same way is shown; supplement not available | none | — |
| C-01 | Positive temperature coefficient, snapback and J2-localised photocurrent together point to avalanche-triggered PNPN switching | yes, in C-01 (each line weakened; alternatives untested) | none | — |
| C-03 | The slope is 32, and M is defined as in ref. [36] | yes, in C-03: slope confirmed (≈ 32 re-read), but M, the data origin and an uncertainty are not given in this paper | none | — |
| C-04 | The fit may use a different voltage normalisation | yes, in C-04 (no reading of the axis reconciles the panels); confirmed by re-reading Fig. 1f at 600 dpi | none | — |
| C-05 | Ref. [36] also reads a high n as more efficient avalanche and higher than Si | yes, in C-05 (the reference offers it "possibly"; n measures knee sharpness; no comparison shown) | none | — |
| C-07 | TMD junctions need not follow Si; ref. [36] also finds VCr rising with temperature in MoS2 | yes, in C-07 (sign accepted; size not accounted for by any cited TMD value; one device in air) | none | — |
| D-01 | VBO falls with CG across devices (Fig. 2e); the ON branches of one device could repeat | yes, in D-01 and Topic 5: five different curves matching five curves under two other variables is not repetition of one curve; the VBO part is credited | none (headline, narrower form: Major) | — |
| D-04 | VH falls with slew rate also in the inset ΔV with the box-plot medians | yes, in D-04 (indirect; inset and main panel disagree) | none | — |
| E-01 | The temperature conclusions rest on the device statistics, not on Fig. 3a | no | severity lowered (Major → Minor); verdict Contradicted kept | Figs. 3d and 3e, p. 8: device statistics give the decrease of ON-state voltage and VBO with temperature (E-02, E-03 Supported), so every temperature conclusion stands after the panel is corrected; the coincidence still supports D-01 and D-04 |
| G-02 | A snapback S-curve is the DC signature of an SCR ESD clamp | yes, in G-02 (ESD protection is a pulsed-current property; no pulse or failure data; VH and VBO not matched to a protection window) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Spread of the ON-branch coincidence understated: "≤ 0.15 V" (blocks, extraction) and "≤ 0.16 V in all forty comparisons" (synthesis, Topic 5); the table gives up to 0.21 V, and one of the forty cells is a pair | Stated as ≤ 0.21 V at all forty points, ≤ 0.16 V above 0.04 µA, with pairwise maxima (2a–2f 0.16, 2a–3a 0.11, 2f–3a 0.21 V) | 03_scrutiny/group_D.md, group_E.md, 05_methods.md, 00_extraction.md, 06_synthesis.md | D-01, D-04, E-01 | no |
| 2 | B-02: the block said current-source data never show two stable states at one bias | Rewritten: the S-curve shows two positive-slope branches over a common voltage range; voltage-driven switching is a note | group_B.md, group_G.md (G-03 text), 05_methods.md (Topic 1), 06_synthesis.md (summary, Section 2, I-4, Section 9, Appendix A) | B-02 | yes: Partially Supported, Major → Supported |
| 3 | B-06 rated Major although no conclusion rests on "ultralow" | Severity Minor; moved from I-6 to Section 4 | group_B.md, 06_synthesis.md | B-06 | no (severity only) |
| 4 | E-01 rated Major although the temperature conclusions rest on Figs. 3d, 3e | Severity Minor; I-1 notes it | group_E.md, 06_synthesis.md | E-01 | no (severity only) |
| 5 | Section 8 said items 1–4 address every Major issue | "items 1–7 together" | 06_synthesis.md | — | no |
| 6 | B-04 did not answer the "(maximum)" defence | Added: no open-gate distribution; conclusion generalises 183 V | group_B.md | B-04 | no |
| 7 | Synthesis said no Contradicted or Critical rests on unverified sources, but omitted [38] from the list | [38] added; sentence now says Major findings mention [18], [19], [35] only for textbook definitions; Phase 7 context stated | 06_synthesis.md | — | no |
| 8 | Citation table incomplete or thin: no entries for triage refs [23], [40]–[44]; C-010, C-014 without DOI; C-001 without article number; C-003 note without the temperature of Vbd; C-006 reference without the current title | C-016–C-021 added (unverified); DOIs and access "metadata" for C-010, C-011, C-014; C-001 "9, 23 (2025)"; C-003 note; C-006 title; Phase 7 notes on every entry; Appendix B updated | citations.json, 06_synthesis.md | — | no |
| 9 | Group B summary counts | 2 Supported, 4 Partially Supported | group_B.md | — | — |

Totals after correction: 10 Supported, 14 Partially Supported, 11 Unsupported, 4 Contradicted, 10 Cannot Evaluate; 12 Major, 27 Minor, no Critical.

Final sweep: no source was marked as an error, so none can still be in use; a search of all phase files for citation ids, DOIs and author names found no source missing from `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (ref [38]): only the paper's own citation for low-temperature SCLC; E-06 is Cannot Evaluate, Minor.
- C-010, C-011 (refs [18], [19]): the textbook definitions of latching and bistability used in B-02 (Supported) and B-03 (Major). B-03's argument rests on the paper's own Fig. 2c and p. 7, not on these sources.
- C-012 (ref [35]): textbook gate and avalanche triggering mentioned in C-01, D-01, E-02; no verdict rests on it.
- C-013, C-014 (refs [28], [26]): that light-triggered and pulsed-power thyristors are an established class (F-01, F-03). The Hur et al. record cited by the paper (IEEE TED 37, 2520) was not found by a Crossref search.
- C-015 (ref [39]): the Si values behind ref. [36]'s comparison, mentioned in C-05.
- C-016 to C-021 (refs [23], [40]–[44]): reference triage only.
- Also: the requirement of pulsed (TLP/HBM) testing for an ESD claim (G-02) is stated in the review as judgement without an opened source.
