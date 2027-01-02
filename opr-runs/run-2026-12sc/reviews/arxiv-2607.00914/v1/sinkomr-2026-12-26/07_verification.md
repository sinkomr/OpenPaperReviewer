# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Chapman, Du & Gunzburger 1996 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014, C-015, C-016, C-017 (16 sources).

Method: `verify_citations.py` (17 records match after C-007 was given its first author). Quotations of C-001 to C-004, C-007, C-009, C-010 and C-017 were found in the downloaded texts, by script or by hand where the two-column layout broke the match. Abstracts of C-005, C-006, C-008 and C-012 to C-016 were re-read through OpenAlex. Some statements attached to C-001 and C-007 were reworded (section 6); these did not make the source an error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-2 slope | 5 V/K | 4.8 V/K | 2 mV/µA × (480 µA / 0.2 K) | yes |
| E-02, I-2 local heating | 0.2 mK | 4–20 mK | 0.2 mK took a segment spanning the full 20 µm width. Patch 0.5–1 µm: f = (0.25–1 µm²)/(20 µm × 1000 µm) = 1.25–5×10⁻⁵; δT = 1 µV/(f × 4.8 V/K) = 17–4 mK | no, corrected |
| E-05 depairing current | 1.09×10⁻³ | 1.089×10⁻³ | (2/(3√3)) × 0.02^1.5 | yes |
| E-05 equilibrium \|ψ\| | 0.14 | 0.141 | √0.02 | yes |
| E-06 ξ(0), ratio | 7.0 nm, 2.9×10³ | 6.96 nm, 2.87×10³ | 7.8 µm/1120; 20 µm/6.96 nm | yes |
| B-04 | 397; 333 | 397; 333 | 119 µm/0.3 µm; 100/0.3 | yes |
| A-05 2Δ | 5.3 meV | 5.27 meV | 4.22 × 0.08617 meV/K × 14.5 K | yes |
| C-06 | 1.5σ | 1.49σ | 170/√(110² + 30²) | yes |
| Methods, Topic 4 | 1.57 kΩ | 1.572 kΩ | 1.006×10⁻⁵ × 10⁻³/(2×10⁻⁵ × 3.2×10⁻⁷) | yes |
| A-04 | at least 2 times lower | 2.25 | 1006/448 | yes |

Figure images re-read for Fig. 1d (off-strip and centre levels), Figs. 2 and 3, and Fig. 4.

## 3. Quotations

`build_claims.py --paper` on all 38 claim texts: 37 exact, 1 as words only (A-03, checked by hand against p.3: verbatim apart from extraction of the reference number and hyphenation), 0 not found.

## 4. Consistency

`claims.json` was built from the registry and blocks. No mismatch remained after the changes in section 6.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The off-strip and strip-centre levels are equal, a constant offset that is subtracted; the signal is tied to tip position; a superconductor precedent used first or second harmonic | partly | answered with evidence; the offset is no longer used against the claim; confidence High to Medium; severity stays Major (no control for the edge profile) | — |
| E-01 | In wide films the resistive state above Ic is vortex motion (p.6, refs 23–26; E-04), and V_PV follows it at three temperatures | yes, E-01 and E-04 | none: the regime is not identified in this device, and a narrowed headline claim is Major | — |
| E-02 | The abstract words it as an attribution and the simulation shows the route | yes | heating estimate corrected; conclusion holds; severity stays Major | — |
| E-03 | p.7 states one-to-one correlation is not possible and calls Nb-depleted regions plausible candidates | yes | none: the abstract and p.6 go on to state defects as found | — |
| E-05 | The listed features are visible in Fig. 4e; the defect is stated as an input and the missing downturn is stated | no | severity lowered, Major to Minor; verdict stays Partially Supported | p.6 ("The simulated strip contains a defect close to the center") and p.7 ("we do not reach the downturn"), with Fig. 4e: the qualitative resemblance stands, and the unit mismatch calls for definitions |
| E-08 | p.7 words the instability reading as a suggestion, citing refs 25, 34, 35 | yes | none: the conclusion drops the hedge ("indicates") | — |
| F-01 | Position-fixed local features are mapped, which implies some inhomogeneity | yes | none: the vortex-assisted nature remains inferred | — |
| E-06 (Contradicted, Minor) | "Closer to 10⁴" is an order of magnitude | no | answered in the block: 2.9×10³ is still nearer 10³ | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Local-heating estimate used a full-width segment, understating δT by a factor of 20 to 80 | 4–20 mK, by area share | group_E, synthesis | E-02 | no |
| 2 | Off-strip offset and negative centre presented as evidence against near-field origin | treated as consistent with a constant offset; C-007 precedent added | group_B, methods, synthesis | B-02 | no; confidence High to Medium |
| 3 | E-05 rated Major for a matter of undefined units | Minor; moved to the minor list | group_E, synthesis | E-05 | no; severity Major to Minor |
| 4 | "Sub-100 nm" attributed to C-001, which reports about 100 nm | reworded | group_B | B-03 | no |
| 5 | Trends (peak at transition, larger at low Tc) attached to C-007 as if reported there | marked as expectation from local heating | synthesis, group_E | E-02 | no |
| 6 | C-007 entry lacked authors | added, with regime and harmonic in the note | citations, synthesis | — | no |
| 7 | E-06 did not address the order-of-magnitude reading | sentence added | group_E | E-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. 38): only the remark under E-05 that the cited method paper could not be read.
