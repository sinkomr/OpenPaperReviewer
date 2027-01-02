# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by scripts/verify_citations.py; source texts were the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wang et al., arXiv:2503.00837 | full_text | error | unsupported | D-07 and I-2 reworded to what the source says; verdict re-judged, unchanged |
| C-010 | Liu et al., Phys. Rev. Lett. 136, 016602 (2026) | metadata | could not open | — | stays unverified; used only for a pointer marked as unverified |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011, C-012 (10 sources). Records: 9 matched; C-005, C-011 and C-012 lacked a year in the reference text (added). C-007's recorded quotation did not cover the v = +2 statement attached to it; the copy was reopened, the quotation replaced and the statement worded as an absence of report.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, D-05, I-1: Fig. 2(f) at B = 0 | Rxy 0.72–0.76, Rxx 1.15 h/e² | 0.73–0.78, 1.15 | pixel reading of enlarged crop against axis ticks | yes (within ±0.05) |
| D-04: Fig. 2(f) at 0.1 T | Rxy 1.0, Rxx 0.62 | 1.0, 0.62 | same | yes |
| I-1: Figs. 3(d), (e) at B = 0 | "about the same" as Fig. 2(f) | Rxx 1.1, Rxy 0.8 | pixel reading | values now stated |
| D-05: Hall angle | 0.65 | 0.64 | 0.74/1.15 | yes |
| D-07, I-2: ridge slope, Fig. 2(e) | −0.16 to −0.23 /T (0.817, 0.833); −0.12 (0.850); ±1 in C | about −0.15 to −0.35; 0.850 poorly defined (0 to −0.4) | linear fits to colour-thresholded edges and centres over 0.12–0.6 T | range and precision overstated; restated |
| Středa slope | 0.042 /T | 0.0422 | A = (√3/2)(14.2 nm)² = 1.746e-16 m²; A/(h/e) | yes |
| C-02: Fig. 1(d) at 0.15 T | 0.02–0.04 h/e² | 0.025–0.04 | 1173 px per h/e² from ticks 0 and 0.7 | yes; verdict holds |
| C-01: Fig. 1(d) at B = 0 | Rxx 0.12 h/e² | 0.18 | (922−708)/1173 | no; corrected |
| B-01 | 14.21, 14.44 nm; 0.31° | 14.21, 14.42; 0.313° | moiré formula at δ = 0.017, 0.01673 | yes (14.42 vs 14.44, no effect) |
| C-04 | 0.214 meV | 0.214 | 2 × 1.24 K × 0.08617 meV/K | yes |
| D-14, D-15 | 0.11 meV; ratio 0.52 | 0.109; 0.52 | 1.27 × 0.08617; 0.11/0.21 | yes |
| E-02 | 7 gapless, 1 unsure, 16 gapped |C| = 1 | same | counted in Fig. 4(a) | yes |

## 3. Quotations

41 claim texts matched by script: 38 exact, 2 as words only (E-02, E-05), 1 not found (E-08). All three were checked by hand against the extracted text; the differences are symbols in the extraction, and the claims are verbatim and correctly located.

## 4. Consistency

claims.json is built from the registry and the blocks. No difference between blocks and Appendix A was found by build_claims.py and the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | p. 4 says Rxx stays large, likely from the competing C = 0 state; Rxx → 0 and Rxy = h/e² in field (Figs. 3(d), (e)) | yes, I-1 | none (Major: the abstract and p. 4 go on to state an intrinsic, zero-field state) | — |
| D-05 | the Rxy loop at B = 0 is large and sign-reversing | yes, D-05 "strongest reading" | none | — |
| D-06 | Hall sign reverses with D in Figs. 2(b), 3(b) | yes, D-06 | none | — |
| D-07 | quantized Rxy ≈ −h/e² with small Rxx from 0.1 to 0.8 T (Figs. 3(f), (g)) | only partly | answered with evidence (no Středa slope or loop; fixed ν = 2.03 lies on the other side of ν = 2 from a C = −1 line) | — |
| E-01 | claim is hedged ("can originate", "possible explanation", p. 2; mechanism to be developed, p. 6); Fig. 4(c) shows near-degenerate bands | yes, I-3 | none (Major: abstract says "demonstrate"; no band-weight test) | — |
| A-06 | significance statement; "promising platform" is a prospect | yes, A-06 | none (Major: follows D-04) | — |

No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-005 credited with reading large-slope features as not C = −1 | reworded to what it reports, including an incipient Chern phase at v = 2 | group_D, ref_9, synthesis, citations | D-07 | no |
| 2 | ridge slope range and ±1 precision in C too narrow | range widened, precision claim removed; fixed-ν argument and authors' reply added | group_D, synthesis | D-07, D-06 | no |
| 3 | C = 1 Rxx at B = 0 read as 0.12 h/e² | 0.18 h/e² | 00_extraction, group_C | C-01 | no |
| 4 | Rxx range at ±0.15 T stated per sign inaccurately | 0.025–0.04 h/e² at both | group_C | C-02 | no |
| 5 | "report no v = +2 QAH state" stated as a finding of [3], [5] | worded as absence of report; quotation for C-007 replaced | group_E, ref_3, synthesis, citations | E-07 | no |
| 6 | C-006 listed for a trivial v = 2 insulator its quotation does not show | removed from that sentence | group_D, citations | D-02 | no |
| 7 | "about the same" for Figs. 3(d), (e) | values stated | synthesis | D-04 | no |
| 8 | years missing in three arXiv references | added | citations, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the pointer in A-06, Phase 1 and synthesis §6 that a later paper reports an odd-Chern QAH effect at even filling in heptalayers, by its title). No verdict or severity rests on it.
