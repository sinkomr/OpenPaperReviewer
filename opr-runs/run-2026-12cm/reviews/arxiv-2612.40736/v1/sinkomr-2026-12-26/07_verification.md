# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Seah and Dench 1979 | metadata | could not open (Phase 4 search logged) | none | stays unverified; D-04 does not rest on it |
| C-013 | Yeh et al. 2016 (ref. [29]) | metadata | could not open (Phase 4 search logged) | none | stays unverified; C-05 confidence Low, no Contradicted or Critical rests on it |

Valid: C-001 to C-009, C-011, C-012 (11 sources). Records: verify_citations.py gave 12 matches; C-011 has no record, which is the finding it supports (doi.org 404 and the Zenodo API reply re-fetched in Phase 7). Titles of C-003 to C-005 contain markup and were compared by eye. The recorded quotations of C-001 to C-009 and C-012 were matched against the source texts. Numbers attributed to C-001 (Table 1), C-002 (table in Fig. 3), C-004 (gap and resolution), C-003 (broadening argument) and C-007 (Γ gaps hard to quantify) were also checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04 K-Γ ticks, Fig. 5a | 0.29, 0.19, 0.025, 0.18, 0.12, 0.22 eV | 0.290, 0.189, 0.025, 0.180, 0.123, 0.223 eV | page rendered at 600 dpi; centres of the coloured ticks; 323 px per eV from the axis ticks | yes |
| E-04 K-Γ ticks, Fig. 4a | 0.14, 0.235, 0.23 eV | 0.139, 0.235, 0.234 eV | same | yes |
| E-04 pairing with Fig. 6b | differences +0.08, -0.06, -0.05, -0.04 eV | +0.079, -0.060, -0.051, -0.039 eV | tick value minus the Fig. 6b point of the same composition and angle: 7°: 0.156; WS2/WSe2 0.6° (lowest-angle point of the WSe2/WS2 series): 0.249; WS2/MoSe2 13° (13° point of the MoSe2/WS2 series): 0.076; MoSe2/WS2 2°: 0.162 | yes |
| E-04 Γ ticks against EDC peaks | agree | agree within reading precision, all nine | tick energy against peak position in Figs. 4b, 5b | yes |
| E-01 | 2t = 0.45, 0.55 eV | 0.451, 0.549 eV | sqrt(0.63² - 0.44²); sqrt(0.55² - 0.03²) | yes; the wording on ranking was narrowed |
| E-11 permutation | p ≈ 0.015 (offset), 0.1 (splitting) | 0.0154, 0.105 | all assignments of 10 heterobilayer points to groups of 3, 3, 2, 2 | yes |
| E-08 | r = 0.07 | 0.073 | Pearson over the 14 points | yes |
| C-03 | 0.62, 0.55, 0.45 eV | consistent | peak positions in Fig. 4b | yes |
| F-02 | 0.65 Å⁻¹ | 0.652 Å⁻¹ | sqrt(b1² + b2² - 2 b1 b2 cos 16.5°) | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text with build_claims.py: 37 exact. B-02 matched as words only; E-05 (split across pages 6-7 by figure captions) and E-06 (hyphenated line break) did not match by program and were checked by hand: verbatim.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | The splitting falls monotonically in four samples with ±0.01 eV errors, and the mechanism is in the literature | yes: one sample per angle, spacing not measured, the paper reports large sample-to-sample scatter | none | — |
| E-01 | The paper says the bands cannot be a superposition of monolayer bands, and compares trends within one composition | partly | wording narrowed (ranking not determined; trends within a composition unaffected); verdict and severity kept, since the abstract claims strengths | — |
| E-03 | The paper offers an overview and says the fabrication is not fully controllable | yes: the missing table and data and the Fig. 6b conflict are not stated by the paper, and the abstract still offers it for selecting heterostructures | none | — |
| E-04 | Fig. 6 averages three photon energies; each spectrum shows one | yes, in the E-04 block: the spread would then exceed the plotted errors | none | — |
| E-10 | Si 2p residue is shown (Fig. 2c) and defects were seen optically (p. 7-8) | yes: neither is tested against the band parameters | none to verdict; Blocked by removed (it does not fail only because of A-03) | — |
| E-11 | The offset does separate by composition, and the twist statement is already cautious | yes: splitting separates weakly and twist and sample are confounded | one sentence corrected | — |
| F-05 | Reconstruction is offered as a possibility with literature support; the negative result rests on the linewidth | no | verdict changed to Partially Supported (the linewidth part holds); severity lowered to Minor | p. 6, "This may cause relaxations into large areas of 2H or 3R stacking configuration without a moiré potential"; Fig. 6c. The conclusion that moiré bands were not resolved survives on linewidth alone |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 judged Unsupported although its linewidth part holds | Partially Supported, Minor; issue I-5 moved to minor points | group_F.md, 06_synthesis.md, claims.json | F-05 | yes |
| 2 | Blocked by used where the claim also fails on its own | removed | group_B.md, group_E.md, group_F.md, claims.json | B-06, E-10, F-05 | no |
| 3 | Reversal of the heterobilayer ranking stated without its uncertainty | qualified | group_E.md, 06_synthesis.md | E-01 | no |
| 4 | Heterobilayer splitting said to be "dominated" by the monolayer offset, against the review's own E-01 numbers | "part of" the splitting | group_E.md | E-11 | no |
| 5 | Reason for the difficulty in ref. [42] not given, reading as a linewidth limit | reason added | group_F.md | F-04 | no |
| 6 | Quotation for C-001 too short to show what it supports | longer quotation; table checks noted | citations.json | B-03 to B-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (usual size of the inelastic mean free path, D-04, marked as unverified); C-013 (ref. [29], layer separation against twist angle, C-05 and C-06).
