# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001 to C-011 (11 sources). Record lookup: 11 of 11 match. Recorded quotations for C-001 to C-008 and C-010 were matched against the downloaded text; C-009 against the OSTI abstract (abstract only). C-002 and C-008 were reread where findings rest on them. C-011 was unverified before this phase; an open copy (arXiv:cond-mat/0503565v1) was opened and its relevant passages read.

## 2. Numbers

Figure values were reread on crops rendered at 300 dpi (400 dpi for Liu et al.).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, fit at 296 K | R 0.22 fitted, 0.15 measured; σ1 0.12 vs 0 | 0.22–0.23, 0.146; 0.12–0.13 vs 0 | Fig. S4(a,b) | yes |
| C-02, K∞ per (10³ cm⁻¹)² | 0.433 meV | 0.433 meV | ε0·d_c·(ħω)²/e², ħω = 0.124 eV, d_c = 5.1 Å | yes |
| C-02, L2 ωp | 2900, 3250, 7730 cm⁻¹ | same | Fig. 3(b); S4(b) peak 2900²/(60·1200) = 117 S/cm | yes |
| C-02, L2 ratio | 7.1; '5' matches neither | 7.1 from 296 K; 5.0 from 448 K | (7730/3450)² = 5.02 | no: corrected |
| C-02, Fig. S6(b) L2 ratio | about 25 | about 25 | 24.7/1.0 | yes |
| D-03, L1 K∞ | 4.7 → 11.8 meV | 4.7 → 11.7 | Fig. S6(b) | yes; "roughly doubles" corrected to "more than doubles" |
| B-02, B-05 | +33, −72, −39; 42 by 530 K | same | Fig. 2(b); 33/72 = 0.46 | yes |
| A-06, σ(0) and ρ | 2.1 kS/cm, 0.47 mΩ·cm | 2.13, 0.47 | 3450²/(60·93) | yes |
| A-06, Liu et al. | ρ(300 K) ≈ 2 mΩ·cm; σ1(1000) 0.25 | 1.9; 0.256 | their Fig. 1(a,e) | yes |
| A-06, Liu et al. at 2300 and 4000 cm⁻¹ | stated as room-temperature comparison | 0.25–0.33, weak shoulder, at 150 K only | their Fig. 2(a); Fig. 1(c) stops near 1600 cm⁻¹ at 300 K | no: corrected |

## 3. Quotations

All 37 claim texts were matched mechanically: 28 exact, 4 as words only, 5 not found. The unmatched and words-only texts of Critical or Major claims (A-03, A-06, D-04, E-01) and C-02 and D-05 were checked by hand and are verbatim apart from line breaks, a page break and symbols. F-02, B-03 and B-06 were not checked by hand (not Critical or Major).

## 4. Consistency

claims.json was rebuilt from the registry and blocks. D-01 (Major) was missing from the issue headings of the synthesis and was added to I-2. No other mismatch remained after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | The decomposition is stated to be phenomenological and model dependent (p.4); the centres converge smoothly with small error bars | partly | answered with evidence: Abstract and Summary drop the caveat; separation is smaller than the widths; identical oscillators fix only their sum. Kept Critical: no narrower statement about two excitations is shown by the data | — |
| D-04 (Critical) | The wording is "point to"; tilt removal is expected to change dz2 states | yes | none; the optical change itself is B-01, a separate claim, and nothing orbital-specific survives | — |
| D-02 | Fig. 4 bands (tilted cell) show two antibonding branches; p.4 allows a different alignment of bands | no | answered with evidence: the tilted cell keeps the mirror, folded copies keep parity, and alignment does not change parity. C-002's finite-kz, rotation-promoted low-energy term added as an alternative. Kept | — |
| D-03 | "Bonding branches" means the two in Fig. 4 | yes | none: the claim is that the splitting grows in the tilt-free cell, which has one | — |
| D-01 | L4 and L5 are hedged ("could respectively") | yes | none: the Fig. 4 caption is unhedged | — |
| C-02 | "5 times" is across Tst; Fig. 3(b) gives 5.0 from 448 K; L2 and L3 do gain most | no | verdict lowered (Contradicted → Partially Supported), severity lowered (Major → Minor) | Fig. 3(b) and its caption ("5 times for L2", "across Tst"). L2 and L3 have the largest low-energy gain in both Fig. 3(b) and Fig. S6, so no conclusion changes; the Fig. S6 values still need correcting |
| B-02 | The paper says the loss is only partially recovered | no | verdict lowered to Supported (Partially Supported, Major → none) | p.3, "Because this loss is only partially recovered at lower energies…", and Summary p.5; the Abstract does not say the transfer is complete, and a caveat the paper states is at most Minor |
| B-05 | Fig. S3 and p.3 show the change sharpening across Tst; phases coexist over a range | yes | none: holds for the low-energy part only, so Major | — |
| A-03 | Cycling is stated; temperature was capped at 450 °C against deterioration (SI B) | yes | none: still asserted without data | — |
| A-06 | The claim is about these spectra; samples differ; Liu's broadband curve is at 150 K | partly | answered with evidence: the difference is present at 300 K near 1600 cm⁻¹ and in resistivity; this paper's minimum deepens on cooling (Fig. S4(a)), so 150 K would not be expected to remove it (inference). Kept Major, Medium | — |
| E-01 | Stated as a route, not a mechanism | yes | none: the link to the relevant orbitals rests on D-04 | — |
| E-02 | The body says the two transitions are not identical and speaks of a "reference point for understanding" | partly | answered with evidence: the Abstract claim is broader than that wording. Kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "5 times matches neither" ignored that Fig. 3(b) gives 5 from 448 K | Rewritten; moved from the Critical issue to minor points | group_C, synthesis | C-02 | yes: Contradicted/Major → Partially Supported/Minor |
| 2 | Partial transfer, stated by the paper, rated Major | Verdict Supported; removed from I-3; added to section 2 | group_B, synthesis, 05_methods | B-02 | yes: Partially Supported/Major → Supported |
| 3 | Liu et al. 150 K values presented as a room-temperature comparison; 300 K curve ends near 1600 cm⁻¹; weak shoulder near 4000 cm⁻¹ not mentioned | Temperatures stated; 300 K comparison made at 1600 cm⁻¹ | group_A, synthesis, ref_uncited_liu | A-06 | no |
| 4 | "Fit misses the data where L2 and L3 sit" | "On the low-frequency side of the pair" | group_C, synthesis | C-01 | no |
| 5 | D-02 did not address Fig. 4's tilted-cell bands or C-002's alternative for in-plane low-energy weight | Both added | group_D | D-02 | no |
| 6 | D-01 absent from section 3 headings | Added to I-2 | synthesis | D-01 | no |
| 7 | C-011 unverified | Opened; status confirmed; verification set to all | citations.json, run.json, synthesis, 05_methods | — | no |
| 8 | "et al. et al." in the sources table; "roughly doubles" | Fixed | synthesis, group_D | D-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-009 was read as an abstract only; other sources were read as preprints, several only in the relevant passages. References [2]–[6], [12]–[14], [16] and [17] were checked as records only; no finding rests on them.
