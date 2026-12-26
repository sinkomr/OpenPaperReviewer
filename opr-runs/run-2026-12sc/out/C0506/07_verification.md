# Verification log

Done in a fresh context: yes (a separate agent given the phase files, the paper and the sources, not the reasoning)
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`. The sources behind Critical and Major findings (C-001, C-002, C-003, C-004, C-007, C-011) were reopened as saved text and their quotations matched. The other quotations were matched against the saved copies. C-012 and C-013 were not reopened: their records were confirmed by lookup and their recorded quotations are abstract sentences.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Kalboussi et al. 2024 (arXiv:2402.04137v1) | full_text | error | unsupported | patched: "native oxide dissolves at 650 °C" became "Nb2O5 is removed and 1.5–2 nm of suboxide remains" (I-3, F-06, F-09); argument survives; status corrected |
| C-014 | Chattaraj et al., Vacuum (ref. [23]) | metadata | could not open | — | stays unverified; nothing Critical or Major rests on it |
| C-015 | Naito and Matsui 1984 (ref. [27]) | metadata | could not open | — | stays unverified; C-04 rests on C-009 |

Valid: C-001, C-003 to C-013 (12 sources). C-001 has a published corrigendum (doi:10.1088/1361-6668/adbce1; Crossref record read): it re-evaluates oxygen depth profiles and says the conclusions stand. Four arXiv references lacked a year, which made the record lookup report a mismatch; years were added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-4, F-07 | 2.25×10⁻⁸ mol O/cm² | 2.25×10⁻⁸ | 5 × 4.6 × 2.6×10⁻⁷ / 265.8 | yes |
| I-4, F-07 | 2.3 at.% of 108 nm Nb | 2.26 % (O per Nb) | Nb: 8.57 × 108×10⁻⁷ / 92.9 = 9.96×10⁻⁷ mol/cm² | yes |
| Topic 4 | NbO alternative 1.7 at.% | 1.75 % | 7.3 × 2.6×10⁻⁷ / 108.9 / 9.96×10⁻⁷ | yes |
| I-4, F-07 | D ≈ 6×10⁻⁸ cm²/s, √(4Dt) ≈ 0.4 mm | 5.7×10⁻⁸; 0.40 mm | 0.075·exp(−119900/(8.314×1023)); t = 7200 s | yes |
| I-4, F-07 | about 2 K; at most about 5 % | 2.0 K; 4.9 % | 0.9 × 2.26; (0.1/0.9)/2.26 | yes |
| I-2, F-01, F-03 | 0.501, 0.481, 0.398, 0.246, 0.123 | same | sums of Tables S2 and S4 | yes |
| I-1, F-02, C-08 | 0.253 vs 0.260; factors 5.8, 2.3 | same; 5.75, 2.27 | Table S4: .253/.044, .338/.149 | yes |
| C-06 | Nb4+/Nb5+ 0.28 to 0.64 | 0.285, 0.640 | .074/.260, .162/.253 | yes |
| I-5, E-05 | about 18 independent points | 18.3 | 2 × 11.5 × 2.5 / π | yes (see below) |
| E-02 | fcc a ≈ 4.23 Å; bcc Nb lines | 36.8, 42.8, 62.1, 74.4, 78.3°; 38.6, 55.7, 69.8, 82.7° | Bragg, λ = 1.5418 Å | yes |
| A-04 | RRR about 66 and 63 | 65.8, 62.9 | 0.77/0.0117, 0.66/0.0105 | yes |
| D-02 | adhesion 0.3–3.5 J/m² | source text: nearly zero to 3.6 | Hemmingson and Campbell, Table 1 and text | reworded |

The tabulated Nind of 29.52 would follow from an R window about 4 Å wide (2 × 11.5 × 4 / π = 29.3), so the windows or the count may be misstated; this was added to I-5. The "+2" form of the count is standard practice from recollection, not from C-011.

Figure values checked at 300 dpi: Fig. 2b,d (O peak present, then absent), Fig. 3 (component colours and trends), Fig. S1c (reference lines).

## 3. Quotations

All 44 claim texts were matched with `build_claims.py --paper`: 41 exact, 3 as words only (B-04, C-04, E-02, checked by eye against the text: verbatim), 0 not found. Locations were checked page by page with `pdftotext`: most page numbers in the registry and blocks were one page low (printed page numbers), for example A-02 to B-03 on p. 5, not p. 4, and the Introduction claims F-05 to F-07 on p. 4, not p. 3. All were corrected. Source quotations in `citations.json` match the saved copies up to line breaks and column layout.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and the built `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | Both films saw air, yet the treated one shows no O-rich EDX layer and keeps a metallic alloy at the surface | no; the text said XPS gave no sign of suppression and left EDX out | answered with evidence: one time point, no matched control, 15–20 at.% O background; wording of I-1 softened; Critical kept | — |
| F-03 (Critical) | Aqua regia resistance and alloy formation show stability | yes, in I-1 and B-02 | none | — |
| B-02 (Major) | The observation is incidental and alloying is shown otherwise | yes: it is the only direct support offered for chemical stability | none | — |
| F-01 (Major) | The paper itself says the oxides are only partially reduced (p. 8) | no | answered: abstract and conclusions drop the qualifier, so the caveat rule does not lower it | — |
| F-07 (Major) | The claim says oxygen moves into the Nb film, not that it dissolves; Nb2+ moves inward | partly | answered in F-07 and I-4: oxide inside the film is compatible with the wording but not located | — |
| F-08 (Major) | The caption describes the annealed state; oxides could have regrown in air | yes, in F-08 | none: Tc excludes most dissolution either way | — |
| F-09 (Major) | DFT shows no dispersion without Pt; annealed oxide regrows anyway | no | answered with evidence: a measured vacuum reduction (C-001) shows the control is needed; regrowth after treatment not measured | — |
| F-12 (Major) | DFT gives the alloying energy and the oxygen energetics | partly | answered: cost-neutral O motion is not a driving force | — |
| E-05 (Major) | NbPt3 fits best, NbPt is unphysical, and the paper allows a secondary NbPt2 | yes; the Nind window question added | none | — |

