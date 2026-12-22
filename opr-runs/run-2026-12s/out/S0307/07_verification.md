# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Miller et al. 2015 | full_text | error | unsupported | patch the reference note (it said power dependence occurs in vacuum too); status corrected |
| C-005 | Jones et al. 2022 | abstract | error | unsupported | D-06 wording "covalent bonding to sulfur" not in the abstract; reworded; status corrected |
| C-010 | Dingle et al. 1978 (paper's ref. [65]) | metadata | could not open (record only; full text not sought) | — | added to the table as unverified; no verdict rests on it |

Valid: C-002, C-003, C-004, C-006, C-007, C-008, C-009 (7 sources). The C-002 quotation was made verbatim.

C-001 and C-002 were read in the downloaded arXiv full texts; C-003 and C-005 to C-009 abstracts were re-fetched by DOI from OpenAlex; C-004 from the publisher page. Records: the script matched the identifiers of the table (C-002 and C-003 titles differ only by markup).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 slope | 0.23 cm-1 per 1e12 | 0.231 | (19.8 − 16.1)/16 | yes |
| C-04 densities | 9e12, 7e12 | 8.7e12, 6.5e12 | 2.0/0.231; 1.5/0.231 | yes |
| C-04, D-03 gating slope | 0.22 | 0.222 | 4/18 | yes |
| D-03 expected broadening | 2-3 cm-1 | 2.3-3.0 | 6 × 7/18; 6 × 9/18 | yes |
| C-02 | 1.5 cm-1 | 1.5 | 2.0 − 0.5 | yes |
| C-05 starting density | 1e11 | 1e11 | 1e13/100 | yes |
| C-03 vacuum effect | 1.2-1.5 (Table I); 1.4 (Fig. S2) | 1.2, 1.5; 1.4 | 403.7 − 402.5; 404.1 − 402.6; 403.4 − 402.0 | yes |
| C-06 | 2.2, 2.8, 2.7-3.6 | same | 2.2×1; 1.4×2; 0.9×3 and ×4 | yes |
| A-02 | separation 19.07 | 19.07 | 405.26 − 386.19 | yes |
| B-07 (read from Figs. S4, S6, S8) | E2g broadens in thin regions | confirmed on the images | visual check; bulk unchanged | yes |
| B-02, D-05 E2g shift | 0.2-0.3 | up to about 0.4 (sample 1 bilayer) | Fig. S3 colour scale | no, reworded |

## 3. Quotations

All 33 claim texts were matched mechanically: 27 exact, 3 as words only (B-04, B-05, C-01), 3 not found (B-08, C-06, E-04). B-08, C-06 and E-04 were compared by hand with the paper (line-break hyphenation; C-06 "n/N" checked on the rendered page) and are verbatim. The numbers in B-04, B-05 and C-01 agree with the text. No mislocation found among those checked.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; the script reports no problem. The synthesis table was updated for A-04; no other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (I-1), Critical | The monolayer shift (2-2.2 cm-1) exceeds the vacuum-ambient difference (1.2-1.5, Fig. S2 1.4) and the N2 control (0.5); the excess is NHC | no; the synthesis compared the vacuum effect with the already corrected 1.5 and with bilayer values | answered with evidence; verdict and severity kept | — |
| C-02, C-04, E-04, Major | same; the gate-calibration arithmetic stands | yes, after the C-03 addition | none | — |
| D-02 (headline), Major | a 1/N dependence is expected for surface donors | yes, D-02 (desorption gives the same dependence) | none | — |
| C-05 (I-2), Critical | The paper says "typically two-orders of magnitude"; [64] reports almost two orders on such flakes and has a bilayer gate curve | partly | answered with evidence; kept | — |
| A-04, Major | Power was raised to keep comparable power density; any power effect on the ambient reference softens A1g and so shrinks the reported shift; the treated state was annealed and kept in N2 | no; the synthesis said the sign was unknown | severity lowered to Minor; moved to the minor points | Experimental, Optical measurements, p.3 (before: ambient, up to 1 mW; after: N2 cell, up to 2 mW, "comparable power density"; bulk as reference). With [64]'s direction of the effect, the softening does not depend on the sentence, so conclusions stand with a correction |
| B-07 (I-3), Major | The extra width is a few tenths of cm-1 on a coarse colour scale and E2g does not move | yes, B-07 | none; maps re-read | — |
| D-04, Major | No LA(M) band was seen | yes: no spectrum covering it is shown | none | — |
| D-05, D-06, Major | E2g position is fixed and donors sit outside the lattice | yes, in the blocks | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-1 compared the vacuum effect (which includes the gas exchange) with the NHC-only 1.5 and called the bilayer total "attributed NHC shift" | compare with the total; state and answer the authors' reply | synthesis, group_C | C-02, C-03 | no |
| 2 | A-04 severity; "sign unknown" | Major to Minor, direction of the effect stated, I-3 removed and I-4 renumbered | group_A, synthesis, methods, claims.json | A-04 | severity only |
| 3 | Reference [64] note: power dependence "in vacuum" | "not in vacuum" | 04_references/ref_64, citations | none | no |
| 4 | "Covalent bonding to sulfur [C-005]" not in that abstract | attributed to the paper's own statement | group_D, citations | D-06 | no |
| 5 | E-05 called [66] the wrong citation on an abstract-only reading | softened to what the abstract shows | group_E | E-05 | no |
| 6 | E2g stability stated as 0.2-0.3 cm-1 | a few tenths, up to about 0.4 | group_B, group_D | B-02, D-05 | no |
| 7 | "No bilayer calibration" omitted that [64] has one; ambient power not considered for the baseline | added | group_C, synthesis | C-05 | no |
| 8 | "Only one monolayer flake exists" | only one NHC-treated monolayer | synthesis, group_B | B-08 | no |
| 9 | C-002 quotation not verbatim; [65] missing from the citations table | fixed; C-010 added | citations, ref_77, synthesis | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. [65]); only the remark that the Fig. S1c caption cites it for electrolyte gating, and the note under E-03, which rest on its bibliographic record. The lookups for the paper's refs. [15] and [61] in the reference check returned a rate limit; no statement rests on them.
