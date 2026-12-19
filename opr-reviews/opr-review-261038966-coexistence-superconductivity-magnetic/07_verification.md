# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method (Phases 0–7) ran in one agent, as SKILL.md allows. To offset the lack of a fresh checker, the checks below were done mechanically where possible: claim texts were matched by script against the paper's text, source quotations against the downloaded source texts, the synthesis verdict table against `claims.json`, and every derived number was recomputed in code.
Web access: yes
Run: not resumed (the output folder did not exist at start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Ref. [18] as cited, PRB 92, 054520 (2015) | none | could not open | nonexistent (as far as could be found: DOI 404, no title match) | Kept as a reported problem of the paper's reference list; no verdict rests on it (G-05 rests on C-012, C-014). Status unverified. |
| C-015 | Strässle et al., PRB 90, 014101 (2014) | metadata | could not open beyond record | n/a | Used only for the remark that 9.9 GPa slightly exceeds the EOS range in the title; marked unverified; no verdict rests on it. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014 (13 sources). `scripts/verify_citations.py` on `citations.json`: 14 matches, 1 not found (C-011). Quotations for C-001, C-003, C-004, C-005, C-006 were matched by script against the downloaded full texts; abstract quotations (C-002, C-007–C-010, C-012–C-014) were copied from the fetched abstracts.

Note on C-005: it is the record found at the volume and page the paper gives for its ref. [16]; the review cites it correctly under its real title, to show that the paper's ref. [16] does not contain the BaFe2S3 values attributed to it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, F-01 | neutron V = 493.3, 468.3, 447.8, 429.8 Å3 | 493.3, 468.3, 447.8, 429.8 | a·b·c from Table S2 | yes |
| A-04, F-01 | XRD-equivalent P = 1.7, 3.9, 6.2, 10.2 GPa | 1.66, 3.93, 6.21, 10.19 | linear interpolation in Table S1 V(P) | yes |
| A-04 | offsets 5–8× stated uncertainty | 1.6/0.3 = 5.3; 1.5/0.2 = 7.5 | | yes |
| A-04 | lattice excess at 5.5 GPa: a 0.9%, b 1.3%, c 1.6% | 0.91%, 1.33%, 1.56% | 8.564/8.4867, 10.537/10.399, 5.190/5.1102 | yes |
| B-02 | V drop 5.1% (≈4.2%/GPa) then 8.9% over 4 GPa (≈2.2%/GPa) | 5.07%, 4.22%/GPa; 8.92%, 2.23%/GPa | 1 − 495.16/521.58; 1 − 450.99/495.16 | yes |
| B-02 | Chi et al. V at 1.3 GPa ≈ 495.2 Å3 | 495.17 | 8.6172 × 11.0169 × 5.2159 | yes |
| B-03, Topic 6 | V(0.3 GPa) uncertainty ≈ ±1.2 Å3 | 1.22 | V·√Σ(σi/ai)² with σ = 0.013, 0.007, 0.009 | yes |
| D-01 | 9.4 vs 7.1 GPa difference ≈1.5σ | 0.13/√(0.06²+0.06²) = 1.53 | | yes |
| D-02 | S/S0 at 8 GPa ≈ 0.35 | 0.30 + (0.9/2.3)·0.13 = 0.351 | linear interpolation | yes |
| D-03 | mean above 10 GPa 0.18 | (0.24+0.19+0.14+0.15)/4 = 0.18 | | yes |
| D-04 | 65–70% suppression where order exists; 67% with plotted S0 | 1 − 0.35 = 65%, 1 − 0.30 = 70%; 0.30/0.92 = 0.326 | | yes |
| D-04 | ambient local moment ≥ ≈3.9 µB (range 2.8–5.6) | 1.3/0.334 = 3.89; 1.1/0.39 = 2.82; 1.5/0.27 = 5.56 | µord / (S/S0) at 7.7 GPa | yes |
| E-03 | drops ≈3% and ≈58% | 1 − 2.20/2.27 = 3.1%; 1 − 0.67/1.59 = 57.9% | values read from Fig. 4b | yes |
| E-04 | 6.5 ± 1.0, 9.0 ± 0.8 GPa | 6.5, 1.0; 9.0, 0.8 | midpoints and half-gaps | yes |

Values read from plots (Fig. 3b, Fig. 4b) carry a reading uncertainty of about ±0.01 in S/S0 and ±0.02 mΩ cm; none of the conclusions depends on that precision.

## 3. Quotations

All 40 claim texts in `claims.json` were compared by script with the paper's extracted text (whitespace and Unicode normalised; ellipses split): all found. Locations were checked by hand against the rendered pages for the headline claims (B-02, C-01, C-02, D-01, D-04, E-03, F-01, F-02, F-04).

## 4. Consistency

The verdict, severity, tier and confidence of each claim in the synthesis Appendix A were compared by script with `claims.json`: no differences. `claims.json` was generated from the scrutiny blocks and the registry, so those agree by construction. Verdict counts agree in the synthesis, `claims.json` and the group summaries (15 Supported, 15 Partially Supported, 8 Unsupported, 1 Contradicted, 1 Cannot Evaluate).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-01 (Critical) | Each cell uses a standard gauge (ruby, Pb); SC at 7.5–8.2 GPa and order at 7.7 GPa overlap within the stated errors; DAC with a solid medium cannot reach zero resistance (as Takahashi et al. found), and Tc ≈ 22 K matches the literature. | yes: the paper's own Tables S1/S2 show a ~1.5 GPa disagreement between two of its cells, larger than the stated errors and comparable to the overlap; the transport cell was not calibrated at low temperature; bulk SC is not shown; earlier reports put SC above 10–11 GPa. The reply explains why zero resistance is absent but does not supply the missing evidence. | none |
| F-01 | The volume mismatch could come from powder vs crystals rather than pressure error. | yes, A-04 Alternatives: whatever the cause, the two experiments are not on one pressure axis, which is what the overlap argument needs. | none |
| F-04 (Critical) | The abstract only "attributes" coexistence, an interpretation. | yes: the attribution presupposes F-01, which is not established; blocked by F-01. | none |
| E-03 (Major) | The 8.2 GPa drop (≈58%) with onset near the known 24 K optimum is clearly SC. | yes: the review accepts 8.2 GPa as consistent with (possibly partial) SC and keeps Partially Supported, not Unsupported. | none |
| D-04 (Major) | "Nearly 80%" summarises the whole pressure range; the local moment of these ladders is temperature-independent (as assumed in ref. [22] for the selenide). | partly: the abstract pairs 80% with the ordered regime, and no source for temperature independence in BaFe2S3 is given in the paper. | none; confidence kept High because the 80%/order mismatch is read directly from Fig. 3b |
| D-01 (Major) | The authors themselves state the covalency caveat. | yes: acknowledged in the review; the caveat is not tested, so the narrower reading stands. | none |
| F-02 (Major) | The paper says "points to" and "most natural interpretation". | yes: the verdict is already Partially Supported, recognising the hedge; the title's "evidence for" is stronger than the Discussion's caveat. | none |
| F-05 (Major) | The sentence says only that the framework does not need phase separation, which is true of the framework. | partly: as a statement about the framework it is true; as applied to these data it presupposes coexistence and excludes phase separation without a measurement. Verdict kept Unsupported, blocked by F-01. | none |
| A-04 (Major) | The quoted uncertainty is the Pb-gauge precision, correctly stated. | yes: the verdict is Partially Supported for that reason; the Major severity reflects its use in the cross-cell overlap argument. | none |
| G-06 (Major) | Significance statements are conventional in a Discussion. | yes: it depends on F-01. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry status note said 41 claims | 40 | 02_claims_registry.md | none | no |
| 2 | C-009 quotation exceeded 40 words | trimmed with an ellipsis | citations.json, 04_references/ref_44.md | A-05 | no |
| 3 | D-01, D-02, D-04 interpolation and σ values first written as 0.36 and 1.6σ | recomputed: 0.35, 1.5σ, 65–70% | 03_scrutiny/group_D.md | D-01, D-02, D-04 | no |
| 4 | A-04 initially described the neutron–XRD lattice difference as "anisotropic" | replaced by the computed percentages | 03_scrutiny/group_A.md | A-04 | no |
| 5 | G-06 contained a statement about coexistence being common in iron pnictides from sources not opened | removed (recall is not verification) | 03_scrutiny/group_G.md | G-06 | no |
| 6 | C-01 mentioned specific anvil materials not given in the paper | replaced by generic cell components | 03_scrutiny/group_C.md | C-01 | no |
| 7 | A-04 and F-01 blocks exceeded word limits | shortened | 03_scrutiny/group_A.md, group_F.md | A-04, F-01 | no |
| 8 | Short-form Supported blocks lacked a Basis line where they rest on sources | added Basis lines | group_C.md, group_D.md, group_G.md | C-01, C-02, D-05, G-04, G-05, G-07 | no |

Final sweep: no source has an error result other than C-011 (the paper's own unfindable reference, reported as such) and C-015 (record only); neither is the basis of any verdict. A search of all phase files found C-011 only in ref_18.md, G-05 (as the unfindable item), the synthesis source list and this log, and C-015 only in A-04's literature note, the synthesis source list and this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-011 (ref. [18] of the paper): the statement that the paper cites a reference that could not be found (G-05, references section).
- C-015 (Pb EOS, record only): the remark in A-04 that 9.9 GPa slightly exceeds the EOS range stated in that paper's title.
