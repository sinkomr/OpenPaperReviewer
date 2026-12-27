# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | arXiv:cond-mat/0402012 | full_text | error | misattributed | first author corrected from "de Lima" to "Machado"; content (5.8164 and 5.7762 Å) re-read and unchanged |
| C-010 | Sarapajevaite and Baltakys 2022 | metadata | could not open | — | stays unverified |
| C-011 | Chakrabarti and Laughlin 1981 | metadata | could not open | — | stays unverified |
| C-012 | Ishii et al. 1993 | metadata | could not open | — | stays unverified |
| C-017 | Kaur et al. 2007 | metadata | could not open | — | stays unverified |

Valid: C-001 to C-005, C-007 to C-009, C-013 to C-016, C-018, C-019 (14 sources). Records matched by the lookup script; the C-016 title, which the script could not match because of markup, was compared by hand. C-002, C-014 and C-016 abstracts and the C-001 and C-009 thickness passages were read again in this phase. C-015's abstract was not returned on re-query; its record matched and the Phase 4 quotation was kept.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04, I-1 | parent intensities at 200–240 °C within 0.03 | 0.019, 0.005, 0.027 | Fig. S4b,c re-read at 600 dpi | yes |
| F-04, I-1 | 90% threshold 209 and 228 °C | 209, 228 | mean of 40–180 °C (0.933, 0.853), linear interpolation | yes; depends on the baseline chosen |
| F-04, I-1 | half loss 301 and 258 °C | 301, 258 | same method at 50% | yes |
| F-04 | order reverses at 80% | 244 and 242 °C | same method | yes |
| C-06, I-3 | 90–10% widths 108 and 48 °C | 108, 48 | 317 − 209; 276 − 228 | yes |
| F-04 (added) | equal fraction of 180 °C value at 240 °C | 83% and 83% | 0.747/0.90; 0.72/0.865 | yes |
| B-09, I-5 | TEM 3.5 × 10⁻⁴, XRD 8 × 10⁻⁵ K⁻¹ | 3.5 × 10⁻⁴, 8.1 × 10⁻⁵ | 0.15/(5.65 × 75); 0.013/160 | yes |
| E-01 | S/Si 0.203 → 0.190; Cu/Si 0.169 → 0.297 | same | atom percentages of Fig. S6 | yes; the inference drawn from them was too strong (see 6) |
| E-02 | 44% for Cu1.8E; 47% from EDS | 44.4%, 46.8% | 1 − 1/1.8; 1 − 0.83/1.56 | yes |

Figures re-read: S4, S5, S6, 2 (including 2h), 3b, 4, 5c. All values behind the Critical findings and the Contradicted verdicts were reproduced.

## 3. Quotations

All 49 claim texts were matched against the paper's text by script: 46 exact, 3 as words only (B-11, D-04, F-08; checked by hand, differences are only symbols and superscripts), none missing. The abstract, pp. 5–14 quotations used by the Critical and Major findings were compared by eye.

## 4. Consistency

No disagreement between blocks, the synthesis table and `claims.json` was found before the changes below; `claims.json` was rebuilt afterwards. Group D and E summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-04 | A point-below-baseline rule gives exactly 200 and 240 °C; XRD is the ensemble, TEM one crystal | no | answered with evidence; verdict and Critical kept | — |
| F-05 | Hedged with "suggests"; a much weaker bond not giving a much earlier onset already argues against bond control | partly (rests on F-04) | none: the claim is a headline conclusion and no narrower form of the inference is established | — |
| A-03, F-01 | Sheets grown from the platelets; same chemistry and ligands | yes (thickness, ligands unmeasured) | none | — |
| C-01 | Verbal criterion stated; a 90% threshold gives 161 and 209 °C; ordering holds everywhere | partly | answered; Major kept (headline claim holding in a narrower form) | — |
| C-05 | 240 °C is the first value below the whole low range and the first clear product | partly | answered; Major kept (headline claim; the value is compared unlike with CuS) | — |
| C-06 | Direction holds on every definition and in TEM | partly | severity lowered to Minor | Fig. S4b,c and Fig. 2b,c: CuSe narrower, so F-06 and the conclusion stand on direction |
| D-02 | Sheets agree within the Raman step; NPL gap is stated with a cause | no | verdict Contradicted → Partially Supported; severity Major → Minor | p. 11: "agree with the in situ XRD within the 40 °C steps" and the stated 60 °C NPL gap; the cubic product has no dimers, so the conclusion that they break in the conversion stands |
| D-05 | A 32° peak compatible with digenite is present | yes (27°, 48° peaks on Cu2S lines; no CuSe data) | none | — |
| D-08 | "Decreases between 200 and 310" and "collapses between 310 and 340" are literally compatible with the spectra | no | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 5c and p. 9 text; only the emphasis is wrong, and the conclusion drawn from it is judged separately in D-09 |
| D-09 | XRD peak also keeps shifting | yes (optics are from air-heated specimens) | none | — |
| E-01 | Cu:S is internal to one spectrum; the paper calls the ratios approximate | no | severity Major → Minor | p. 8 caveat and Fig. S6; chalcogen loss also follows from the cubic phases (Figs. 2, 3) |
| E-02 | Identified cubic phases plus retained copper fix the loss | no | verdict Partially Supported → Supported | p. 10 equation and copper retention; pp. 6, 8 cubic cells; Fig. S6 agrees |
| E-03 | Statement is conditional; p. 10 offers it as "one simple way" | no | severity Major → Minor | p. 10; the loss (E-02) and restacking (E-04) do not depend on the electron source |
| B-09 | Paper itself gives XRD as "more than twice" | partly | severity Major → Minor | p. 12 and Fig. 2a; faster expansion holds with either rate; the attribution is judged in E-09 |
| E-08, E-09 | Excess expansion exceeds thermal expansion in both techniques | yes (no composition against temperature, no beam control) | none | — |
| F-06 | The two sheet samples differ in anion | yes (thickness and synthesis route differ) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 first author | Machado, not de Lima | citations, synthesis, blocks | B-06, E-08, E-09 | no |
| 2 | F-04 said the 200/240 onsets come from applying the criterion at different points, without testing a rule that reproduces them; product-appearance temperatures were not used | added the defence, the XRD product temperatures (p. 6, p. 8) and rewrote I-1 | group F, synthesis, methods | F-04 | no |
| 3 | E-01 read the Si ratios as showing no sulfur loss | they show unmatched material; Cu:S unaffected | group E, synthesis, methods | E-01 | severity |
| 4 | Defence pass lowerings (table above) | as listed | groups B–E, synthesis, methods | B-09, C-06, D-02, D-08, E-01, E-02, E-03 | D-02, D-08, E-02 |
| 5 | Issues for lowered findings remained under Major | former I-5 and I-7 removed, I-6 renumbered I-5, I-3 and I-4 rewritten; points moved to section 4 | synthesis | — | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (F-03, bulk decomposition near 300 °C), C-011 (reference list only), C-012 (E-07, Raman assignment), C-017 (F-04, bond energies). No Critical severity or Contradicted verdict rests on any of them.
