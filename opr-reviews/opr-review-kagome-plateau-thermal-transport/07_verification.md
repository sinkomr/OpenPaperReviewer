# Verification log

Done in a fresh context: no. The tool available to this run had no way to start a sub-agent, so verification was done by the same agent that wrote phases 0-6. To reduce the risk of seeing what was expected, every source was re-checked against the downloaded text rather than from memory, every claim quotation was compared programmatically with the paper's extracted text, and every derived number was recomputed in code.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Peroni et al., Nucl. Phys. B Proc. Suppl. 78, 573 (1999) | metadata | could not open | | keep as unverified; only A-07 mentions it, and A-07 does not depend on its value |

Valid: C-001, C-002, C-003, C-004, C-005 (full text, quotations re-checked against the downloaded arXiv texts), C-006, C-007, C-008 (abstracts via the Semantic Scholar record; quotations re-checked) (8 sources).

`scripts/verify_citations.py citations.json` reported all 9 records as matching (first author, year and title), with no correction or retraction notices.

Removed during drafting (never in the citations table): a sentence in C-10 that leaned on the paper's Ref. [34] for the definition of K0, and a remark in A-06 about Refs. [38, 39]; neither source was opened, so the sentences were rewritten not to rely on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, E-05, E-06 | centre gap 7-8 K from half-width | 7.39 K (g = 2), 8.13 K (g = 2.2) | gμB(5.5 T)/kB, μB/kB = 0.6717 K/T | yes |
| B-06, E-06 | gap at 18 T 5.4-5.9 K | 5.37 K, 5.91 K | gμB(4 T)/kB | yes |
| E-06 | gap at 15 T 1.3-1.5 K; 16 T 2.7-3 K | 1.34-1.48 K; 2.69-2.96 K | gμB(1 T)/kB, gμB(2 T)/kB | yes |
| E-05, Sec. 4 | Zeeman at 18 T 24-27 K | 24.2 K, 26.6 K | gμB(18 T)/kB | yes |
| A-09, C-10 | κxy^2D/K0 ≈ 0.025 for tan θH = 1×10⁻³ | 0.025 | 1×10⁻³ × 0.04 W K⁻² m⁻¹ × 0.6×10⁻⁹ m ÷ (π²kB²/3h = 9.46×10⁻¹³ W K⁻²) | yes (corrected, see §6) |
| A-09, C-10 | ≈ 0.05 for tan θH = 2×10⁻³ | 0.051 | as above with 2×10⁻³ | yes |
| D-02 | κxx/T = 0.030 W K⁻² m⁻¹ | 0.030 | 0.024 ÷ 0.8 | yes |
| D-02 | [36] κ/T ≈ 0.025 W K⁻² m⁻¹ at 0.8 K | 0.025 | 0.25 mW K⁻² cm⁻¹ × 100 cm/m × 10⁻³ | yes |
| A-07 | lead leak 0.19% | 0.194% | 14 nW/K ÷ 7.2 µW/K | yes |
| A-07 | implied manganin κ ≈ 0.08 W K⁻¹ m⁻¹ | 0.080 | 14 nW/K ÷ Σ(A/L): 8 wires 25 µm × 3.1 cm and 8 wires 10 µm × 1.3 cm, Σ(A/L) = 1.75×10⁻⁷ m | yes |
| A-04 | ratio ~10 | 10 | 3% ÷ 0.3% | yes |
| D-03 | 10% reduction at 14 T, 0.81 K | 10% | Fig. 2: 0.95 − 0.05 offset = 0.90 | yes |
| C-05, A-05 | κ(18)/κ(14) at 1 K ≈ 1.03; 0.81 K ≈ 1.02; 0.58 K ≈ 0.98 | 1.033; 1.019; 0.984 | Fig. 2 readings with offsets removed: (0.997/0.965), (0.917/0.900), (0.853/0.867) | yes |
| E-07, M1 | M rises ~12% over 14-18 T | 12.5% | (0.117 − 0.104)/0.104 from digitized Fig. 1(a) | yes |
| E-07 | M within about ±6% of 1/9 | −6.3% to +5.4% | 0.104 and 0.117 vs 0.111 µB/Cu | yes |
| E-11 | quantized response 17-33 times the uncertainty | 16.7-33.3 | 0.5/0.03, 1/0.03 | yes (corrected, see §6) |

