# Verification log

Done in a fresh context: yes
Web access: yes (copies of sources read in Phase 4 were used for the text checks; record lookups run by script)

## 1. Sources

No source has an error result. Records: `verify_citations.py` reports 10 matches of 10 (titles of C-006, C-007, C-009 and C-010 differ only by markup or by the reference form; authors and year agree).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources).

- Quotations or statements compared with the Phase 4 copies: C-001, C-002, C-003 (with supplement Fig. S1), C-005 (text and Fig. 4a), C-006, C-009.
- C-004 and C-007 rest on abstracts recorded in Phase 4; their text was not reopened here. No verdict or severity depends on either alone.
- C-008 and C-010 remain unverified (record only). No negative verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-4, D-02: rows within 2 nm | "six metal-chain rows", 0.32 nm spacing | about 3 zigzag chains, or 6 metal atomic rows | chain period 0.64 nm (Fig. 5c); 2/0.64 = 3.1; 2 metal rows per chain | no: wording corrected |
| D-02: STEM width | about 2 nm | 2 nm | Fig. 4b inset, marked 6.3 to 8.3 nm, re-viewed at 600 dpi | yes |
| E-08: screening | about 1% at 10 nm of value at 1 nm | 1.2% (d = 0.3 nm), 1.4% (d = 0.5 nm) | ln(1.0036)/ln(1.36); ln(1.01)/ln(2) | yes |
| E-08: extent of spectral change and strip | roughly 20 nm | about 20 to 25 nm | Fig. 5d curve settles near 50 to 55 nm, boundary at 30 nm; Fig. 5b bright strip against the 10 nm bar | yes |
| I-5, E-06: flat region of Fig. 5d | about -0.45 to -0.1 V | about -0.4 to 0 V | re-viewed against the voltage axis | yes, within reading error |
| E-05: peak positions | -0.62, 0.42, 1.15; -0.66, 0.50 V | same within 0.02 V | arrows in Fig. 5d | yes |
| C-02, F-05: flake height | about 2.6 nm | 2.6 nm | 3.1 - 0.5 nm, Fig. 3d | yes |
| E-03: size of Fig. 5c images | "1 nm scale" | about 5 nm wide (1 nm is the scale bar) | Fig. 5c | no: corrected |

## 3. Quotations

All 38 claim texts were matched mechanically against the paper's text by `build_claims.py`: 38 exact.

## 4. Consistency

`claims.json` was built from the registry and blocks; the validator compares it with the synthesis. No mismatch remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Every stated recipe runs below ref. 7 temperatures | yes, I-2 | none | — |
| A-02, F-02, F-04 | Optical series and several Raman-mapped flakes show the recipe works repeatedly (Figs. 2c, 3e-g) | partly, I-2 | none: no run count, yield or large-area data | — |
| A-03 | Raman data for the other products are in Figs. S4-S8 | yes, I-3 | none | — |
| A-07 | Te was supplied; Fig. 2a draws Te species and Fig. S2 may show the source | yes, I-1 | none: no mass, position or form in the text | — |
| B-04 | The claim of controlled geometry rests on the two programmes of Fig. 2b, not on the explanation offered | no | severity lowered, Major to Minor | p. 2 and Fig. 2b give the two recipes; abstract and p. 4 do not repeat the barrier explanation, so every conclusion stands with it caveated |
| D-02 | The paper says "nearly" and states about 2 nm; smoothing can only broaden the step | partly | answered with evidence; kept Major, since one profile at one place supports the width and p. 4 and the Fig. 4 caption drop "nearly" | — |
| E-03 | Fig. 5c resolves both lattices and STEM shows continuity | yes, I-4 | none: the claim is about STM imaging of the junction | — |
| E-06 | Ref. 25 calculated monolayer WTe2 DOS has a feature near +0.4 eV; published experimental WTe2 spectrum resembles the data | partly | answered with evidence; verdict kept: finite calculated weight at E_F differs, nothing on MoTe2, no comparison shown | — |
| E-07 | The WTe2 curve matches monolayer WTe2 on bilayer graphene (C-005) | no | verdict raised from Unsupported to Partially Supported; Blocked-by E-06 removed; severity stays Major | p. 3 and Fig. 5d (WTe2 curve), read with C-005 Fig. 4a: broad features survive on Au(111); low-energy states and MoTe2 remain untested |
| E-08 | The paper hedges ("can be attributed to", "may further") and builds no conclusion on it | no | severity lowered, Major to Minor | p. 3 wording; abstract and p. 4 summary do not use band bending, so they stand without it |
| F-03 | "In-situ" means side by side on one substrate (pp. 2-3) | partly | severity kept Major: the rubric requires it for a headline claim that stands only in narrower form | — |
| F-05 | "Within a single atomic layer" means lateral, not stacked; the STM sample is stated to be monolayer (p. 3) | partly | confidence lowered, High to Medium; kept, since no layer count is shown | — |
| F-06 | The two sides do differ (E-05) | yes, I-5 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Published monolayer WTe2 spectrum was used only against the paper; its resemblance to the WTe2 data was not said | Stated; E-07 re-judged | group_E.md, ref_tang2017.md, 06_synthesis.md, citations.json | E-06, E-07 | E-07: Unsupported to Partially Supported |
| 2 | B-04 and E-08 rated Major though no conclusion depends on the explanation | Severity Minor; moved to section 4 | group_B.md, group_E.md, 06_synthesis.md | B-04, E-08 | severity only |
| 3 | Metal-chain row spacing misdescribed | Three zigzag chains or six metal rows; 2 nm as upper limit | group_D.md, 06_synthesis.md | D-02 | no |
| 4 | Fig. 5c axis labels called reversed relative to the usual convention; both settings occur | Reworded as a convention to state | group_E.md, 06_synthesis.md | E-04 | no |
| 5 | Fig. 5c images called "1 nm scale" | About 5 nm wide | group_E.md | E-03 | no |
| 6 | F-05 confidence too high for a reading of wording | Medium | group_F.md, 06_synthesis.md | F-05 | confidence only |
| 7 | Source notes did not record all statements used | Notes extended; C-006 added to E-04 | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (cited beside C-007 as the second WSe2-MoS2 reference under E-02) and C-010 (ref. 20, noted under F-06 as not opened).
