# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning behind them)
Web access: yes (some hosts refused by the network settings; not worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Egerton 2019 | metadata | could not open | — | unverified; no finding rests on it |
| C-013 to C-022 | paper references mentioned in triage and limits | metadata | could not open (record only looked up) | — | entries added, unverified; no finding rests on their content |
| C-023 | Hubbell and Seltzer (paper's Ref. [50]) | none | could not open | — | entry added, unverified; D-04 does not rest on it |

Valid: C-001 to C-007, C-009 to C-012 (11 sources). Record lookup: 21 of 22 identifiers matched; C-001 (a Zenodo DOI) is not in that registry and was confirmed from the Zenodo API record. C-003 was upgraded from abstract to full text because C-05 rests on it. C-009, C-006 and C-005 were checked against their indexed abstracts or the recorded quotation. C-010, C-011 and C-012 (corrigendum, correction, erratum) were not in the table before this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 2.645; decay constants 34 and 234, ratio ~7 | same | 865/327; 37/ln(1.09/0.368) = 34; 234/ln(2.72) = 234; 234/34 = 6.9 | yes |
| B-03 | data crossing ~265, ratio ~2.9 | ~262–268 on the rendered Fig. 3e | 265/91 = 2.9 | yes |
| C-05 | range 270 and 370 nm | 271 and 365 nm | γħv/E = 1.117 × 197.3 × 0.446 / 0.363 (0.269) | yes |
| C-05 | "about a third beyond 11 nm" | formula gives 0.36, but Fig. 4e residuals (≈ 0.1, 0.2) bound it lower | ln(270/11)/ln(270/0.04) | no: estimate removed, bound used |
| C-05 / C-03 | EELS doses 3.8 and 6.3 ×10⁵ MGy | 3.8 and 6.4 | 4.2×10⁴ and 7.1×10⁴ × 9 MGy per e⁻/Å² | yes |
| C-04 | 3.1×10³ cell average, ~230× in probe | 3125; 227 | 1.25×10⁶ e / 400 Å²; 400/1.77 | yes |
| E-04 | σ(H) 46 b at 300 keV, 135 b at 60 keV; 4×10⁻⁵ and 0.06 per H | same | 0.2495 × (1−β²)/β⁴ × (Tmax/5 eV − 1); × fluence | yes |
| E-04 | 21 eV | 21.3 eV | 2E(E+2mc²)/Mc², E = 9.7 keV | yes |
| A-03 | 1.14 | 1.144 | 0.429/0.375 | yes |
| B-07 | ~1.1×10³ | 1.05×10³ | (200 ms/11 µs)/17 | yes |

## 3. Quotations

All 30 claim texts were matched by `build_claims.py`: 24 exact, 2 as words only (A-03, C-04), 4 not found (A-01, B-01, B-03, B-05). The six were compared by hand with the extracted text; they differ only by symbols, superscripts and line-break hyphenation. Locations were wrong for many claims (Sec. 6, correction 1).

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the script reports no problem. The synthesis table and headline table were brought into line with the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | The 1/e definition is stated, applied to the measured intensity, and gives 2.6 without any model | partly; the block called the definition unstated | wording corrected; severity kept (±0.02 and the undiscussed lag remain); confidence High → Medium | — |
| C-05 (Major) | The signals fall to 0.1 and 0.2, so remote undamaged material cannot carry them; direction matches diffraction | no | delocalization argument narrowed to that bound; Major kept on one area each, unstated thickness and a tier-3 result | — |
| E-03 (Major) | The mechanism is only proposed; equal cross-sections and the observed difference already place the origin after the primary event | no | verdict Partially Supported → Supported, severity Major → none | p. 3: "We cannot directly detect the presence of these transient intermediates"; p. 3, "we propose that perdeuteration impedes"; Appendix B and the knock-on paragraph (p. 4). The claim names no step, so the open steps do not defeat it |
| F-02 (Major) | A proof of principle; efficacy is stated to vary; other aromatics show H/D effects in cited work; the closing is hedged | no | verdict Partially Supported → Supported, severity Major → none | p. 4: "perdeuteration is likely to have varying degrees of efficacy for different organic molecules"; Conclusion, "We anticipate … could serve". The conclusions do not ignore the caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Page locations off by one for most claims from p. 2 on, and some figure and table pages | corrected to the paper's printed pages | 00, 01, 02, 03, 04, 05 | most | no |
| 2 | E-03 rated on open mechanistic steps the claim does not assert | see defence pass | 03 group_E, 06 | E-03 | yes |
| 3 | F-02 rated on a limitation the paper states | see defence pass | 03 group_F, 06 | F-02 | yes |
| 4 | F-03 Unsupported although the specimen-side classification holds | Partially Supported | 03 group_F, 06 | F-03 | yes |
| 5 | C-05 delocalization estimate ignored the bound from Fig. 4e residuals | estimate replaced by the bound; knock-on at EELS fluences noted | 03 group_C, 05, 06 | C-05 | no |
| 6 | B-03 called the critical-fluence definition unstated | reworded; confidence Medium | 03 group_B, 06 | B-03 | no |
| 7 | Chamberlain corrigendum noted but not read; 2.4× and 80 kV reported as unchecked; source described as about isolated molecules only | corrigendum read and cited (C-010) | 01, 03, 04, 06, citations | A-04, E-04 | no |
| 8 | Cited sources without table entries; C-003 read only as abstract | entries C-010 to C-023 added; C-003 full text | citations, 01, 06 | C-05 | no |

Final sweep: no source was found in error, so none remains in use as such.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Egerton 2019: source of Table III fluences, and the recalled benchmark behind checklist item P-11); C-013 to C-022 (bibliographic triage of the paper's references only); C-023 (NIST tables behind the paper's Fig. S6). No Critical or Major finding and no Contradicted verdict rests on any of them.
