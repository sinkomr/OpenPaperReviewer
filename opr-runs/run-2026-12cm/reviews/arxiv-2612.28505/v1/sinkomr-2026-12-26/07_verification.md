# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Khestanova et al., arXiv:1604.00086v1 | full_text | error | misattributed | title of the journal version replaced by the title of the version read; argument unchanged |
| C-012 | Markeev et al. 2021 ([26]) | abstract | could not open | n/a | stays unverified; no finding rests on it. OpenAlex lists open copies (publisher, PMC8237262, University of Twente); none could be fetched |

Valid: C-001 to C-010 (10 sources). Records: all 12 entries match their DOI or arXiv record (`verify_citations.py`).

Quotations from sources were matched against the copies downloaded in this run (C-001, C-002, C-004, C-005, C-006, C-009 mechanically; C-003 and C-011 by eye, because two-column layout breaks the match; C-010 against the Europe PMC abstract fetched again). C-007 and C-008 were not reopened: they carry a recorded quotation and URL and no Major finding rests on them. Ad hoc checklist sources: C-001 (P-10), C-010 (P-12, abstract), C-003 (P-13); records and quotations checked. The full text of C-010 was tried again (Europe PMC full-text error; NCBI hosts blocked), so E-08 is unchanged.

## 2. Numbers

The figure checks used a second script: the rectangle coordinates were taken from the vector drawings in the PDF, and the embedded images were decoded with their own colour bars.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 rectangle lengths, 1a, 1c, 3a, 3c, 5a, 5c (µm) | 1.06, 1.41, 0.88, 0.81, 0.74, 0.68 | 1.04, 1.39, 0.89, 0.79, 0.74, 0.67 | rectangle width in points / scale-bar length in points × 2 µm | yes, within 0.03 |
| A-05 ratios profile/rectangle | 1.39 to 1.78 (1c 1.04) | 1.41 to 1.80 (1c 1.06) | 1.47/1.04, 1.21/0.67 | yes |
| C-02 marked Au, Fig. 1(d) | 231 mV | 231.0 mV | mean inside the cyan square | yes |
| C-02 needed MoS2 mean | −95 mV | −95 mV | 231 − 326 | yes |
| C-02 range of 0.5 µm window means | 127-296 mV (169) | 127-296 mV | sliding window | yes |
| C-02 white-rectangle contrast, 1(d), 1(b) | +9, −9 mV | +9.0, −8.7 mV | Au − rectangle mean | yes |
| C-03 contrasts | +87, +135 mV | +87.5, +134.5 mV | same method | yes |
| C-04 marked Au, Fig. 5(d) | 156 mV | 155.7 mV | mean inside the cyan square | yes |
| C-04 needed MoS2 mean | 35 mV | 35 mV | 156 − 121 | yes |
| C-04 1st percentile | 81 mV | 82 mV | all pixels | yes |
| C-04 largest attainable contrast | about +55 mV | +63 (0.2 µm), +51 (0.4 µm) | 156 − minimum window mean | refined |
| C-04 before-ironing rectangle contrast | +102 mV | +94 mV | Au 391 − 297 | roughly (rounding of the rectangle; noise 0.1 V) |
| C-04 "other regions could reach +162" | yes | no compact region does | 391 − 247 (lowest 0.2 µm window) = 144 | no; corrected |
| B-04 Sample 1 Sq, before/after (nm) | 3.7 / 14 | 3.4-3.7 / 12.5-14 | plane and line levelling | yes |
| B-04 Sample 2 Sq, before/after (nm) | 4.0 / 17 | 3.8-4.0 / 5.0 (line), 16.4 (plane); 2.2-2.9 without the top strip | plane and line levelling | no; corrected |
| A-03 Au shifts | +177.2, −6.9, −259.1 mV | same | after − before | yes |
| C-01 shifts relative to Au | −355, −52, +41 mV | same | −ΔC | yes |
| Table 1 contrasts | six values | same within 1 mV | V_Au − V_MoS2 | yes |
| B-01 percentages | 18.9%, 9.6% | 18.9%, 9.5% | 1.66/8.76, 0.19/1.99 | yes (rounding) |
| D-04 pixel std in rectangle, Sample 2 | 46 to 32 mV; Au 33 to 19 | 45.5 to 31.8; 33.1 to 19.3 | decoded maps | yes |
| D-04 pixel std in ironing area, Sample 1 | 19 to 53 mV | 19.4 to 53-54 | decoded maps | yes |

