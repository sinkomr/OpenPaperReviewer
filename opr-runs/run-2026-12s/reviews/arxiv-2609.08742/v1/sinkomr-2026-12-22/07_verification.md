# Verification log

Done in a fresh context: yes
Web access: yes (limited: zenodo.org and digital.csic.es were refused by the network settings)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Schulz et al., Nature Physics 2015 | metadata | could not open (record only) | — | kept as a record-based note on ref. [4] |
| C-014 | Palmgren et al. 2006 | metadata | could not open | — | F-05 stays Cannot Evaluate; D-06 confidence stays Low |

Valid: C-001, C-002, C-004, C-006 (quotations matched in the locally held texts); C-003, C-005 (abstracts re-read through OpenAlex); C-008, C-016, C-017 (recorded quotation judged against the statement; not reopened) (9 sources). The record lookup on `citations.json` matched all 11 entries. Crossref showed no update notice for ten of them; the lookup for C-013 was rate-limited.

C-003 is valid for what the abstract says, but it did not carry the Contradicted verdict placed on it (see §6). The full texts of [43] and [44] were not accessible.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-06 | unit cell 1.77 nm² | 1.771 nm² | (√3/2) × 1.43² | yes |
| F-06 | 1.76 nm² is "a different, undefined convention" | 1.767 nm² | π × (1.5/2)², with the 1.5 nm diameter in [35] | no; corrected |
| D-05, D-04 | 200 °C in both cited studies | 200 °C | CoPc Sec. 2; CuPc methods | yes |
| D-02 | about 50 % changed | 50 % | SI Sec. 6 text | yes |
| G-04 | 180 meV | 180 meV (PBE; 240 meV HSE) | CuPc results | yes |
| Minor list (Fig. 4a) | tick "1.5" should be 1.0 | 1.0 V | ticks 0.0, 0.5 and "1.5" are equally spaced on the rendered page | yes |

No Critical finding exists. No Major finding rests on a value read off a figure.

## 3. Quotations

All 42 claim texts were matched against `paper_raw.txt`: 27 exact, 14 as words only (symbols and numbers lost in extraction), 1 not found. F-04 was checked by hand: it is verbatim, and the mismatch is the line-break hyphen in "Self-metalation". The G-04 quotation is in the abstract only; its location had also named Sec. 5, which words the point differently.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis appendix was updated to match. The record paragraph of `01_checklist_and_references.md` contradicted the lookup output and was rewritten.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Molecules are intact after 300 K deposition and about half are not after ≈50 °C, so the onset is bracketed | yes: changed appearance is not shown to be decomposition | none (Major) | — |
| D-05 | The comparison holds with 200 °C in place of 250 °C | no | severity lowered to Minor | Abstract and Sec. 3.2: change at ≈50 °C is far below the growth temperature (D-04), so every conclusion stands after correcting the value |
| E-01 | The claim is a non-observation, and Sec. 3.3 states the STM/AFM limit | no | verdict raised to Supported (a headline claim cannot be Partially Supported and Minor) | Sec. 3.3: "no evidence of self-metalation is found", with the limit and a thermal argument; the wording asserts no absence |
| G-01 | Films grown per [37] have optimized surfaces and give the same site | partly | answered in the block (Major) | — |
| G-02 | The sentence is hedged and the chemistry is declared open | no | severity lowered to Minor | Sec. 4, p. 13 "appears directly connected"; p. 14 "the specific chemistry involved remains open". Sec. 5 does not repeat the bond mechanism; the headline conclusion is judged under G-01 |
| G-03 | H2Pc is the direct test of whether a metal is necessary | no; "two metals" was not the right objection | reasoning corrected, blocked-by G-01 (Major) | — |
| G-04 | Sec. 5 limits the role to CoPc; the CuPc barrier explanation is itself metal-dependent | partly | answered in the block (Major, by the headline rule: only the narrower form stands) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 Contradicted on an abstract that gives no onset temperature | Cannot Evaluate | group_F, ref_43, citations, synthesis | F-02 | Contradicted → Cannot Evaluate |
| 2 | E-01 judged a claim of absence the paper did not word | Supported | group_E, synthesis, 05 | E-01 | Partially Supported (Major) → Supported |
| 3 | D-05 severity failed the Major test | Minor; supplementary files noted as unread | group_D, ref_35, ref_36, synthesis | D-05 | severity only |
| 4 | G-02 severity ignored the paper's own caveat | Minor | group_G, synthesis | G-02 | severity only |
| 5 | F-06 overlooked that a 1.5 nm disc gives the stated area | Supported | group_F, synthesis | F-06 | Partially Supported → Supported |
| 6 | F-01 narrower statement did not differ from the claim | Supported | group_F, synthesis | F-01 | Partially Supported → Supported |
| 7 | C-02 Unsupported at High confidence, though static imaging at 300 K is shown | Partially Supported, Medium | group_C, synthesis | C-02 | Unsupported → Partially Supported |
| 8 | G-03 reasoning rested on the number of metals | Rests on the G-01 comparison | group_G, synthesis | G-03 | no |
| 9 | G-04 omitted that the CuPc barrier argument is tied to bond strength; wrong location | Added; location corrected | group_G, ref_36, registry, synthesis | G-04 | no |
| 10 | Record-check paragraph overstated what had matched | Rewritten after repeating the lookups for [9], [12], [13], [22], [33], [34], [46], [47] | 01 | — | no |
| 11 | Limits section implied some references were not used at all and omitted unread supplements | Reworded | synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (venue of ref. [4] is Nature Physics; record only); C-014 (ref. [24], on which F-05 and part of D-06 depend).
