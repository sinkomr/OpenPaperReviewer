# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Chowdhury et al., ref. 32 | full text (arXiv v2) | error | unsupported (the review said the source gave the lifetime only at the collapse, not beyond it) | statement corrected; E-06 re-judged |

Valid: C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (9 sources). C-005 is not used.

Records: `verify_citations.py` matched 9 of 10. C-011 is a DataCite DOI, which the script does not find in Crossref; it was confirmed through the Zenodo record (authors, title, year, CC-BY 4.0). For C-008 the script could not compare the title because of markup in the registry record; compared by eye. C-003, C-006, C-008, C-009 and C-010 were read as arXiv copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | E_J2/h = 8.1 MHz, not 17 MHz | 8.11 MHz | J2 = 0.4318, J4 = 0.0647, J6 = 0.0034; Σ(J2n/n)² = 0.1875; 103 MHz × (5.22/8.054)² × 0.1875. Own Floquet run at Ng = 0, θac = 2.4048: the charge ±1 pair splits by 8.12 MHz. Same formula in ref. 32, Eq. 21, gives its quoted 0.5 GHz | yes |
| A-03 | 0.028; 1.30 times; n = 7.3e3 | 0.0279; 1.29 times; 7.4e3 | (2π/Φ0) × 0.49 × 270 pH × 70 nA = 0.02814 with these factors, 0.02789 from IS = 34 nA; against 0.49 × 0.49 × 0.09 = 0.02161; (2.405/0.0279)² = 7.4e3 (0.02814 gives 7.3e3) | yes within rounding of Table II; wording changed |
| A-04 | 121.6 kHz from Eq. C19 | 121.1 to 121.5 kHz | (pφzpf)²/8 × √(8 × 103 MHz × 5.22 GHz), pφzpf = 0.02161 to 0.02165 | yes |
| A-01 (Fig. 19, read again at 400 dpi) | P(1,1) 0.8, 0.7, 0.4 to 0.6; P(0,0) 0.75 at 12e3 | the same within ±0.05; lowest P(1,1) about 0.35 just past 12.3e3 | by eye against the axis | yes; low point added |
| A-05 | 1.24e4 | 1.24e4 | (2.405/0.0216)² | yes |
| C-01, C-02, C-03 | 109 of 125; 0.60 GHz; rms 15, 27, 66 to 77 MHz; E_J scale 1.007 | the same | reviewer's scripts re-run on the released data | yes |
| Synthesis section 2 | maximum 1.21 GHz | 1.209 GHz at θac = 3.78 | the same re-run | yes |
| C-07 | satellite 98 to 118 MHz below, 2.0 to 3.4σ, three of four windows | the same | script re-run | yes |
| E-07 | 0.999 | 0.999 | exp(−πΔ²/2v), Δ = 2π × 1 MHz, v = 2π × 1e16 Hz/s | yes |

The scripts re-run in the third to eighth rows are the reviewer's own, so they check reproducibility, not independence of method. The B-03, A-03 and E-07 calculations were written afresh.

## 3. Quotations

All 39 claim texts match the paper's text exactly (`build_claims.py`). The longer quotations in the scrutiny blocks and the synthesis were matched mechanically; none was unmatched. Source quotations for C-001 to C-004, C-006 to C-010 were matched against the arXiv texts; the C-011 quotation is from the released Figure 4 notebook.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | 'Detrimental' means spoiling the observation; App. G says the loss is too weak to do that, and the dips are extrinsic | not in the block | answered with evidence; severity kept; confidence High to Medium | — (App. G supports the narrower form only: Fig. 19 shows 15 to 25 point dips below the collapse and the abstract says 'any' without the condition) |
| F-01 (was Major) | The claim is a new limitation, not new averaging; neither Wilson et al. nor ref. 32 states the collapse as a limit on drive power | partly: the block conceded that the experiment shows the limitation | verdict raised to Supported, severity removed | p. 2 (similar averaging acknowledged, ref. 34) and p. 5 to 6 outlook (the limitation is stated as following from the dependence of drive processes on E_J). The measured collapse (Fig. 3, Fig. 4) establishes it, and no opened source states it earlier |
| F-02 (was Major) | 'This phenomenon' is the upside-down stabilisation named in the sentence before; magnitude-only data such as Wilson's cannot show it | no: the block read it as 'collapse and inversion' | verdict raised to Supported, severity removed; the missing citation kept as a point in synthesis section 4 | p. 2, last paragraph of Concept (antecedent) and p. 4 ('does not provide direct evidence of the inverted regime'). The claim survives because the sign-sensitive evidence (Fig. 4) is not in the 2007 work |

B-03 is Contradicted but Minor; its basis (Eq. C12 and stated parameters) was recomputed above.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 judged against a wider phenomenon than the sentence names | re-judged | group_F, ref_W1, synthesis, claims.json | F-02 | yes: Partially Supported, Major → Supported |
| 2 | F-01 lowered for a mechanism being known, though the claim is about a limitation | re-judged | group_F, ref_W1, synthesis, claims.json, 05_methods (P-14) | F-01 | yes: Partially Supported, Major → Supported |
| 3 | Ref. 32 said not to cover drive beyond the collapse; its text and Fig. 4d do | statement corrected, E-06 re-judged | group_E, ref_32, synthesis, citations.json | E-06 | yes: Partially Supported, Minor → Supported |
| 4 | A-01 did not answer App. G's own defence; confidence High for a judgement about wording | defence added; Medium | group_A, synthesis | A-01 | confidence only |
| 5 | A-03 rounding; design-simulation origin of the circuit values not stated | 7.4e3, 1.29; stated | group_A, synthesis | A-03 | no |
| 6 | Fig. 4 AC-Stark axis read as independent; the released notebook converts it with the same Bessel model and χz | stated | group_C, 05_methods | C-04 | no |
| 7 | F-03, F-04 attributed a qubit proposal to ref. 30 | ref. 30 derives the term; ref. 31 proposes the qubit | group_F | F-03, F-04 | no |
| 8 | A statement attached to refs. 68 to 70, which were not opened | reworded so that nothing rests on them | group_E | E-02 | no |
| 9 | ref_W1 gave the citation verdict 'Contradicts' to a work the paper does not cite | removed | ref_W1 | F-01, F-02 | with 1 and 2 |
| 10 | Independent support for B-03 not recorded | ref. 32 Eq. 21 added as basis | group_B | B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001 is marked corrected and is used only as now described.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened where an arXiv copy was read. Refs. 68 to 70 and the other background references were checked for record only, and no statement of the review rests on their content. No new search for earlier statements of the F-01 limitation was made in this phase.
