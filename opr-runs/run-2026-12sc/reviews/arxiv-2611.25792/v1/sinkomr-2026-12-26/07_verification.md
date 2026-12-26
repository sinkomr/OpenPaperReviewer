# Verification log

Done in a fresh context: yes
Web access: yes (the copies fetched in earlier phases were re-read; record lookups were run again)

## 1. Sources

No source has the result error or could not open among those the review relies on. The sources never opened beyond their record (C-014 to C-022) keep the status unverified; they are listed in section 7.

Valid: C-001 to C-013 (13 sources). Each recorded quotation was found in the copy read. C-001, C-002, C-003 and C-013, on which a Major or Contradicted finding rests or rested, were re-read around the quoted passage.

Record lookup: the first run gave two mismatches (C-003, C-013), both because the reference text carried no year. The years were added and all 22 records now match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | standard error ≈9 nΩ·cm | 9.2 | 130 nΩ·cm / √200; scatter read again from Supp. Fig. 3b | yes |
| D-01 | ≈9×10⁵ points to reach 0.14 | 8.6×10⁵ | (130/0.14)² | yes |
| D-06 | a-axis SC2 ≥0.44 kA/cm² | 440 times 10⁻³ | 0.44/0.001; 10/0.44 ≈ 23 for the SC3 ratio | yes |
| Topic 2, I-1 | 0.50 µW; 1.5 W/cm² | 0.50; 1.47 | (5×10⁻⁷)(2.6×10⁸)² × 1.49×10⁻¹⁷ m³; / 3.43×10⁻¹¹ m² | yes |
| Topic 2, I-1 | 16 µW; 47 W/cm² | 16; 47 | (3×10⁻⁶)(6×10⁸)² × volume | yes |
| Topic 2 | τ ≈0.1 µs | 0.12 µs | (4.9×10⁻⁶)² / (π² × 2×10⁻⁵) | yes (inputs partly recalled) |
| F-03 | 20–90 fold | 20–86 | 10³/50; 4.3×10³/50 | yes |
| F-01 | 3.6×10⁻⁶ | 3.6×10⁻⁶ | m*J/(neħk_F) | yes |
| B-11 | ±32% about the mean | 32% | (21.5−11)/(21.5+11); S4 value read again | yes, but it does not contradict "up to ±30%" (section 6) |
| C-03 | 31°: 4 K value "about half" | 0.58 | 7.3/12.5 | no; corrected to about 60% |
| Synthesis, section 6 | 44 records checked | 41 | count in the lookup output | no; corrected |

Figure values behind B-03, B-10, C-03 and D-01 (Fig. 1c, Figs. 2–4, Supp. Figs. 1 and 3) were read again and agree within reading error.

## 3. Quotations

All claim texts were matched mechanically against the plain-text extraction: 43 exact, 8 as words only (A-05, A-08, A-09, B-02, B-07, F-02, F-03, F-04), 7 not found by the script (A-06, B-11, B-14, B-15, B-16, C-07, E-01). The seven were then matched on letters only, after joining hyphenated line breaks, and all were found. The numbers and symbols of the eight words-only texts were not checked one by one; none belongs to a Critical or Major finding. B-18, added in this phase, was compared with p. 5 and matches.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks (59 claims, no problems). The synthesis table was edited for B-03, B-10, B-11, B-18, C-03, D-01 and F-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | The abstract compares with values near the end point (≈250 µΩ·cm at ≈35°), not with the 10 K curve at 54° | no; the block's own strongest reading granted a factor of 1.5 | verdict lowered to Supported; the p. 5 angle comparison split off as B-18 (Minor) | Abstract; Fig. 1c, peak at 35°, against Fig. 3, 265–378 µΩ·cm: "comparable" holds |
| B-10 (Major) | The supplement says shape and Jc* vary and claims only the common temperature behaviour | no | severity lowered to Minor | Supp. Sec. I; no conclusion uses quantitative agreement between devices |
| C-01 (Major) | The sentence excludes only a gradual build-up of heating | yes, in the block; the paper uses it as evidence against a thermal origin (p. 3) | none | — |
| C-03 (Major) | The body says "initially increases", gives the reversal above 1.75 K, and the supplement repeats it | partly | verdict lowered to Supported (the headline rule leaves no Minor grade for a headline claim) | p. 4; Supp. Sec. I: the reversal is stated and the thermal argument uses only the low-temperature rise |
| C-04, C-06 (Major) | Supp. Sec. II allows any non-linear leak into substrate or liquid; several geometries show the same trend; pulses remove build-up | yes: Eq. 4 fixes the leak by local and bath temperature; a boiling transition depends on saturation conditions; a 1 ms pulse is quasi-static | none; confidence stays Medium because no ³He data were opened | — |
| C-07, E-05, E-06 (Major) | The temperature trend excludes heating, so the switching is electronic | yes, via C-04 | none | — |
| D-01 (Major) | SC3's superconductivity has other support and a drop of 10⁴ already suffices | partly (D-02) | severity lowered to Minor | Supp. Sec. III, opening paragraph (radio-frequency and calorimetric support): the assignment stands once the number and the copper comparison are corrected |
| D-06 (Major) | The ∼10⁻³ figure holds for c-axis current, where SC3 is also ≈10 kA/cm² (S5) | no | answered in block and synthesis; severity kept, since "for the SC1 and SC2 phases" and the pinning inference need narrowing | — |
| E-02 (Major) | It is reported as an observation, with data to 2.3 K in Fig. 3 | yes: no trace follows the stated path, and Fig. 4b is a schematic | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 judged the abstract sentence on a different comparison made on p. 5 | B-03 Supported; new B-18 Partially Supported, Minor | registry, group_B, synthesis, methods | B-03, B-18 | yes |
| 2 | B-11 called Contradicted for ±32% read from plots against "up to ±30%", using also a pair at unequal temperatures | Supported, Medium confidence | group_B, synthesis, methods | B-11 | yes |
| 3 | B-10 rated Major although the supplement states the variation | Minor | group_B, synthesis | B-10 | severity only |
| 4 | C-03 treated a range stated in the body as a failure of the claim; "about half" | Supported; "about 60%" | group_C, synthesis | C-03 | yes |
| 5 | D-01 rated Major although no conclusion changes | Minor | group_D, synthesis | D-01 | severity only |
| 6 | D-06 left out the c-axis reading | added | group_D, synthesis | D-06 | no |
| 7 | F-06 called Contradicted, but a suggestion of possible sub-phases does not contradict the paper's inference; it only fails to support it | Unsupported, Minor | group_F, ref_33, synthesis | F-06 | yes |
| 8 | Record count 44 | 41 | synthesis | — | no |
| 9 | Years missing from two reference texts | added | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use. `claims.json` was rebuilt after the corrections.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-014 (thermal-bistability background in B-05, C-01 and the checklist benchmark); C-015 (the cuprate value, D-05, judged Cannot Evaluate); C-016 and C-017 (part of the bulk comparison, A-06); C-018 and C-019 (part of the heavy-fermion range, D-04, which C-008 and C-009 support); C-020 and C-021 (precedent mentioned in B-01 and F-10); C-022 (checklist only). The ³He properties recalled in the methods topic (no liquid above 3.3 K; heat capacity inputs for UTe2) are marked there as not verified. No verdict of Contradicted rests on an unverified source.
