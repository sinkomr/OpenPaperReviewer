# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Phan 2016, J. Phys. Chem. B 120, 7681 | metadata | could not open | — | stays unverified; no verdict rests on it (Phase 4 logged the open-copy search) |
| C-012 | Tayebi et al. 2012, Nat. Mater. 11, 1074 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). Record lookup (verify_citations.py): 11 of 11 match. Quotations for C-002 to C-005, C-007 and C-008 were matched against the downloaded copies; C-001 and C-006 were re-read on PubMed Central through a fetch tool, and their quotations agree; C-009 rests on the Phase 4 abstract record and was not re-opened (it carries no verdict).

A description of C-003 was incomplete and is corrected below (corrections 2 and 3); the citation itself is valid.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 0.040 M; 34.23 g | 0.0400 M; 34.23 g | 6.846/342.30/0.5; 0.2×0.5×342.30 | yes |
| D-04 | 32 mN/m; +0.3 mN/m; 140× | 32; 0.28; 143 | 72 − 200×2×10⁻⁴×1000; 1.4×0.2; 2×10⁻⁴/1.4×10⁻⁶ | yes |
| D-05 | Ma 2000; 14 | 2000; 14 | 2×10⁻⁴×0.005×10⁻³/(10⁻³×5×10⁻¹⁰); same with 1.4×10⁻⁶ | yes |
| D-05 | about 100 µm/s; about 1 µm/s | 125; 0.9 µm/s | ∆γ h0/(4µR), ∆γ = 10⁻⁶ or 7×10⁻⁹ N/m | yes |
| D-07 | 0.02 pN; 400× below 7 pN | 0.016 pN; 445× | 10 µPa × π×5 µm×100 µm; 7/0.016 | yes |
| D-07 | drag estimate 0.03 pN | 0.034 pN | 4π×10⁻³×10⁻⁷×10⁻⁴/ln(40) | yes |
| D-03 | 496 kPa | 495.8 kPa | 200×8.314×298.15 | yes |
| D-06 | 0.2 and 10 µPa | 0.2; 10 µPa | µU/h0; divided by (1 − 0.99²) | yes |
| B-04 | 0.743 nm⁻¹; 1.93; 4.33 nm | same | (4π/0.1033) sin 0.35°; 0.707/0.367; 2π/1.45 | yes |
| B-05 | exponent about 1.7 | 1.7; linear onset t0 ≈ 25 s | ln2.2/ln1.6; (47−t0)/(73−t0) = 0.016/0.035 | yes, but see correction 4 |
| F-01 | factors 2.2–2.5 and about 6 | 2.2–2.5; 6 projected, about 1.5 spherical | Fig. 6 re-viewed; 4×900 = 3600 vs 5500 µm² | partly (correction 6) |

## 3. Quotations

All 44 claim texts were matched against paper_raw.txt: 42 exact, G-03 as words only, A-06 not found. Both were checked by hand and are verbatim: G-03 is split by a page number inside "[62, 63]", and A-06 by the line-end hyphen in "lipid-solvent". Both are Minor findings.

## 4. Consistency

No mismatch between blocks, synthesis table and claims.json after the changes; claims.json was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 | Hydrated stacks yield far more easily than a tense vesicle | yes, D-07 | none (drag estimate added) | — |
| E-01 | Tracers do move inward and tubules point inward | yes, D-01, D-02 | none | — |
| E-02 | Cited ref [55]: halting evaporation stopped myelin growth in a drying drop | no | answered with evidence; confidence High → Medium | — |
| D-04 | A positive slope still gives inward flow along the substrate; speed and force come from measurement | no | severity lowered Critical → Major | p. 12, Eq. (2), uses the measured U, and Fig. S4 shows the tracer motion; the headline on flow loses support for the slope but does not fall on this finding alone |
| D-05 | With the right slope the implied speed is near the measured one | no | answered with evidence; stays Major | — |
| D-02 | Fig. S4 tracks are coherent and radial, not noise | no | verdict raised from Unsupported to Partially Supported; stays Major | Fig. S4 (SI p. 5) |
| D-01 | Tubules visibly point inward | yes | none | — |
| C-06, C-07 | SI p. 7 already says the water swap changes several properties | no | answered: the main text (p. 10) still concludes from it; stays Major | — |
| C-08 | PEG result is a supplementary observation | yes, it is used for the Marangoni conclusion | none | — |
| C-09 | Sequence shows onset on uncovering, as in ref [55]'s drop | partly | answered with evidence; stays Major | — |
| C-10, E-03 | Growth on hydration is shown | yes | none | — |
| A-01 | A typo; the paper uses 0.2 M throughout | partly | severity lowered Major → Minor | p. 8, Fig. 7 caption and SI Table 2 state 0.2 M; no conclusion turns on a factor of 5 in concentration |
| B-02 | The claim is about where the ring deposits lipid | yes | none | — |
| B-05 | "Linear" growth with the delayed onset the text describes | partly | verdict Contradicted → Partially Supported; severity Major → Minor | p. 6 ("much delayed with respect to P1") and Fig. 3d: the points fit a delayed linear rise |
| B-06 | A side interpretation; bilayers rest on P1 | no | severity lowered Major → Minor | abstract claim rests on P1 (Fig. 3c), so no headline or conclusion changes |
| F-01 | Relative retraction in images and graph agree; area may mean surface area | no | severity lowered Major → Minor | Fig. 6a,b: shortening ratio about 0.4 and 0.5, so retraction and trend stand after a scale correction |
| F-03 | p. 13 already names hydration gradient, stiffening and osmosis | no | severity lowered Major → Minor | p. 13 ("With both driving mechanisms ceasing …") states the other causes |
| G-01 | In-droplet vesicular structures are imaged (Fig. 7a–c) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 and synthesis omitted that a positive slope gives inward return flow at the substrate | Stated; D-04 Critical → Major; D-05 adds the estimate with the literature slope | group_D, synthesis | D-04, D-05 | no |
| 2 | Ref [55]'s drying-drop result (growth stops when evaporation halts) left out where it favours the authors | Added; E-02 confidence Medium | group_E, ref_55, synthesis | E-02 | no |
| 3 | C-09 said myelins commonly form on immersion; ref [55]'s intact immersed stack gave none until punctured | Reworded | group_C | C-09 | no |
| 4 | B-05 judged Contradicted although a delayed linear rise fits | Partially Supported, Minor; B-06 Minor, no longer blocked by B-05 | group_B, synthesis | B-05, B-06 | yes |
| 5 | D-02 said inward flow not isolated from noise; Fig. S4 shows coherent radial tracks; track length range overstated | Partially Supported; wording and range revised | group_D, synthesis | D-02 | yes |
| 6 | F-01 area factor assumed projected area | Both readings given; Minor | group_F, synthesis | F-01 | no |
| 7 | A-01, F-03 severity | Minor | group_A, group_F, synthesis | A-01, F-03 | no |
| 8 | Blocked-by lists named claims that no longer block | Removed D-04 (C-07, E-01, E-02), D-02 (D-01, E-01, F-03), B-05 (B-06) | group_B to group_F | as listed | no |

Final sweep: no source is marked as an error. The phase files were searched for the superseded statements; 01 to 04 keep their phase-time notes and the blocks and synthesis carry the current judgement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (SI ref [2], cited for the sucrose concentration gradient; the review only says it was not read) and C-012 (ref [57]; only listed as not read). No verdict rests on either.

Counts after verification: verdicts 9 Supported, 15 Partially Supported, 15 Unsupported, 3 Contradicted, 2 Cannot Evaluate; severities 3 Critical, 12 Major, 20 Minor, 9 none.
