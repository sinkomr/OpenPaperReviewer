# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network settings; see section 1)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Dallinger et al. 2023 | full_text | error | unsupported | The source does not study defocus. Statement removed from B-02 and from I-1; the rest of its uses re-read and kept. Status corrected. |
| C-006 | Major et al. 2020 | abstract | error | unsupported | Wording narrowed to what the abstract says (C-02, methods Topic 4). Status corrected; C-02 stands on the paper's Tables 1 and S2. |
| C-009 | Mamleyev et al. 2019 | abstract | could not open (full text) | — | Stays unverified; no verdict rests on it. |
| C-010 | Nasser et al. 2020 | metadata | could not open | — | Stays unverified; no verdict rests on it. |
| C-011 | Huhtamäki et al. 2018 | metadata | could not open | — | Stays unverified; correction notice on the record added to the note. |

Valid: C-002, C-003, C-004, C-005, C-007, C-008 (6 sources). Record lookup: 11 of 11 match. Re-read in this phase: C-001 and C-004 (full text); C-002, C-003, C-005, C-006, C-008 (abstracts via OpenAlex). C-007 was checked by record and recorded quotation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-2: Rs in Fig. 4 (400 dpi) | 63, 46.5, 38.5, 40, 30.5, 47 Ω/sq | same within ±1 | Panels re-rendered and read | yes |
| E-02: spread at default setting | factor of two | 2.07 | 63 / 30.5 | yes |
| E-03: line-density series | 24 to 46.5 Ω/sq | same | Fig. 4c | yes |
| E-02: "no trend" across other parameters | power, speed, PWM, water level | passes was omitted | Passes: 30.5 ± 2, 48.5 ± 8, 40 ± 8.5 | corrected |
| B-02: C-001 oxygen values | 5.18 → 2.65 at.% | same | Full text | yes |
| B-08: Fig. 2i height ratios | 0.59, 0.55 | 0.58–0.59, 0.54–0.56 | Traced pixels at 600 dpi, two baselines | yes |
| B-08: Fig. 2i area ratios | 0.67, 0.76 | D/G 0.60–0.69; 2D/G 0.71–0.90 | Window sums and Gaussian/Lorentzian fits | partly: 0.82 lies in the 2D/G range |
| B-08: Fig. S7f at 500 lpi | 1.00, 0.97 | same | Figure re-read | yes |
| C-02: bound on O/N-bonded carbon | at most 4.8 %; 3.1 at.% O needed | 4.8 %; 3.1 | (2×1.6 + 3×0.5)/98.0; (0.079×98 − 1.5)/2 | yes |
| D-04: 50 µL evaporation | about 220 min | about 250 min | Pinned contact line (the original assumed a shrinking footprint); numerical integration | corrected, same conclusion |
| B-05: 4V/A | 4.1 and 4.7 nm | 4.12, 4.71 | 4×0.167/162; 4×0.185/157 | yes |
| D-03: retention force and weight | 4 × 10⁻⁴ N, 5.9 × 10⁻⁴ N | 4.4, 5.9 | 0.072×0.0034×1.8; 60 mg × 9.81 | yes |
| F-01: intrusion pressure | about 1.3 kPa | 1.32 kPa | 599 µm × 0.072 × 0.719 / 23 560 µm² | yes |
| G-01: probe correction | about 8 % | 7–9 % | 4.532/4.17 = 1.087 (circle, from memory formula); square somewhat less | yes, approximate |

## 3. Quotations

All 44 claim texts were matched mechanically against the paper text: 43 exact, 1 (G-04) as words only, because a page break and page number fall inside the sentence. It contains no numbers. Locations of the Major claims and B-08 were checked by hand. No mislocation found.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Confidence of B-08 changed to Medium in block, synthesis table and `claims.json` together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Water absorbs the beam, so equal settings are impossible; each medium was optimized (Sec. 4.1). Inert-gas literature shows the oxygen effect. The island–trench texture is a plausible bubble effect. | Mostly, in B-02 and I-1 | none (Major kept) | — . Sec. 4.1 states that the dose is hard to match, but the abstract and Sec. 3 attribute the differences to liquid confinement, and no air sample at 3 mm defocus exists. |
| E-02 | The claim says only "tunable" and "partial". Fig. 4c gives a monotonic twofold change with flat contact angle, Fig. S7 shows the matching morphology change, and Sec. 2.4 itself says line density gives the clearest change. | Yes, in the strongest reading; the passes data were missing | answered with evidence (passes added); Major kept | — . Fig. 4c supports the narrow form. It does not answer why nominally identical settings give 30.5 to 63 Ω/sq, which limits setting Rs by laser parameters (abstract; Sec. 3). This is the closest of the three to a Minor rating; an expert could weigh it so. |
| D-07 | The wording is an attribution; chemistry is credited with supporting the high angle, and Sec. 2.3 calls it critical. Multiscale texture is shown. | Yes | answered; reviewer's own "necessary" inference softened; Major kept | — . No passage separates texture from chemistry, and the ranking is stated in the Conclusions. |

On the severity tests alone, all three need a narrowed statement or added evidence and survive in that form: Major. No Critical finding: none of the headline claims fails outright.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 cited for an effect of defocus | Kept for fluence; defocus attributed to the paper's own introduction (its Ref. [24], not opened) | 03 group_B, 06, citations | B-02 | no |
| 2 | B-08 said Figs. 2i and S7f do not give 0.82; High confidence | 0.82 can arise as an area ratio; finding kept for D/G 0.84; confidence Medium | 03 group_B, 05, 06, claims | B-08 | no (confidence High → Medium) |
| 3 | Evaporation estimate assumed a shrinking footprint for a pinned drop | Redone with pinned contact line (about 250 min) | 03 group_D, 06 | D-04 | no |
| 4 | Passes series left out of the Rs trend statement | Added | 03 group_E, 06 | E-02 | no |
| 5 | A-LIG contrast said to show chemistry is "necessary", though textures differ too | Softened | 03 group_D, 06, claims | D-07 | no |
| 6 | C-001 conclusion quoted without "coverage is more important" | Added | 03 group_D, 04 ref_33, 06, citations | D-07 | no |
| 7 | C-006 described beyond its abstract | Narrowed | 03 group_C, 05, citations | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed statements. No source is marked removed.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-009 (Ref. [45]): whether it supports the paper's BET contrast; no verdict rests on it.
- C-010 (Ref. [32]): the Table S4 entry and the low-DPI statement; G-04 is Cannot Evaluate.
- C-011: the benchmark for contact-angle reporting (checklist P-21, methods Topic 2); treated as unverified judgement.
- Statements from the reviewer's memory, marked as such and carrying no verdict alone: water absorption at 10.6 µm (A-02), turbostratic spacing (B-07), the finite-size correction formula (G-01).
