# Verification log

Done in a fresh context: yes (a separate agent with the phase files, review files and source copies, not the reasoning that produced them; same model)
Web access: yes (limited)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Petrovic 2005 | full_text | error | unsupported (for "defect-related Curie tails" in bulk FeSb2; the defect attribution in it concerns FeSi) | that statement moved to C-006, which reports a small impurity tail in FeSb2; C-002 kept for B-02 |
| C-015 | T. Li 2012 | metadata | could not open | none | stays unverified; only the title is used (B-02) |

Valid: C-001, C-003 to C-012, C-014, C-016, C-017, C-019, C-020 (16 sources, plus C-002 for B-02). Records were looked up with `verify_citations.py`: 17 match; C-006 differs only in year (arXiv 2002, published 2003). Abstracts of C-009, C-010, C-016, C-019 were re-read from the OpenAlex index. C-004 was raised from abstract to full main text (Europe PMC XML; SI not read). Other quotations were matched against the downloaded copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 M×⟨d⟩ | 33, 16, 97, 53, 15 | same | 0.1×325, 0.1×160, 2.25×43, 4.4×12, 5.9×2.5 | yes |
| E-03 θ | −12.7, −4.4 K | −11.4, −5.0 K | line fit to inset points in a 600 dpi render, T = 0 at the left frame | yes within ±1.5 K; restated as ≈ −12 and −5 K |
| E-04 χs at 2 K | 5.8, 7.7×10⁻⁵; cross 7 K | ≈6, 6.5–7.5×10⁻⁵; cross 3–7 K | same fits and lowest points; total χ read from main panel: 6.3 (a), 6.0 (b) | restated |
| E-08 b ranges | a 2.7–3.7, b 0.8–6 /T | 2.65–3.65, 0.80–6.3 | refit rerun; also varied the number of independent points and freed an offset | yes; dependence on assumptions now stated |
| D-07 χ′ spread | 0.041, 0.012 µemu/Oe | 0.042, 0.012 | 0.306−0.264; 0.169−0.157 | yes |
| E-10 plate estimate | 1.6–3.3×10⁻⁴ | same | 0.013×0.6325/(25 to 50) | yes; thickness caveat added |
| C-04 | 0.6–1.75; 3.4–5.7 | same | 7/11, 7/4; 11.3/√11, 11.3/√4 | yes |
| C-01 | 1.10×10³, 11.3, 97 | same | 0.33²×16×632.5; √(1100/8.6); √(1100×8.6) | yes |
| C-02 | 59.7 µB/nm² | same | 5.9×10⁻³×16×632.5 | yes |
| F-04 | 3.6×10⁸, 7×10⁵ | same | exp[T0(1/1.8 − 1/3.5)], T0 = 73, 50 K | yes |
| C-07 | 2.7, 4.3 | same | 60/22.5, 97/22.5 | yes |
| F-02 amplitude | 3.3, 9.0, 12.5, 7.7 mΩ | same | Fig. 9c viewed | yes |

## 3. Quotations

All 44 claim texts were matched against the plain-text extraction: 41 exact. C-07, E-08 and F-01 were not matched because of line and page breaks and were checked by eye against the layout text; all three are verbatim.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the registry and blocks; the synthesis table was updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | Only the sign convention differs; magnitudes are right | yes: the paper's formula fixes the sign | none | — |
| E-05 | The conclusion never rests on ferromagnetism | yes: p.4 states it as a result, and it does not stand | none | — |
| E-04 | Measured χ is larger along a at every T | no | answered with evidence, confidence lowered; verdict and severity kept | — |
| A-02 | Optical ⟨d⟩ misses fines, so area is unknown | partly | wording changed to "not shown to scale"; severity kept | — |
| B-04, C-02, C-06 | App. C treats only the finest powder | yes | none | — |
| D-07 | The paper already allows a spin glass; no conclusion uses this | no | severity lowered Major → Minor | p.3 (a spin glass cannot be ruled out; cluster-glass or blocking possible) and p.6 ("freeze or order collectively") stand without the AC argument |
| D-08 | An appendix remark; summary claims only freezing or order | no | severity lowered Major → Minor | p.3 and p.6, as above |
| E-08 | Authors fitted denser data with uncertainties not printed | partly | caveat added | — |
| E-09 | Negative MR and Curie constant are both larger for a | yes | reworded with E-04 | — |
| E-10, E-11 | Plate may be much thinner than 0.1 mm; p.4 already concedes a modified layer | partly | thickness caveat added; severity kept, since surface origin rests on one thickness | — |
| F-06 | A second channel with high mobility is implausible on a low-mobility surface | partly | confidence lowered High → Medium | — |
| G-03 | p.6 says the origin is undetermined | yes: the inference is still drawn as a conclusion | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | b-axis "more susceptible at 2 K" stated too firmly; total χ is larger along a | restated as a property of the fitted surface term; easy axis at 2 K not established | group_E, synthesis | E-03, E-04, E-09 | no (E-04 confidence) |
| 2 | "Does not scale" stronger than the evidence | "not shown to scale" | group_A, synthesis | A-02 | no |
| 3 | D-07, D-08 rated Major | Minor; former issue I-3 moved to minor points and later issues renumbered | group_D, synthesis | D-07, D-08 | no (severity) |
| 4 | F-02, F-03 Contradicted although growth holds from 3.5 to 2.5 K; Fig. 9c is not curvature | Partially Supported | group_F, synthesis | F-02, F-03 | yes |
| 5 | G-02 left open with Ref. [15] partly read | main text read; Partially Supported | group_G, ref_15, citations, synthesis | G-02 | yes |
| 6 | C-002 cited for a defect tail it does not report | C-006 | group_C, group_E, citations, synthesis | C-06, E-10 | no |
| 7 | B-01 wording slip rated Minor | Cosmetic | group_B, synthesis | B-01 | no (severity) |
| 8 | B-06 High confidence on an abstract | Medium | group_B, synthesis | B-06 | no |
| 9 | Li et al. surface result stated without "cleaved"; plate-thickness assumption not flagged | caveats added | group_E, synthesis | E-09, E-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it does not support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-015 (Ref. [36]): record only. The remark that Ref. [36] appears misplaced rests on its title (B-02).
- Not unverified but limited: C-009 (Ref. [38]) abstract only, so the 4–11 roughness range is unchecked (C-05, Cannot Evaluate); the SI of Ref. [15] was not read (G-02).
