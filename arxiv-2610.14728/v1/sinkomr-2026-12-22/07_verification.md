# Verification log

Done in a fresh context: yes
Web access: yes

Model: claude-sonnet-5-6, effort medium, the same as for phases 0 to 6.

## 1. Sources

Records of C-001 to C-014 were looked up with `verify_citations.py` (14 match; title differences are markup only, compared by hand). The C-015 lookup returned HTTP 429; its saved Crossref record agrees (volume 137, article 156302, published 9 October 2026, no update listed). Recorded quotations were matched against the saved copies of the sources; C-012 was checked against its OpenAlex abstract, refetched. C-001, C-002, C-003, C-005, C-008, C-009 and C-013 were searched or read again for the statement attached to them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Itahashi et al., SrTiO3, Sci. Adv. 6, eaay9120 | full_text | error | unsupported | redo D-08 and E-07; status corrected |
| C-014 | Wakatsuki et al., Sci. Adv. 3, e1602390 | metadata | could not open (record only) | — | kept unverified; used only for the article number |
| C-015 | Published version, Phys. Rev. Lett. 137, 156302 | metadata | could not open (text not read) | — | kept unverified |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources). C-008 concerns critical-current nonreciprocity and C-009 bulk crystals; the wording in the blocks now says so.

## 2. Numbers

Values read from figures were checked on page renders at 300 and 600 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | ratio about 14 | 13.7 | 123/9 | yes |
| C-03 | sign opposite between Fig. 1g and Fig. 4c at +4 T | opposite | read; Fig. 2d is also negative at +4 T | yes |
| C-08, D-02 | 63 against 18 mΩ | 3.5-fold | 63/18 | yes |
| A-05 | 5% and 28% | 4.5% and 27.8% | 50/(2×550), 50/(2×90) | yes |
| E-07 | data 82, curve 52 at 12 K | same | read from Fig. 4f | yes |
| C-01 | 4×10⁻⁸ W | 4.25×10⁻⁸ W | (5×10⁻⁵)²×17 | yes |
| E-04 | 1.6-fold, 21% fall | 1.59, 21% | 14.3/9.0; 1 − 0.143/0.180 | yes |
| C-05 | within a factor of two to five | 2.2 to 3.3 at 2-6 T, larger near 1 T | 1200/550, 300/90, 50/22 | yes |
| C-06 | "about 40 to 200" | about 45 to 180 for panel g, several hundred for panel h | 550/8, 90/0.5, 22/0.5; 300/0.5 | no, range widened |
| E-02 | 45-53 of 59 Ω | same | read from Fig. 4a | yes |

## 3. Quotations

All 37 claim texts were matched by `build_claims.py`: 32 exact, 5 as words only (B-05, C-03, D-03, D-05, D-06), none missing. The five were compared by hand with the text; the differences are symbols and line breaks. Source quotations were matched as in section 1.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Along-boundary current obeys (P×B)·I with comparable γ (Fig. 2e,h); the across signal is a further tensor component or a transverse pickup on one-sided probes; B_z coupling and the flat control support the kink | partly | wording narrowed: the mirror argument applies to the longitudinal resistance, and the along-ridge agreement is now stated. Severity re-rated: stays Critical, because no narrower form in which transport reveals the polarity is established (no selection rule, no reversal with asymmetry). A reader who accepts "consistent with polarity" as that narrower form would call it Major | — |
| C-08 (Major) | The paper only says "could enable"; a real ridge is not ideal | partly | caveat on probe pickup added; unchanged | — |
| A-05 (Major) | Unequal curvature implies nonuniform deformation whatever its size | yes | unchanged: strain is the proposed mechanism and is not measured | — |
| D-01 (Major) | The shape lacks inversion, so a polar axis is allowed | yes | unchanged | — |
| C-01 (Major) | Signal collapses above Tc and is weak in the flat flake | yes | unchanged: phase and contact tests are absent | — |
| C-02 (Major) | The flat response is two orders smaller at 10 and 11 K (Figs. 1f, 2i) | yes | unchanged: one flake, unmatched contacts | — |
| C-07 (Major) | γ divides out resistance | yes | unchanged | — |
| C-03 (Major) | Fig. 4 may use other contacts or configuration than Fig. 1g | partly | confidence lowered to Medium; Fig. 2d sign added. Verdict and severity stay: no configuration is stated, and Fig. 1g is the lead demonstration | — |
| D-08 (was Contradicted, Minor) | The cited polar superconductors show the same orthogonal geometry; an in-plane P turns their in-plane B into B_z | no | verdict lowered to Partially Supported, confidence Medium | p. 7, "mutually orthogonal polarity, magnetic field and current components": the comparison is by this rule and holds for [39,40]; [11] is not presented as polar |
| E-03 (Major) | γ rises toward Tc as paraconductivity predicts (Fig. 4f) | partly | note added; unchanged: most of the enhancement lies below the fitted region | — |
| E-07 (Major) | The 1.5 T transition lies below the zero-field Tc, and the source of Eq. (2) also assigns the low-temperature excess to vortices | no | "anchored below Tc, outside the source's form" removed; block rewritten on the unstated, weakly constrained fit; confidence High to Medium. Verdict and severity stay | p. 11 and Fig. 4f answer the anchoring objection, not the missing fit range and uncertainty |
| E-08 (Major) | Both regimes are spanned by the data (Fig. 4e) | yes | unchanged; still blocked by E-07 | — |
| F-01 (Major) | The abstract states a route, not a survey | yes | unchanged: "general" is not shown with one material | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [39,40] said not to support the comparison; verdict Contradicted | Orthogonality rule supports it with a rotated frame | group_D, ref_39, ref_40, ref_11, synthesis | D-08 | yes: Contradicted to Partially Supported |
| 2 | Fit said to be anchored below Tc and against its source's use | Source fits above an in-field effective Tc0 and assigns the excess to vortices; objection restated | group_E, ref_39, ref_8, 05_methods, synthesis, citations | E-07, E-03 | no; confidence High to Medium |
| 3 | Mirror argument stated for any longitudinal measurement | Limited to the longitudinal resistance; one-sided probe pickup noted | group_C, group_D, synthesis | C-08, D-02 | no |
| 4 | Edge-barrier and FeSe sources described slightly too broadly | "critical-current", "bulk crystals" | group_C, group_D, citations | C-07, D-02 | no |
| 5 | C-06 ratio range too narrow | about 40 to several hundred | group_C | C-06 | no |
| 6 | C-03 confidence High with an unstated configuration | Medium | group_C, synthesis | C-03 | no |
| 7 | Triage reported a record match for [16] with no citation entry | Statement removed | 01_checklist_and_references | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001 stays in use with the corrected statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the article number of ref. [9]); C-015 (that a published version exists with no correction in its record).
