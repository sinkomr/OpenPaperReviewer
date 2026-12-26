# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-009 (9 sources). Record lookup: 9 of 9 match.

Fixes to entries that were not errors of attribution: the quotations of C-003, C-004 and C-008 were replaced by passages that show the statement attached to them (the cubed term; the onset and longitudinal-field test; anisotropy and reduced α). C-007 now carries the published title.

Missing source found: ref. [39] of the paper (Schaak et al. 2005) had not been opened, although the Contradicted verdict on B-02 depended on what the cited set reports. Its abstract was read (added as C-009) and gives TC = 1.10 K for Ag2Pd3S. No open copy was found (OpenAlex and arXiv title search). Ref. [40] has no abstract in the index and no open copy listed; it was not opened and nothing in the review rests on it.

C-001 and C-002 were re-read as abstracts from their OpenAlex records. C-003, C-004, C-005, C-007 and C-008 were checked against the local arXiv copies; C-006 was searched for the ratio ranges, which it does not state.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 orbit sizes | 212: 12, 8, 4; 213: 24, 8, 8 | same | group closure of each space group applied to Table S1 points | yes |
| D-02 inset values | 0.288 (1.24 K), 0.278 (1.50 K), 0.212 (2.2 K) | same | inset rendered at 800 dpi | yes |
| I-1 "Δ 0.30-0.31 below TC" | 0.30-0.31 | 0.295-0.340 | nine plotted points | no, corrected |
| D-03 means | 0.261, 0.249; 0.011 ± 0.017 | 0.2606, 0.2492; 0.0114 ± 0.0170 | means and standard errors of 5 + 5 points | yes |
| D-03 χ²/dof | near 7 | 6.8 | about the mean, σ = 0.010, 9 dof | yes |
| D-04 temperatures | 7 of 10 | same | Fig. 2e, 2f | yes |
| D-01 internal field | 0.21 µs^-1, 0.25 mT | same | √(0.30² − 0.21²) / 0.8516 µs^-1 mT^-1 | yes |
| C-01 α-model | 12.7 at 0.93 K; 0.008 at 0.13 K | 12.67; 0.0075 | α = 1.43, TC = 0.96 K, γ = 6.99 | yes |
| C-02 jump in α-model | 0.93 | 0.94 | 1.426 × (1.43/1.764)² | no, corrected |
| C-02 C/γT | 0.39, 0.36, 0.41 | 0.39, 0.36, 0.41 | Cp/(6.99 T) at 0.059, 0.114, 0.172 K | yes |
| C-02 power law | T^2.6 | T^2.63 | ln(1.015/0.0099)/ln(0.29/0.05) | yes |
| C-05 λ | 421, 376, 466 nm | 421.5, 375.9, 466.8 nm | Eq. 3 with b = 0.0593, without and with the cube; 4.59^-0.5 µm | yes |
| F-03 eigenvalues | 1.656, 0.486, 0.245, 0.142, 0.070 | same | diagonalization of Eq. 19, b_i = 1/(2i+1) | yes |
| B-03 | ±0.25 mT, 2.77 mT | same | 2.2(2)/(1 − (0.5/1.1)²) | yes |
| B-07 | 506 K, ±37 K | 505.9 K, ±37 K | θD formula; 22%/3 | yes |
| B-08 | 0.42 | 0.420 | inverse McMillan | yes |
| C-04 | 1.04 | 1.043 | 7.0/(6.99 × 0.96) | yes |

Fig. 1f and S3 values near TC were compared by eye with the rendered figures and agree.

## 3. Quotations

All 37 claim texts were matched against the paper text. Ten were not found on the first pass. Nine differed only by line-break hyphenation left inside the text (B-01, B-04, C-02, C-07, D-01, D-05, E-03, E-06, F-03); the hyphenation was removed. C-08 contained a garbled extraction of a fraction and was rewritten from the page. Three still do not match mechanically and are verbatim by hand: C-02 and F-03 ("electron-phonon" and "loop-supercurrent-ordered" have real hyphens at line ends) and C-08 (the printed fraction is written TC/λ−2eff).

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Refs. [39] and [40] report 1.1 K, so "consistent with earlier reports" is correct | no | verdict lowered (Contradicted to Partially Supported), severity Major to Minor | p. 2, the citation of [37–40]: ref. [39] reports 1.10 K. TC = 1.1 K for this sample and every conclusion stand; only the omission of the 2.25 K value needs correcting |
| A-01, A-03 | Table S1 has a typographical slip; the handedness is a label | yes | none | — |
| C-01 | The curve in Fig. 1f follows the symbols | yes (the stated parameters do not give it; no competing model) | none | — |
| C-02 | TF-µSR also saturates, so the gap is nodeless | yes, in I-3; it does not show isotropy | none | — |
| C-03 | Fig. 1f is Cel derived from the S3 data | yes (values differ near TC) | none | — |
| C-07 | λ^-2 is flat at low T | yes | none | — |
| D-01, D-06 | TC is 1.1(2) K and two runs plus PCA show a change | yes | none | — |
| D-02 | 1.24 K is within the TC uncertainty | yes: 1.50 K is also elevated | none | — |
| D-03 | The shaded band shows a step | yes: several points fall outside it and 2 K is high | none | — |
| D-04 | PCA shows a model-free step between 0.75 and 1.1 K | yes: three temperatures missing, cause unidentified | none | — |
| F-03 | The paper says only "suggests" | yes: verdict is Partially Supported | none | — |
| G-01 | The specific-heat jump and gap ratio are non-BCS | yes: anisotropy is not unconventional pairing | none (Unsupported was considered; the narrower statement of superconductivity in a chiral multifold metal stands) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 judged without opening ref. [39], which supports the statement | rewritten; ref. [39] added; main problem I-3 moved to the minor points and later problems renumbered | group_B.md, 06_synthesis.md, citations.json | B-02 | Contradicted/Major/High to Partially Supported/Minor/Medium |
| 2 | F-02 called Contradicted although β'/β > 0 is exact where the free energy is bounded (β > 0) | narrowed to β > 0 | group_F.md, 06_synthesis.md | F-02 | Contradicted to Partially Supported (Minor, High unchanged) |
| 3 | Δ range below TC omitted the 0.340 point | 0.295-0.340 | 06_synthesis.md | D-02 | no |
| 4 | α-model jump 0.93; attribution to [C-008] broader than the source | 0.94; wording narrowed | group_C.md | C-02 | no |
| 5 | Claim texts not verbatim | fixed (section 3) | registry, scrutiny blocks, claims.json | B-01, B-04, C-02, C-07, C-08, D-01, D-05, E-03, E-06, F-03 | no |
| 6 | Quotations and one title in the citations table | replaced | citations.json | C-05, D-01, C-01, C-02, G-03 | no |

Final sweep: no source is marked as an error. Ref. [38] is still cited, for the 2.25 K value it reports.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Paper references [40], [5] and [50] were not opened, and no verdict rests on them. Published versions behind the arXiv copies, and the full texts of C-001, C-002 and C-009, were not read.
