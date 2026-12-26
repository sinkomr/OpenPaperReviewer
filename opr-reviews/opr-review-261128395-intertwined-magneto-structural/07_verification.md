# Verification log

Done in a fresh context: no. This run had no sub-agent (Agent/Task) tool, so the whole method, Phase 7 included, ran in one agent that had written phases 0–6. The checks below were made against the paper, the SM and the sources themselves, with scripts where possible, to reduce the effect of remembering why sentences were written.
Web access: yes

Run history: a fresh run, not resumed. The agent's context was compacted once, between Phase 5 and Phase 6; all phase files were on disk and were re-read from disk for this phase.

## 1. Sources

Only sources whose result is error or could not open are listed here; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Cipelletti et al., PRL 84, 2275 (2000) | metadata | could not open | none | kept as unverified; E-05 rests on C-006 (read) and the paper's own wording, not on C-005 |
| C-007 | Crawford et al., PRB 49, 9198 (1994) | metadata | could not open | none | kept as unverified; C-02 rests on the paper's own Fig. 2(d) and SM caption |
| C-011 | Sutton, C. R. Physique 9, 657 (2008) | none | could not open (publisher host blocked by the session proxy) | none | kept as unverified checklist benchmark (P-31); the speckle-size estimate is recomputed below from first principles |
| C-012 | Sutton et al., Opt. Express 11, 2268 (2003) | none | could not open (publisher host blocked) | none | kept as unverified checklist benchmark (P-32); A-03 rests on the paper (absence of any stationarity evidence) and C-003 |
| C-013 | Bramwell & Holdsworth, J. Phys.: Condens. Matter 5, L53 (1993) | metadata | could not open (publisher browser check) | none | kept as unverified; the 2D XY value it was selected for is confirmed in C-009 |
| C-014 | Götze & Sperl, PRE 66, 011405 (2002) | metadata | record only, by design | none | used only to show the paper's ref 62 points to another work; record confirmed by verify_citations |
| C-015 | Kukreja et al., PRL 121, 177601 (2018) | metadata | record only, by design | none | used only to show the paper's ref 63 duplicates ref 49; record confirmed by verify_citations |

Valid: C-001, C-002, C-003, C-004, C-006, C-008, C-009, C-010 (8 sources, all read in full text, arXiv versions). verify_citations.py: 11 records match, 1 flagged (C-010, year 2016 on arXiv vs 2017 in print; the arXiv journal reference reads "Scient. Reps. 7, 3962 (2017)", so the reference is correct), 3 without identifier (C-011 to C-013).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D group preamble; Methods Topic 5; synthesis 3.2(a) | speckle size ≈ 3 µm | 3.32 µm | λ = 12.398/11.215 keV = 1.105 Å; λL/D = 1.105e-10 × 1.5 m / 50e-6 m | yes |
| D-07; synthesis 2 | ⟨γ⟩ = 1.80 | 1.804 | mean of 2.45, 1.25, 1.3, 1.5, 1.65, 2.15, 1.95, 1.97, 1.72, 2.1 | yes |
| C-04 | θ ≈ 9.3° from d and a at 100 K | 9.29° | cos θ = (5.4835/√2)/2 / 1.9645 = 0.9869 | yes |
| C-10; Methods Topic 3; synthesis 3.2(d) | Ye apical/basal 1.037 | 1.0374 | 2.055 / 1.981 | yes |
| C-11 | baseline slope ≈ −7 × 10⁻⁵ Å/K | −7.14 × 10⁻⁵ Å/K | (25.8036 − 25.8061)/35 K | yes |
| C-11 | Δc ≈ −0.0016, −0.004, −0.0066 Å at 300, 250, 200 K | −0.0017, −0.0039, −0.0066 Å | measured c minus 25.8061 + slope × (T − 340) | yes |
| C-11; synthesis 3.2(c) | more than half of Δc(200 K) accumulates above TN | 0.60 | Δc(250 K)/Δc(200 K) = 0.0039/0.0066 | yes |
| Methods Topic 5; synthesis 3.2(a) | g2(1) − 1 falls 14-fold from 200 to 215 K | 14.4 | 0.093574 / 0.006483 (SM Fig. 9) | yes |

## 3. Quotations

