# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened at all. C-006 (ref. 33) and C-010 (ref. 53) remain abstract-only and unverified. The publisher PDF of ref. 33 was tried again in this phase (HTTP 403).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009 (8 sources). Records for all ten entries matched in the lookup. Checked in this phase: C-001, C-002, C-003 quotations against the downloaded preprints, including the C-001 Fig. S2 caption on Li segregation; C-004 against its preprint (the quotation was not verbatim and was corrected in the table); C-005, C-007, C-008, C-009 against abstracts re-fetched from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, methods Topic 2 | expected C:O 1.13 | 1.13 | per litre: EC 7.49 mol, EMC 4.83 mol; C 41.8, O 37.0 | yes |
| I-1 | measured C:O 0.48 | 0.48 | 76,000 / 158,000 (Fig. S7a, re-read) | yes |
| I-1 | Li:P about 50 | 49.7 | 50,200 / 1,009 | yes |
| methods Topic 2 | F:P about 12 | 11.9 | 12,000 / 1,009 | yes |
| added: Li:F about 4 (expected 0.17) | 4.2 | 4.2 | 50,200 / 12,000; 1/6 | yes |
| I-1 | water-type ions 40 % | 40 % | Fig. S7b inset | yes |
| I-6 | atomic C about 3 % | 3.1 % | about 5,000 of 160,000 ionic counts | yes |
| B-09 | fill-in more than about 30 times deeper than the data | 31 | 1.5 um / 48 nm | yes |
| B-09, added | about 70 nm depth for the ions collected | 70 nm | 1.17e6 / 0.5 = 2.3e6 atoms; / 80 nm^-3 = 2.9e4 nm^3; / (pi x 11.5^2 = 415 nm^2) | estimate |
| methods Topic 3 | 6/7 ratio 0.086, natural 0.082 | 0.086, 0.082 | 120/1400; 7.59/92.41 | yes |
| methods Topic 3 | 14.5 Da expected about 5 counts | 5.1 | 100 x 4.7/92.2 | yes |

Figure values re-read: Fig. 7a, 7b (700 dpi, colours decoded against the scale bars in 5 nm slices); Fig. 9a peaks (600 dpi; agree); Fig. 9c (Cr about 35 nm below the apex; agrees); Fig. S6b (29, 41-43 Da present; agrees); Fig. S7a-b (agree). Decoded slice means from the top (mean over pixels above background): Li 0.15, 0.11, 0.16, 0.24, 0.20, 0.17, 0.15, 0.13, 0.10, 0.11; HxF+P 0.02, 0.02, 0.03, 0.05, 0.05, 0.06, 0.06, 0.05, 0.05, 0.07; CxHyOz 0.07, 0.07, 0.09, 0.09, 0.07, 0.07, 0.07, 0.07, 0.06, 0.05.

## 3. Quotations

