# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the proxy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Schneider et al. 2014 | abstract | could not open (pressure figure) | — | status set to unverified; B-04 rests on the paper's S2 and Fig. S8 |
| C-011 | Pu et al. 2020 (ref. 16), was missing from the table | abstract | could not judge | — | added as unverified; not relied on |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (10 sources). C-012 (ref. 28) was cited in Phase 3 without an entry and was added. Record lookup: all DOIs match; C-009 is the handle record for a DOI with no registration, so "not found" is the expected result. It was queried again (responseCode 100, DOI link HTTP 404); the DataCite API was blocked by the proxy. Re-read in this phase: abstracts of C-001, C-002, C-004, C-005, C-010, C-011, C-012 (OpenAlex); C-003 quotation on the PubMed Central page; C-006 quotation in the Europe PMC full text. C-007 and C-008 quotations were checked against their statements and not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06 | 1.9e7 to 4.4e8 Gy/s | 1.91e7 to 4.39e8 | (1+100/238)×2.798 = 3.97 MeV cm²/g; ×1e16 e/cm²s ×1.602e-10 = 6.37e6 Gy/s per e/Å²s; ×3, ×69 | yes |
| C-02, I-1 | lag 8 s and 15 s; r 0.44, 0.98 | 8 s; best 16.5 s; r 0.44, 0.98 | pixels digitised from fig2a.png, cross-correlation 0–63 s; r = 0.95 at 8 s | partly: 15 changed to 16 |
| I-1 | 73 nm and 68 nm | 73; 34−(−34) = 68 | Figs. 4C, 2A | yes |
| B-04 | 48–126 bar | 48, 126 | 0.144/30 nm; 0.144/11.5 nm + 1 bar | yes |
| B-04 | few-bar line at 86–89° | about 87–89° | read from Fig. S8 | yes |
| B-04, I-4 | 5 µs; about 0.03 s | 5.3 µs; 0.005–0.06 s for bubble length 40–500 nm | R²/(2DL); L_b·ℓ/(DL), D = 4.5e-9, L = 0.019 (recalled), ℓ = 10 µm | yes, as an order of magnitude; far below 10 s |
| D-04 | 44 and 14 nm/s | 53/1.2 = 44; paper gives 14 | Fig. 3, p. 6 | yes |
| D-04 | about 0.1 m/s | 0.1 | r²ΔP/8ηℓ, r = 20 nm, ΔP = 20 bar, ℓ = 1 µm | yes |
| A-05 | 1.6 e/Å²s | about 1.6 | read from Fig. 4A | yes |

## 3. Quotations

All 26 claim texts were matched by `build_claims.py`: 24 exact. B-01 differs only by a line-break hyphen ("water-filled" printed as "waterfilled" in the text extraction) and B-02 only by a page number inside the sentence; both were checked by hand and are verbatim. Source quotations in `citations.json` for re-read sources agree.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before corrections. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | p. 4 and p. 6: focusing the beam was what made bubbles form | partly | added to block; unchanged, no before-and-after record is shown | — |
| B-04 (Major) | confinement slows gas loss, so pressure builds | yes (dissolution estimate) | none | — |
| C-02 (Major) | zones I–III follow the flux; lag varies and is stated | yes | lag value adjusted | — |
| C-03 (Major) | p. 6 gives position–history evidence and says full history is needed | yes | none; the abstract still asserts dependence of the delay | — |
| C-04 (Major) | Fig. 4A shrinks after the cut, so reversal occurs twice | no | answered: about 6 nm, within constant-flux retreats | — |
| C-05 (Major) | Fig. 4A does show a late negative motion after the decrease | no | verdict lowered in strength from Contradicted to Partially Supported; confidence High to Medium; severity kept | Fig. 4A and p. 7: a slight retreat means the data are not inconsistent with the claim, only weak |
| D-01 (Major) | it is the standard Young–Laplace balance | yes | none | — |
| D-04 (Major) | p. 6: geometry and Laplace numbers fit a Haines jump | yes | none; speed does not show an instability | — |
| E-01 (Major) | p. 8 already says earlier nanotube work used closed-end tubes; no headline claim asserts first beam-driven motion | no | severity lowered to Minor | Sec. 3.2, p. 8: "utilized either closed-end nanotubes that were filled with water during their synthesis or they focused on imaging bubbles and water menisci under static conditions"; every conclusion about the present open tubes stands, a sentence of clarification suffices |
| E-02 (Major) | motion changes with flux in three tubes | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 called Contradicted and "no trace shows negative motion"; Fig. 4A shrinks about 6 nm | Partially Supported, Medium confidence; finding rewritten | group_C, 06 | C-05 | yes |
| 2 | E-01 rated Major though p. 8 discloses the closed-tube work | Minor; I-6 moved to minor points | group_E, 06 | E-01 | severity only |
| 3 | Refs. 39, 42 said to report more than the paper's summary allows; the paper's "either … or" summary is accurate for them | citation verdict Supports; wording fixed | ref_39, ref_42, 06 | E-01 | no |
| 4 | Best-correlation lag 15 s | about 16 s, broad maximum | group_C, 06 | C-02 | no |
| 5 | Refs. 16 and 28 cited without table entries | added C-011, C-012 | citations.json, group_B, group_C, 06 | B-03, C-03 | no |
| 6 | Statement on content of unopened refs. 9–11 | removed | group_C | C-06 | no |
| 7 | C-002 marked confirmed although the cited pressure figure was not checked | unverified | citations.json, 06 | B-04 | no |
| 8 | γ = 72 mN/m presented as checked against ref. 29 | marked as not checked | group_D | D-02 | no |
| 9 | D-05 basis was not a location or citation; searches unrecorded | basis p. 6; one search recorded | group_D | D-05 | no |
| 10 | C-04, B-01 blocks lacked the authors' likely reply | added | group_B, group_C, group_E | B-01, C-04, E-02 | no |

Final sweep: no source is marked as an error; a search of the phase files found no use of an unverified source as established.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (the "few bar" bulk-radiolysis figure, which the review reports as the paper's own statement); C-011 (nothing rests on it). The B-04 dissolution estimate uses recalled constants and is labelled as such.
