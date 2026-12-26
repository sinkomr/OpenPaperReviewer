# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Ahamed et al., APL Mater. 13, 041114 (2025) | abstract | error | unsupported | E-12 said both cited LuIG studies report symmetry-related effects; this abstract does not. Sentence rewritten; verdict unchanged |

Valid: C-001 to C-013, C-015 to C-022 (21 sources). Records were looked up by DOI in OpenAlex. Recorded quotations were matched by program against the downloaded full text (C-002, C-003, C-006, C-008 to C-012, C-018, C-019) or the OpenAlex abstract (the others; C-007 by eye, as math markup defeats the match). C-022 (an erratum noted in Phase 1) was missing from the table and was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07 conversion | 0.3 nOhm cm per mOhm | 0.3 | 1e-3 Ohm x 3e-9 m = 3e-12 Ohm m = 0.3 nOhm cm | yes |
| E-07, Fig. S4a, 8 nm, 300 K | hump 3.3±0.3 mOhm; swing 8.3 mOhm; 1.0 and 2.5 nOhm cm | 3.3-3.5; 8.5; 1.0 and 2.5 | 10 mOhm bar = 130 px (4x); excess 43-46 px; swing 110 px; x 0.3 | yes, within reading error |
| E-07, Fig. 4e, 3 nm, 290 K and 240 K | 1.15 and 0.45 mOhm | 1.18; 0.47 | 5 mOhm bar = 248 px (3x) | yes |
| D-09, Fig. 4e, 240 K | step 0.8, swing 1.75 mOhm against 2.95 in Fig. 4f | 0.8; 1.75 | 40 px and 87 px on the same bar | yes |
| E-03, Fig. 5b against 5c | large signal at 350 K out to 1 T; 5c zero | seen | colour about half to full scale; "near-full-scale" reworded | yes, reworded |
| E-06 ratio | about 3 (about 8 in Fig. 5c) | 2.9; 8.2 | 3.3/1.15; 3.2/0.39 | yes |
| D-01, Topic 2 | substrate about 200 times film; 0.1 % = 37 kA/m | 215; 37 | 0.5 mm slab, chi 0.092, H 15.9 kA/m; 1.83e-5 / 8.5e-8 A m2 | yes |
| Topic 2 wording | "about 4e4"; "= 2.5e4" | 3.7e4 | 1.5 kA/m x 2.5e4 | corrected |
| C-03 | 115.5, -146, +10 kA/m | same | 0.825 x 140; (90-115.5)/0.175; (75-70)/0.5 | yes |
| C-04, C-07 (Table 2) | Hu 93.6, 97.2, 152.3 mT; ratio 1.62 | same | Ms - Meff; 152.3/94 | yes |
| C-06 | 17 % | 17.2 % | 19.4/113 | yes |
| C-10 | 1.8 standard uncertainties | 1.79 | 0.002/sqrt(0.0005^2+0.001^2) | yes |
| A-05, Fig. 1b, 7 nm | no resolvable peak or fringes | no clear fringes; broad weak minima near 49 and 53.5 degrees | figure inspected | reworded |

## 3. Quotations

All 48 claim texts were compared by program with the plain text extraction: 47 exact. A-01 fails only on line-break hyphenation. The C-04 text stopped before the clause its verdict rests on ("which is stronger than the shape anisotropy") and was extended to the full sentence; it matches.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the changes; the synthesis appendix was updated to match. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-11 (was Critical) | The claim says "could contribute"; a composition gradient breaks inversion symmetry; the text asks for further study | in part | verdict raised to Partially Supported, severity lowered to Major, confidence Medium | Fig. 2 (gradient), Sec. 2.4 last sentence, Sec. 3 "could modulate". The possibility survives; "AHE measurements reveal" does not |
| B-03 | Sec. 2.1 gives 3 to 4 nm from XRR; nothing depends on the exact value | no | no longer treated as headline (existence is B-02); severity lowered to Minor | Sec. 2.1 XRR paragraph; Sec. 3 conclusions hold for any few-nm layer |
| C-04 | "PMA" means the uniaxial term, and 7 nm and Pt/7 nm do overcome shape anisotropy | yes: 20 nm has positive Meff, the Pt step is not strain | none | - |
| D-01 | The background was "systematically subtracted"; Hc peaks independently | yes | none | - |
| D-02 | Lu is nonmagnetic, so Gd is the natural source; 8 and 15 nm show nothing because Pt does not touch the Gd layer (Sec. 2.3) | yes: the 3 nm reversal is credited; the 20 nm Ms shape and the missing Gd-free control remain | none | - |
| D-06 | The sign change with Hc divergence is direct | yes: the signature is direct, the Gd origin on an uncharacterised film is inferred | none | - |
| E-03 (not headline) | Features are in the raw loops; only the map's high-temperature edge is off | no | severity lowered to Minor | Figs. 4e, 5a, S4a; Sec. 3 does not use the map |
| E-06 | The ordering 8 > 3 nm holds in raw loops | yes | none (size and 15 nm point still unverified) | - |
| E-07 | Another conversion or a mislabelled scale bar | in part | alternative added; severity kept, as the value does not follow from what is shown and supports E-06 | - |
| E-09 (not headline) | The sentence is hedged and further study is requested | no | severity lowered to Minor | Sec. 2.4 end; abstract and Sec. 3 do not rest on it |
| F-01 | Strain anisotropy in tensile garnets is well known | yes (as recalled) | confidence lowered to Medium | - |
| F-02 | Thin LuIG can have low damping (MBE, 2.8 nm) | yes: not these films | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-11 rated Critical although a narrower form stands | Partially Supported, Major, Medium; synthesis has no Critical finding | group_E, synthesis | E-11 | yes |
| 2 | B-03 severity and headline flag | Minor, not headline; moved to minor points | registry, group_B, synthesis | B-03 | no |
| 3 | E-03 and E-09 severity | Minor; moved to minor points | group_E, synthesis | E-03, E-09 | no |
| 4 | F-01 confidence High despite recalled basis | Medium | group_F, synthesis | F-01 | no |
| 5 | C-014 attribution | rewritten; status corrected | group_E, citations | E-12 | no |
| 6 | C-04 claim text truncated | full sentence | registry, group_C | C-04 | no |
| 7 | D-07 omitted that ref 12's films are on Nd3Ga5O12 (C-002, full text) and ref 35's on GGG (C-003) | added | group_D, synthesis | D-07 | no |
| 8 | A-05, E-03 wording; E-07 alternative; Topic 2 arithmetic wording | reworded as above | group_A, group_E, 05_methods | A-05, E-03, E-07 | no |
| 9 | Quote for C-003 replaced with one closer to the use; erratum added | citations updated | citations, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Twelve sources were read as abstracts only; statements marked recalled rest on no source. Ref 29 and background references were not read, and no statement rests on them.