Figure images were looked at again for the three KPFM and topography pages; the colour bars start at 0, and the panel assignment of the embedded images is correct.

## 3. Quotations

`build_claims.py` compared all 35 claim texts with the paper text: 33 exact, 1 as words only (E-07, subscripts), 1 not found (C-07). C-07 was checked by hand: it is verbatim, split across pages 7-8 by the Fig. 7 labels. No mislocated quotation found.

## 4. Consistency

No difference in verdict, severity or confidence between the scrutiny blocks, the synthesis table and `claims.json`, which was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Sec. 2.2 states the assumption that the probe is stable, and Sec. 2.6 names tip wear | yes, in the A-03 block: the abstract and conclusions still rest the all-three-samples decrease on it, so the caveat is ignored downstream | none (Major) | — |
| A-05 | the rectangles are schematic, or a line was taken diagonally | partly | answered with evidence (diagonals do not give the profile lengths, except about 3a) | — |
| A-06 | Sec. 2.2: corresponding regions were selected in the common scanned area | yes: it does not say where they are | none (Major) | — |
| B-04 | the claim is about selected profiles, and Sec. 2.2 says they are not areal roughness | partly: the areal estimate had carried weight | areal point demoted to context and corrected; severity kept on provenance (A-05) | — |
| C-02 | another MoS2 region was used | yes | answered with evidence: the zero floor of the scale bounds the contrast at 231 mV for any region | — |
| C-04 | another MoS2 or Au region was used | yes for MoS2; Au added | answered with evidence: Sec. 2.2 ties the Au to the marked squares; no sizeable MoS2 region gives +121 | — |
| C-01 | the claim is about referenced potential, which Table 1 shows falling; Sample 2 is consistent | partly | answered in the block: those values cannot be checked from the maps, and the same table's S1 and S3 entries do not match them | — |
| C-05 | Table 1 is computed from the raw data | yes | none (Major) | — |
| D-01 | worded as an interpretation, and contact changes are acknowledged (Sec. 2.6) | yes: composition is not caveated, and the abstract states residue reduction without it | wording about layer thickness corrected; severity kept | — |
| D-04 | the abstract says "can reduce", and Sample 2 shows a pattern removed | yes, in the narrower statement | none (Major) | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Whole treated boxes got rougher", about fourfold in Samples 1 and 2 | holds for Sample 1; Sample 2 depends on levelling and the edge strip, and the box below the strip is smoother | group_B, 06_synthesis | B-04 | no |
| 2 | "Other regions could reach +162" in Fig. 5(b) | no compact region does; value treated as not reproduced | group_C | C-04 | no |
| 3 | Largest attainable Sample 3 contrast and Sample 1 bound | refined and strengthened | group_C, 06_synthesis | C-02, C-04 | no |
| 4 | Residue layers being "molecularly thin" used against PDMS accumulations | C-005 reports about 2.5 nm; swept material can pile up, so thickness does not decide | group_D, 05_methods, 06_synthesis, ref_19, citations.json | D-01 | no |
| 5 | C-011 title | version-read title | 01_checklist, ref_28, citations.json | D-01 | no |
| 6 | Shifts referenced to Au presented without saying they use the disputed table values | caveat added | group_C, 06_synthesis | C-01 | no |
| 7 | "The height profiles do not fit" (1c nearly does) | "most height profiles are longer" | 06_synthesis | A-05 | no |
| 8 | [26] had no logged search for an open copy | search done and recorded | ref_26, citations.json, 06_synthesis | A-03 | no |
| 9 | C-009 reference lacked the subtitle | added | citations.json | E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 ([26]); only the reference check of [26] ("could not access"). No finding, verdict or severity rests on it.
