# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network policy; not worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Dorfmann 2004, Q. J. Mech. Appl. Math. 57, 599 | abstract | error | misattributed (co-author Ogden left out, following the Crossref record) | author added; status corrected; no analysis depends on the change |
| C-006 | Ogden, Saccomandi, Sgura 2004 | metadata | could not open (HAL blocked) | — | kept as unverified, used only by its title and record |
| C-007 | Dorfmann, Ogden 2004, Acta Mech. | metadata | could not open | — | kept as unverified, marked "record only" |
| C-010 | Agirre-Olabide, Elejabarrieta 2018 | metadata | could not open (only the record was looked up) | — | kept as unverified probable record |
| C-012 | Schubert, Harrison 2015 | metadata | could not open (only the record was looked up) | — | kept as unverified probable record |
| C-013 | Abdul Hamid et al. 2023 | metadata | could not open (only the record was looked up) | — | kept as unverified probable record |
| C-015 | Truesdell, Noll 1965 | metadata | could not open (only the record was looked up) | — | kept as unverified probable record |

Valid: C-002 (quotation and statements checked in the full text), C-003, C-004, C-005 (now read at abstract level), C-008, C-009, C-011, C-014 (8 sources). The record lookup matched all 15 entries. The DOI statements about the paper's reference list (which do not resolve, which resolve to unrelated articles) were looked up again and agree.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 | −0.148 at λ = 0.70; ratio 2.7–2.9 | −0.148; 2.89, 2.81, 2.69 | 2(c1 + c2/λ)(1 − λ⁻³) over −0.098, −0.074, −0.055; Eq. 1 re-read on p. 3 | yes |
| E-03 | refit c1 ≈ 0.017, c2 ≈ −0.002 | 0.0179, −0.0024 | least squares on five points of the grey curve in Fig. 3d | yes, within reading error |
| E-04 | row 4 positive for λ > 0.33; c3+c4 ratio 1.8 | λ² > 0.109; 0.0109/0.0062 = 1.76 | from Table 1 | yes |
| E-05 | c3 2.6×, c4 3.7× | 2.59, 3.69 | from Table 1 | yes |
| D-02, I-2 | 2.8–3.3 N; 0.117 at 40% | about 2.6–3.5 N; 0.117 | load − stress × 506.7 × λ; 35.5/(506.7 × 0.6) | yes, within reading error |
| D-03 | 17%, 33% | 1.17, 1.33 | 35.5/30.4, 40.3/30.4 | yes |
| D-04 | 11%, 12% | 0.107, 0.119 | 1 − 0.109/0.122, 1 − 35.5/40.3 | yes |
| D-05 | 68% | 1.68 | 51.0/30.4 | yes |
| B-03, I-3 | 21 N at 30 mm, 44 N at 19.8 mm | 20.97, 44.23 | independent numerical integration, same assumptions | yes |
| C-01 | 16 shims = 10.16 mm | 10.16 | 16 × 0.635 | yes |
| A-05 | specimen about 15 g | about 20 g | 12.9 cm³ × 1.53 g/cm³ (35% iron by mass, matrix 1.07 g/cm³, reviewer's value) | no; corrected |

Figure values behind the Major findings were read again from Figs. 3d, 4d and 5d; Fig. 1e,f was looked at again for A-01.

## 3. Quotations

All 34 claim texts were matched against the non-layout text. A normalised match (line breaks, hyphenation, ligatures, numbers kept) finds all but B-02, F-03 and F-04, which run across a page or column break; these were checked by eye and are verbatim. D-01's numbers were checked by hand. Locations were checked for the headline and Major claims. The new E-03 text (first sentence of the Table 1 caption) matches.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Sec. 4.2 describes the Hall-probe calibration and interpolation | yes: no value of H or B appears | none | — |
| B-03 | Sec. 4.3 gives two procedures; data are available on request | yes | none | — |
| B-04 | "System-induced" means only the magnet–magnet attraction, which Sec. 4.3 removes | partly: Sec. 4.3 counts a specimen-dependent part in the pull-force, given only as an unreported minimum; Sec. 6 says the contributions are not separable | none | — |
| C-03 | The paper calls the curves estimates and the scenarios illustrative (Sec. 5) | yes: the abstract says "reconstructs", and no fixed-gap test supports even the estimate's accuracy | none | — |
| D-02 | −0.11 is what Fig. 5d shows | yes: Figs. 3–4 give −0.117 and no passage explains the difference | none | — |
| D-03 | Both figure sets give the same ordering | yes: the sizes differ by about 1.7 times | none | — |
| D-04 | Equal shim totals cancel the baseline, and the b runs show the same sign at 2.5 mm | the cancellation was; the b pair was not | answered with evidence: b pair added; still one specimen, one run each, and a body force is not excluded | — |
| D-05 | A rise of 60% or more is far larger than a likely baseline error | yes: the baseline is not shown and grows along the same stroke | none | — |
| E-03 | A typo or unit slip in the table or in Eq. 1 | yes: the printed pair and equation still fail, and no common stress measure repairs it | registry text changed (see 6) | — |
| E-04 | One misprinted coefficient in row 4 | yes, noted as an alternative | none | — |
| E-05 | Curves differ, so parameters must differ | yes: size of the sensitivity is not established | none | — |
| E-08 | Figs. 3–4 alone show curves that differ between field histories | yes: the paper draws it from the calibration, and the raw difference includes system forces (B-04) | none | — |
| F-01 | "Can influence" needs one demonstration; loads are ordered by gap in both series | largely: one specimen, no repeats, size tied to an unshown correction; the narrower form stands | none | — |
| F-03 | The large magnet force and the gap dependence show circuit effects | yes: contributions are not separated and no gradient is quantified | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 quoted "C1 and C2 are identical across all cases" but judged the values; the quoted sentence itself is not contradicted by the data | Claim text replaced by the caption sentence saying C1–C4 come from calibrating Eq. 1 on these data, judged for C1, C2 | registry, group_E, claims.json | E-03 | no |
| 2 | C-001 listed Dorfmann alone | Ogden added | citations.json, synthesis | E-01, E-02 | no |
| 3 | C-005 recorded as unreadable; an abstract is available | read; access abstract, confirmed; F-05 reasoning updated | citations.json, group_F, ref_19, synthesis | F-05 | no |
| 4 | D-04 and I-4 missed the second centred/offset pair (b runs) | added | group_D, group_F, synthesis | D-04, F-01 | no |
| 5 | Specimen mass given as about 15 g | about 20 g | group_A | A-05 | no |
| 6 | Record-only reference corrections not marked in the synthesis | marked unverified | synthesis, 01 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-001 is now cited with both authors).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (what [23] is about, from its title; part of E-01); C-007 (that Dorfmann and Ogden's Acta Mechanica paper is relevant and uncited); C-010, C-012, C-013, C-015 (probable correct records for [13], [16], [17], [24]). No Critical or Major finding or Contradicted verdict rests on any of them.
