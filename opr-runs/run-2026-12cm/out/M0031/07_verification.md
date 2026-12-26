# Verification log

Done in a fresh context: yes
Web access: yes (limited: several repository hosts blocked by network settings)

## 1. Sources

Records checked with `verify_citations.py`: 9 match; C-010 has no identifier.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Carley et al. 1997 | abstract | could not open (abstract gives no shift sign) | — | stays unverified; B-03 stays Cannot Evaluate |
| C-010 | Harms thesis 2008 | none | could not open | — | stays unverified |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources).

- C-001, C-005, C-006 had been marked full_text after partial reading. The extracted text of the arXiv versions was read in full in this phase, so the level stands.
- C-002, C-004, C-007, C-008 and C-003 abstracts were fetched again from OpenAlex.
- C-009: the 0.88 eV sentence is in the abstract. The full text could not be opened (publisher HTTP 503; repository copies blocked). The review's wording "neutral single-layer gold" went beyond the abstract and was changed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | cell volume 82.3 Å³ | 82.34 | (√3/2)·4.805²·4.118 | yes |
| D-04, I-1 | even electron count, 24 | 24 | 2 + 2×11, one formula unit per cell | yes |
| D-04, E-01, I-1 | ne − nh = 0.11 per f.u. | 0.107 | 1.3×10²¹ cm⁻³ × 82.34 Å³ | yes |
| D-04 | n = p gives linear ρyx | linear | two-band Drude: ρyx = ±B(µh − µe)/[ne(µe + µh)] | yes, for constant mobilities |
| D-04 | model ρ(0) = 1.19 µΩ cm | 1.193 | 1/[e(neµe + nhµh)] | yes |
| D-04 (read from Fig. 4a) | data ρ(0) ≈ 1.08 | ≈1.08; drawn fit ≈1.17 | figure re-rendered | yes |
| D-02, D-03 | ρxx(14 T) ≈ 3.15, ρyx ≈ 1.7 µΩ cm | model 3.21, 1.69 | two-band model at 14 T with fitted values | consistent |
| D-06 | n/p ≈ 1.74 | 1.74 | 30/17.2 | yes |
| D-02 | MR ≈ 190% | 192% | (3.15 − 1.08)/1.08 | yes |
| I-3, C-08 (read from Fig. 3b) | loop 0.3-0.4 eV below E_F | crossings ≈10.75-10.85, E_F ≈11.15 | figure re-rendered | yes, on the plotted A-L and H-A lines |
| C-02 | S9, S10 contain no density of states | confirmed | pages viewed | yes |

## 3. Quotations

All 37 claim texts were compared with the paper's text by `build_claims.py`: 28 exact, 3 as words only, 6 not found. After ignoring hyphenation, spacing and symbols, all match except C-04, C-10 (lost π), D-04 (lost symbols) and D-05 (page break inside the sentence). These four read correctly against the passages at their stated locations. No claim text was changed.

## 4. Consistency

No verdict or severity differed between blocks, synthesis and `claims.json`. The synthesis headline table agrees with the verdicts (B-06, E-01, E-03 "established in part"; the other eight "established").

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (I-1) | Only qualitative consistency is claimed; the two-carrier model is stated to be a minimal phenomenological description (pp. 7-8). Compensation is a statement about pockets, not effective fit values; off-stoichiometry or anisotropic scattering could explain the curvature. | partly | answered with evidence; Major kept; confidence High → Medium. The caveat covers D-04 (Minor) but leaves the abstract's agreement with the calculation without any compared quantity, so the claim holds only in the narrower word "qualitatively". The electron-count argument survives spin-orbit coupling and any band shape, and fails only with doping or off-stoichiometry, which the review states. | — |
| B-06 (I-2) | The body says only "compatible" (p. 5); DFT alone carries "substantial charge transfer"; the Ba Auger parameter also points to cationic Ba (SI p. 10). The conclusion therefore stands. | Auger argument was missing | answered with evidence; Major kept, confidence Medium. The abstract gives XPS a supporting role that the Au 4f sign cannot carry, and the SI says the Auger value is ambiguous. Under the rubric's headline rule a narrower form standing is Major. An expert could reasonably rate this Minor, since the transfer itself is not in doubt. | — |
| E-03 (I-3) | BaAu2 is offered as an example; charge transfer stabilizes the net and the gapped loop forms a Fermi-surface sheet (C-12); substitution is proposed for later (p. 8). | partly | answered with evidence; Major kept (the word "demonstrate" and the general "noble-metal networks" go beyond one calculation); confidence High → Medium | — |

No severity was lowered or raised.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Goldene called "neutral"; cause and reference level of its shift unknown | Reworded to gold with no electropositive partner; abstract-only access stated | group_B.md, 06_synthesis.md | B-06 | no |
| 2 | B-06 omitted the paper's Ba Auger parameter evidence | Added and answered | group_B.md, 06_synthesis.md | B-06 | no |
| 3 | C-10 leaned on the inversion-parity analogy and missed the reflection-operator phase term in the paper's own ref. [32] | Added | group_C.md, ref_32.md, citations.json, 06_synthesis.md | C-10 | no |
| 4 | Compensation argument did not state its model assumption or its independence of spin-orbit coupling; alternatives incomplete | Added constant-mobility assumption, anisotropic scattering, the paper's caveat | group_D.md, group_E.md, 06_synthesis.md | D-04, E-01 | no |
| 5 | C-001 quotation concerned GW corrections more than orbital character; C-004 quotation did not show "good agreement" | Quotations replaced | citations.json, ref_9.md | C-03, B-04 | no |
| 6 | ref_14 listed the paper's use as "goldene has been reported" and marked it B-06; open-copy search not logged | Corrected and logged | ref_14.md | B-06 | no |
| 7 | Reading extent of C-001, C-005, C-006 | Read in full; notes updated | citations.json, ref_9/32/34.md, 06_synthesis.md | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 (Carley 1997): the sign of earlier Au 4f shifts attributed to ref. [24] (B-03, Cannot Evaluate).
- C-010 (Harms thesis): lattice constants and earlier electronic structure (A-03, E-02 background; no finding rests on it).
- Table S1 experimental values (ref. [25], read as abstract only) are not checked; B-04's comparison takes them as the paper quotes them.
