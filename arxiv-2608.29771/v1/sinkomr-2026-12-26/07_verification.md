# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Potočnik et al. (2024), the paper's ref. [39] | metadata | could not open | none | stays unverified; the Phase 4 search for an open copy is logged; no verdict rests on its content |
| C-012 | Poddar et al. (2024), the paper's ref. [40] | metadata | could not open | none | as C-011 |
| C-013 | Ohtomo and Hwang erratum (2006) | metadata | could not open (not attempted beyond the record) | none | entry added: it was cited in Phase 1 without one; no statement rests on its content |

Valid: C-001 to C-010 (10 sources). `verify_citations.py`: all 13 records match. Quotations for C-001, C-002, C-004, C-007 to C-010 were matched against OpenAlex abstracts fetched in this phase; C-003, C-005 and C-006 against the downloaded arXiv texts, together with the statements attached to them (Ti/Al recipe, contact resistance below 500 Ω, critical field 150 ± 10 mT, small hysteresis field scales).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, α | 1.69e-7 H/m, 0.134 µ0 | same | 0.098 / 5.8e5; divided by 4πe-7 | yes |
| D-03, D-04, I-2 | 2.66e5 A/m | 2.66e5 | 0.045 / 1.69e-7 | yes |
| D-04, I-2 | 5.2e5 and 4.9e5 A/m; about half | 5.21e5, 4.90e5; 0.51 | 58.57 × 8900; 55.1 × 8900; 2.66/5.21 | yes |
| D-04 | 3.6e4 A/m | 3.58e4 | 0.045 / 4πe-7 | yes |
| D-01, E-05 | 0.10-0.13 µ0 | 0.095-0.126 | (2/π) arctan(120/800 and 120/600) | yes |
| E-05, I-5 | αx ≈ 0.46 µ0, over three times αz | 0.44-0.46; 3.3-3.5 | 0.33 or 0.35 T / (4πe-7 × 6e5); / 0.134 | yes |
| C-03 | 0.12/0.11, 1.1/0.055, 0.55/0.30 kΩ | same | Fig. 1e ranges against Fig. 1d steps | yes |
| E-01 | ratio 3-4 | 3.5-3.9 | 130/37; 82/21 | yes |
| F-02 | 9.1, 7.8, 2.3 µV; x 8.3-9.1; y 6.6-7.1; z 1.3-4.2 | y is 6.6-7.8 | Ic × Rn at the five gate voltages | no, y range corrected |

## 3. Quotations

All 37 claim texts were compared with the paper by `build_claims.py` and by a letters-only match page by page. B-03, E-01, F-02, F-04 and C-06 match by letters and pages; the script's misses come from symbols and line breaks. D-04 and F-01 run across a page break with figure text between; both were read by hand and are verbatim. D-04's location was "p. 3" and is now "pp. 3-4". The review placed the 120 nm normal-incidence Ni deposition on p. 7; it is on p. 8. No other quotation from the paper in the Major findings was wrong. C-06, a Cosmetic finding, was checked by eye against the caption.

## 4. Consistency

No verdict, severity or confidence differed between the blocks and the synthesis table before the changes below. `claims.json` was built from the registry and blocks by script. A stray token "APPA" in the synthesis was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The Methods disclose Ti, a usual contact layer; the electrodes are still ferromagnetic | yes, A-01 and I-1: abstract and conclusion say nickel contacts and the thickness is not given | none (stays Major) | — |
| A-02 | STO is insulating, so conduction must come from the milled sides | partly; the block allows conduction from the side and faults the metal and characterization | none (stays Major, with A-01) | — |
| D-04 | Films can have a lower moment than bulk, as refs. 39, 40 say | yes: those refs are unread, and agreement in value does not show remanent saturation (the paper's own p. 5 doubts out-of-plane remanence) | none (stays Major) | — |
| D-05 | p. 5 and the Conclusion already call it an effective magnetization | no: the review said the Conclusion dropped the qualifier, which is wrong | statement corrected; confidence High to Medium; Major kept because the abstract and Introduction claim the magnetization itself and no independent check exists | — |
| D-07 | A single field, Bz − αMz, accounts for sign, size and history | yes; but the block used the z/in-plane current ratio as proof of incomplete nulling, which E-02 rejects as evidence | wording changed to the paper's own reading; confidence High to Medium; Major kept | — |
| E-03 | The claim compares upward sweeps of Bz and By, which Figs. 2 and 5 show; an asymmetric By response implies a magnetized state, so the reverse sweep mirrors it | no | severity Major to Minor; confidence High to Medium | p. 5 ("the dependence of the compensation field on the sweep direction") with the arrows of Fig. 5a-c: the shifts and their signs are measured for one common direction. The missing reverse sweep is a caveat; the statement stands |
| E-04 | p. 6 attributes the unseen crossings to inhomogeneity; regime 2's middle crossing lies near the coercive field | no: the block missed that attribution and offered a coercive-field reading as a separate alternative | block and I-4 rewritten around the bound Bcomp ≤ αMs; Major kept | — |
| E-05 | Fig. 5e is used only for signs (p. 6), which hold | partly | answered: the By offsets need a stray field of at least their size; equality of αx and αz in any y-uniform cross-section added; Major kept | — |
| E-08 | Shape anisotropy is textbook and x and y differ within one geometry | partly; "in-plane hysteresis is not shown" was too strong | reworded; confidence High to Medium; Major kept (the Introduction says "we demonstrate") | — |
| F-06 | The abstract only offers a platform for future studies, and the Outlook lists open requirements | yes: the Outlook does not address the Ti interlayer or show any spin signal | none (stays Major) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ni deposition located on p. 7 | pp. 7-8 | 00, group_A, group_F, 05, 06 | A-01, A-02, A-03, F-06 | no |
| 2 | D-04 location p. 3 | pp. 3-4 | 02, group_D | D-04 | no |
| 3 | "abstract and conclusion" drop the effective-magnetization caveat | the Conclusion keeps it | group_D, 06 | D-05 | no; confidence lowered |
| 4 | z/in-plane current ratio stated as proof of non-uniform nulling | attributed to the paper's reading | group_D, 06 | D-07 | no; confidence lowered |
| 5 | E-03 rated Major | Minor, with the reason above; moved from I-4 to section 4 and added to section 2 | group_E, 06 | E-03 | severity |
| 6 | E-04 reasoning and summary | rewritten | group_E, 06 | E-04 | no |
| 7 | E-05 did not answer the signs-only reply | answered | group_E, 05, 06 | E-05 | no |
| 8 | E-08 overstated what is not shown | reworded | group_E, 06 | E-08 | no; confidence lowered |
| 9 | F-02 y range 6.6-7.1 µV; z "matches only at one gate voltage" | 6.6-7.8 µV; "roughly matches" | group_F | F-02 | no |
| 10 | F-06 stated prior spin injection without a source | attributed to the paper's refs. 11, 23, 24, not opened | group_F | F-06 | no |
| 11 | Erratum cited without a citations entry | C-013 added | citations.json, 01, 06 | none | no |
| 12 | Stray token in the synthesis | removed | 06 | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012 (the paper's thin-film nickel magnetization range; D-04 rests on the bulk values C-001 and C-002 and on the paper itself, not on these); C-013 (only the statement that an erratum to ref. [14] exists, confirmed as a record).
