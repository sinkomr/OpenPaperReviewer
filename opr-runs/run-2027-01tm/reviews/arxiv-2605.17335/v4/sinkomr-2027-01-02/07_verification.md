# Verification log

Done in a fresh context: yes
Web access: yes (record lookups were made in this phase; source texts are the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records: `verify_citations.py` gave 6 matches and 1 mismatch on the first pass (C-004: year, because the reference gave the journal year against an arXiv identifier); after the reference text named both years, 7 matches. The C-001 quotation contained a formula that the text of the source does not reproduce, and was replaced by a verbatim sentence from the same paper. All quotations now match the source texts. All were read as arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-2 | h/2e² = 12.9 kΩ local | 12.91 | 25.81/2; two three-segment paths in the drawn insets | yes (schematic geometry) |
| B-07, I-3 | 17.2 and 8.6 kΩ ideal Rnl | 17.21, 8.60 | insets of ED Fig. 6 re-read at 600 dpi; 2h/3e², h/3e² | yes (schematic geometry) |
| B-07, I-3 | Rnl(−3) 1.35, 0.95; Rnl(−2) 9.0, 4.7 kΩ | 1.34, 0.91; 9.1, 4.8 | new digitisation of ED Fig. 6, maximum near each filling at E = 0 | yes |
| B-07, C-03, I-3 | ratio "about 0.2 up to 8 T" | 0.10–0.19 at 2.5–3 T, 0.26–0.37 at 5 T, about 0.2 at 8 T | new digitisation of ED Fig. 9 | no: corrected |
| A-06, I-5 | Rnl/Rxx(−4) 0.08–0.14 | 0.08–0.14 at E = 0, up to 0.17 at E ≠ 0 | new digitisation of Fig. 1f | yes, range widened |
| B-09, I-6 | Rxx(−3)/Rxx(−2) 0.7–0.8, 4–8 T | 0.68, 0.72, 0.70, 0.78 at 4, 5, 6, 8 T | new digitisation of ED Fig. 5b | yes |
| D-07 | offset of dashed lines about 1.1 n_M | about 1.2 n_M | 2.0×10¹² / 1.71×10¹² (read from ED Fig. 8c) | corrected |
| A-01 | n_M 1.71×10¹² cm⁻²; shifts 0.51, 0.13 | 1.714×10¹²; 0.508, 0.127 | a = 0.328 nm, 2.29°, C eB/(h n_M) at 9 T | yes |
| C-03, E-06 | kB·1.4 K 0.12 meV; kB·10 K 0.86 meV | 0.121; 0.862 | 0.0862 meV/K | yes |
| F-02 | flux per cell about 0.04 h/e at 3 T | 0.042 | 58.3 nm² × 3 T / 4.14×10⁻¹⁵ Wb | yes |

Figures 2c, 2d, 3b, 3c, 4b, 5 and ED Figs. 7 and 8c were looked at again; the readings used by Major findings agree.

## 3. Quotations

All 46 claim texts were matched against the paper's text: 45 exact. F-01 was not matched because the text layer joins "field-stabilized" across a line break; checked by hand against the abstract. Its location was given as "Abstract; Conclusion", but the Conclusion words it differently, so the location is now "Abstract". Quoted strings in the scrutiny blocks and synthesis were searched for in the paper and sources; one loose quotation in B-03 and one composite phrase in quotation marks in I-2 were fixed.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` (built by `build_claims.py`; checked by `validate_review.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 (Critical) | Same local Rxx as the QSH state at ν = −2, Rxy crossing zero, Rnl and an in-plane dip near −3; weak Rnl is expected from a smaller gap, and ref. 22 also measured Rnl far below ideal. The text says "suggests" (Results, p.4). | partly | answered with evidence: ref. 22 comparison added; if bulk conduction lowers Rnl, equal Rxx no longer counts channels; abstract and conclusion state the result without the hedge. Kept Critical | — |
| C-05 | The in-plane data were taken with a perpendicular field held | partly | answered with evidence: one 9 T magnet (Methods), so B⊥ ≈ 0 at 9 T in plane | — |
| B-03, B-04 | "Same range" was meant as a narrower window | yes; even ±0.1 V/nm varies by about 25 % | none | — |
| B-05, D-04 | Agreement holds at the field and E where the state is best formed | yes, narrower statement given | none | — |
| B-06 | The drawing is not the device; "quantized" means equal to the ν = −2 plateau | yes, geometry assumption stated | none; stays Major at Medium confidence | — |
| A-06, A-07 | "Order of unity" is loose, and ν = −4 is far above the 3 % floor | partly | answered with evidence: ideal ratio is independent of the number of pairs | — |
| B-08, B-09 | The ED Fig. 5 caption attributes the lower resistance to current distribution and bulk conduction | yes: the caption's statement of equality is what the map does not show | none | — |
| C-02, C-06 | Some nonlocal and in-plane response is present | yes, narrower statement given | none (C-06 comparison with ideal ratios corrected) | — |
| D-07 | "Linearly sweeps" refers to the asymptote; the divergence is the expected one where Rxy = 0 and is opposite in sense to the van Hove feature | no | verdict lowered (Contradicted → Partially Supported), severity Major → Minor | ED Fig. 8c and its caption: dashed line continuous through −3, sense of the sign change opposite to that at −3.5; the argument against a van Hove singularity survives, only the wording needs correcting |
| E-06 | Rxx at −3 also falls between 5 and 12 K, so a 10 K scale is seen twice | yes: a temperature scale is accepted, its reading as a gap closing is not | none | — |
| E-08 | A gap whose scale does not grow with B is unlikely to be single-particle Zeeman | yes, premise (E-06) not established | none | — |
| F-01 | Resistive, field-induced, thermally suppressed half-filled state with Hall sign reversal | yes, narrower statement given | none | — |
| F-02 | Offered only as "a qualitative understanding" (Discussion, p.7) | no | severity Major → Minor | Discussion, p.7, first sentence; abstract and conclusion do not rest on the cyclotron step, so every conclusion stands without it |
| F-03 | Same qualitative picture | yes: the Conclusion repeats that the Mott state exposes the helical edge conduction | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 read the caption without the asymptote argument | verdict, severity, confidence and text revised; I-7 moved to minor points | 03 D, 06 | D-07 | yes |
| 2 | F-02 rated Major although the paper presents it as qualitative | Minor | 03 F, 06 | F-02 | no (severity only) |
| 3 | Rnl ratio said to be similar at all fields up to 8 T | 0.1–0.4 over 2.5–8.7 T | 00, 03 B, 03 C, 06 | B-07, C-03 | no |
| 4 | Ref. 22's own below-ideal nonlocal values not weighed | added | 03 B, 05, 06 | B-07, C-02 | no |
| 5 | Perpendicular field in ED Fig. 7 left open | constraint from the single 9 T magnet added; test proposed corrected to tilted field | 03 B, 03 C, 05, 06 | C-05, B-07 | no |
| 6 | Ohmic-nonlocality remark claimed more than can be estimated; one ideal ratio given for two geometries | reworded; 1.33 and 0.67 | 03 C | C-02, C-06 | no |
| 7 | ν = −4 ratio range at E ≠ 0 omitted | 0.1–0.17 | 03 A, 06 | A-06 | no |
| 8 | C-001 quotation, C-004 reference year, F-01 location, two loose quotation marks | fixed | citations.json, 02, 03, 04, 06 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; every source was read as an arXiv version.
