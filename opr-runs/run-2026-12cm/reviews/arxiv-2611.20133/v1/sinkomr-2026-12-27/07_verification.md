# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the session network)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Makuła et al. 2018 | metadata | could not open | — | kept in Phase 5 only, marked unverified; no finding rests on it |
| C-009 | Knee et al. 2004 | metadata | could not open | — | kept; no negative verdict rests on it |
| C-010 | Ackerman 1991 | metadata | could not open | — | kept; no verdict rests on it |
| C-011 | Hancock et al. 2012 | metadata | could not open | — | kept; no verdict rests on it |
| C-013 | Tsujimoto et al. 2022 (paper ref. [34]) | metadata | could not open | — | record and correction notice only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-012 (8 sources). All 13 records match in `verify_citations.py`; the only notice is the correction on C-013.

C-012 and C-013 were added to the table in this phase: Phase 1 made statements about them without an entry.

Checked in the text of C-001: TN about 545 K, difficulty of fixing TN from magnetisation, defect-spin rise, 9.1(8) degrees, 1-10 mm crystals, single-cell exfoliation with 1.2-1.3 nm steps, air sensitivity, no Neel temperature measured for Ca3Fe2O5Cl2. In C-002: the 735 and 660 K values. In C-003: 115 K, 550 K, 600 ± 50 K.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06 gaps | 1.91, 2.25, 2.48 A | 1.914, 2.246, 2.483 A | c/2 - 2(Fe-O1 + Fe-X): 10.692-8.778; 11.900-9.654; 12.713-10.230 | yes |
| I-4 chi from M(H), 400 K | 2.68, 2.68, 2.30 x10^-3 | same | M x 2 x 5585 / 70000, M = 1.68, 1.68, 1.44 x10^-2 | yes |
| C-06 powder mismatch | 25%, 21% | 24.5%, 21.2% | 1 - 2.68/3.55; 1 - 2.30/2.92 | yes |
| Topic 3 crystal/powder | -42%, +35% | -42%, +35% | 2.05/3.55; 3.93/2.92 | yes |
| I-5 AFM step | 3.75 ± 0.15 nm | about 3.77 nm | dashed lines 162 px apart at 43 px/nm | yes |
| C-03 | about 12 K | 12 K | 545 - 533 | yes |
| E-01 order of magnitude | about 10^4 K for S = 5/2 vectors | about 10^4 K | S(S+1)(J1 + 4 J2)/3k, about 0.9 eV | yes |
| E-02 | 4-8% high | 3.9-7.6% | 624/580, 554/533, 569/540 | yes |
| E-03 | about 10% | -9% (J1, F), +12% (J2, F) | Table 2 | yes, approximately |
| D-01 | Br below 2 eV "by two of three" | by all three | 1.78, 1.98, 1.95 eV | no, corrected |
| D-03 | 0.09, 0.02, 0.03 eV | same | direct Tauc minus DASF | yes |

## 3. Quotations

All 37 claim texts were matched against `raw.txt`: 34 exact, 1 as words only (F-02), 2 not found (C-04, C-10). All three were checked by hand and are verbatim; line-break hyphenation, a page number and symbols defeat the match. Source quotations in the Phase 4 files used by Major findings were compared with the downloaded texts and the OpenAlex abstracts.

## 4. Consistency

No differences after `claims.json` was built from the blocks. The synthesis table was updated for C-06 (severity) and E-04 (confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Halides prefer the apical site; XRD fits are good | partly | none: O/F content still unmeasured | — |
| B-02 | AFM steps carry offsets; the label is "approximately 3 nm", near c | yes | none: the Conclusion's one-cell flakes still need an internal step | — |
| C-01 | Neutrons (Br), Mössbauer (Cl), minima for all | yes | none: F still lacks an order probe | — |
| C-02 | A minimum near 580 K like those that match Cl | yes | none | — |
| C-04 | Cl structure known from [29, 30] | yes | none: nothing for F | — |
| C-05 | Minima agree with Mössbauer for Cl and neutrons bracket Br | partly | answered with evidence; Major kept because the F value rests only on this criterion | — |
| C-06 | "Similar characteristics" means feature temperatures | no | severity lowered Major to Minor | Fig. 3b,g and 3c,h (same feature temperatures); Fig. 3i and Fig. 4 (independent support for Cl and Br), so no TN conclusion depends on the magnitudes; F data agree between Fig. 3a and 3d |
| E-04 | "Could persist"; method is in SI Note 4 | partly | Major kept; confidence High to Medium | — |
| F-01 | The body restricts the claim to vdW materials (Sec. II.C p. 7) | yes | none: abstract ignores the restriction and the value depends on C-02 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Br gap said to be below 2 eV by two of three analyses | by all three | group_D | D-01 | no |
| 2 | C-06 rated above what its own effect supports | Major to Minor, defence added | group_C, synthesis | C-06 | no |
| 3 | E-04 confidence High although the method note was not seen | Medium, defence added | group_E, synthesis | E-04 | no |
| 4 | C-05 did not state the independent support for Cl and Br | added, with the C-001 remark on magnetisation | group_C, synthesis | C-05 | no |
| 5 | Anisotropy argument in C-06 loosely worded | reworded | group_C | C-06 | no |
| 6 | Swap of bulk Cl and Br computed TN in the paper's text not noted | added | group_E, synthesis | E-05 | no |
| 7 | Two sources without table entries; C-008 not marked unverified | C-012, C-013 added; C-008 marked | 01, 05, synthesis, citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Phase 5 note on optical-analysis practice); C-009 (what Knee et al. report, C-04 and C-08 context); C-010 (the paper's exclusion of c-axis spins, C-08); C-011 (fluorination route); C-013 (correction notice on the paper's ref. [34]). No Critical or Major finding rests on any of them.
