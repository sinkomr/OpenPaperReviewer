# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | López-Moreno et al. 2026 | metadata | could not open | — | stays unverified; F-02 is Cannot Evaluate |
| C-015 | Wilkinson et al. 2016 (FAIR) | abstract | error | unsupported | patched: statement narrowed in 05_methods |
| C-016 | Zin Elabedine et al. 2025 | metadata | could not open | — | stays unverified |
| C-017 | Barrera et al. 2005 | metadata | could not open | — | stays unverified |
| C-018 | Sleight 1975 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (13 sources).

Record lookup (verify_citations.py): 17 match; C-001 differed in year only (first posted 2025, version cited 2026), and the reference now gives both. C-015's record lists an addendum (doi:10.1038/s41597-019-0009-6), which was not opened; nothing here depends on it. For C-004 the publisher version was not compared; the PubMed Central copy was read. For C-007 the stored quotation was a fragment and was replaced.

## 2. Numbers

Points were re-read from the vector drawing of Fig. 3 with the Phase 2 script (same method, rerun).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Rietveld drop | (1.75 ± 0.55)×10⁻⁴ Å | 1.75 ± 0.55 | mean c 190–210 K minus 245–260 K | yes |
| D-01, Le Bail drop | (0.33 ± 0.56)×10⁻⁴ Å | 0.33 ± 0.56 | same windows | yes |
| D-01, below 80–112 K | about 2×10⁻⁴ Å | 2.23 ± 0.48 | mean 80–112 minus 245–260 K | yes |
| C-06, against 275–295 K | (5.05 ± 0.60)×10⁻⁴ Å | 5.05 ± 0.60 | windows 245–260 and 275–295 K, two points each, σ = 6×10⁻⁵ Å (the script missed the 279 K error bar; set by hand) | yes |
| A-04, labels and HS values | 5.0120 vs 5.01176 Å | TS 5.01201, HS 5.01176 | plotted points; Ref. [8] Table S1 | yes |
| A-05, static offset in c | −0.005 % | −0.0050 % | (5.01176 − 5.01201)/5.012 | yes |
| A-06, static offset | 2.3–2.6×10⁻⁴ Å | 2.5, 2.3, 2.6, 2.5 | TS minus HS at 7, 50, 95, 120 K | yes |
| A-01, cooling rates | 0.75, 0.57, 0.39 K/min | 0.752, 0.568, 0.38 | Table S1 span / 20 min | yes |
| C-04, expected rise | 8×10⁻⁴ Å | 8×10⁻⁴ | 2×10⁻⁵ Å/K × 40 K | yes |

## 3. Quotations

All 33 claim texts were matched by build_claims.py against the paper text: 24 exact, 6 as words only (A-04, B-01, C-03, C-06, E-02, F-05; symbols and line breaks), 3 not found (D-01, F-02, F-04). D-01 and F-04 were read against the text (abstract; Sec. IV) and are verbatim apart from line-break hyphens; F-02 is verbatim after its leading ellipsis, across a page break. A-04's figure label was checked on the page image. Source quotations in citations.json were matched against the local copy or the OpenAlex abstract; C-012's is split by the two-column layout and was checked on the page image.

## 4. Consistency

claims.json was built from the registry and blocks with build_claims.py. No disagreement between blocks and the synthesis table was found after the D-01 change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (was Major) | The abstract says Le Bail reproduces the plateau and minimum, not the depth. Referenced to each series' own low-temperature value, the Le Bail c minimum is 1.9×10⁻⁴ Å deep (Rietveld 2.2) and is followed by a 4.8×10⁻⁴ Å rise. The supplement states that the depth is method-sensitive. | partly: the 80–112 K comparison and the SM caveat were given, but the finding was still rated Major | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | SM Sec. IV ('both give their lowest sampled c near 250 K and show a similar increase'; 'The estimated dip depth is therefore sensitive to the refinement method'), Fig. S4, and Sec. V ('visible in Le Bail fits to the same BS-bank patterns'). The minimum exists in both analyses and no conclusion quotes a Le Bail depth, so the conclusions stand with the caveat the paper states. |

There were no other Critical or Major findings. Confidence is Medium because an expert could read 'the minimum' as the contraction from 200 K, which Le Bail does not resolve.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated beyond what the paper's own caveat and the Le Bail points support | rerated; caveat moved to Sec. 4 with the authors' reply; summary, headline table and appendix updated | 03_scrutiny/group_D.md, 05_methods.md, 06_synthesis.md | D-01 | yes |
| 2 | FAIR paper cited for 'or a stated reason' | narrowed | 05_methods.md, citations.json | none | no |
| 3 | Effect of a serial-correlation correction stated as certain from an abstract that does not say so | marked as a judgement | 05_methods.md, 06_synthesis.md | C-05 | no |
| 4 | Ref. [8] year mismatch; fragmentary C-007 quotation | both years given; quotation replaced | citations.json, 06_synthesis.md | none | no |
| 5 | Width of the spin-chain maximum not tied to anything read | Fig. 8(a) of the source viewed and noted | 04_references/ref_24.md, citations.json | F-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (F-02, the 20 GPa result, Cannot Evaluate); C-016 (F-01, the MgWO4 half of the wolframite statement; the verdict rests on C-005 for ZnWO4 only); C-017 (F-03, second source for an accepted mechanism); C-018 (B-01 context only; the verdict rests on the paper's figures). Ref. [21] was not opened and is not relied on. No Contradicted verdict or Critical severity rests on an unverified source.
