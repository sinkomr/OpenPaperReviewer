# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open. `verify_citations.py`: 13 records match, no notices reported.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (13 sources). The texts downloaded in this run were searched for the statements attached to them; C-009 is the published version, the others arXiv versions. The recorded quotations were matched against those texts (C-006 by hand, because the two-column layout splits it). C-012's quotation was replaced with the sentence that the E-07 and E-09 findings rest on (the gap must vanish at a topological transition); C-001's was completed to the end of its sentence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-09, I-4 | decoupled layers give 1, 0, 1 | 1, 0, 1 | N × 1 mod 2 for N = 1, 2, 3; Z2 adds mod 2 over decoupled insulating layers | yes; wording "parity addition" replaced, since the multilayers lack inversion symmetry |
| B-03 | gap 0.06 ± 0.02 eV | 0.06 | −0.03 − (−0.09) eV | yes |
| C-01 | offset about 0.12 eV, twice the gap | 0.12; 2.2 | −0.42 − (−0.54); 0.12 / 0.055 | yes |
| C-04 | shift about 30 meV | 30 meV | −0.06 − (−0.09) eV | yes |
| D-02, D-03 | 8.6, 25.9 meV; 6.4, 2.1 | same | 0.08617 meV/K × 100, 300 K; 55 / each | yes |
| Fig. 4 readings | about 55, 31, 0 meV | about 55, 31, 0 | pixel scale of the 0–80 meV axis | yes |

Figure values behind Major findings were looked at again at 600 dpi: no conduction-band intensity in Fig. 2(a) apart from the overlay, none in Fig. 1(e), and the flat line near E_F in all three panels of Fig. 2(b).

## 3. Quotations

All 42 claim texts were matched against the paper's text: 35 exact, 3 as words only (C-01, D-04, F-01), 4 not found by the script (A-01, A-02, B-04, E-09). The four were checked by hand and differ only by hyphenation at line breaks ("bilayer-/graphene", "high-/energy", "self-/doping", "coupling-/induced"). Quotations from the paper in the blocks and synthesis behind Major findings were compared with the text and found verbatim.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the registry and blocks with 0 problems. Synthesis Appendix A was updated for the three severity changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The new bilayer band and the agreement with calculation identify the layer number (p. 5) | partly, in A-01 | none; the trilayer label still has no support | — |
| B-02 | Published work sees the pocket; the Fig. 2(a) overlay shows where to look | yes | answered with evidence (Fig. 1(e) also shows no pocket) | — |
| B-03 | 55 meV agrees with earlier MBE work within its error | yes | none | — |
| C-05 | The fits may be in the supplement; other studies were at higher temperature | no | answered: both points added to C-05 and I-1; the main text cites no supplement for the fits | — |
| C-06 | Conduction band hidden by background (p. 5); exfoliated trilayers are metallic | yes | none | — |
| C-07 | "Bulklike" means the gap has closed; nothing else rests on it | no | severity lowered, Major to Minor | Abstract and conclusion (p. 7) do not use it; p. 7 and Fig. 4 treat the trilayer as a distinct phase. Rewording leaves every conclusion as written |
| C-11 | Valence-band evolution is shown directly | yes | none | — |
| E-07 | WCC calculation over the zone; Fig. 4 says "local direct gap"; p. 7 says it rests on calculation | partly | answered in E-07; summary no longer says "from one functional", since the functional of the trilayer Z2 is not stated | — |
| E-08 | p. 7 says "expected to oscillate" | yes | none: the abstract says "shown" | — |
| E-09 | Coupling produces the band insulator and semimetal phases; the clause is only an explanation, and the paper's conclusion says merely that phases are related to band changes | partly | severity lowered, Critical to Major; headline flag changed from yes to no in the registry and block. Verdict stays Unsupported | p. 7, conclusion: "intimately related to the changes in the electronic bands"; p. 7 results argue the alternation from edge states, not coupling. No result, figure or conclusion builds on the abstract's clause, so it is not a headline claim, and the weaker statement stands |
| E-10 | p. 7 presents the continuation as an expectation; Fig. 4 has no gap marker at N = 4 | no | severity lowered, Major to Minor | p. 7: "is expected to oscillate". The abstract's extrapolation is carried by E-08; marking the label as expected leaves every conclusion as written |
| F-03 | Refs. [29,33] are cited on p. 7 and the introduction treats it as known | yes | none: the abstract gives it among the paper's results | — |
| F-04 | The abstract says the topology comes from calculation | partly | none: the trilayer condition (E-07) and the unanalysed "how" (E-09) still narrow it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-09 rated Critical as a headline claim | Not headline; Major | registry, group E, extraction note, synthesis, methods, claims.json | E-09 | no (severity) |
| 2 | C-07 and E-10 rated Major | Minor | groups C and E, synthesis, claims.json | C-07, E-10 | no (severity) |
| 3 | Cucchi's bilayer data called "similar temperature"; the paper measured at 10 K, they at 30–40 K, above the reported metallic onset near 20 K; Jing at 44 K and higher | Stated | group C, ref_35, ref_36, synthesis | C-05 | no |
| 4 | Synthesis said the one- and two-layer films are described as "gapped or barely doped"; the paper calls the monolayer metallic from n-doping | "where the valence bands stop below E_F" | synthesis | C-06 | no |
| 5 | EDC fits said to appear nowhere, without noting the unseen supplement | Caveat added | group C, synthesis | C-05 | no |
| 6 | E-07 summary attributed the trilayer Z2 to one functional | Reworded; the defence passage added | group E | E-07 | no |
| 7 | "Parity" wording in E-04 and E-09; C-10 literature line overstated ("structural sensitivity") | Reworded | groups C, E, synthesis | E-04, E-09, C-10 | no |
| 8 | Citation verification recorded as partial although every source relied on was opened | all | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's background references and [39-41] were not opened; no finding or verdict rests on them.
