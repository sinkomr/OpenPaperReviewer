# Verification log

Done in a fresh context: yes
Web access: yes

Scope note: records were confirmed by DOI lookup (`verify_citations.py`). C-002, the source behind a Major finding, was reopened in the arXiv copy read in Phase 4; the quotations of C-001 and C-004 were matched in their arXiv copies. The abstract-only quotations (C-003, C-006, C-010) were taken as recorded and not reopened; no Major finding rests on them.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Jacquot et al. 2002 ([34]) | abstract | could not open | — | stays unverified; no verdict rests on it |
| C-008 | Ishizaki and Nagano 2019 ([30]) | metadata | could not open | — | stays unverified; B-07 also rests on the point-heater data |
| C-009 | Touloukian 1979 ([37]) | none | could not open | — | added, unverified; named in the synthesis limits |
| C-011 | Cardarelli 2000 ([41]) | none | could not open | — | added, unverified; E-04 checks the arithmetic only |

Valid: C-001, C-002, C-003, C-004, C-006, C-010 (6 sources). The titles of C-004 and C-008 were given in shortened form and are now complete.

## 2. Numbers

Recomputed with separate code (line integral of K0 over the line, linear fits of ln A and phase against offset).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, SiNx 63 Hz, 400 µm line | D_A +3 %, D_φ +5 % | +2.6 %, +5.0 % | D = 0.71 mm²/s, offsets 15-100 µm; +2 to +3 % and +3 to +6 % over other windows | yes |
| C-02, Fig. 3c readings | -20 %, +21 % | -19.6 %, +21.4 % | 0.571/0.71; 0.862/0.71; markers checked against the panel | yes |
| C-02, Si 63 Hz | D_A ≈ 16, D_product ≈ 38 | 16.4, 38.0 | D = 76 mm²/s | yes |
| C-02, loss rate | Γ ≈ 78 s⁻¹; 82, 81, 73, 78 | 82.1, 80.5, 73.2, 77.8 | r/sqrt(1-r²)·2πf | yes |
| Topic 2, loss coefficient | h ≈ 9 W m⁻² K⁻¹ | 9.4 | 78 × 3000 × 800 × 50e-9 | yes |
| C-02/C-03, off-centre probe as an alternative | not stated | does not reproduce D_φ | probe 150-180 µm from the line centre: D_A -19 to -21 %, D_φ -1 to -7 % at 63 Hz | — |
| C-02, shorter effective line | not considered | SiNx rms 0.079 (400 µm), 0.013 (200 µm), 0.005 (loss); Si rms 10.6 (400 µm), 4.6 (260 µm) | SiNx 63-341 Hz, offsets 20-98 µm, D fitted; Si 12 points read from Fig. 2f, D = 76 | **changes the finding** |
| C-01, l/μ = 4 | D_A -8 %, D_φ +19 % | -7.7 %, +19.4 % | 400 µm, offsets 15-100 µm; D_A -5 % to -12 % for a largest offset of 50-200 µm | yes |
| C-01, l/μ = 7 and 10 | D_φ +4 %, within 0.2 % | +4.0 %, -0.2 % | same | yes |
| D-02 | C_Au d / C_s d = 0.10, D 9 % low | 0.103, 9.4 % | 2.48e6×5e-9 / (3000×800×50e-9) | yes |
| D-04 (random) | 1.04; 32 %; 0.78 | 1.042; 32 %; 0.78 | 2.5/(3000×800) | yes |
| B-01 (random) | 3.4 % | 3.39 % | 76.2/73.7 | yes |
| B-07 (random) | 31 Hz | 30.8 Hz | D/(πμ²), μ = 873 µm | yes |
| E-02 (random) | 832 Hz | 833 Hz | k²D/(4π(k_Au d)²) | yes |
| E-04 (random) | 7 % | 7.2 % | (0.937-0.87)/0.937 | yes |

## 3. Quotations

All 37 claim texts were compared with the paper's text by `build_claims.py`: 31 matched exactly and 1 as words only. The unmatched ones (B-01, B-07, C-07, D-02, E-04) match once line breaks, hyphens and page footers are ignored. C-06 differs only where the extraction moves a superscript. No claim text was mislocated among those behind Major findings.

## 4. Consistency

No difference between the scrutiny blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | Sec. 4.3 says the amplitude is "strongly" affected only below 4; the threshold is "approximately"; D_product is only about 5 % off there. | in part | severity kept (the abstract and Sec. 5 say "undistorted", and a headline claim that holds in a narrower form is Major); confidence High → Medium, as the bias depends on the offset range and no tolerance is stated | — |
| C-02 (Major) | Both membranes deviate from about the same μ, as a length effect must; the line may act shorter than its nominal 400 µm. | no | verdict and severity kept (no calculation reproduces the data with the stated length, and the paper shows none); text rewritten so that heat loss is one of two open explanations, not the leading one; confidence High → Medium | — |
| C-03 (was Contradicted, Major) | The D_product collapse on Si is at μ > 100 µm, which SiNx never reaches; at equal μ the data agree; loss at a fixed rate cannot give the Si onset. | no | verdict lowered to Supported, severity removed, confidence Medium | Figs. 2f and 3c, Sec. 4.2: at μ 45-60 µm the two membranes agree within the Si scatter, so the claimed common onset and its reading as a length effect stand |
| C-09 (Contradicted, Cosmetic) | A typing slip; Sec. 4.3 has it right. | yes, in C-09 | none | — |
| D-02 (Major) | The claim is about lateral conduction ("sample-dominated in-plane heat transport"), and 90 % of the areal heat capacity is still the membrane's. | yes, in D-02 and Topic 4 | severity kept: D is presented as the membrane's value and no passage corrects for, or mentions, the gold heat capacity | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 rested on comparing D_product across different ranges of μ | verdict and check rewritten | group_C.md, 06_synthesis.md, claims.json | C-03 | yes: Contradicted/Major → Supported |
| 2 | "Not a line-length effect" and "heat loss is the leading explanation" did not consider a shorter effective line, which also fits Si better | I-1, C-02, Topic 2, summary and plain-language text rewritten; figure redrawn with a third curve | group_C.md, 05_methods.md, 06_synthesis.md, figures/ | C-02 | no (confidence High → Medium) |
| 3 | C-01 bias quoted without its dependence on the offset range | range added | group_C.md, 06_synthesis.md | C-01 | no (confidence High → Medium) |
| 4 | B-04 used the SiNx loss rate as if established | worded as an upper bound | group_B.md | B-04 | no |
| 5 | Handbooks named but absent from the citations table; two titles shortened | entries added, titles completed | citations.json, 06_synthesis.md | E-03, E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([34], the 4.7 μ criterion quoted in Table 1), C-008 ([30], the 2.75 μ edge criterion used in B-07, which also has the point-heater control), C-009 ([37], glass heat capacity), C-011 ([41], literature conductivity of soda-lime glass in E-04). No Critical or Major finding rests on any of them.