All 31 claim texts were matched against the plain-text extraction: 27 exactly, 1 as words only (B-01, "LiPF6"; numbers checked by hand), 3 not found (B-02, C-08, D-01). Those three were checked by hand and are verbatim: the extraction splits or joins "C-containing", "three-dimensional" and "site-specific" at line ends. Quotations in the Major scrutiny blocks were compared by eye with the text and are verbatim apart from line breaks and subscripts.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was compared with it mechanically after the changes; no differences remain.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | The sentence states a design aim, and the next paragraph says plainly that freezing was not under inert gas | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Sec. 3.1, p. 6 ("Ideally, this freezing process would also take place under inert conditions") and Sec. 2.2: the limitation is stated; the sentence holds from freezing onwards, and the effect of the exposure is carried by A-03 |
| A-03 | Freezing took 15-30 s, the wording is hedged, and literature says damage grows with time | partly | answered with evidence (exposure time added); kept Major | — |
| A-07 | An edge deposit and the electrode under it are sequential, which is what "allows different phases" means | yes, in I-2 | none; a headline claim that holds in a narrower form is Major | — |
| B-01 | Li and HF are clear; CxHy peaks were deliberately not assigned to electrolyte; 45-47 and 85-88 Da are listed | no | answered in the block and I-3; kept Major, because P and some organic assignments in a headline list need overlap evidence | — |
| B-03 | The Li-rich region is above the Cr and in the upper part of the volume | no | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor), confidence Medium | Fig. 7a: Li is high above the Cr boundary and the upper slices are richer than the bottom ones; the deposit inference is judged in B-04 |
| B-04 | A Cr- and Cu-free cap with Li and organics at the wetted edge is the deposit (Fig. 7c-d) | partly | answered with evidence (HxF and P nearly absent in the cap, Fig. 7b); Blocked by B-03 removed; kept Major | — |
| B-05 | Li and CxHyOz visibly overlap (Fig. 7c) | yes | severity raised (Minor to Major): the "electrolyte phase in the top region" it is said to indicate strongly must be weakened | — |
| B-06 | Species that overlap did not separate from each other | yes | kept Major; confidence High to Medium, a judgement experts could weigh differently | — |
| B-07 | C, Cu and electrolyte ions are all in one volume (Fig. 7b, 7d) | yes: granted as the narrower form | none | — |
| B-08 | The only Cu in the electrode is the foil, and it sits next to C | yes (redeposition, tape, composition) | answered with evidence; scale-definition caveat added; kept Major | — |
| B-09 | The label does not affect any result | no | severity lowered (Major to Minor); verdict kept | Fig. 5 (edge lift-out) and Fig. 6c (species): the edge position and the species do not depend on what the Cr is |
| C-04 | Surrounding species may lie outside the volume; the peaks may be other ions | yes, in the block | answered; kept Major | — |
| C-05 | Li does lie above Cr, and retention is shown by the Li-dominated data | no | severity lowered (Major to Minor) | Fig. 8b and 9a: a needle cut on the dendritic edge gives Li-dominated data, so retention holds without the "fill-in" label |
| C-08 | The claim is only that the data are consistent with Li dendrites | no | verdict raised (Partially Supported to Supported), severity removed | Sec. 3.3, p. 19 and Conclusion ("consistent with"), Fig. 8b, 9a, 9c: Li-dominated data from the dendritic edge; metallic Li is not claimed |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 judged more harshly than a stated limitation allows | Partially Supported, Minor | group_A, synthesis, claims.json | A-02 | yes |
| 2 | B-03 "Contradicted" rested on the peak pixel only; the upper volume is Li-richer than the bottom | Partially Supported, Minor, Medium | group_B, 00, synthesis, claims.json | B-03, B-04 | yes |
| 3 | B-04 reason ("not more concentrated than the band") was weak; missed that HxF and P are nearly absent at the top | reason replaced; block removed | group_B, synthesis, claims.json | B-04, B-05 | no (B-05 severity raised) |
| 4 | Severity of the fill-in label above what its effect on conclusions warrants | Minor | group_B, group_C, synthesis, claims.json | B-09, C-05 | no |
| 5 | C-08 judged against a stronger claim (metallic Li) than the one written | Supported | group_C, synthesis, claims.json | C-08 | yes |
| 6 | Exposure time said to be unreported; p. 6 gives 15-30 s | corrected | group_A, synthesis | A-02, A-03 | no |
| 7 | Stoichiometry argument lacked APT biases; Cu said only to be absent from Table S1 although counted in Fig. S7; scale definition caveat | caveats and Li:F added | 05, group_B, synthesis | B-01, B-06, B-08 | no |
| 8 | C-004 quotation not verbatim | replaced with the preprint's wording | citations.json | A-10 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 33): the "<2 minutes of air" statement, judged Cannot Evaluate (A-11), and the part of A-03 that says ref. 33 was not readable. C-010 (ref. 53): the paper's organic-ion assignments were not checked against it (B-01). No Contradicted verdict or Critical severity rests on either.
