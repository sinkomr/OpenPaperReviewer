# Verification log

Done in a fresh context: yes (an agent with the phase files, not the reasoning that produced them; same model as the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Orlova et al., arXiv:2512.11344v1 | full_text | error | other | The review gave all hysteresis data as 100–180 K and "13 to 30 times wider". Rxy(H) is at 1.2 K; the stated range is 13–20 times the transport one; branch separation differs by only about 1.5–6 times. F-03 redone. |
| C-007 | Chakraborty and Black-Schaffer | full_text | error | other | The review said no finite-momentum phase is reported for s-wave pairing; the supplement shows a field-driven FF phase. Statement narrowed in F-05 and I-3. |
| C-009 | Golod and Krasnov | full_text | error | unsupported | The review said trapped vortices alone can give nonreciprocity; the source says vortex stray fields do not. Reworded everywhere; no verdict rested on it. |
| C-016 | Esin et al., NiTe2 (Ref. 31) | metadata | could not open | none | Entry added; no statement rests on it. |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-010, C-011, C-012, C-013, C-014, C-015 (12 sources). C-015 (Ref. 79) was cited in A-04 without an entry and was added; abstract only, and the current density is unverified.

Record check by `verify_citations.py`: 16 of 16 match. C-002 carries a generic erratum notice, already noted.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-02 (Fig. 3a windows) | −11.0 to −6.0 and +2.7 to +11.0 mT | same | vector data, dV/dI < 0.05 Ω; centres −8.5, +6.9 mT | yes |
| C-02 (Fig. 3a at 13 mT) | ≈1.17 Ω both sweeps | 1.18 and 1.17 Ω | interpolation of vector data | yes |
| Fig. 3b at 13 mT | zero from −0.20 to +0.22 mA | −0.21 to +0.23 mA | vector data; a ≈0.04 Ω shelf extends to −0.44 mA | yes |
| C-05, I-1 (Fig. 4b shift) | ≈±0.8 mT | ±0.8 mT | window centres −1.05 and +0.6 mT | yes |
| D-01 mismatch of curves | 0.05 rms, max 0.12 mA | 0.05, 0.14 mA | K(B) − M(B), \|B\| ≤ 9 mT | maximum corrected |
| D-01 nonreciprocity | 0.11 rms, max 0.26 mA | 0.10, 0.28 mA | K(B) − M(−B), \|B\| ≤ 9 mT | corrected |
| D-01 at ±4 mT | −0.19, −0.02 mA | −0.19, −0.02 mA | K(4) − K(−4), M(4) − M(−4) | yes |
| F-03, I-2 | 13–30 times wider | 13–20 on stated range | 200/15, 300/15 | corrected |
| F-03 branch separation (new) | — | 1.5–6 times | about 22–49 mT (diamagnetic M(H)) and 58–85 mT (Rxy) over 15 mT; rough | added |
| F-05, I-3 Zeeman | 1.5 µeV, 0.3 % | 1.505 µeV, 0.29 % | 2 × 57.88 µeV/T × 0.013 T; / 520 µeV | yes |
| F-05 Pauli limit | about 6 T | 6.35 T | 520 / (√2 × 57.88) | yes |
| A-04 | 15 mA | 15 mA | 5×10⁻⁹ cm² × 3×10⁶ A/cm² | yes |
| E-03 flux area | 0.16 µm² | 0.159 µm² | 2.07×10⁻¹⁵ Wb / 0.013 T | yes |

The periods read from Figs. 5b and 6a (E-03) were not re-read.

## 3. Quotations

`build_claims.py` against the raw text: 20 claim texts exact, 10 matching as words only (A-01, A-03, A-05, C-02, C-03, C-05, C-07, D-01, E-06, F-03), 2 not found (C-01, C-06). C-01, C-06, C-02, C-03, C-05, F-03 and A-05 were compared by hand with the layout text and are verbatim apart from ligatures, line-break hyphens, symbols and reference superscripts. C-06 stops before the sentence's further words "and the supeconducting gap oscillations in Figs. 5 and 6" (spelling as printed). A-01, A-03, C-07, D-01 and E-06 were not checked by hand.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | Flux could only shift the pattern; the solenoid holds none; outer parts of Fig. 3a coincide | yes (C-04, C-06, I-1) | none | — |
| F-01 (Critical) | Offered as an interpretation, with surface states known on (100) and an M(H) analogy | yes | none | — |
| F-05 (Critical) | Only a resemblance is claimed; splitting could come from CrSb, and finite momentum need not use the applied field | yes (energy scale, no mechanism). Refs. 87, 88 not opened, now listed in the limits | none | — |
| A-05 (Major) | Flux was verified absent; the outer traces coincide | yes | none | — |
| C-02 (Major) | Fig. 3b was measured after a separate magnetization, so a 2 mT edge difference is unsurprising; nothing rests on it | no | verdict lowered (Contradicted → Partially Supported), severity lowered (Major → Minor), confidence Medium | Fig. 3 caption, p. 3 ("after magnetization of the sample"). The reversal (C-03) and every headline assessment rest on Fig. 3a alone, so no conclusion changes. |
| C-05 (Major) | Mirroring is seen in the second orientation too | yes | none | — |
| C-06 (Major) | A uniform offset would move the outer parts as well | yes | none | — |
| C-08 (Major) | s-wave leads cannot supply unconventional behaviour | yes | none | — |
| D-01, D-02 (Major) | Ten sweeps per field; the inverted curves coincide well | yes | numbers corrected | — |
| E-03 (Major) | The outer feature sits at the In gap (dashed lines, Fig. 5a) and persists at 1.2 K | partly; identification of the moving feature in field is still not shown | none | — |
| F-03 (Major, Contradicted) | Compare branch separation (tens of mT), not field range | no | answered with evidence; confidence High → Medium | — (on that measure the values still differ by about 1.5–6 times) |
| F-04 (Major) | Worded "we suggest" | no | wording noted in the block; rating unchanged, as it is carried into the account of the mechanism without a test | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated without allowing for the different field history | Partially Supported, Minor; I-4 moved to Section 4 with its figure; later issues renumbered | group_C, synthesis, claims.json | C-02 | yes |
| 2 | M(H) temperature, factor and definition of width | Restated with both measures | group_F, ref_74, synthesis, methods, citations | F-03 | no (confidence lowered) |
| 3 | Vortex-only nonreciprocity attributed to C-009 | Reworded | group_A, group_C, group_D, methods, synthesis, citations | A-05, C-04, C-08, D-02 | no |
| 4 | s-wave statement attributed to C-007 | Narrowed | group_F, ref_83, synthesis, citations | F-05 | no |
| 5 | Fig. 4b inset statistics slightly off | Recomputed values | group_D, methods, synthesis | D-01, D-02 | no |
| 6 | Sources cited without table entries | C-015, C-016 added | citations, group_A, group_D, synthesis | A-04, D-03 | no |
| 7 | Unopened Refs. 75, 76 described | Statement about their content dropped | group_A | A-02 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the erroneous statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (metadata only; nothing rests on it). Two values within abstract-level sources are also unchecked: the 110 mT critical field (C-013, A-05) and the current density 3×10⁶ A/cm² (C-015; A-04 takes it as the paper states it). No Critical rating or Contradicted verdict depends on either being correct, except that A-04 tests the paper's arithmetic on its own figure.
