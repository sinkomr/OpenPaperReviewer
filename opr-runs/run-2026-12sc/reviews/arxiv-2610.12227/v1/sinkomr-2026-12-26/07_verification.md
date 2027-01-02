# Verification log

Done in a fresh context: yes (the checker had the skill's phase files and the review folder, not the reasoning that produced them)
Web access: record lookups through verify_citations.py; source texts read from the copies downloaded in this run

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Li et al., PRX Quantum 6, 030303 (2025) | metadata | could not open | | stays unverified; no finding rests on it |
| C-013 | Sank et al., PRL 117, 190503 (2016) | metadata | not opened (record only) | | stays unverified; checklist benchmark in Topic 5 |
| C-014 | Gao et al., J. Low Temp. Phys. 151, 557 (2008) | metadata | not opened (record only) | | stays unverified; checklist benchmark in Topic 4 and E-02; the recomputation of E-02 uses the paper's own equations |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012 (11 sources). All 14 records match (verify_citations.py). The quotation of each of the 11 was found verbatim in the downloaded arXiv text. C-001 was re-read in the passages and figure that B-03, C-01 and C-02 use.

## 2. Numbers

Plotted values were re-derived independently from the vector coordinates of Fig. 2 (marker centres and axis ticks). The dashed curve of Fig. 2d is not a single extractable path, so it was read from a 600 dpi rendering.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Extraction, Fig. 2a–d markers and Nb T1 bars | as listed | same within rounding | log or linear axis from tick positions | yes |
| B-04, I-2 | T1 47.7→35.3 µs; Γ +35 %; ΔΓ 0.007 µs⁻¹ | +35 %; 0.0074 | 1/35.24 − 1/47.71 | yes |
| B-02, B-04 | Al Γ 0.024→0.68 µs⁻¹; ΔΓ 0.65 | 0.0238→0.676; 0.652 | 1/42.07, 1/1.48 | yes |
| B-06 | ratio 10–30×, about 8× at high excess | 10× at ΔΓ 0.0068, about 22× at 0.07, about 8× at 0.65 | log interpolation in power | yes |
| C-02 | curve +10, −90, −595 kHz; −234√P + 144 | pixel trace: −13 at 0.45, −170 at 1.8, −278 at 3.2, −522 at 8 nW; formula gives −13, −170, −275, −518 | offset square root | yes |
| C-01 | exponent about 0.9 | 0.93 | ln(625/25)/ln(31.6) | yes |
| C-05 | 0.026→0.071 µs⁻¹ | 0.0264→0.0710 | 1/T2* − 1/2T1 | yes |
| C-08 | 1/2T1 part +0.004 of +0.047 | +0.002 of +0.047 (0.32–10 nW) | 1/(2·35.24) − 1/(2·41.1) | no, corrected |
| C-08 | Γ fivefold by 32 nW | 4.4-fold | 47.7/10.8 | no, corrected |
| C-08 | decay error change under 1 point | 1.4 points | exp(−2/47.7) − exp(−2/35.3) | no, corrected |
| B-03, I-3 | McEwen T1 unchanged to about −200 kHz, about 7 µs near −600 kHz | −0.58·√0.1 = −0.18 MHz; points at full power 5.6–8 µs | read from Fig. 4b,c | yes |
| G-01 | EJ ratio about 1.5 | 1.52 | (f + EC)²/8EC for both devices | yes |
| A-01, G-02 | 41 µeV; 6 µeV = 1.4 kBT | 41.0; 6.0; 1.39 | 900(1/t1 − 1/t2); kB·50 mK = 4.31 µeV | yes |
| E-03 | Q ratio at equal density about 240 | 244 (198 with √ω) | (10 nH/(2·0.5 pH))/(410/10) | yes, frequency factor added |
| E-03 | density ratio about 1500 | 1500 | 244·0.81·(1.9×10⁵/2.52×10⁴) | yes |
| E-03 | resistance ratio about 1800 | about 1200 | 1500·√(4.4/6.7); also (R/Lk)bandage ÷ (R′/L′k)resonator | no, corrected |
| E-04 | Rs 1.6×10⁻³ Ω/sq, about 2000× | 1.6×10⁻³; 2300× | Q = 40/Rs(Ω/sq) from Fig. 7; ÷ 0.7×10⁻⁶ | ratio corrected to 2300 |
| E-02 | Qqp 5.9, 1.0, 0.19×10⁶ | 5.92, 1.01, 0.193×10⁶ | 1/(1/Q − 1/2.1×10⁶) | yes |

## 3. Quotations

All 54 claim texts were matched by build_claims.py against paper_raw.txt: 44 exact, 7 as words only (B-08, B-10, C-02, C-05, D-06, F-01, F-04), 3 not found (A-06, A-08, D-01). The three were checked by hand in the layout text and are verbatim (a page break or ket symbols defeat the match). The 7 word-only matches were not compared symbol by symbol, except C-02, which was compared with the page image. Quotations from sources: see section 1.

## 4. Consistency

build_claims.py reported no disagreement between blocks and claims.json, before and after the corrections. The synthesis counts (6 Major, 1 Cosmetic, 20 Minor) agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | "Behavior" means the qualitative onset and negative shift; the lead thickness (18 against 15 nm) is stated | yes: strongest reading of B-03 and A-07 grant the qualitative match; the wording says "closely" | none | — |
| B-04 | T1 stays near the 40–50 µs of Table I, and the day-to-day spread is large | yes: at 10 nW the spread lies below that at 0.1 nW and below the Table I range | none; Major kept because the narrower wording changes C-08 | — |
| C-08 | The abstract says only "protected"; errors grow far more than relaxation can explain | yes: the narrower statement is stated as established | none; Major by the headline rule | — |
| G-01 | The junctions are nominally identical, the wording is "suggest", and resonators on both metals are measured | yes: B-06 is Supported; attribution to the landscape is not isolated by any of these | none | — |
| G-02 | The caption says only "are expected to", and the thickness model does make the bandage the lowest-gap region | partly: A-06 grants the model; the step is 1.4 kBT and the conclusion (p.5) relies on the landscape without the hedge | none; Medium confidence kept | — |
| G-03 | The word is "suggest", and optical injection is a common stand-in for impact-generated quasiparticles (Ref. [30] argues this way) | yes: impacts act through substrate phonons with a different source distribution | none; the optical half of the sentence stands, so Major | — |

No verdict or severity was changed. G-03 covers the radiation part of an abstract sentence and is marked non-headline in the registry, although item 5 of the headline list in 00_extraction.md names it; its severity would be Major either way, since the rest of the sentence stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Resistance ratio given as about 1800 | about 1200; √ω factor noted; possible origin of ∼500 noted | group_E.md, claims.json, 06_synthesis.md | E-03 | no |
| 2 | Fig. 7 ratio rounded to about 2000 | about 2300 | group_E.md, claims.json, 06_synthesis.md | E-04 | no |
| 3 | Synthesis gave "order 1500–2000" for both factors | order 10³ (1200 lumped, 2300 simulation); 240 attributed to D1 | 06_synthesis.md | E-03, E-04 | no |
| 4 | Three arithmetic slips in C-08 | +0.002; more than fourfold; about 1.4 points | group_C.md | C-08 | no |
| 5 | "D2 drops a factor 2" stated as fact | "appears to drop the factor 1/2 of D1" | 05_methods.md | E-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (only that Ref. [43] could not be read); C-013 (readout practice named in Topic 5); C-014 (loss-estimate practice named in Topic 4 and checklist item P-12). No Critical or Major finding and no Contradicted verdict rests on them.
