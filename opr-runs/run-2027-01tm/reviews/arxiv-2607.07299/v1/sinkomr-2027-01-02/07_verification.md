# Verification log

Done in a fresh context: yes
Web access: yes (abstracts re-read through OpenAlex and record lookups; full texts re-read from the copies saved in Phase 4)

## 1. Sources

No source was found to be an error of the kinds the rubric lists (misattributed, unsupported, nonexistent). Three descriptions were tightened (rows 3–5 of section 6). Two sources could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-023 | de Gennes, Phys. Rev. 118, 141 (1960) | metadata | could not open | none | stays unverified; only identifies ref. [48] in E-08 (Cannot Evaluate, Minor) |
| C-024 | Bose et al., Author Correction (2022) | metadata | could not open | none | added in this phase; the synthesis marks the statement as a record link only |

Valid: C-001 to C-022 (22 sources). The record lookup gave 23 of 23 matches for C-001 to C-023; C-024 was checked in Crossref. Text re-read in this phase: C-001, C-002, C-005, C-009, C-011, C-013, C-014, C-016, C-017, C-018, C-019 (saved full texts); C-003, C-006, C-008, C-012, C-015, C-020, C-021, C-022 (abstracts). For C-004, C-007 and C-010 the recorded quotation was accepted without reopening; no Critical or Major finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G-02 switched Hall fraction | 27%, at most about a third | 27–33% | Fig. 2f, 170 K remanence +1.22 and −1.25 Ω, difference 2.47; Fig. 4b 0.67/2.47 = 0.27; Fig. 4c largest 0.81/2.47 = 0.33 (0.5 Ω bar = 47 px; 30–50 mT loops 73–76 px) | yes (wording "32%" changed to "about a third") |
| G-04, G-02 amplitude variation | factor about 2.5 | 2.5 | 0.81 (50 mT) / 0.32 (150 mT) | yes |
| F-01 dip midpoints | −0.7, +1.6, −2.7, +1.6 mT (±0.5) | −0.8, +1.5, −2.8, +1.4 mT | Fig. 3d dips: FC −22.7/+21.0; +1 T −12.1/+15.0; −1 T −17.6/+12.1; +1 T −14.5/+17.2 | yes, within ±0.5 |
| F-01 branch crossings | −4, +4, −5, +3 mT | −4.5, +4, −4.5, +3 mT | read from the enlarged panel | yes |
| G-08 ratio μ0Hc/Jc | 7.7, 7.7, 4.8, 1.3 (50, 100, 170, 220 K) | 7.7, 7.6, 4.7, 1.3 | Fig. 4e: 291/37.6; 176/23.2; 67/14.2; 13/10 | yes |
| G-08 inset slope | ≈ 11.5 mT cm² MA⁻¹ | 11.5 | (290 − 13)/(34 − 10) | yes |
| G-09 coercivity at 170 K, Fig. 2f | ≈ 180 mT | ≈ 170 mT | loop edges at ±0.17 T on an axis of 81 px per tesla | yes, within ±0.02 T |
| E-03 areal moment | 1.8e−5 emu/cm² (1.5–2.1e−5) | 1.6e−5 | peak mSLD 0.15e−4 nm⁻² → 52.6 emu/cm³; FWHM ≈ 2.9 nm; 1.064 × 52.6 × 2.9e−7 | yes, inside range; ratio to m_i (0.6e−5) is 2.7–3 |
| E-04 moment per Pt | 0.40 µB | 0.40 | 50 / 1.36e22 cm⁻³ / 9.27e−21 emu | yes |
| C-04 ΔR/R0 at 300 K | −7.8e−4 | −7.8e−4 | 0.4/514.6 | yes |
| G-05 scale of threshold change | 20%, 5%, 1% at H_K = 1, 4, 20 T | 0.198/H_K | (0.15 − 0.01)/√2 divided by H_K/2 | yes |

## 3. Quotations

