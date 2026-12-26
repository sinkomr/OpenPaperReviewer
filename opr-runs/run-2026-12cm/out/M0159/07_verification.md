# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zhang et al. 2012, ref. [9] | metadata | could not open | none | stays unverified; no Critical or Major finding rests on it |
| C-010 | Asali et al. 2019, ref. [22] | metadata | could not open | none | stays unverified; only the title is relied on (E-03, Minor) |
| C-013 | Chang et al. 2018, ref. [24] | metadata | could not open | none | stays unverified; only the title is relied on (E-03, Minor) |
| C-014 | Yan et al. 2000, ref. [18] | metadata | could not open | none | stays unverified; only the title is relied on (B-08, Minor) |
| C-015 | Santana Gil et al. 2007, ref. [14] | metadata | could not open | none | entry added (was cited without one); record only |
| C-016 | Onyszczak et al. 2019, ref. [17] | metadata | could not open | none | entry added (was cited without one); record only |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011, C-012 (10 sources). All 16 records match the registry lookup. Re-opened in this phase: C-001 (arXiv PDF, quotation found), C-002, C-009 and C-012 (abstracts via OpenAlex), C-003 (OSTI abstract), C-004 (passage in the arXiv text). C-006, C-007, C-008 and C-011 rest on the Phase 4 quotations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 density, internal field | 8.54 g/cm³, −1.4 kOe | 8.545, −1.36 kOe | M = 434.79, V = 84.50 Å³; 4πρ × 12.7 = 1364 Oe | yes |
| C-02 corrected remanence and ratio | 15–24 emu/g, 1.2–1.8 | 15.3–24.1, 1.15–1.85 | 12.7/(1 − 0.107 N s); 27.7 divided by each | yes (N and slope s assumed) |
| C-01 ratios from inset | 0.55/0.33, 0.59/0.33 | same | 27.7/50, 12.7/39, 27.7/47, 12.7/38 | yes |
| C-01, A-05 moment | 5.30(7) μB, 68 emu/g, 0.41 | 5.299(72), 68.1, 0.407 | 2×0.767 + 3×1.255; × 5585/434.79; 27.7/68.1 | yes |
| B-01, B-03 powder ratios | 1.47, 0.93, 2.81, 0.73; (002)/(110) 0.79 | 1.47, 0.93, 2.81, 0.73; 0.78 | independent script, form factors and anomalous terms from memory | yes (same kind of input, so not an outside check) |
| B-01 to B-03 peak heights | free 0.44, 0.60, 1.21, 0.63; wheel 0.07, 0.47, 0.23, 0.36 | agree within reading error | Fig. 1a image re-read | yes |
| D-01 means | 406, 335 nm | 406, 335 nm | bin centres weighted by bars; sums 78, 81 | yes |
| D-02 width | 0.028° | 0.0284° | 0.9λ/(L cos 21°) | yes |
| A-02 peak indexing | (111) 41.32°, (301) 66.92°, (221) 77.73° | 41.33, 66.94, 77.75 | λ = 1.484 Å (fitted) with the paper's cell | yes |

## 3. Quotations

The claim check matched 29 of 30 claim texts exactly. A-02 was not matched because a page footnote splits the sentence in the extracted text; compared by hand, it is verbatim.

## 4. Consistency

`claims.json` rebuilt from the registry and blocks; before the corrections below it was identical to the earlier file. The synthesis table was updated for the three confidence changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The 50 m/s defocus images show lines absent in focus, and the circled areas mark walls | no | answered with evidence; text corrected. Straight lines, no ripple or labyrinth, not separated from boundary fringes. Verdict and Critical stand | — |
| D-04 | The circles exist, in the p. 11 schematic | no (review said they were absent) | text corrected; confidence lowered to Medium. Verdict and Major stand | p. 11 answers only the missing-marker point, not the in-focus reading |
| D-05 | In-plane Mr/Ms above 0.5 indicates coupling | no | answered with evidence. Critical stands | — |
| A-01 | Fig. 5f and similar loops show the 50 m/s ribbon is the same phase | partly (SAED not indexed) | none | — |
| B-01 | "Preferentially" allows some c-normal grains | yes, in B-01 strongest reading | none; Major kept because (002)/(110) stays at the powder value | — |
| B-02 | (110) is strongly enhanced against (111) and (101) | no | answered in the block; Major stands: (00l) suppression is moderate | — |
| B-03 | "Nearly" random; all reflections present | yes, ratios 2–3 times from powder | none | — |
| B-04 | The 50 m/s data exist but were omitted | yes: not shown | none | — |
| B-05 | Two different faces imply a gradient | yes: skin or bilayer also fits; no property profile | none | — |
| B-06 | Stated only as an attribution; asymmetric cooling is well known | yes | none | — |
| C-01 | Ratios come from raw data; direction holds | yes | none | — |
| C-02 | Loops agree with the XRD texture; correction leaves a ratio above 1 | yes | none | — |
| C-03 | The paper says the layer is only part of the thickness (p. 6) | yes; that caveat does not isolate the layer or address shape | none | — |
| C-05 | 2.2 kOe out of plane exceeds the 1.6 kOe benchmark | no | answered in the block; confidence lowered to Medium (abstract-based) | — |
| D-06 | Coercivity rises with finer grains, as ref. [10] reads it | yes | none | — |
| E-01 | Claim is only a route, not a finished magnet | yes | confidence lowered to Medium (abstract-based) | — |
| E-02 | Novelty is the domain-plus-gradient combination | yes: blocked by D-03 | none | — |

No verdict or severity changed. Severities re-rated on the rubric's tests agreed with those given.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said the yellow dashed circles are in no figure; they are in an uncaptioned schematic on p. 11 | Statement corrected; schematic recorded; minor point added | 00, 02, group_D, 06 | D-04 | no; confidence High → Medium |
| 2 | Review said no wall-like line is absent in focus and changes with defocus; Fig. 5a,c hold a few such lines | Statement narrowed | group_D, 05, 06 | D-03, D-04 | no |
| 3 | D-05 did not answer the Mr/Ms > 0.5 reply | Added | group_D | D-05 | no |
| 4 | B-02 did not mention (110) rising against (111), (101) | Added | group_B | B-02 | no |
| 5 | High confidence on verdicts resting partly on an abstract | Lowered to Medium | group_C, group_E, 06 | C-05, E-01 | no |
| 6 | Refs [14], [17] cited with no citations entry | C-015, C-016 added | citations.json, 06 | B-08, D-07, E-04 | no |
| 7 | "Does not support" for refs [15], [16], [19], [23] did not say abstracts | Qualified | 06 | references | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. [9] is ball-milled flakes: C-04, E-04); C-010, C-013 (refs [22], [24] concern YCo5: E-03); C-014 (ref. [18] concerns SmCo5: B-08); C-015 (ref. [14] concerns YxPr1−xCo5 ribbons: D-07; its page range comes from the record); C-016 (ref. [17] concerns CeCo5–CeZn5: B-08). No Critical or Major finding and no Contradicted verdict rests on any of them.

Limits of this check: Figs. 4 and 5 were judged from the embedded images (about 310 pixels per panel), and the powder-pattern inputs are from memory.
