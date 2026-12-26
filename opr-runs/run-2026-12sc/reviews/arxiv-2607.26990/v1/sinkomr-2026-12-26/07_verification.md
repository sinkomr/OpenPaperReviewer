# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error. Could not open (not needed for any Critical, Major or Contradicted finding):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Bruin et al. 2013 | metadata | could not open | - | stays unverified |
| C-019 | Montgomery 1971 | metadata | could not open | - | stays unverified |
| C-020 | dos Santos et al. 2011 | metadata | could not open | - | stays unverified |

Valid: C-001, C-002, C-004 to C-018, C-022 (18 sources). `verify_citations.py`: 21 records match; C-014 carries the correction notice recorded as C-022. Recorded quotations were matched against the downloaded source texts (column layout checked by search for C-007, C-011, C-014, C-017); C-022 was re-read on the web. For all full_text entries except C-022, only the relevant passages were read; the notes now say so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, ρab 290 K at 20 GPa | 0.078 / 0.48 / 1.7 mΩ cm | same | Figs. 2c, 3b, ED 6b re-read | yes |
| D-02, ρab 100 K | 0.022 / 0.70 / 2.75 | same; ratios 32, 125 | 0.70/0.022; 2.75/0.022 | yes |
| D-03, 2#-a 14 GPa, 100 to 220 K | 0.76 to 0.3 | 0.70 to 0.43 | Fig. 4e | no, corrected |
| E-02, others just above Tc | 700, 2800 µΩ cm; 30-200 times | 730, 3000; 56-230 times | 730/13, 3000/13 | no, corrected |
| E-02, 20 GPa slope | 0.283 | 0.287 | Fig. 4 caption | no, corrected |
| E-04 α | 1.63; 1.36 without 1.2 | 1.626; 1.355 | (ħ/kB)(e²/2πħd) Σ kF vF × A, A = 0.28 µΩ cm/K, d = 10.26 Å, Σ = 1.678×10^15 s^-1 (with 1.2: 2.01×10^15) | yes |
| E-06 Bloch-Grüneisen | within 2 %; zero at 23-59 K | 1.2-1.7 %; 23-59 K | numerical integral, θ = 200-400 K, fit 80-300 K | yes |
| E-06 λ | 0.26 | 0.255 | 1.6/2π | yes |
| E-10 polycrystal slope | about 10; 40 times | about 12; about 42 | (4.3-1.7)/220 K; 12/0.287 | corrected |
| E-11 n, kF, vF | 1.05×10^28, 0.823, 2.46×10^5 | 1.050×10^28, 0.823, 2.45×10^5 | sums in Supp. p. 34 | yes |
| C-02/C-06 step at 10 K | 23 to 95; 40 to 65 | same | Figs. 3, 4a, ED 9 | yes |
| C-08 ρab ratio d/e | 2-4 | 2-5 | Fig. 3b, ED 6b | no, corrected |
| B-05, Fig. 2d against Fig. 2a-c at 290 K | not noticed | 2.3-2.6 times lower | 0.45/1.04, 0.064/0.17, 0.032/0.078, 3.95/9.8 | added |

## 3. Quotations