All 59 claim texts were matched against plain.txt: 49 exact, 8 as words only (A-03, A-05, B-01, D-05, E-03, H-01, H-05, H-07), 2 not found (B-04, E-09). All ten differ only in subscripts, superscripts, fractions, symbols or line-break joins ("PTsymmetry", "Xray") and were compared by hand. In H-05 the quoted "180" may stand for "180°"; the text extraction shows no degree sign. Quotations from the paper in the Major and Critical blocks of groups G and F were compared with the text and are located correctly.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after all corrections. The synthesis table was updated for C-03, C-04, C-05 and F-04. Counts: 13 Supported, 10 Partially Supported, 17 Unsupported, 2 Contradicted, 17 Cannot Evaluate; 1 Critical, 18 Major, 27 Minor, 13 none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-02 | J_c ignores H_x; 4 nm devices switch almost fully; the model favours switching L over m_i alone; partial switching is common | partly | added the reply to G-02 and I-1; Critical kept: no reply observes L, and a moment alone can also switch fully | — |
| B-05 | controls show no AHE; DFT gives an L-odd Hall vector | yes | none | — |
| C-03 | bulk CrSb has moments along c and the film is (0001) textured | yes | confidence High → Medium (the assumption is reasonable, experts may weigh it differently) | — |
| C-04 | exchange bias shows antiferromagnetic order independently | no | severity Major → Minor | p.5, exchange bias with blocking temperature ~230 K (Fig. S16): order at the switching temperatures does not depend on the SMR reading, so later conclusions stand |
| C-05 | same; only the value of T_N is at stake | no | severity Major → Minor | p.5, same passage; no switching or readout conclusion uses 350 K |
| D-02 | Fig. S17 shows the controls | yes (unseen; neither contains the junction) | none | — |
| D-05 | theory reproduces the symmetry and a sizeable AHC | yes | none | — |
| D-06 | PtTe2/Cr2O3 has a moment and weak AHC (Fig. S6) | yes | none | — |
| D-08 | thickness trends of T_C and T_N track each other (Figs. S20, S21) | yes (D-09, unseen) | none | — |
| E-03 | same order of magnitude | yes | none | — |
| E-04 | XPS and DFT point to a Pt moment | yes (neither measures it) | none | — |
| E-07 | DFT shows strong Cr–Te–Pt coupling | yes | none | — |
| F-01 | the branches cross near ±3–5 mT; M–H loops may give 5 mT | yes after addition | added that the quoted value is for the AMR data and no definition is stated; Major kept | — |
| F-02 | the sign follows the field history | yes | none | — |
| F-03 | Fig. S29 separates the two layers | yes (unseen) | none | — |
| F-04 | Figs. S30–S33 and Note VI give the evidence | no | verdict Unsupported → Cannot Evaluate, confidence Medium → Low | p.8, "see Figs. S30-33 and Supplementary Note Ⅵ for details": the evidence is in material not supplied |
| F-05 | all theory and experiment agree | yes | none | — |
| G-05 | same argument used for other antiferromagnets; 150 mT is about twice H_c at 170 K | yes (H_K, not H_c, sets the threshold) | none | — |
| G-08 | the ratio still exceeds 1 at 50–200 K | partly | added to G-08 and I-5; Major kept, since the advantage shrinks by a factor of about 2.5 at 170 K | — |
| G-11 | J_c of order 10⁷ A/cm² is competitive | yes | none | — |
| H-05 | simulations give no deterministic switching without m_i | yes (model, not measurement) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the paper does not report partial switching; p.9 implies it for 8 nm devices | reworded; Han et al.'s 41% added | group_G.md, 06_synthesis.md | G-02 | no |
| 2 | F-04 judged on evidence that is in the unsupplied supplement | Cannot Evaluate, Low | group_F.md, 06_synthesis.md | F-04 | yes |
| 3 | C-001 described as using the field argument "up to fields of order 0.8 T" | reworded: no switching at 0.8 T is a further check there | group_G.md | G-05 | no |
| 4 | C-022 quotation stopped before the source's own claim to have settled the debate | reworded and quotation extended | group_F.md, citations.json | F-02 | no |
| 5 | C-012 described as showing reconstruction "by interfaces and strain", beyond its abstract | "through crystal symmetry" | group_C.md | C-03 | no |
| 6 | C-019 quotation was only the title | replaced with a sentence from the abstract | citations.json | D-02 | no |
| 7 | Severity of C-04, C-05 | Major → Minor; issue moved to section 4, later issues renumbered | group_C.md, 06_synthesis.md | C-04, C-05 | no |
| 8 | H-06 listed as blocked by F-04, though it fails on its own | blocked-by removed | group_H.md | H-06 | no |
| 9 | Author Correction on ref. [24] had no citation entry | C-024 added, unverified | citations.json, 06_synthesis.md | none | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-023 (identification of ref. [48] in E-08); C-024 (that ref. [24] has an Author Correction). No Critical or Major finding and no Contradicted verdict rests on either.