Severities re-rated on the rubric's tests: F-02 and F-03 are headline claims with no narrower form of stability or suppression that the data show (Critical); the other seven need narrowing or added evidence (Major). No verdict, severity or confidence changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 overstated: said the native oxide dissolves under the cap | Nb2O5 removed, 1.5–2 nm suboxide remains | 06, group_F, citations.json | F-06, F-09 | no |
| 2 | Page locations one low for most claims | corrected | 00, 01, 02, 03 (all groups), 04, 05, 06 | about 35 | no |
| 3 | I-1 said nothing gives a sign of suppression, ignoring the EDX result | EDX result stated and weighed | 06, group_F | F-02 | no |
| 4 | "Relevant work not cited" did not say the paper notes vacuum annealing and cites an earlier study by the C-001 group | §6 reworded | 06, 01 | — | no |
| 5 | C-007 described only as after 200 °C anneals | poor as deposited, more oxidation after a 200 °C air anneal | 06 | F-02 | no |
| 6 | Adhesion range and aqua regia remark presented without their basis | reworded; aqua regia remark marked as unsourced | group_B, group_D, ref_28, citations.json | D-02, B-02 | no |
| 7 | Defence-pass replies missing | added | 06, group_F | F-01, F-07, F-09, F-12 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its earlier form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref. [23]: room-temperature films are columnar; how far it anticipates the Pt encapsulation, which limits F-06 to Medium confidence) and C-015 (ref. [27]: oxygen solubility in the phase diagram; C-04 rests on C-009 instead). No Critical or Major finding or Contradicted verdict rests on either. The 0.9 K per at.% coefficient is quoted by C-003 from a measurement not opened.
