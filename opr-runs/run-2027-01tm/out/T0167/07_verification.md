# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found misattributed, nonexistent or unsupported for the statement the review attaches to it.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Aguilera et al. 2019 | abstract | could not open | none | stays unverified; D-05 remains Cannot Evaluate; searched again (OpenAlex, arXiv title), no open copy |

Valid: C-001 to C-008, C-010, C-011, C-012 (11 sources). All 12 records match a DOI lookup (`verify_citations.py`). Crossref lists a correction entry for [8] (C-002); content not established. Every recorded quotation except C-009's (abstract, no local copy) was matched mechanically in the opened text. C-012 was metadata only; an arXiv copy (2002.00378v1) was found and Sec. IV read. C-007 (D-08) and C-008 (D-10) were re-read: [26]'s article states no enlarged gap (Supplementary Information not reached, host blocked); [27]'s linear beta band is centred at Γ and its DFT explains it by overlapping bands of two terminations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | ħvF = 3.4 eV·Å | 3.36 | 1.0546e-34 × 5.1e5 / 1.602e-19, in eV·Å | yes |
| C-02 | crossings of k = 0.06 at −0.38 and −0.30 eV | −0.38, −0.30 | −0.58 + 0.06 × 3.36; −0.50 + 0.06 × 3.36 | yes |
| C-02 (added) | TSS lower cone at −0.35 eV | −0.35 | −0.15 − 0.06 × 3.36 | added |
| C-02 | spin values near −0.36 and −0.40 eV, sign change near −0.22 eV | same | Fig. 2d re-inspected | yes |
| C-04 | combined σ 0.64; up to 25 % at 2σ | 0.64; 25 % | √(0.5² + 0.4²); 2 × 0.64 / 5.2 | yes |
| C-03 | 3.2, 3.5 eV·Å = 4.9–5.3 × 10^5 m/s | 4.86, 5.32 | v = slope/ħ | yes |
| C-03 | wider fit window up to 6 × 10^5 | 6.2 to 7.7 × 10^5 | `fit.py` rerun, windows reaching the apex | no: corrected |
| B-05 | half-separations; 0.057 expected at −0.45 eV | same | `fit.py` rerun; (0.65 − 0.45)/3.5 | yes |
| A-05 | rms 0.57, 0.53, 0.69, 1.29 nm | same | `afm.py` rerun | yes |
| E-02 | about 3 times | 2.95 | 0.65/0.22 | yes |

The MDC statements for Figs. 1(a), 1(b) and S1(c) were compared with the plotted cuts. The cuts of Fig. 1(b) also show a pair near |k| = 0.065 Å⁻¹ at −0.30 to −0.35 eV, which either the new band or the TSS lower cone could give. Figs. 1(b) and 2(c): high-pass correlation of the embedded images 0.79 here (0.81 in Phase 0), against below 0.15 for other distinct panels; same spectrum confirmed.

## 3. Quotations

All 33 claim texts were matched with `build_claims.py`; those it did not find (A-05, B-05, B-07, C-04, D-03 to D-08) were checked by hand in column-wise text. They are verbatim apart from line breaks and hyphenation, except C-04 and C-03, whose units had been garbled by text extraction ("m s", "ms") and now read "m/s". D-10's claim text was extended by the preceding sentence of Sec. IV.D.

## 4. Consistency

Before this phase, blocks and synthesis table agreed. `claims.json` is built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Critical) | With the −0.50 eV apex, the new band crosses k = 0.06 at −0.30 eV, where P(+k) is −10 to −12 %, opposite to the TSS upper cone | no: only the −0.38 eV case was discussed | answered with evidence (TSS lower cone at −0.35 eV gives the same sign); kept Unsupported, Critical | — |
| B-01 | The PTB sample shows before and after; Fig. 1(a) has a band not known for these films | yes | none; Major | — |
| B-06 | The cone moves while the bulk background does not (Sec. III.B), so it is not plain band bending | no | answered (by eye, no positions); Major | — |
| B-07 | A faint structure appears at PTB after treatment (Supplement) | yes | none; Major | — |
| B-09 | The trend is hedged ("seem to") and the conclusion does not use it | no | severity lowered Major → Minor | Sec. III.B wording; Sec. V rests on reproducibility only, so stated conclusions stand |
| C-04 | Helicities differ, so the two cones cannot be one TSS in two regions; Fig. 1(c) slopes agree | partly | answered (helicity not established, overlays not fits); Major | — |
| D-08 | Fig. 3(a) of [26] shows a wide bulk-free window away from Γ | no | answered; confidence High → Medium; severity lowered Major → Minor | Sec. IV.F and V assign no mechanism, so conclusions stand once the citation is corrected |
| D-09 | Offered only as "could" | no | severity lowered Major → Minor | Sec. IV.C wording; Sec. IV.F, V |
| D-10 (Contradicted) | [27] does report off-Γ features, and its DFT invokes overlapping bands | no | answered: the linear band's overlapping bands are at Γ; verdict kept, Minor | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 omitted the authors' best reading (reversed sign where the −0.50 eV band crosses) | reply and answer added | group_C, 06 | C-02 | no |
| 2 | Fit-window velocity range understated | 6–8 × 10^5 m/s | group_C | C-03 | no |
| 3 | Garbled units in two claim texts | "m/s" | registry, group_C | C-03, C-04 | no |
| 4 | D-10 verdict rested on a sentence outside the claim text | claim text extended; reasoning and synthesis reworded | registry, group_D, 06 | D-10 | no |
| 5 | Authors' bulk-background argument unaddressed | added | group_B, 06 | B-06, B-09 | no |
| 6 | Severity above the rubric's test | Major → Minor | group_B, group_D, ref_26, 06 | B-09, D-08, D-09 | severity only |
| 7 | [26] Supplementary Information not read, not stated | stated; confidence Medium | group_D, ref_26, citations, 06 | D-08 | confidence |
| 8 | [28] recorded as not opened | opened; record updated | ref_28, citations, group_D, 06 | D-10 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [20] (C-009, abstract only), on which D-05 (Cannot Evaluate) depends. [18, 19] were not opened and no statement of the review rests on them.
