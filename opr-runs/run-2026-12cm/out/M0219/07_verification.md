# Verification log

Done in a fresh context: yes
Web access: yes (record lookups through scripts/verify_citations.py; sources read from the copies opened in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Wang et al. 2025 ([22]) | metadata | could not open (as logged in Phase 4) | none | stays unverified; no verdict rests on it |
| C-014 | Hubert and Schäfer 1998 ([21]) | none | could not open (not tried beyond Phase 4; a book) | none | added to the table in Phase 7; marked unverified |

Valid: C-001 to C-012 (12 sources). All 13 entries with a DOI matched their public record (verify_citations.py).

Attribution of [18] (C-001) re-read in the full text. The 100 MHz figure is there, for "the whole assembly (cabling, holder, and µMCPO)". The source does not name pole-piece inductance as the cause, but it also does not rule out inductance (it quotes uH values). "Contradicted" was too strong; see section 6.

Small repairs to recorded quotations: C-006 had a full stop where the source has a comma; the C-012 quotation did not support the statement attached to it (damping value 0.005) and was replaced by the caption of Table 1, whose intrinsic-damping column gives 0.0050 for Ni80Fe20.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 marker loop, Fig. 5 | 342 x 428 nm | 344 x 428 nm | bar 140-142 px = 1 um; zoom box 79 px shown as 460 px; loop 283 x 354 px x (79/460) / 141 | yes |
| D-06 speed | 60 m/s | 60.5-60.7 m/s | pi x 385 nm x 50 MHz; ellipse perimeter 1.21 um / 20 ns. Even the minor axis alone gives 54 m/s | yes |
| D-06 38 m/s equivalent diameter | 242 nm | 242 nm | 38 / (pi x 50e6) | yes |
| D-06 Video 1 | 290 nm, then 340 nm and 53 m/s | 288 nm; 336 nm; 53 m/s | arc centroids; uniform 108 degree arc centroid at 0.858 r; 800 nm bar in the video frame | yes (rough, noisy frames) |
| D-06 range "53-67 m/s" | 53-67 | 53-60 | 67 would use the major axis only | no, corrected |
| A-02, Fig. 1(b) | 200 x 140 um | about 198 x 145 um | 250 um = 196 px; outline about 155 x 114 px | yes |
| A-02, Fig. 2(a) | 0.8 mm, 0.2 mm bar | about 0.8 mm (at least the inset width), 0.21 mm | 300 um = 159 px on the displayed image; inset 425 px; bar 110 px | yes |
| B-03 loop | +0.5 / -0.45 at 0 mT, open -5 to +4.5 mT | same within reading error | Fig. 2(a) axes | yes |
| E-05 momentum ratio | 0.471; 104 urad | 0.4715; 103.7 urad | pc = 296.9 and 629.8 keV | yes |
| E-04, E-05 slit times | 69, 3.2, 53, 100 ps | 68, 3.2, 53, 103 ps | asin(w/D)/(pi f), D = peak-to-peak angle x 80 nm/urad, f = 3 GHz | yes |
| E-05 250 nm scaling | about 3 ps | 3.25 ps | 65 x 0.25/5 | yes |
| A-04 bond wire | 19 ohm | 18.8 ohm | 2 pi x 3 GHz x 1 nH (1 nH/mm is a rule of thumb) | yes |
| Methods Topic 4 | orbit 4 to 6 times too small | 3.9 at 52 MHz, 6 at 50 MHz, more further off resonance | Fig. 3 | partly, reworded |
| C-02 | 75-80% | 77%, 79% | 230/300, 236/300 | yes |
| D-10 exchange length | 5.2 nm | 5.23 nm | sqrt(2A/(mu0 Ms^2)) | yes |
| C-04 Kittel | 4.9 GHz | 4.92 GHz | 28 sqrt(0.030 x 1.03) | yes |

## 3. Quotations

All 36 claim texts were matched by build_claims.py: 31 exact. B-01, C-02, D-06, D-08 and E-06 were not matched because of hyphenation, a page break and m/s set as a fraction; they were checked by hand against the extracted text, D-06 and D-08 also against the rendered page 5, and are verbatim. E-04's quotation had dropped the opening qualifier "In improved electron-optical setups (see Supplementary Information)"; it was restored in the registry, the block and claims.json.

## 4. Consistency

Before correction, verdict, severity and confidence agreed between blocks, synthesis appendix and claims.json. After the changes, claims.json was rebuilt from the registry and blocks and the synthesis table updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The range means the pole gap or other devices | yes | none | — |
| A-04 | 50 ohm resistor gives matching; dashed curve is a band model | yes (no origin or measurement given) | none | — |
| B-03 | Appendix S1 shows near-harmonic beam motion at 1 MHz | only partly | answered with evidence; confidence High to Medium | — (verdict and severity unchanged: S1 cannot show absence of hysteresis) |
| C-06 | "Similar" means the same GHz band, and differences are acknowledged | yes | none | — |
| C-07 | The paper says "suggesting" | yes (conclusion says "identified") | none | — |
| C-09 | Height dependence of FMR is shown | yes (no deflection peak moved) | none | — |
| C-10 | A GHz sinusoidal sweep is sub-ns switching, which is what a chopper needs | yes, in the block (resonant response is narrow-band; no step shown) | none; a judgement call, Medium confidence. Headline claim in part, so Major by the rubric | — |
| D-05 | Ref. [23] shows cores avoiding grains | yes | none | — |
| D-06 | Fig. 3 gives 248 nm at 50 MHz, so 38 m/s; or a bar is wrong | partly | answered with evidence | — (Sec. IV says the radius came from the Fig. 5 dataset) |
| E-03 | Sec. II C states the limit of the present setup | yes (the abstract does not) | none | — |
| E-04 | Stated as an outlook for improved setups; the geometry reaches 3 ps at 250 nm | partly | quotation completed; summary reworded | — |

No severity was changed. Ratings re-applied on the rubric's tests gave the same levels.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 rated Contradicted, but [18] does not state the opposite of the claim | Partially Supported, confidence Medium; [18] "Supports in part" | group_E, ref_18, 06, claims.json | E-01 | yes: Contradicted to Partially Supported |
| 2 | B-03 block called the S1 fit evidence of nonlinearity, though S1 reports almost perfect harmonic motion | S1 stated as it is and answered; confidence Medium | group_B, 06, claims.json | B-03 | no |
| 3 | D-06 upper speed 67 m/s not supported; colour-scale range misread; the Fig. 3 reply was not addressed | 53-60 m/s; about 28-48 m/s; reply added | group_D, 06 | D-06 | no |
| 4 | E-04 quotation omitted its qualifier | restored | registry, group_E, claims.json | E-04 | no |
| 5 | "4 to 6 times" orbit ratio | reworded | 05 | D-02 | no |
| 6 | [15] marked "Does not support" although it supports the column-modification part of the sentence | "Supports in part" | ref_15, 06 | E-02 | no |
| 7 | [21] was cited but missing from the citations table | added as C-014, unverified | citations.json, 06 | B-01 | no |
| 8 | Two recorded quotations (C-006, C-012); year of Möller et al. in the checklist | fixed | citations.json, 01 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 ([22]), the similarity to published stripe-domain resonances (C-05, C-09 background; no verdict rests on it). C-014 ([21]), the textbook account of weak stripe domains (B-01 background; the verdict rests on Fig. 2(a)). Several other sources were read as preprints, as noted in the citations table. Dimensions, loop values and the orbit are read from figures; no raw data were available.
