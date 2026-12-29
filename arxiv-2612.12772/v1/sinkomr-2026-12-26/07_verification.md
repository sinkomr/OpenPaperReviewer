# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result "error". The rows below are sources that could not be opened far enough to confirm the cited point.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001, C-002, C-003, C-005 | Sahoo; Senthilkumar; Mishra; Wandelt | metadata | could not open | none | kept as unverified; no Major finding rests on them |
| C-007 | Di et al. | abstract | could not open (abstract does not settle) | none | C-01 (Minor) marks it unverified |
| C-008, C-010, C-011, C-015 | Macleod 1986; Grave 2012; Grave 2014; Davis | metadata | could not open | none | kept as unverified |
| C-012, C-014, C-016 | Fujiwara 2000; Ennos; Thielsch | abstract | could not open (abstract does not settle) | none | statements stay marked as unverified |
| C-017, C-020, C-021, C-022 | Stenzel 2009; Hilfiker; Janssen; Holder and Schaak | metadata | could not open | none | kept as unverified |
| C-024, C-026 | Macleod book; Fujiwara book | metadata | could not open | none | added in this phase; record only |

Valid: C-004, C-006, C-009, C-013, C-018, C-019, C-023, C-025 (8 sources). C-013 and C-025 abstracts were re-read in this phase; C-023 was added from its abstract. For C-004, C-006, C-009, C-018 and C-019 the recorded quotation was compared with the statement it supports.

Records: `verify_citations.py` run on the whole table. First run: one mismatch (C-009, no year in the reference text; year added). Second run: one mismatch (C-024, the same cause; Crossref year added). The open-copy search for C-013 was not repeated beyond OpenAlex, which lists none.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 | lattice fraction 0.35, 0.38, 0.43 at 60 V; as received 0.22, 0.26, 0.32 | same | read from Fig. 1b (image re-opened) | yes |
| B-03, I-1 | carbonate 3.3, 2.9, 1.9; fall 42–44 % | 42 % | Fig. 2c (image re-opened); (3.3 − 1.9)/3.3 | yes |
| B-03, I-1 | n550 1.85, 1.89, 1.92 | same | Table 2, S11, S8, S14 | yes |
| G-01, I-2 | power 2.75–3.3 and 5.0–6.5 kW | same | 50 A × 55–66 V; 50 A × 100–130 V | yes |
| G-01, I-2 | index 1.79→1.90 (rate) and 1.89→2.02 (ions) | +0.11, +0.13 | Table 2 | yes |
| E-03, I-4 | +60 to +125 MPa on silica | 62 to 125 MPa | (3.0e-6 − 0.55e-6) × 255 K × 100–200 GPa | yes; the stated film-expansion assumption was not used |
| I-3 | "eight films only as ranges" | nine | S1–S6, S8, S11, S14 | no, corrected |
| A-03 | 5.5 % | 5.45 % | 116/110 − 1 | yes |
| D-02 | calculated (-402) 30.1°, peak 0.4–0.5° below | 30.14°; 0.44–0.54° | monoclinic d-spacing, Cu Kα 1.5406 Å | yes |
| B-07 | 13 % hydroxyl oxygen | 13 % | 39 %/3 | yes |
| F-05 | at most 0.6 % | 0.55 % | (4π × 1.52/257)² | yes |
| D-01 | weak peaks near 42–51° | present | Fig. 3a image re-opened | yes |

## 3. Quotations

All 47 claim texts were matched against `paper.txt` by `build_claims.py`: 39 exact, 6 as words only (A-01, A-07, C-01, D-02, E-03, G-03), 2 not found (D-05, F-06). D-05 and F-06 were compared by hand: both are verbatim and are split in the extracted text by a page break. E-03 and G-03 (Major) were compared by hand with the abstract and are verbatim. The other words-only matches were not checked by hand.

## 4. Consistency

