# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, ran in one agent, as SKILL.md allows. The checks below were run mechanically where possible (scripts comparing quotations with the paper's text, and verdicts across files) to limit the effect of remembering why each sentence was written.
Web access: yes
Resumed run: no (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Anton et al., PRL 110, 147002 (2013) | abstract | valid for the statements made (temperature dependence; independence of outer dimension); the plotted 1 Hz value in the paper's Fig. 3(c) could not be checked | — | kept; ref_31 verdict "Could not access" for the paper's use; review statements limited to what the abstract says |
| C-005 | Zakosarenko et al., SUST 37, 075024 (2024) | abstract | valid for the statements made (4.2 K; weak dependence on width and area); plotted value not checked | — | kept, as for C-004 |
| C-008 | Skocpol, Beasley, Tinkham, J. Appl. Phys. 45, 4054 (1974) | metadata | could not open (content) | — | kept as background only, marked unverified; no verdict rests on it |
| C-009 | Clarke and Braginski, The SQUID Handbook Vol. 1 | none | could not open | — | benchmark of ad hoc items P-43, P-44, which stay unverified judgement; no verdict rests on it |
| C-010 | Faoro and Ioffe, PRL 100, 227005 (2008) | metadata | could not open (content) | — | C-05 states that the attribution was not checked; its verdict rests on the paper's lack of a model calculation |

Valid: C-001, C-002, C-003, C-006, C-007 (5 sources, full text), plus C-004 and C-005 at abstract level for the statements attached to them. All 10 records were checked with `scripts/verify_citations.py`: 9 match, 1 has no identifier (C-009). The paper's own 25 identifiable references were checked in Phase 1: all match, no notices.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 160 nm from 103 mT | 159.9 nm | ⌀ = 2[(Φ0/ΔB)/π]^1/2, Φ0 = 2.0678×10⁻¹⁵ Wb | yes |
| B-03 | 1 nT at 350 nm = 47 nΦ0 | 46.5 nΦ0 | B·π(175 nm)²/Φ0 | yes |
| B-03 | 200 nΦ0 at 240 nm = 9 nT | 9.14 nT | 200×10⁻⁹Φ0/π(120 nm)² | yes |
| B-05 | 25 nΦ0 at 150 nm = 2.9 nT | 2.93 nT | 25×10⁻⁹Φ0/π(75 nm)² | yes |
| B-05 | 125 nm, 4.3 nT = 25.5 nΦ0; 140 nm, 4 nT = 30 nΦ0 | 25.5; 29.8 | B·A/Φ0 | yes |
| B-06 | 42 nΦ0 at 39 nm ≈ 73 nT | 72.7 nT | 42×10⁻⁹Φ0/π(19.5 nm)² | yes |
| C-03 | ratios 5.8–7, 3.5–4.2, 2.7–3.2, 1.5–1.8 | 5.83–7.0; 3.5–4.2; 2.67–3.2; 1.5–1.8 | comparator / 0.6 and / 0.5 with comparators 3.5, 2.1, 1.6, 0.9 read from Fig. 3(c) | yes |
| D-03 | readout time constant ~3 µs | 3.18 µs | 1/(2π·50 kHz) | yes |
| D-08 | 10 µs relaxation ↔ ~16 kHz | 15.9 kHz | 1/(2π·10 µs) | yes |
| D-08 | gain × cut-off ≈ 1.8 mA Φ0⁻¹ kHz | 1.88, 1.75, 1.75 | 0.75×2.5, 0.35×5, 0.25×7 (read from Fig. 4(f)) | yes (approximately constant) |
| D-05 | calibration span 0.26 K | 0.26 K | 1.85 − 1.59 | yes |
| Synthesis Appendix A | 15 / 13 / 5 | 15 / 13 / 5 | counted from claims.json | yes |

Values read from figures are estimates from rendered pages (100–250 dpi) and are stated as approximate in the review.

## 3. Quotations

All 33 claim texts were compared by script with the paper's reading-order text (pdftotext without layout), ignoring spacing and punctuation. All match. Three differ only in how sub- and superscripts are rendered: A-06 ("µm²" for "µm2" in the extracted text), B-03 and B-06 (S_B^1/2 and S_Φ^1/2 written inline). The review's preface to the registry states this convention.

Quotations from sources were checked against the downloaded texts (C-001, C-002, C-003, C-006, C-007) and the abstract records (C-004, C-005). One was not verbatim and was corrected (item 1 in section 6).

Page locations: the Group D locations were first written as pp. 5–6 and corrected to pp. 4–5 in the registry before scrutiny (the PDF has Fig. 4 and the voltage-state discussion on p. 4).

## 4. Consistency

A script compared verdict, severity and confidence for every claim across the Phase 3 files, the synthesis table (Appendix A) and `claims.json`, and tier across the synthesis and `claims.json`. No differences. The Group D summary line was corrected during Phase 3 (it first gave 4 Supported; the count is 5).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-01 (Major) | "Optimized" refers to the sum of refinements over many runs; the 47-sensor population and the best-in-class noise show it works. | yes, in A-01: the strongest reading credits a working, reproducible procedure; what is missing is evidence of optimization (yield, comparisons) | none |
| C-02 (Major) | The abstract quotes the best working point, which is what a user would choose; Fig. 3(c) shows exactly those values. | yes: the review accepts the values as best-working-point values and asks only that the range, temperature and uncertainty be stated; the abstract does not say "best" | none |
| C-03 (Major) | Fig. 3(c) shows the comparison openly; the improvement over most literature values is several-fold. | yes: credited for three of four comparators; the remaining issues (Anton ratio 1.5–1.8, a flux qubit labelled as dc SQUID, unmatched temperatures, prior nSOT 1 Hz value in ref 4) come from the paper and opened sources | none |
| D-04 (Major) | The transient vs steady-state comparison with a temperature-calibrated family is a direct, controlled demonstration; the body text says "strongly suggests". | yes: the review calls the evidence strong for this sensor; the Major rating is for the abstract's generalization ("reveal", "the regime") from one sensor and one flux | none |
| D-08 (Major) | Self-heating is established in D-04, and thermal relaxation is necessarily slow, so the roll-off follows. | partly: the review now notes (D-08) that the gain-bandwidth trade-off in Fig. 4(f) fits electrothermal feedback; the bandwidth at positive-slope points or in exchange gas, which would test the cause and the "dramatic" reduction, is still absent | none; verdict kept |

No Critical findings.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Quotation of C-002 omitted the symbol "SΦ =" before 42 nΦ0 | quotation restored with the symbol; the B-06 block now quotes only "as low as" | citations.json, 04_references/ref_6.md, 03_scrutiny/group_B.md | B-06 | no |
| 2 | Group C first gave current-state and working-point noise values from Fig. 3(a) incorrectly (0.05 and 0.2–0.7 nA Hz−1/2) | re-read: ~0.03 and ~0.15–0.35 nA Hz−1/2 at 1 Hz | 03_scrutiny/group_C.md | C-01 | no |
| 3 | Group C contained an unverified characterization of ref 37 from its record title | removed | 03_scrutiny/group_C.md | C-04 | no |
| 4 | Group A, A-06 check contained a garbled sentence about the histogram width | rewritten | 03_scrutiny/group_A.md | A-06 | no |
| 5 | Group D page locations | corrected to pp. 4–5 | 02_claims_registry.md | D-01 to D-11, E-02 | no |

Final sweep: no source was marked as an error, so no search for withdrawn sources was needed; the corrected quotation (item 1) was searched for across all files and no old form remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 (Skocpol 1974): background for the hot-spot model in D-04, alongside C-007, which was read in full.
- C-009 (SQUID Handbook): benchmark for ad hoc checklist items P-43 and P-44 (unverified judgement).
- C-010 (Faoro and Ioffe 2008, the paper's ref 34): mentioned in C-05 as not opened.
- C-004 and C-005 were read at abstract level; the plotted literature values for them in the paper's Fig. 3(c) were not checked.
