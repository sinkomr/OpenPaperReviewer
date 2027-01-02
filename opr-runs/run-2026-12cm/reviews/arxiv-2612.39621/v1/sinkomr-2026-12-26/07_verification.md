# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Anaya et al., Acta Materialia 103, 141 | metadata | could not open | — | left unverified; F-02 stays Cannot Evaluate |
| C-010 | Castagné and Vapaille, Surface Science 28, 157 | metadata | could not open | — | dropped from E-07, Methods Topic 1 and checklist P-10 (status removed); C-002 carries the statement |
| C-011 | Ferrari and Robertson, Phys. Rev. B 61, 14095 | abstract | error | unsupported | C-01 sentence reworded to what the abstract says; verdict unchanged |
| C-013 to C-018 | paper references [8], [26], [27], [28], [30], [32] | metadata | not opened (record only) | — | added to the table as unverified; no Critical or Major finding rests on them |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-012 (9 sources). The record lookup (`verify_citations.py`) matched all entries. Supporting quotations for C-004 and C-005 were replaced by sentences that bear on the statement the review attaches to them; the C-012 quotation was replaced by one naming the limits discussed. C-001 (contact and sheet resistances, film thickness, grain sizes, α formula), C-004 and C-005 were checked against the saved full text; C-007, C-008, C-009, C-011 and C-012 against the abstracts, fetched again. The full texts behind C-002 and C-003 were not reopened; the recorded quotations were taken as they stand.

## 2. Numbers

Figure values were re-read from the embedded images of Figs. 4, 7 and 8.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, E-06, Fig. 8c bars (pF) | 1.99, 1.92, 5.09, 1.30 | 1.98, 1.91, 5.10, 1.31 (mean markers 1.96, 1.88, 5.09, 1.33) | pixel positions on a 0–6 pF axis | yes |
| E-06 ratio | about 47 (34–76) | 3.79/0.08 = 47; 3.79/0.11 = 34; 3.79/0.05 = 76 | from the bar values | yes |
| E-06 etched difference needed for 15 | 0.25 pF | 0.253 pF | 3.79/15 | yes |
| E-06 implied area and etched Dit | 7.9×10⁻⁵ cm², 6×10⁹ | 7.89×10⁻⁵, 6.3×10⁹ | 3.79 pF/(q·3×10¹¹); 0.08 pF/(q·A) | yes |
| E-05 series resistance | 1.30 pF at Rs ≈ 53 kΩ; etched change 0.4% | 1.32 pF; 0.39% | C/[1+(2πfRsC)²] | yes |
| E-05, pure resistor of 10⁵ Ω (added in this phase) | 0.45 pF | 0.45 pF | 5.09/(1+3.20²), with ωRC = 3.20 | yes |
| E-03, Fig. 8b unetched current | −18 µA at −2 V; 2 µA (magnitude) at −1 V | −20 µA; −3 µA | curve centroid | no, corrected |
| E-03, Fig. 8b etched resistance | about 4×10³ Ω | 4.4×10³ Ω at 0.85 V, 7×10³ Ω near zero | V/I | yes |
| D-02, Fig. 7 | 21 and 11 Ω | 21, 11 Ω; (21−11)/21 = 0.48 | bar heights | yes |
| A-06, Fig. 4b | 2.48 µm | 2.48 µm | plotted point | yes |
| C-05 cap on α | 6×10³ cm⁻¹ at 3.8 µm | 9×10³ cm⁻¹ for the 2.48 µm etched film | 2.302/d | wrong thickness, corrected |
| A-05, C-02, C-03 | 0.163 µm/min, 0.436, 0.58 | same | as shown in the blocks | yes |

## 3. Quotations

All 34 claim texts were matched against the paper: exactly, or with letters only after removing page numbers, except A-03 and A-05, which are split by a page break or a figure caption; both were read by hand and are verbatim. The quotations from the paper used in the Major findings were matched. Several page numbers for pages 16–24 were wrong (by one to three pages) and were corrected in the registry, blocks, methods, reference files, checklist and extraction.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was updated to match after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Major) | Three samples were annealed alike; Fig. 8b also shows lower resistance after etching | in part: one set per condition, no uncertainty, and an unetched 6.27 Ω in [C-001] | none; Fig. 8b uses other electrodes and does not measure the halving | — |
| E-03 (Major) | The claim says only "qualitatively consistent", and injection "may therefore contribute" | no | severity lowered to Minor | p. 17: both measurements show lower resistance after etching, so the stated agreement in direction holds and no conclusion uses TLM magnitudes for these contacts |
| E-05 (Major) | The wording is "consistent with", and series resistance is acknowledged | in part | verdict lowered from Unsupported to Partially Supported; severity kept, because the conclusion reports a lower trap density without the caveat | p. 18 "is therefore consistent with"; p. 19 "may also contribute": compatibility holds, attribution does not |
| E-06 (Contradicted, Major) | Areas may differ; Dit may be averaged per device; values are comparative estimates | in part | none; reply added to the block. The Methods average C per group (p. 24), one area is defined, and the ratio is stated in the introduction, results and Fig. 8 caption | — |
| E-07 (Major) | "Estimated" and called comparative | yes, after edit | none; claim narrowed to its trap-density clause, the rest being E-01 and E-04 | — |
| E-08 (Major) | A doubly conditional hypothesis; the paper says the barrier change cannot be established and names contact injection too | no | severity lowered to Minor | p. 18 "If this barrier…, could partially account" and "cannot be established"; p. 17 "may therefore contribute"; Sec. 4 does not repeat the mechanism, so no conclusion changes |
| F-04 (Major) | "Route toward" is prospective and the devices are a proof of concept | yes | none; p. 19 says the results "demonstrate" the route | — |
| A-06 (Contradicted, Cosmetic) | "Approximately" covers 0.08 µm | no | verdict lowered to Partially Supported | p. 9 "approximately 2.4"; the value needs only to read 2.5 and nothing rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A rounding difference rated Contradicted | Partially Supported | group_A, synthesis | A-06 | yes |
| 2 | E-05 verdict did not allow for its wording | Partially Supported | group_E, synthesis | E-05 | yes |
| 3 | E-03 and E-08 severities too high | Minor; moved from main problems to minor points | group_E, synthesis | E-03, E-08 | severity only |
| 4 | E-07 combined three statements under one verdict | narrowed to the trap-density clause | registry, group_E | E-07 | no |
| 5 | Fig. 8b unetched currents misread slightly | −20 µA, −3 µA | group_E, extraction | E-03 | no |
| 6 | α cap computed with the other paper's thickness | 9×10³ cm⁻¹ | group_C | C-05 | no |
| 7 | One-resistor model presented without its limit | noted that a resistance of 10⁵ Ω or more predicts more dispersion than measured, so it is a plausibility check, not a fit; unetched 1 MHz value also below etched | group_E, methods, synthesis | E-05 | no |
| 8 | Wrong page numbers | corrected | registry, blocks, methods, references, checklist, extraction | several | no |
| 9 | Unsupported and unopened citations | C-011 reworded; C-010 removed; C-013 to C-018 added | group_C, group_D, group_E, methods, checklist, citations, synthesis | C-01, E-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error or removed, other than the record of the removal.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([10]; F-02 is Cannot Evaluate for that reason); C-013 to C-018 (mentioned only as not opened; no verdict rests on their content). C-007 and other abstract-only sources are used only for what the abstract states.
