# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Kangas et al. 2012 (ref. 11) | metadata | could not open (no abstract returned) | — | kept, unverified; F-01 says it was judged by title |
| C-016 | Thiede et al. 1998 (ref. 12) | metadata | could not open | — | same |
| C-017 | Moze et al. 1998 (ref. 13) | metadata | could not open | — | same |
| C-018 | Niemann and Jeitschko 1995 (ref. 14) | metadata | could not open | — | same |

Valid: C-001 to C-014 (14 sources). All 18 records match the registry lookup (`verify_citations.py`). C-012 to C-018 were cited by F-01 without table entries and were added. C-009 to C-011 were opened as abstracts in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 table, E-01 | 45° below mean of 0° and 90°, 100-300 K | same | independent pixel read of page 9 at 300 dpi: 100 K 0.81 vs (0.92+0.98)/2; 200 K 0.58 vs 0.745; 300 K 0.52 vs 0.655 | yes |
| E-01 | 90°/0° about 1.8 at 20 K | 1.85 | 2.40/1.30 | yes |
| E-02 (old) | 45° step needs about 2 µg O2 per mg | arithmetic right (1.8 µg), premise wrong | 0.4e-3 × 1e4 Oe / 1337 g/mol × 1 mg = 3.0e-6 emu; /1.7 emu/g. The step is downward on warming; the oxygen jump is upward | no: removed |
| E-02 (new) | ZFCW rise at 0° about 0.07e-3, under 1 µg O2 | 0.3 µg | (1.234 − 1.165)e-3 × 1e4 / 1337 × 1e-3 g = 5.2e-7 emu; /1.7 emu/g | yes |
| B-07 | 0.07 Å shift adds about 0.005 Å² | 0.0016 Å² | Ueq gains d²/3 | no: corrected |
| B-07 | Ir shifts up to about 0.1 Å | 0.102 Å | reran the mapping script; Table S2 also puts supercell Ir2 0.19 Å and Ir3 0 Å from the same ideal position | yes |
| B-07, I-3 | Ir1 Ueq 0.0099 vs "0.0026-0.0065", "about twice" | sites derived from average Ir1 are Ir2-Ir4, 0.0046-0.0065; ratio 1.5-2.2 | Table S2 | no: corrected |
| C-02 | Sm-Ir1 +3.1%, Sm-Ir2 +0.3%; a +0.81%, c +0.14%, V +1.8% | same | ratios to C-001 values | yes |
| A-02 | Al30.8 | 30.76 | (56 + 4×0.58 + 8×0.40)/2 | yes |
| B-05 | Al06-Al08 1.28 Å | 1.278 Å | Table S2 coordinates | yes |
| D-02 | 91 and 337 J mol⁻¹ K⁻¹ | 90.7, 336.5 | two-Debye integral | yes |
| A-03 | Al 30.8 ± 1.3 | same | 2×75.5/4.9; 4.2% relative | yes |

## 3. Quotations

All 29 claim texts were matched mechanically: 24 exact, 3 as words only (A-04, D-01, F-01), 2 not found (A-01, a superscript and line break; B-03, an overbar). All five were checked by eye and are verbatim. Citations [32]-[34] for E-05 are on p. 2, not p. 11; location notes corrected.

## 4. Consistency

`claims.json` was built from the registry and blocks. E-02's short description in the synthesis added the word "intrinsic", which the claim does not use; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The sentence is a comparison: no Cp or R anomaly, so not a bulk transition; the ZFCW maximum appears at 0°, on a principal axis, as well as 45°; the CEF origin is stated as untested | partly | verdict Unsupported → Partially Supported; severity Critical → Major | p. 10 ("absence of a corresponding heat-capacity anomaly ... substantial entropy change"), Fig. 4c, 4d. The "rather than a bulk transition" half survives on these data. The positive "anisotropic crossover" half needs evidence it lacks, which is the Major test, not the Critical one |
| D-03 | The text gives the range as 100-330 K; Cp and R cover 50 K and carry the comparison | no | severity Major → Minor (verdict unchanged) | p. 9, Fig. 4c, 4d: with the lattice item removed, the classification stands on heat capacity and resistance as before |
| E-01 | The sentence is qualitative; 0° and 90° differ and 0° shows the feature | yes, in E-01 | none: the 45° data break tensor symmetry, so the claim needs evidence it lacks | — |
| B-07 | "Largely preserving" the framework allows small Ir shifts; Al sites do order | yes, in B-07 | none: the sentence and title give the superstructure to Al, and the Ir share is untested | — |
| C-02 | p. 8 says structural and electronic effects cannot be separated | yes, in C-02 | none: the abstract attributes the response to chemical pressure and ignores that caveat | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The oxygen estimate applied an upward susceptibility jump to a step that falls on warming | Estimate replaced; oxygen kept as a possible contributor to the ZFCW rise only | group_E, 06 | E-02 | with #2 |
| 2 | E-02 rated as not standing in any form | Narrower form stated | group_E, 06 | E-02 | yes: Partially Supported, Major |
| 3 | D-03 severity too high | Minor; moved to section 4 | group_D, 06 | D-03 | severity only |
| 4 | E-02 and E-05 listed as blocked, though each fails independently | Blocked-by removed | group_E | E-02, E-05 | no |
| 5 | Feature "most pronounced" and large step at 45° stated without saying FC | Said to be FC | group_E, 06 | E-01, E-03 | no |
| 6 | B-07 displacement arithmetic and Ueq comparison | Recomputed | group_B, 06, group_C | B-07, C-06, C-02 | no |
| 7 | "Abstract and title" omit the C-02 caveat; the title does not mention chemical pressure | "Abstract" | group_C, 06 | C-02 | no |
| 8 | F-01 relied on sources with no table entry; F-02 judged from titles only | Entries added; abstracts read; F-02 confidence Low → Medium | group_F, citations | F-01, F-02 | confidence only (F-02) |
| 9 | Citation page for E-05 | p. 2 | registry, ref_32 | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 to C-018 (refs 11-14). Only the F-01 remark that they concern aluminides rests on them, by title. F-01's verdict rests on refs 7-10, which were read.
