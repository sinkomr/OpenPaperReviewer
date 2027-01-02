# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning behind them)
Web access: yes (some hosts blocked by the network; not worked around)

## 1. Sources

No source was found in error. Records were looked up with `verify_citations.py` (citations table: 16 of 16 then listed matched; paper's reference list: 35 match, 7 mismatch, 2 not found, consistent with Phase 1). Recorded quotations were matched against the copies read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Record at ref. 3's listed DOI | metadata | could not open | — | kept, unverified; G-01 (Minor) rests partly on the record |
| C-014 | Batool et al., J. Mater. Sci.: Mater. Electron. | metadata | could not open | — | kept, unverified |
| C-019 | Correction notice to ref. 25 | metadata | could not open | — | added in this phase; no verdict rests on it |

Valid: C-001 to C-008, C-010 to C-013, C-015 to C-018 (16 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 widths | 0.18-0.33° | about 0.13-0.28° | FWHM of four peaks in five traces, Fig. 4b native image | yes, within ±0.05°; conclusion unchanged |
| D-02 Scherrer | 21 nm, 31 nm | 21 nm, 31 nm | 0.9×1.278 Å / (β cos 17.5°), β = 0.33°, 0.22° | yes |
| D-02 | 10 nm → 0.69°; 1 nm → 7° | 0.69°; 6.9° | same relation | yes |
| Synthesis I-1 | bounds "21-31 nm" for 0.18-0.33° | 21-38 nm | β = 0.18° gives 38 nm | no; corrected |
| D-02 grain count | 2.6×10¹⁰ | 2.55×10¹⁰ | π×25²×13 µm³ / (10 nm)³ | yes |
| A-04 | 0.255 µJ/µm²; 2.8; 11× | 0.255; 2.83; 11 | 500 µJ / π r² | yes |
| C-02 | 2.8 MJ/kg; need 0.42; ×6 | 2.78; 0.423; 6.6 | 25.5 J/cm² / 13.47 µm / 6800 kg/m³; 0.19×687+131+0.26×620 | yes |
| C-03 | 16-20, 30-35 µm | 18, 32 µm | 13.47×ln(2.78/0.74), ln(2.78/0.26) | yes |
| A-03 | 61 mm reaches about 28° | 28.5° | atan((179+61)/444) | yes |
| A-05 | 118 nm | 118 nm | 8.3 µm / 70.5 | yes |
| I-4 | factor about 7 | 7.0, 7.3 | 0.49/0.07; 0.66/0.09 | yes |

## 3. Quotations

All 41 claim texts were matched with `build_claims.py`: 37 exact, 3 as words only (G-01, G-02, G-03; checked by hand, symbols and line breaks), 1 not found (A-05, a figure label; checked on the Fig. 6a image, verbatim). Quoted strings in the blocks and synthesis showed only matching artifacts. Three citation quotations were not verbatim or not supporting enough (C-003, C-005, C-006) and were replaced.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Outliers are flagged as fitting errors (p. 5); fine grains may be at the beam edge | yes | none | — |
| D-03, D-04, D-06 | Relative trends could hold; D-04 says "may" | yes | none | — |
| F-02 | Text says "expected"; low-exposure curves turn upward | partly | answered with evidence (breakthrough lag, Fig. 8) | — |
| A-02 | p. 3 says the work builds on ref. 18 | yes | none: p. 3 does not say what ref. 18 lacks | — |
| A-04 | Methods and models use 50 µm; 15 µm may be an oval's short axis | partly | severity lowered Major → Minor; confidence High → Medium | Methods p. 8-9 and p. 5 (50 µm, 0.25 µJ/µm²): a smaller spot only raises temperatures, so the conclusions stand |
| C-04 | Atomization comes after vaporization | no | severity lowered Major → Minor; "possibly vaporized depth" removed | Methods p. 8-9, sequence steps (1)-(6): melting and vaporization precede decomposition, so thresholds and depths are unaffected |
| B-02 | Energy is far above the vaporization threshold | yes | none: removal route still unmeasured | — |
| B-03 | Two timescales are also seen in XRD and images | yes (B-01, B-07) | none: the slope argument is the TXM evidence for distinct pathways | — |
| B-04, F-05 | Fig. 8 is declared illustrative (p. 9) | yes | none: the agreement is still claimed on p. 5 and p. 7 | — |
| E-02 | p. 5 hedges the thermal histories | yes | none: abstract states it unhedged | — |
| F-01, F-06 | Slow change is shown; p. 3 credits ref. 18 | yes | none | — |
| F-03, F-04 | Worded as expectation or suggestion | yes | none: restated as conclusions on a premise not shown | — |
| G-03 | p. 2 cites a polycrystalline film (Sahu); refs. 12 and 28 not read | no | answered with evidence (both opened; Sahu noted) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 rated Major though conclusions stand | Minor, Medium; removed as main problem (old I-5), listed under minor points; later items renumbered | group_A, synthesis | A-04 | severity only |
| 2 | C-04 said vaporized depth might be affected | Removed; Minor | group_C, synthesis, registry (C-03 no longer depends on C-04), methods | C-04, C-03 | severity only |
| 3 | Width-to-size bounds misstated | 21-38 nm | synthesis | D-02 | no |
| 4 | Ref. 18 size estimate quoted without its conditions | Added: rough, rotating grains, much lower fluence | group_D, synthesis | D-02 | no |
| 5 | F-02 said curves rise fastest early, not true of low exposure on 63 µm | Reworded with the breakthrough lag | group_F, synthesis | F-02 | no |
| 6 | Refs. 12 and 28 not opened though a Major finding rests on them | Opened (C-017 full text, C-018 abstract) | group_G, synthesis, citations | G-03 | no |
| 7 | Three citation quotations inexact or weak | Replaced | citations, ref_29, ref_36 | G-02, G-05, G-07 | no |
| 8 | Notes on C-014 to C-016 called their DOIs the listed ones | Corrected; abstracts read for C-008, C-010 to C-013, C-015, C-016; C-019 added | citations, synthesis | G-01 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 and C-014 (ref. 3's listed DOI and the other-journal title; part of G-01, Minor); C-019 (ref. 25 carries a correction; a note in Phase 1 and the synthesis). The NIST, thermochemical and detector values noted in the synthesis limits were not checked against any source.
