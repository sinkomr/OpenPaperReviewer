# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001 to C-012 (12 sources). Records of all 12 match (`verify_citations.py`). C-001 to C-005, C-009 and C-011 were opened as full text; C-006, C-007, C-008, C-010 and C-012 as abstracts (OpenAlex). C-012 was added in this phase for the record behind the note on reference [5]. The paper's other background references ([9], [13], [21], [28] and the rest) were looked up as records only in Phase 1; no finding rests on them.

## 2. Numbers

Figures 2 to 4 were re-rendered at 350 to 700 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | Fig. 3a E_x, E_y V_pp 43, 63 | 43.5, 64.5 | 25.5+18; 41.5+23; against 92/88 (3c) and 43/64 (3d) | yes |
| D-03 | E_y/E_x = 1.50 | 1.50 | 64.3/43.0 | yes |
| C-05 | ΔA1 falls 55% (Py), 22% (Ni) | 54%, 24% | 1-95/205; 1-80/105 (arrows re-read) | yes, within reading error |
| D-08 | factors ×1.04, ×1.04, ×0.96 | ×1.04, ×1.035, ×0.97 | (88/88)/(87.7/91.8); (64.5/41.5)/(64.3/43); (192/221)/(199/221) | yes; Ni restated as ×0.97 |
| D-08 | Ni half modulation 15 | 14 to 15 | (221-192)/2; (222-192)/2 | restated |
| D-08 | Ni η near 0.03 with Fe factor | 0.031 | 0.90×1.044 = 0.940; 0.060/1.940 | yes |
| D-08 | (added) Fe η with Ni factor | -0.040 | 0.955×0.967 = 0.924; -0.076/1.924 | added |
| D-12 | η 0.22 (4b), 0.44 (4e) | 0.217, 0.44 | 23/106; (86.5-33.5)/120 | yes |
| D-10 | η rises 45% from 2 to 4 nm | 45% | 0.64/0.44 | yes |
| E-06 | axes differ 16 to 25% | 16 to 26% | (223-188)/223; 103/82-1 | yes |
| E-09 | S/O about 0.45 | 0.45, 0.32, 0.25 | S from O-S = 223, rO·O - rS·S = 188; (rS, rO) = (1.39, 1.09), (1.64, 1.099), (2.28, 1.198) | algebra right for one definition of "relative anisotropy"; range now given |
| B-04 | orbital-to-spin ratio below 0.01 | 0.01 | 1/100, at equal lengths | yes; the equal-length premise now qualified by the paper's λ fits |

## 3. Quotations

All 44 claim texts were matched against the paper's text: 37 exact, 4 as words only (B-06, C-05, C-10, D-05; page breaks and symbols), 3 not found by the matcher (B-05, C-08, D-11). The three were compared by hand with pp. 3, 8 and 12 and are verbatim; they differ only by line-break hyphenation. Source quotations for C-006 to C-008 and C-010 were re-read in the retrieved abstracts.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the changes below; `claims.json` was built with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (with B-06) | RuO2|Fe matches the negative spin Hall sign of the CoFeB study [C-004], and Fe's signal survives Cu | yes | none | — |
| B-05, B-06 | The paper concedes that spin and orbital parts are not quantified (pp. 14-15) | yes | none: the abstract and conclusion go on to claim disentanglement, so the stated limitation does not reduce it to Minor | — |
| C-04 | The text only says IOREE is "unlikely the dominant" mechanism | yes (narrower form excludes FM/RuO2 contact only) | none | — |
| C-09 | Short orbital lengths are consistent with [26] | yes | none: no uncertainties and a fit driven by the sub-d_Xtal rise | — |
| D-08 | The differences are a few per cent and may be reading error or spectral differences | partly | answered with evidence: Cu and Fe factors agree, Ni is opposite, E_par mismatch of 4 to 5 units; confidence stays Medium | — |
| D-12 | Fig. 4e,g show the stated values, and the ordering Fe > Ni holds with 0.22 or 0.44 | no | severity lowered Major to Minor | Fig. 4b,e,g: at about 2 nm Cu, 0.22 or 0.44 for Fe against about 0.10 for Ni, so "Fe more anisotropic than Ni" and "Ni below 0.12" stand; what is needed is a reconciliation |
| E-01 | The sentence says only that no evidence was found | yes | reworded: the domain argument overstated what Eq. (3) shows ((M·L)L is even in L; cancellation needs balanced opposite domains; single-variant growth [C-011] noted). Verdict kept: an IASSE-shaped signal exists and its exclusion rests on E-02 | — |
| E-02 | IASSE adds nothing to E_101, so the rise of E_101 cannot be IASSE | no | answered with evidence: by Eqs. (3) and (4) the anisotropic term of either mechanism sits on E_010 only; the sign-and-growth argument is credited as the authors' best one but is not the one stated | — |
| E-03 | "Consistent with" is a weak statement and is true | yes | none: "Instead" and p. 14 present it as displacing IASSE, which rests on E-02 | — |
| E-05 | The comparison intended is in Cu-spaced stacks (Fig. 4e,g) | yes | confidence lowered to Medium: the no-spacer part depends on the D-08 correction | — |
| E-06 | Direct determination is admitted to be open (p. 15) | yes | none: the abstract states the property without that condition | — |
| E-07 | Ni anisotropy has the phase of the Fe spin anisotropy and opposite to the calculated orbital one | partly | answered with evidence: the Ni anisotropy does not follow the Cu dependence of the spin anisotropy (Fig. 4a,e,g) | — |
| E-09 | The claim is only an ordering, and theory and Cu-spaced data agree on it | partly | verdict lowered Unsupported to Partially Supported; severity stays Major | Fig. 4e,g and p. 15: ordering agrees, conditional on Ni being mainly orbital |
| E-10 | Both mechanisms are plausible readings of Figs. 1-4 | yes | none: "establish" is stronger than that | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-12 rated Major although the ordering it compares survives | Severity Minor; moved from I-4 to the minor points | group_D, synthesis | D-12 | severity only |
| 2 | E-09 Unsupported although the ordering claimed is matched under the assignment | Partially Supported; scale estimate given for three definitions of the percentage | group_E, synthesis | E-09 | yes |
| 3 | E-01 domain argument overstated | Reworded | group_E | E-01 | no |
| 4 | E-02 did not use the paper's own Eqs. (3)-(4) or answer the best reply | Added both | group_E, synthesis I-3 | E-02 | no |
| 5 | E-07 lacked the Cu-dependence test and the authors' phase argument | Added | group_E, synthesis I-5 | E-07 | no |
| 6 | D-08 did not show that the mismatch matters | Added the RuO2|Fe consequence; Ni numbers restated | group_D, synthesis I-4 | D-08, D-05 | no |
| 7 | B-04 estimate assumed equal lengths against the paper's fits | Qualified | group_B | B-04 | no |
| 8 | E-05 confidence High | Medium | group_E, synthesis | E-05 | confidence only |
| 9 | Citation verification marked partial although every source relied on was opened and confirmed | `all` | synthesis, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. Five sources were read as abstracts only. The supplement (S1-S8) was not available, and values read from plots carry the reading uncertainties stated.
