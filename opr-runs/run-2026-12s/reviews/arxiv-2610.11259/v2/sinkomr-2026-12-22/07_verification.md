# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Mizuno et al. (ref. 17) | abstract | could not open (full text) | - | stays unverified; E-08 remains Cannot Evaluate |
| C-007 | Heringhaus and Painter (ref. 29) | metadata | could not open | - | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Record lookup (`verify_citations.py`): 7 of 7 match.

Checked in this phase: C-002 (re-read; nonreciprocity, temperature and field), C-003 (table of straight-wire Ic), C-004 (abstract re-read verbatim from Crossref), C-001 and C-005 (arXiv abstract wording). C-004's recorded quotation was verbatim but did not support what it is cited for; it was replaced (correction 4).

Mentions of Silsbee's rule (D-01) and the FAIR principles (Methods, Topic 6) are marked "not opened" where they appear; no verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, synthesis | ΔIc 58 vs 125 A (530 Oe); 34 vs 83 A (550 Oe) | same | annotations of Figs. S6e,f, S7e,f | yes |
| C-03 | large branch 101/162, 68/137, 42/93 A | same within reading error | Fig. 3 re-read | yes |
| C-03, synthesis, methods | "more than a factor of two above 500 Oe" | 1.7 at 510 and 520 Oe; 2.2 at 530; 2.4 at 550 | 147/87, 141/81, 125/58, 83/34 | no (correction 2) |
| E-04 | ΔIc 141 to 87 A, 500 to 510 Oe | 140.5, 87 A | 159.5 - 19; 101 - 14 | yes |
| E-02 | η = 82% for a ratio of 10 | 81.8% | (10-1)/(10+1) | yes |
| D-01, Methods Topic 3 | max surface field 2.16 Hext; Ic0 = 64 A | 2.15-2.16; 64.0-64.2 A | `meissner_rings.py`, 8 and 9 turns | yes |
| Methods Topic 3 | one-ring check 2.01, 223 A | 2.01-2.02, 223 A | `solve` with one ring of 100 mm radius | yes |
| D-01, synthesis I-2 | no current-carrying fully screening state above about 260 Oe | zero current: 265 Oe; any current: about 328 Oe | scan of Hext with both current signs | no (correction 1) |
| C-02 | 1.2 points of η per ampere | 1.23 | 2·137/149² | yes |
| C-09 | RRR 1700; 0.06-0.12 W/cm² | 1700; 0.059-0.12 | 17/0.01; I²ρ/(Aπd) | yes |
| C-10 | rise of 60-70% | 60%, 71% | 160/100, 169/99 | yes |
| D-03 | 112 A | 112 A | 45.4 kA/m × 0.021 m / 8.5 | yes |

Method of the screening calculation: it imposes constant flux on each torus with total current I, which is the fully screening (Meissner) condition, and it reproduces the cylinder limit. It supports two statements: a fully screening wire would see about twice the applied field, and would give a zero-current Ic below the measured 84 A. It does not describe the intermediate state, so it cannot show where superconductivity is lost; a straight wire of this solder still carries 16 A at 500 Oe [C-003]. The wording was corrected to match.

## 3. Quotations

All 29 claim texts were matched against the paper text: 28 exact, 1 (D-03) as words only, which was checked by hand against the Supporting Information and is verbatim.

## 4. Consistency

`build_claims.py` found no difference between blocks, registry and `claims.json` before the changes. `claims.json` was rebuilt from them afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (was Major) | The text says the properties are "slightly different"; at the 500 Oe of the coil #2 headline, coil #3 gives 147 A and 77%; each headline value is attributed to one coil | no | severity lowered to Minor | Abstract and §4 give each value by coil; Fig. S7d reproduces the large ΔIc and high η at 500 Oe. Every conclusion stands once "all the examined fields" is narrowed to fields up to 500 Oe. The non-reproduction of 84% is stated under C-03 and I-1 |
| D-01 | §2-1 and the SI call the simulation a first approximation using normal-conduction equations; Fig. S4c shows zero field inside the wire, so the wire is not treated as transparent | partly | none: the stated caveat concerns the current distribution, not the absence of screening in Fig. S4e, and "Ic is governed by local maximum field in the inner edge" is not hedged; answered in this row | - |
| E-02 | 84% is above the 82% that a ratio of 10 gives; the self-field junctions carry µA-mA currents | yes: the margin is about 2 points with no uncertainty, the source reports more than an order of magnitude at finite field, and 79% is below it | none | - |
| E-04 | A 500 Oe magnet is ordinary; §3 names alignment and temperature as open | yes: no magnet, AC or load test | none | - |
| E-05 | "will be highly useful" is an outlook | yes: a headline outlook with no rectification test holds only as candidate status | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The screening limit of about 260 Oe was given as the limit for any current and, in the synthesis, as loss of superconductivity | 264 Oe at zero current, about 330 Oe at any current; limits of the fully screening state | group_D.md, 05_methods.md, 06_synthesis.md | D-01 | no |
| 2 | "More than a factor of two above 500 Oe" | up to 2.4; about 1.7 at 510-520 Oe; agreement at 500 Oe stated | group_C.md, 05_methods.md, 06_synthesis.md | C-03 | no |
| 3 | C-03 rated Major | Minor (defence pass); main problems renumbered I-1 to I-3; reference in section 8 updated | group_C.md, 06_synthesis.md, claims.json | C-03 | severity only |
| 4 | C-004 quotation did not support the ΔIc statement | replaced by the abstract's ΔIc and rectifier sentence | citations.json, ref_18.md | E-07 | no |
| 5 | E-02 omitted that coil #2's 79% is below 82% and that the source reports more than an order of magnitude at finite field | added | group_E.md, ref_X1.md, 06_synthesis.md | E-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the η > 50% and ΔIc < 1 A benchmark, E-08, Cannot Evaluate); C-007 (the solder resistivity quoted in §2-2; C-09 does not rest on it).
