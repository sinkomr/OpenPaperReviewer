# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kotur et al., Phys. Rev. B 113, 245203 | full_text | error | misattributed | title was abbreviated; replaced by the recorded title; content holds |
| C-011 | Lagüe et al., Nano Lett. 26, 4126 | abstract | could not open | none | stays unverified; D-05 now Cannot Evaluate |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources). `verify_citations.py`: 11 records match. Quotations for C-001 to C-003 and C-005 to C-008 were matched mechanically in the saved full texts; those for C-004, C-009, C-010 and C-011 were compared with abstracts fetched from Europe PMC in this phase. The C-002 quotation was trimmed of a hyphenation fragment; the C-010 quotation now shows the room-temperature thin-film statement the review relies on. No 72 µeV was found in the saved preprints of [3] or [4].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02 | 280, 360, 3.8 MHz | 280, 356, 3.8 | gµB Δ/h with g = 0.54, 2.83, 0.54; Δ = 37, 9, 0.5 mT | yes |
| F-03 | 0.57, 0.45, 42 ns | 0.57, 0.45, 42 | ħ/(gµB Δ) | yes |
| D-03 | σ = 15, 26, 31 MHz | 14.8, 26.4, 30.8 | Eq. (7), A = 72 µeV, aloc = 9.1, 6.2, 5.6 nm | yes |
| D-03, D-04 | Ea at fixed and free γa | e 3.44 / 4.78; h1 2.35 (260), 6.1 (5000), 2.9 (free, 422 MHz); h2 4.89 / 5.52 | least squares on the listed digitised points | yes |
| D-01 | widths | Gaussian 59 and 20 MHz; 2γ 5–55 (h2), 6–24 (h1) | Fig. 6a times, Eqs. (3), (4) | replaces the earlier two-point estimate |
| C-06 | slopes 0.68, 1.13, 1.03 | 0.69, 1.14, 1.04 | log-log fit of re-read points | yes, within reading error |
| E-01 | double ratios about 1.9, 0.62, 0.32; 0.42 | 1.9, 0.58, 0.30; 0.42 | peak heights read from Fig. 8 | yes |
| E-02 | 13 mT | 12.9 | 478 MHz / (2.64 × 13.996 MHz/mT); Figs. 7a, 8 viewed | yes |
| E-04 | 31 MHz | 31 | Dq²/π | yes |
| D-07 | 1.6 σ | 1.58 | 12 / √58 | yes |
| A-04 | 1.2 mW | 1.21 | 350 W/cm² × π(10.5 µm)² | yes |

## 3. Quotations

All 34 claim texts were matched mechanically against the plain text. 32 matched exactly, C-06 matched as words only, and A-03 was not found because of symbols; both were compared by eye with the extracted text and agree. Short quotations used in the Critical and Major blocks ("we can hypothesize", "increased density of photocarriers", "affected by photocarriers") are in the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table and headline rows were regenerated from it. D-03 listed D-04 (electron activation energy) under Depends on although it concerns holes; removed. The checklist items labelled "benchmark C-009" collided with a citation id and named no source; relabelled as unverified judgement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | The shift, measured from peak positions, implies through Eq. (2) a width that is most of the line at low power; h1 at high power is the exception and probe energy may select other localizations | no | verdict lowered to Supported; severity Major → none | Fig. 3b, Eq. (2), Table I, Fig. 6a (7–70 W/cm²), Sec. IV (energy dependence of σ), Sec. V (power dependence). A nuclear field of the measured size must broaden by this much, so dominance stands at the stated low temperature; the missing free-σ fit is kept as a caveat |
| D-03 (Major) | The h2 comparison agrees, and h1 with its own fitted prefactor is within a factor of about 2 | partly | severity kept; prefactor argument narrowed; confidence High → Medium | — (the abstract and Sec. IX say "both", while Sec. VI compares with one number) |
| D-04 (Major) | Sec. VIII already says the intrinsic electron dephasing time cannot be extracted; a free-fit Ea leaves σ below σ0 | no | severity lowered to Minor | Sec. VIII, "Electrons", and Sec. VI: with σ ≈ 8 MHz the mismatch and the conclusion that hyperfine interaction may not dominate both survive |
| C-06 (Major) | Sublinear electron scaling is no sign of quadratic photocreation; electron caveats are stated | yes, in part | none | — (Sec. IX still says "intrinsic electrons and holes") |
| E-01 (Major) | Sec. VII calls the ordering a hypothesis | yes | none | — (abstract and Secs. VIII, IX state it as shown) |
| F-02 (Major) | The paper says the width comparison is not straightforward and words the link as a suggestion | no | severity lowered to Minor | Sec. VIII, "Nevertheless, direct comparison between the Hanle widths measured in Ref. 4 and our data is not straightforward"; the claim of matching carrier families is hedged and no other conclusion rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 did not credit the low-power data and used probe-energy dependence against a nuclear width | rewritten | group_D, synthesis, claims.json | D-01 | Partially Supported → Supported |
| 2 | Prefactor sensitivity for h1 omitted that a free fit favours the paper's value | added | group_D, 05, synthesis | D-03 | no |
| 3 | D-04 severity too high | Minor | group_D, synthesis, claims.json | D-04 | no |
| 4 | F-02 severity too high for a stated caveat | Minor | group_F, synthesis, claims.json | F-02 | no |
| 5 | D-05 called Unsupported although sources that may give the value were not read | Cannot Evaluate | group_D, ref_3, ref_4, synthesis, claims.json | D-05 | Unsupported → Cannot Evaluate |
| 6 | Registry dependency and checklist label (section 4) | fixed | 02, 01 | D-03 | no |
| 7 | C-001 title, C-002 and C-010 quotations | fixed | citations.json, synthesis | none | no |

Final sweep: no source is in use with an unresolved error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Ref. [6], abstract only), relevant only to whether 72 µeV comes from it (D-05). Published versions of [3], [4], [7], [9], [19], [28] and [29] were not read (preprints were); [5], [33] and [40] were read as abstracts.
