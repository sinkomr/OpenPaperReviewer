# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

Records: `verify_citations.py` on `citations.json` returned 10 matches. Texts: the arXiv copies downloaded for this review were converted again and all 10 recorded quotations were found in them. The statements attached to C-001, C-002, C-003, C-005, C-007, C-009 and C-010 were also checked against the surrounding passages. Published versions were not opened. No outside source cited in phases 1 to 6 lacks an entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 table, I-2 | 14 crossing fillings | same within ±0.02 | linear interpolation between plotted points of Fig. S3 (re-read at 160 dpi), e.g. 1.23°, 40 meV: M_orb 0.16 → -0.27 gives ν = 1.44; M_orb - (2-ν) 0.51-0.70 and 1.09-0.80 gives 1.26 | yes |
| E-03, I-2 | shift 0.06-0.18 in ν | 0.06-0.18 | 1.44-1.26, 1.70-1.59, 1.72-1.58, 1.58-1.52, 1.51-1.44, 1.47-1.35, 1.42-1.32 | yes |
| E-03 | ΔV ≈ 79 meV | 78.7 meV | 2 × 0.47 V/nm × 0.335 nm / 4 | yes |
| B-07 block | ≈ 50 electrons (25-100) | ≈ 60 (25-160) | Δn 2.5-4×10^9 cm^-2 (Fig. E5k) × area 1-4×10^-8 cm^2; 3×10^9 × 2×10^-8 = 60 | no; corrected |
| B-07 area | A ≈ 2 µm² (1-4) | about 2-4 µm² | Fig. E1b: 10 µm bar, probe pitch about 1.6-1.9 µm, channel about 1.6-2 µm | yes, within the stated range |
| F-03 | \|C\| = 2 branches 0.40-0.47 h/e², 6-20 % short | 0.32-0.47, 6-36 % | Fig. 4c, both branches; (0.5-0.47)/0.5 and (0.5-0.32)/0.5 | no; corrected |
| F-01 | states indistinct near n = 1.10-1.16 | true there only | Fig. 2e dashed trace is nonzero again from n ≈ 1.17 to 1.45 | incomplete; see section 5 |
| A-02 | spread 0.016° | 0.016° | 1.239 - 1.223 | yes |
| B-01 | 32 % and 55 % of h/2e² | 32 %, 54 % | 0.16/0.5; 0.27/0.5 | yes |

## 3. Quotations

All 29 claim texts were matched by `build_claims.py`: 27 exact, 1 as words only (B-03), 1 not found (D-01). Both were checked by hand and are verbatim: B-03 on p. 4; D-01 on pp. 4-5, where the Fig. 3 caption interrupts the sentence in the extracted text. Quotations from the paper in the Major blocks were read against the text and are verbatim.

## 4. Consistency

Before this phase, no difference in verdict, severity or confidence was seen between the blocks and the synthesis table for the Major findings. `claims.json` was built from the registry and the corrected blocks. The synthesis line for citation verification said partial although every source in the table is confirmed; it now says all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The claim is limited to 1.2-1.3°; transport devices at 1.25° and 1.27° switch, and the window comes from a local probe | partly | reply added; unchanged, since both devices lie at or inside 1.25-1.28° | — |
| D-02 | D3's map (Fig. E3c) also shows one sign at ν = 3 | no | answered with evidence; confidence High → Medium; Major kept (one direction, one field) | — |
| D-04 | Fig. E3f, a D6 map, shows no switching jump at 1 < ν < 2 | no | verdict Cannot Evaluate → Partially Supported; confidence High → Medium; Major kept | Fig. E3f: some evidence for the claim, so it holds in a narrower form; the two-direction control is still missing |
| D-05 | D2 and D3 bracket the pristine angles, so twist angle is unlikely to cause the new reversal | no | answered with evidence; Major kept, since the ν = 3 half stays confounded | — |
| E-01 | The wording is hedged ("likely") and SOC is measured | yes, partly | none; the attribution in the abstract and E-06 goes further and other causes are not excluded | — |
| E-02 | The text calls it a "possible scenario" and a "simple model" (p. 5) | no | reply added; Major kept, because the abstract's "establish" goes on past the caveat | — |
| E-03 | With the spin term the crossings move toward the observed ν ≈ 1.25 | partly | answered with evidence; the assumption that the plotted M_orb holds without SOC is now stated | — |
| E-06 | SOC is measured and the switching differs in four devices | yes, Topic 1 and E-01 | none | — |
| F-01 | Hysteresis survives past ν ≈ 1.3, so the state has not reset | no | verdict Partially Supported → Supported; Major removed | Fig. 2e (dashed ΔRyx nonzero to n ≈ 1.45) and Fig. 2d (wide window at low field): a state that has not switched is not expected to switch on the way back |
| F-03 | Both plateaus lie inside the bistable window | no | verdict Partially Supported → Supported; Major removed | Fig. 4a,c: the two states stay distinct from n ≈ 2.8 to 3.3×10^12 cm^-2, and Fig. 4a,b identify them; the imperfect ν = 3 value and missing loop are caveats |

The severity changes for F-01 and F-03 are from Major to none: neither claim needs narrowing once the hysteresis shown is taken into account, and a direct return sweep is an extra test. Their confidence went from High to Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 and F-03 did not weigh the surviving hysteresis | Supported; issue I-3 removed; two minor notes added; headline assessments now "established" | 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-01, F-03 | yes |
| 2 | D-04 called the evidence absent although Fig. E3f bears on it | Partially Supported; I-1 and summary reworded | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-04, D-05 | yes (D-04) |
| 3 | D3's map at ν = 3 was not credited | added; confidence Medium | 03_scrutiny/group_D.md, 06_synthesis.md | D-02 | no |
| 4 | Bracketing of pristine angles and authors' replies not stated | added | 03_scrutiny/group_D.md, group_E.md, 06_synthesis.md | D-01, D-05, E-02, E-03 | no |
| 5 | E-03 did not state that the no-SOC reading assumes the plotted M_orb | assumption stated | 03_scrutiny/group_E.md, 06_synthesis.md | E-03 | no |
| 6 | B-07 range understated | 25-160 electrons | 03_scrutiny/group_B.md, 06_synthesis.md | B-07 | no |
| 7 | Review said D6 has no Rxx; Fig. E3f includes a D6 Rxx map | reworded | 00_extraction.md, 05_methods.md, 03_scrutiny/group_F.md | F-02, F-03 | no |
| 8 | Citation-verification line said partial | all | 06_synthesis.md, run.json | none | no |

Final sweep: no source is marked as an error, so no phase file uses one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Other entries of the paper's reference list that the review does not rely on were checked for their record at most.