All 53 claim texts were compared with the paper by `build_claims.py`. The five it did not find (A-01, A-03, B-03, B-12, C-08) match once page numbers falling inside the sentence are removed. Ten match as words only (symbols and superscripts); none of the Major ones among them shows a wording difference.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was updated for C-08, C-09 and E-10; `validate_review.py` checks the rest.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | Both anomalies are clear at ambient pressure and track earlier µSR. | yes | none | - |
| B-07 | A feature exists at every pressure in all three crystals. | yes | none | - |
| B-08 | T2 rises smoothly from the SDW temperature in all crystals. | yes | none | - |
| B-10 | The sentence is conditional: where ρab becomes T-linear, the marks vanish. | yes: only one crystal ever meets the condition | none | - |
| B-11 | 'Near the boundary' allows a 2 GPa step in 2#-a. | yes: 2#-d and 2#-e keep marks at 20 GPa | none | - |
| B-12 | 2#-a at 18-20 GPa shows the sequence. | yes: one crystal | none | - |
| B-13 | Ref. 34 holds the structure data. | yes: unpublished, published data differ | none | - |
| B-14 | The transport change at 8-10 GPa is measured. | yes | none | - |
| C-01 | A photograph and Ref. 38 define the method. | yes: faces, axes and raw resistances absent | none | - |
| C-02 | Both Montgomery crystals step up between 8 and 10 GPa. | yes | none | - |
| C-03 | Only low temperatures change, which bond straightening would not do. | yes | none | - |
| C-06 | The text reports 2#-e, which is the figure cited. | yes: 2#-d reaches about 65 at 10 GPa | none | - |
| C-08 | 'Temperature-dependent behaviors' means curve shapes, which Figs. 3a-d and ED 6a-d share. | no | verdict lowered (Contradicted to Partially Supported), confidence Medium; severity kept | Figs. 3a-d and ED Fig. 6a-d: the same qualitative temperature dependences, so the statement holds in that narrower form |
| D-01 | The characteristic temperatures agree (Fig. 4b). | yes | none | - |
| D-02 | 'Corresponding pressures' allows an offset, and Tc agrees. | yes, offset answered in this phase (2#-d) | answered with evidence | - |
| D-03 | Both pairs show high-temperature crossovers and similar onsets (Fig. 4d,e). | yes: opposite slopes at 100-220 K | none | - |
| D-04 | Features shared by three crystals are intrinsic. | yes | none | - |
| D-05 | T2, the change near 10 GPa and Tc occur in all samples. | yes | none | - |
| E-01 | 2#-a is clearly linear, and the polycrystal is roughly linear at 20 GPa. | partly | polycrystal added to the block; verdict kept | - |
| E-04 | The inputs and the ±0.4 are written out (Supp. pp. 33-34). | yes: other pressure and phase, one slope | none | - |
| E-05 | α of order 1 survives moderate input errors. | yes: one crystal; Fig. 2d scale conflict added | none | - |
| E-06 | The wording is 'possibly'. | yes: phonons not excluded | none | - |
| E-09 | At 18-20 GPa the sequence holds. | yes: zero resistance already at 16 GPa | none | - |
| E-10 | The paper states the slopes differ; the polycrystal curve at 20 GPa is linear in shape. | no: the curve's linearity was underweighted | verdict lowered (Unsupported to Partially Supported), severity Major to Minor | p. 11 ('the absolute value of the slope differs'), with Ref. 27 Fig. S6j: the shape is shared, so no conclusion changes beyond a caveat |
| F-03 | Three crystals, 2 GPa steps, consistent temperatures. | yes | none | - |
| F-04 | Large transport changes are measured. | yes | none | - |
| F-05 | Low-pressure density waves have independent support. | yes | none | - |

Each severity was re-rated on the rubric's tests; only E-10 changed. The Contradicted verdicts with Minor severity were also checked: B-09 holds (neither preprint shows a rise near 10 GPa; both do show initial suppression, which is not the disputed part); C-09 holds with its reasoning rebuilt and confidence lowered to Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Conflict between Fig. 2d (290 K) and Figs. 2a-c, 4f was missed; B-01 and B-05 read different scales | Stated, with its effect on α if Fig. 2d were right | group_B, group_E, synthesis | B-05, E-04, E-05 | no |
| 2 | E-10 said Ref. 27 data do not support linearity; its 20 GPa curve is roughly linear over 70-290 K | Block rewritten; slope 12 | group_E, ref_27, synthesis | E-10, E-01 | yes: Partially Supported, Minor |
| 3 | C-08 judged on magnitudes and pressure trends, not on the temperature dependences claimed | Narrower form stated | group_C, synthesis | C-08 | yes: Partially Supported, Medium |
| 4 | C-09 rested on the 20 GPa curve, while the paper's hypothesis concerns finite-resistance drops | Rests on the anisotropy falling below onset; Montgomery caveat | group_C, synthesis | C-09 | confidence High to Medium |
| 5 | Numbers in E-02, D-03, C-08 (section 2) and A-02 spread 'factor about 20' | Corrected | group_A, group_C, group_D, group_E, synthesis | A-02, C-08, D-03, E-02 | no |
| 6 | Citation notes did not all say that only passages were read | Notes rewritten | citations.json, synthesis Appendix C | - | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Bruin; the method and comparison data of the paper's Fig. 4c, not opened), C-019 and C-020 (Montgomery method requirements in the checklist and Methods Topic 3, marked as not opened). No verdict or severity rests on them alone. Not verified: raw data behind any figure; Ref. 34 (unpublished); why Fig. 2d disagrees with Figs. 2a-c; published versions of the sources read as preprints.