## 3. Quotations

All 46 claim texts were compared with the paper's text extracted by pdftotext after removing whitespace and normalizing dashes: 44 matched directly; D-03 spans a column break interrupted by a figure, and E-01 contains two words hyphenated at line ends ("low-temperature", "gap-induced"); both were checked by eye against the page and are verbatim. All claim texts are within 60 words. Quotations from sources in `04_references/` were re-checked against the downloaded texts and are verbatim.

## 4. Consistency

`claims.json` was generated from the verdict lines of the Phase 3 files, and the synthesis Appendix A from the same data, so verdict, severity and confidence agree in all three places for every claim. The headline table in Section 9 of the synthesis was checked by hand against the verdicts (Supported → established; Partially Supported → established in part).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-07 (M1) | "Nearly fixed" is relative to the field dependence below Hp and to the full plateau; dM/dH is strongly reduced; the abstract also says "temperature-field evolution". | yes, in E-07: dM/dH is only about halved at 18 T and M changes by about 12%, more than κ does; the temperature decoupling is credited as the narrower reading | none |
| E-08 (M1) | The decoupling is meant in temperature as well as field. | yes, in E-08: the narrower reading credits exactly that; the sentence judged is explicitly about field ("continues to vary substantially with magnetic field") | none |
| E-06 (M2) | The comparison is with the plateau gap as a whole; at 18 T the gap is several kelvin, well above 1 K. | yes, in E-06: the ratio κ(18 T)/κ(14 T) involves both fields, and at 14-16 T the paper's own estimate gives gaps of 0-3 K, comparable to 1 K | none |
| E-01 (M3) | The claim is explicitly about a "simple" gap-induced picture, and the paper never claims more. | partly; E-01 credits that the simplest picture is excluded (strongest reading) and keeps the verdict at Partially Supported because the premise that 14 T is gapless conflicts with [36] and with the broad onset | none |
| F-01 (M4) | Agreement with Hong et al. in independent crystals answers the single-sample concern; T and H sweeps agree. | yes, in F-01 and C-05: the corroboration is credited and is why C-05 to C-07 are Supported; it covers 14-16 T only, and the sweep agreement shares calibrations | none |
| F-02 | "New constraints" is plainly true. | yes, in F-02: credited in the strongest reading | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The κxy consistency check equated tan θH = 2×10⁻³ with κxy^2D/K0 ≈ 0.025; the correct value is ≈ 0.05 (arithmetic slip). | Restated with the typical Hall-angle scatter of 1×10⁻³ (≈ 0.025, consistent with the stated ±0.03) and the 2×10⁻³ envelope (≈ 0.05). | 03_scrutiny/group_A.md, 03_scrutiny/group_C.md, 06_synthesis.md | A-09, C-10 | no |
| 2 | "15-30 times the stated uncertainty" for a quantized κxy of K0/2 to K0. | Changed to 17-33. | 03_scrutiny/group_E.md | E-11 | no |
| 3 | A sentence leaned on unopened Ref. [34]; a remark described unopened Refs. [38, 39]. | Rewritten without reliance on them. | 03_scrutiny/group_C.md, 03_scrutiny/group_A.md | C-10, A-06 | no |

No tier, verdict or severity was changed in this phase.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Peroni et al., manganin thermal conductivity, [41]) — the paper's lead-loss estimate (A-07) uses it; the review's verdict on A-07 rests on the recomputed ratio 14 nW/K ÷ 7.2 µW/K and on the margin of the estimate, not on the value in [41].