No verdict, severity or confidence differed between blocks, the Appendix A table and `claims.json` after the rebuild. Basis lines in A-02, D-02, E-01 and E-02 were rewritten so that `claims.json` holds citation ids in place of free text.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The 60 V spread (0.08) is within the stated reproducibility (about 0.1), and three single films can fall in order by chance | partly: the circularity was answered; chance was not | verdict and severity kept (§3.2 and §3.6 report the trends, and the §3.2 summary and abstract go on without them); confidence High → Medium | — |
| G-02 | "Little effect" is relative to the effect of ion assistance | yes (strongest reading in the block) | kept Major, since the 60 V change is comparable to the rate effect the paper reports; confidence High → Medium | — |
| B-04 | The text only places the change between 60 and 100 V | yes | none | — |
| G-01 | §3.5 separates ion energy (set by bias) from flux (set by power) | yes, in I-2: both change across the step | none | — |
| E-01 | The conclusion attributes compression to hydroxycarbonate, which FTIR shows; it does not rest on the water citation | no | severity lowered Major → Minor | §4, p. 11: the porous films "accumulate gadolinium hydroxycarbonate in the intercolumnar voids throughout their volume. This keeps their refractive index at 1.79–1.92 at 550 nm and leaves them under compressive stress." The conclusion survives a corrected citation; the unshown mechanism is carried by E-02 (Major) |
| E-02 | It is worded as an inference ("point to"), and thermal stress cannot give compression | yes: the block calls it a plausible hypothesis | none; §4 states the cause without that hedge | — |
| E-03 | Stripe agreement within 2.6 % is stated, and the curvatures are in the supplement | partly | wording corrected ("no uncertainties" was too strong); severity kept, since stripe agreement is not run-to-run reproducibility | — |
| E-07 | "Can be matched" follows from the tensile sign alone | yes | none; no SiO2 or fused-silica value exists in the paper | — |
| G-03 | §4 already limits use to about 300 nm | yes | none; the mechanical stability in the abstract is still untested | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 severity did not pass the rubric test | Major → Minor; removed from the I-3 heading; added to the minor points | group_E.md, 06_synthesis.md | E-01 | no (severity) |
| 2 | B-03 and G-02 confidence too high | High → Medium; chance ordering noted in B-03 | group_B.md, group_G.md, 06_synthesis.md | B-03, G-02 | no |
| 3 | "Neither abstract was available" for Windischmann and Davis was wrong for Windischmann, which also had no citation entry | text corrected; C-023 added | group_E.md, citations.json, 06_synthesis.md | E-05 | no |
| 4 | Sources cited without an entry: Macleod book, Granata corrigendum, Fujiwara book | C-024 to C-026 added | citations.json, 06_synthesis.md, group_A.md | A-06 | no |
| 5 | Year of reference [6] presented as a minor error | removed from the minor points; described as a probable print year | 06_synthesis.md | none | no |
| 6 | Stress estimate listed a film expansion that cancels; silicon and silica values not marked as recalled | wording corrected | group_E.md, 06_synthesis.md | E-03 | no |
| 7 | "Eight films only as ranges"; "no uncertainties" for stress | nine; two-stripe repeatability only | 06_synthesis.md, group_E.md | E-03 | no |
| 8 | "Reference network" line did not say what A-01 claims | reworded | 06_synthesis.md | A-01 | no |
| 9 | C-009 had no year; C-011 and C-020 lacked a use label | added | citations.json | none | no |

Final sweep: no source was marked as an error, so none remains in use as one. A search of the phase files found no remaining use of the corrected statements. Earlier phase logs (01, 04) are left as written; the year of reference [6] in the Phase 1 record check is a record difference, not an error claim.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 to C-003 (literature gap and index, A-02); C-005 (B-01); C-007 (band positions, C-01); C-008 (columnar structure, C-06); C-010, C-011 (XRD indexing and phase change, D-02, D-03); C-012 (the dEMA relation, D-06); C-014 (usual tensile stress, E-02, whose verdict also rests on the paper's lack of a measurement before air exposure); C-015 (E-05); C-016, C-017 (sign of SiO2 stress, E-07, whose finding is the missing stack measurement); C-020 to C-022 (checklist benchmarks); C-024, C-026 (bibliographic remarks). No Contradicted verdict or Critical severity rests on an unverified source. The substrate expansion values in the E-03 estimate are from recollection.
