# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, ran in a single agent (as SKILL.md allows). Verification was done by re-opening sources and re-running checks by script rather than from memory, but the checker had seen the reasoning behind the review.
Web access: yes
Run: not resumed (output folder did not exist at start). Sub-agents used: 0.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Schlottmann, Z. Phys. B 51, 223 (1983) | metadata | could not open | none | kept as unverified; F-08, F-11 judged on the paper's own figure and arithmetic, confidence Medium |
| C-004 | Desgranges & Schotte, Phys. Lett. A 91, 240 (1982) | metadata | could not open | none | kept as unverified; B-06 rests on the paper's data and the standard criterion, confidence Medium |
| C-009 | Mydosh, Rep. Prog. Phys. 78, 052501 (2015) | abstract | error | unsupported | the abstract does not state that frequency dependence distinguishes spin freezing; statement in C-02, P-68 and the synthesis reworded as unverified judgement; status set to unverified |
| C-011 | Seidel & Pöttgen, Z. Kristallogr. 235, 53 (2020) | metadata | could not open | none | kept as unverified; A-04 is Cannot Evaluate |

Valid: C-001, C-003, C-005, C-006, C-007, C-008, C-010 (7 sources). All 11 records were re-checked with `scripts/verify_citations.py` on `citations.json` (11 matches, no notices). Full texts read: C-001 (arXiv:cond-mat/0004302v2), C-007 (arXiv:cond-mat/9609193v1), C-008 (arXiv:0805.4275v4); abstracts via OpenAlex: C-003, C-005, C-006, C-009, C-010. Each confirmed quotation was compared again with the opened text.

The 36 bibliographic records of the paper's own reference list (Phase 1) were checked with `verify_citations.py`: all match, no notices.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | µeff 2.57 µB (easy), 2.55 µB (hard) | 2.567, 2.546 | (8 × 0.824)^½; (8 × 0.81)^½ | yes |
| B-02 | Hsat 3.35 T | 3.350 T | 1.8 K / (0.6717 K/T × 0.8) | yes |
| B-06 | ½Rln2 = 2.88 J/mol K; 2 × 2.7 K = 5.4 K | 2.881; 5.4 | 0.5 × 8.314 × ln 2 | yes |
| B-08, §2 | γ/γLa ≈ 260 | 262 | 2.2 / 0.0084 | yes |
| D-05 | A/γ² rises from ≈ 390 to ≈ 600-700; factor 1.6-1.8 | 391, 447, 470, 538, 650, 686; 1.75 | values read from Fig. 2(c) | yes (approximate readings) |
| D-06, G-01, M-4 | γ falls about sixfold, 1 to 8 T | 6.4 | 1.85 / 0.29 | yes, after correction (was "sevenfold") |
| D-08 | R0 drop 43% | 42.6% | 1 − 7.15/12.45 | yes |
| F-03, Q-7 | 0.944, 0.876 | 0.944, 0.876 | 11.75/12.45; 10.9/12.45 | yes |
| E-04 | γ = 2.20 J/mol K² for TK = 3.96 K | 2.199 | π × 8.314 / (3 × 3.96) | yes |
| E-05 | 1.51 K; 2.42 K | 1.511; 2.418 | 2.25 × 0.6717; × 1.6 | yes |
| E-06 | TK,H ≈ 3.1 K with msat = 1.04 µB | 3.14 K | g = 2 × 1.04 = 2.08; 1.511 × 2.08 | yes |
| E-06 | g = 2.62 to recover 3.96 K | 2.62 | 3.96 / 1.511 | yes |
| F-04 | 1.91 | 1.911 | 4.3 / 2.25 | yes |
| F-10 | 2.52 K | 2.516 K | 0.39 / 0.155 | yes |
| F-11 | 6.87 T; 2.73 T/K | 6.873; 2.732 | Ki(4 K) = 0.39 + 0.62 = 1.01; 17.8 × 0.39/1.01; 17.8 × 0.155/1.01 | yes |
| F-12 | 0.547 µB | 0.547 | 1 / (0.6717 × 2.72) | yes |
| Supp. d check | msat 1.04 µB from 0.58 K/T | 1.035 | 0.58 / (0.834 × 0.6717) | yes |
| F-06 | R0 = 10.77 mΩ at ln γ = 0 | 10.769 mΩ | a = 0.010769 Ω | yes |
| Topic 2 | heating ≈ 11 pW | 1.1 × 10⁻¹¹ W | (30 µA)² × 12.4 mΩ | yes, after correction (was "9 nW") |

