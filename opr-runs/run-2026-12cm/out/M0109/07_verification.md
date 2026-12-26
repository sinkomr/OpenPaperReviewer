# Verification log

Done in a fresh context: yes
Web access: yes

The verifier is a sub-agent on the same model as the review (claude-sonnet-5-6); no different effort was reported to it, so `run.json` lists no second model.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | no source in the table was found in error | | | | |

Valid: C-001 to C-013 (13 sources). `verify_citations.py` matched all eleven draft records (C-006's title is MathML in the record; compared by eye). C-012 and C-013 were added for the statement about Ref. [45], which had no entry; their records and abstracts were read from OpenAlex. Recorded quotations of C-001 to C-011 were compared with the local text copies; those broken by two-column layout (C-001, C-002, C-003, C-009, C-010) were checked by eye. The correction notices on Refs. [7] and [8] (Phase 1) are record-level remarks that no claim or finding rests on; they were not rechecked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, I-3 | ⟨r⟩ ≈ 40 a0 at 0.9 G, below R_vdW | ≈ 125 a0 | single s-wave channel, -C6/r^6, C6 = 2250, hard wall near 18.4 a0 tuned to a level at -3.1 MHz, finite differences in ln r; 1/(2κ) = 42 a0 is invalid at \|E\| ≈ E_vdW | **no** |
| A-05 | R_vdW 80 a0; E_vdW h × 3.5 MHz | 80.3 a0; 3.46 MHz | (M C6)^(1/4)/2; ħ²/(M R²) | yes |
| D-01, D-02, D-03, D-05 | RMS 0.120, 0.236; N 56, 41; common points 0.120/0.245 | same | reviewer's figure-extraction script rerun | yes |
| D-06, I-1 | k = 1 "about 0.9 MHz off at 0.9 G" | the paper gives this for k = 0.95 | p. 3 | **no** |
| D-06 | k = 0.625/1 ≈ 0.63; \|C6ani\| 3.3 a.u. | 0.625; 3.25 | 0.625 × 5.205 | yes |
| E-01, I-2 | pole factor 1.09, 1.11, 1.49 | 1.093, 1.112, 1.487 | 1 + 1.9/(21.9 − B) | yes |
| E-01 | "much of the rise" is the resonance | part of it | 110/1.093, 124/1.112, 270/1.487 = 101, 112, 182 a0 | **no** (overstated) |
| E-02 | values agree within about 1.5–2 σ | 1.1 to 1.9 σ | 122(10) against 136(8), 140(7), 220(50) | yes |
| B-02 | 8.0 MHz; equal at 4.6 G | 8.04 MHz; 4.63 G | 6ħ²/(M a_dd²); gJ μB/h = 1.738 MHz/G | yes |
| B-01 | C6(B) 1040 a.u. at 1 G, 47 at 22 G | 1037; 47 | Eq. (4) | yes |
| A-03 | 0.54 % | 0.544 % | 0.108/19.87 | yes |
| C-03 | 3 to 45 a.u. | 3.3 to 45 | 14/4.2, 188/4.2 | yes |

## 3. Quotations

All 28 claim texts were matched: 19 exactly, 4 as words only (A-03, E-02, E-03, E-06) and 5 not found (B-01, B-02, C-02, D-02, E-05). All nine were compared by hand with `paper.txt` and are verbatim apart from line breaks, hyphenation and mathematical layout. The quotation from p. 3 in D-04 is verbatim. A-06 was verbatim, but the review had misread it: the 10 kHz refers to the contribution of measurement uncertainties to the RMS uncertainty, not to the energies.

## 4. Consistency

The draft `claims.json`, the blocks and the synthesis table were rebuilt with `build_claims.py --write` after the changes. A-05 is the only verdict or severity change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The paper's own definition is size above the van der Waals length, and the state meets it | no | verdict raised to Supported, severity removed | p. 1, "size exceeds the van der Waals length": with ⟨r⟩ ≥ 125 a0 against about 80 a0, the claim stands as written; only the stricter universal regime is not reached at low field |
| D-06 | A sufficiency claim; k = 0.625 matches a published value; the k ≈ 1 misfit is below 3.3 G | partly | answered with evidence; Major kept (the abstract claims the full range and the conclusion cites [24, 30]) | — |
| E-01 | Eq. (4) implies a field-dependent background; the second family differs because of closed channels | partly | answered with evidence; pole statement weakened; Major kept | — |
| E-02 | Hedged as "plausible" with preliminary values that are compatible with the data | no | answered with evidence; Major kept (one of the two stated conclusions) | — |
| E-04 | The dipolar mechanism of Eq. (4) is general to lanthanides | partly | answered with evidence; Major kept (no size is established) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ⟨r⟩ at low field used an asymptotic formula outside its range, giving a size below R_vdW | Numerical estimate; I-3 removed as a Major problem, kept as a minor caveat | group_A, 06, 05, ref_32 | A-05 | yes: Partially Supported, Major → Supported |
| 2 | "Below 10 kHz" treated as the uncertainty of each energy; residuals called 12 times larger than it | Restated as the contribution to the RMS uncertainty; comparison removed | group_A, group_D, 05, 06, 00 | A-03, A-06, D-01 | no |
| 3 | The 0.9 MHz offset at 0.9 G was attributed to k = 1 | Attributed to k = 0.95; note on different C6iso and point sets | group_D, 06 | D-06 | no |
| 4 | Pole factor said to explain much of the rise to 270 a0 | Values with the factor divided out added; part of the rise | group_E, 06 | E-01 | no |
| 5 | Preprint of Ref. [24] described only through its eigenvalue spread | Its Table 6 value, 1.36 a.u. (k ≈ 0.26), added | group_C, ref_24, 06, citations | C-04, D-06 | no |
| 6 | Ref. [45] statement had no citation entry; author list error missed | C-012, C-013 added; Kosloff is not on the 022504 record | citations, 01, 06 | none | no |
| 7 | Citation-verification status "partial" with every listed source confirmed | "all" | 06, run.json | none | no |

Final sweep: no source was marked as an error. The phase files were searched for remaining uses of the corrected statements (A-05 size, I-3, the 10 kHz comparison).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. The published version of Ref. [24] was not opened (C-04 is stated for the preprint), and journal sources were read as arXiv versions.