All 49 claim texts in `claims.json` were compared by script with the paper and SM text extracted in reading order (pdftotext, normalized to letters and digits). 45 matched directly. The other four were checked by hand: A-03 (SM line numbers interleaved), B-02 and F-01 (a figure caption interrupts the sentence in the extracted text) and C-12 (superscripts "2β" and "M²" rendered as "^2β" and "M²"). All four are verbatim apart from that formatting. The quotations from sources in `citations.json` were taken from the downloaded texts; the C-004 quotation is cut short at its end to fit the 40-word limit and says so in its note.

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the scrutiny blocks, `claims.json` (built by script from those blocks) and Appendix A of the synthesis. No differences. Counts: 12 Supported, 22 Partially Supported, 13 Unsupported, 2 Contradicted, 0 Cannot Evaluate; 15 headline claims; severities after correction 6: 6 Critical, 13 Major, 18 Minor, 0 Cosmetic. This check was repeated after correction 6. Neither Contradicted verdict (B-04, C-11) nor any Critical severity rests on an unverified source; all rest on locations in the paper, and B-09 and D-10 additionally on confirmed sources (C-001, C-002, C-003).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-03, D-08 (normalization, stationarity) | The sample was equilibrated 1 h per temperature and the fitted plateaus absorb slow background changes. | yes: a fitted g∞ of 1.085 cannot be told apart from a non-decaying component or drift without two-time maps (Methods Topic 5) | none |
| D-02, D-06, D-12 (two timescales, γ > 1) | The two-step decay appears in all three ROIs and the compressed form fits better in every series. | yes: accepted in the narrower form; drift and beam effects give the same shape and are not excluded (D-06) | none |
| D-10 (critical slowing down; Critical) | τF rises monotonically toward T3D in Fig. 4(i). | yes: four points, all below T3D, one series each, and τF at 170–190 K is longer still (D-10) | none |
| D-04 (2D/3D channels) | The fast channel is strongest where Pk1 contributes most, and the paper calls the assignment "highly suggestive". | yes: Partially Supported rather than Unsupported for this reason | none |
| B-08, B-09, C-08 (2D XY; B-09 Critical) | β1 = 0.25 and the structural 0.186 both lie in the 2D XY h4 window of [25]/Taroni. | yes: accepted in the narrower form; the window is not exclusive and ref 24 reports Heisenberg behaviour (C-001); the two-crystallite alternative is untested | none |
| C-09 (quadratic coupling) | Fitting θoct with 2β is exactly how a quadratic coupling is tested. | yes: it tests consistency of one exponent, not the relation to the measured intensity, and matches only the minority component (C-09) | none |
| C-11 (Contradicted), C-12 (Critical) | Δcmag is defined relative to the paramagnetic baseline, which is standard [37]. | yes: the baseline choice, not magnetism, produces Δc above TN in the paper's own inset; [37] not read, but the check uses only the paper's numbers | none |
| E-03, E-06, E-07, E-09 (causal claims; E-06, E-07, E-09 Critical) | Eq. 4 provides the mechanism and both effects occur in the same material. | yes: Eq. 4 is not connected to any measured quantity; structure and dynamics come from different specimens; lattice dynamics were not measured | none |
| E-08 | Octahedral rotation locking to canting is established in Sr2IrO4. | yes: Partially Supported for that reason; "time-resolved" evidence for the locking is absent | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry heading counts said 47 claims and 16 headline claims | Corrected to 49 and 15 | 02_claims_registry.md | none | no |
| 2 | C-09 carried a "Blocked by: C-12" line, but its verdict does not depend on C-12 | Line removed | 03_scrutiny/group_C.md | C-09 | no |
| 3 | E-06 basis was not in the `paper: <location>` form | Rewritten as three paper locations | 03_scrutiny/group_E.md | E-06 | no |
| 4 | A stray "[FAIR principles, card benchmark]" citation in the methods file had no source entry | Removed | 05_methods.md | none | no |
| 5 | Auto-generated summaries for eight claims were cut at abbreviations | Rewritten by hand within 40 words | claims.json | A-01, A-02, B-01, C-08, C-09, D-01, E-01, E-02 | no |
| 6 | Severity of seven headline claims misapplied the rubric rule that a headline claim that does not stand is Critical and one whose narrower form stands is Major. B-05 (headline, Partially Supported) was Minor; B-09, C-12, D-10, E-06, E-07, E-09 (headline, Unsupported) were Major on the reasoning that a weaker, different statement survives. On re-reading, each Unsupported claim's own content (2D XY state, M² c-axis scaling, critical slowing down, causal driving, SOC/local-distortion mechanism, dynamic imprinting) is not established in any narrower form, so Critical is the correct severity on the merits; B-05's narrower form stands, so Major. Found when the validator flagged the rule; the change follows the rubric's definition, not the validator. Verdicts, tiers and confidences unchanged; each Critical rests on paper locations and confirmed sources only. | B-05 Minor→Major; the other six Major→Critical; synthesis Sec. 3.1 rewritten to list them, Sec. 3.2 relettered, Sec. 8 smallest set re-marked | 03_scrutiny/group_B.md, group_C.md, group_D.md, group_E.md; 06_synthesis.md; claims.json | B-05, B-09, C-12, D-10, E-06, E-07, E-09 | no (severity only) |

Final sweep: no source was marked as an error, so none needed removing. A search of every phase file found no citation id outside C-001 to C-015.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-005 (Cipelletti 2000): cited only as the paper's source for γ ≈ 1.5 in E-05; the verdict rests on C-006.
- C-007 (Crawford 1994): cited only as the paper's source for the c-axis anomaly in C-02; the verdict rests on the paper's figures.
- C-011, C-012 (Sutton 2008, 2003): checklist benchmarks for contrast and two-time maps (P-31, P-32); the findings rest on the paper's own numbers.
- C-013 (Bramwell & Holdsworth 1993): benchmark for the 2D XY exponent; covered by C-009.
- C-014, C-015: record checks only, used to show citation errors in the paper's refs 62 and 63.