## 3. Quotations

All 56 claim texts in `claims.json` were compared by script with the paper text (pdftotext, whitespace and hyphen normalized). 53 matched directly; A-04, D-04 and F-07 span a page break or a figure inserted by the text extraction and were checked by hand against the rendered pages: all three are verbatim. Sub- and superscripts are flattened throughout, as stated in the registry. Locations were spot-checked for all headline claims. Quotations from sources in the citations table were compared with the opened texts; the C-008 quotation omits a footnote marker ("Woods2").

## 4. Consistency

Verdict, severity and confidence for all 56 claims agree between the Phase 3 files, the synthesis Appendix A and `claims.json` (checked by script). Verdict totals: 30 Supported, 17 Partially Supported, 7 Unsupported, 0 Contradicted, 2 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-16 (M-1) | "We wrote 'point to', not 'prove'; the single-ion model clearly fails." | yes: F-14 (failure) is Supported; F-16 is Partially Supported because ordinary alternatives that are also non-single-TK (Kondo disorder, scaling breakdown near TK, high-field excess seen in dilute Ce alloys [C-001]) are untested, and Sec. III states the claim more firmly | none |
| F-15 (M-2) | "We meant the field-dependent part of ρ0." | yes: the strongest reading grants exactly that; the verdict is Partially Supported, not Contradicted, because R0 is unsaturated at 18 T | none |
| F-01, F-02 | "Ce2Rh3Ga5 is a stoichiometric, ordered compound grown as phase-pure crystals, so Kondo disorder does not apply." | yes: no disorder measure is reported (no occupancies, no absolute resistivity; RRR < 1; 2-3% secondary phase in the polycrystal); the review says the alternative is untested, not that it holds | none |
| F-03 | "We state that no fit over the entire range was possible." | yes: stated but not shown; only one theoretical point above 7.2 T; and data-provenance questions about 12/14 T points | none |
| E-01 | "We call the description phenomenological; A↑ and γ both track the Kondo resonance." | yes: E-02 is Supported as phenomenology; E-01 stays Unsupported because the field scale is then used as a Kondo field scale in F-04/F-13 and the source shows A(0) is fixed by the phase shift [C-001]. Severity kept Major on the merits (it carries the factor-of-2 argument) | none |
| F-04, F-05, F-09 | "Two very different field scales cannot come from one mechanism." | yes: a TK distribution or anisotropic g gives different effective scales for γ and ρ [C-007]; F-09: single-ion ρ(T,H) changes shape across T ≈ TK [C-001] | none |
| G-01, G-02 (M-4) | "The resemblance is in transport, which is what we compared." | yes: the transport resemblance is granted in the strongest reading; "striking" omits that γ(H) behaves oppositely [C-005] | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 cited as confirming that frequency dependence distinguishes spin freezing; the abstract does not say this | reworded as unverified judgement; status unverified | 03_scrutiny/group_C.md, 01_checklist_and_references.md, 06_synthesis.md, citations.json | C-02 | no (C-02 rests on the absence of any microscopic probe, from the paper itself) |
| 2 | γ(1 T)/γ(8 T) stated as "sevenfold" / "about 7" | corrected to about sixfold (6.4) | 03_scrutiny/group_G.md, 04_references/ref_34.md, 06_synthesis.md | G-01 | no |
| 3 | Joule heating stated as 9 nW | corrected to about 11 pW in the sample | 05_methods.md | none | no |
| 4 | F-14 block contained an unsupported estimate of where R0 "would have to flatten" with H* = 2.25 T | replaced with the fitted-scale comparison (4.3 T vs 2.25 T) | 03_scrutiny/group_F.md | F-14 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-009 as confirmed support and no remaining "sevenfold" or "9 nW".

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-002 (Schlottmann): the theoretical curve in Fig. 4 used for F-08 and F-11.
- C-004 (Desgranges & Schotte): the entropy criterion behind B-06.
- C-009 (Mydosh): the frequency-dependence test proposed in C-02 and P-68.
- C-011 (Seidel & Pöttgen): the content of [S1] (A-04).
No Contradicted verdict and no Critical severity exists in this review; no Major verdict rests only on an unverified source.

Notes for the run record: no tier, verdict or severity was changed to satisfy the validator.
