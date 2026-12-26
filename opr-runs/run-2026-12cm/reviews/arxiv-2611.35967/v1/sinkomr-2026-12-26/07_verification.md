# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Negusse et al., ref. [36] | abstract | could not open (the abstract does not state the Eu M5 line shape or energy) | none | status changed from confirmed to unverified; B-02 does not rest on it |
| C-015 | Jugovac et al., ref. [8] | metadata | could not open | none | stays unverified; B-03 does not rest on it |

Valid: C-001 to C-011, C-013, C-014 (13 sources).

How this was checked: `verify_citations.py` was run on the table (first run: 14 matches, 1 mismatch on the first author of C-011, which Crossref records as "Kie Ahn"; the reference was rewritten in that form and the rerun gave 15 matches). The recorded quotation of each of the 14 entries that has one was found by text match in the source text saved earlier in this run. The arXiv texts were also searched for the statements behind C-001 (A-08) and C-003 (C-05, C-06).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, faceted region, Fig. 2 | Eu -2.2, -2.3, +4.2 % against local background | -2.4, -2.4, +4.2 % | own discs, grey level mapped on the printed bar; Co same sign as Eu only at 483 K | yes |
| C-02, upper domain | Eu -2.0, -0.85, -1.07 % | -2.4, -0.75, -1.1 % | domain disc minus mean of five neighbouring discs | yes (sign and size) |
| D-04, pi lines | 4.7 eV A, 7.1e5 m/s | 4.69, 4.72 eV A | line tracking on Fig. 3c, 39.75 px per 1/A, 27.4 px per eV; v = slope/hbar | yes |
| D-04, pi* lines | 4.7, 4.6 eV A | 4.5 to 4.9 eV A | two fit methods, three row ranges | no: less precise than stated; wording corrected |
| D-04, text values | 5.67, 5.19 eV A | 5.67, 5.19 | hbar v | yes |
| A-10, Fig. 1h | shifts 1.17 and 0.87 V (1.2 and 1.05 V by arrows) | 1.16 and 0.87 V; arrows 1.2 and 1.0 V | 12.4 px per V | yes |
| A-11 | about 1.8 eV | 1.83 eV | 1.63 + 2.20 - 2.0 | yes |
| A-03 | 1.27e15 cm^-2, 1.67 planes | same | 2 x (1/3)(1.91e15); 2/(5.125 A)^2 = 7.61e14 | yes |
| E-02 | Eu spacing 4.3 A, 6.4e14 cm^-2 | 4.26 A, 6.36e14 | sqrt3 x 2.46 A | yes |
| Synthesis section 2 | about 33 T, 14 % | 33.3 T, 13.9 % | 0.027 eV / (2 x 7 mu_B); Brillouin small-argument limit, J = 7/2, 483 K | yes |
| D-05 | 8.7 %, 1.6 sigma | same | 0.72 / 8.25; 0.72 / 0.45 | yes |

Figure images were viewed again for Figs. 1g,h, 2c-h, 3c and 4. The reversal of the faceted region in Fig. 2h and the Dirac crossings at both Gamma and K in Fig. 4 are plain by eye.

## 3. Quotations

All 45 claim texts were matched mechanically: 41 exact; A-11, D-03, D-10 and D-11 were not matched (line breaks, symbols and an ellipsis in D-11) and were checked by hand against the paper's text. All four are verbatim apart from the marked ellipsis.

## 4. Consistency

No disagreement was found between blocks, synthesis and registry before the changes below. After them `claims.json` was rebuilt from the registry and blocks and `validate_review.py` was run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The faceted feature is a substrate defect, not a domain; over-oxidized Eu2O3 gives no XMCD (Fig. S2), so Eu contrast is not an artefact; Fig. S3 compares Co and Eu | the defect yes; the Eu2O3 null no | answered with evidence: the null is now stated. It is not inspectable, and field, temperature and coverage of the defect are not given. Verdict and severity kept | — |
| C-06 | Antiparallel coupling is what "synthetic antiferromagnet" means loosely, and the abstract says "building block" | yes: the coupling is kept as established | none; the label implies compensation or field response, which is not shown | — |
| A-03 | The paper says "nominal" and "suggests" | partly | kept Major: the abstract ("bilayer thickness") and Conclusion ("This two-layer limit is central") drop the hedge | — |
| B-03 | Co stays metallic under graphene after O2; the membrane is where the reaction happens | yes | none: the causal role needs the graphene-free comparison | — |
| D-13 | Over-oxidation changes the Dirac energy and gap (Fig. S5), so the oxide controls graphene | no | answered with evidence in the block; no before-EuO reference, so kept | — |
| E-02 | Several structural models were explored (Fig. S4) and this one is lowest in energy | no | answered in the block; whether EuO(100) was tried is not stated and LEED shows it. Kept | — |
| E-03 | The text already says absolute energies are slightly shifted | yes | verdict and severity kept because the abstract says "excellent agreement" without that caveat; confidence High to Medium, as "excellent" is a matter of judgement | — |
| D-04 | The velocities are a secondary number; renormalization and n-doping hold with either value | no | severity lowered Major to Minor | Conclusion and Abstract state only that the pi bands are doped and renormalized, with no velocity; a lower velocity keeps both. "Slightly smaller than those of freestanding graphene" (Results) stays true apart from "slightly" |
| A-10, A-11 (Contradicted) | A different onset definition | yes | none: neither the steep edges nor the authors' arrows give 0.46 V | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major although no conclusion depends on the value | Minor; moved from Main problems to Minor points with its figure | group_D, synthesis, claims.json | D-04 | no (severity) |
| 2 | D-04 said all four lines have the same slope to 5 % | hole side robust; electron side 4.5 to 4.9 eV A | group_D, synthesis, methods, extraction | D-04, D-05 | no |
| 3 | C-02 said no artefact control is shown and omitted the Eu2O3 null and Figs. S2, S3 | stated, with its limits | group_C, synthesis, methods | C-02 | no |
| 4 | D-13 and E-02 omitted the paper's partial answers (Figs. S5, S4) | added | group_D, group_E | D-13, E-02 | no |
| 5 | E-03 confidence High | Medium | group_E, synthesis, claims.json | E-03 | no |
| 6 | A-08 confidence High although only the preprint of ref. [20] was read | Medium; noted what 529.7 eV refers to there | group_A, synthesis, claims.json | A-08 | no |
| 7 | C-012 marked confirmed although the abstract does not support the use | unverified | citations.json, synthesis, group_B | B-02 | no |
| 8 | C-011 author form failed the record check | "Kie Ahn" | citations.json, ref_39 | C-03, E-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [36]), the Eu2+ M5 position near 1128 eV cited for B-02, which rests on the paper's own spectrum; C-015 (ref. [8]), oxygen intercalation under graphene/Co, noted in B-03.
