# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Joint et al. 2024 | full_text (arXiv v1) | valid source; the review's description of it was incomplete in a way that changed a verdict (the "patch" antenna is a wide dipole) | other (review's reading; citation record and quotation correct) | patch in place; re-judge E-03 |
| C-010 | Publisher Correction, Nature Astronomy | metadata | could not open (HTTP 503) | — | keep as unverified; no claim rests on it |

Valid: C-001, C-002, C-003 (record and quotation), C-004 (abstract), C-005, C-006, C-007, C-008, C-009 (abstract) (9 sources). The record lookup matched C-001 to C-009. Its one mismatch, C-010 (no year in the reference text), was fixed. Quotations of C-001 to C-008 were matched against the copies on disk; C-009's against the OpenAlex abstract. C-001 (text and Figs. 1, 2), C-002 (the bandwidth passages) and C-003 were opened again because verdicts rest on them.

Wording tightened: two sentences citing C-009 said it "shows" lens geometry is needed, or that such antennas are "normally" analysed with the lens; only its abstract was read, and they now say what it did. A sentence in the methods notes attached "comparison at equal frequency" to C-009; the citation now covers the lens only.

## 2. Numbers

Curves of Figs. 2C, 3A and 3C were re-extracted from the vector paths, independently of the earlier digitization.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 table, C-09 | measured #1/#3: 5.4, 26, 40, 30, 33 at 120, 140, 160, 180, 190 GHz; #2/#3: 1.6, 8.3, 10, 6.8, 6.3 | 5.4, 26, 40, 30, 33; 1.65, 8.1, 10.3, 6.8, 6.4 | ±5 GHz median of Fig. 2C paths | yes |
| I-1 table, C-09 | simulated 0.19, 0.65, 2.1, 12.5, 38; 0.078, 0.30, 1.2, 7.8, 22 | the same | interpolation of Fig. 3C paths | yes |
| I-1, C-09 | model differs from data by up to ~40× | 40 | 26.05/0.653 at 140 GHz | yes |
| C-09, I-1 | measured ratios "flat" 145–200 GHz; model rises "thirtyfold" | #1 30–40, #2 11→5; model #1 ×38 (145–190) | from the paths | partly: wording corrected |
| I-2, A-04 | #1/#2 measured 3–6, model 1.6 | 3.1–6.2; model 1.1–2.4 (1.5–1.8 at 160–200) | ratio of the ratios | model value corrected |
| D-02, I-2 | 3.1 × 1.2 = 3.8 against 8.8 | 3.75; Fig. 3C gives 3.74 | 2.7/0.87; 0.563/0.465 | yes |
| D-01 | q ratios 1.9, 1.2 at 170 GHz; 0.75 at 160 | 1.88, 1.21; 0.75 | Eq. (1) with Fig. 3A values | yes |
| C-03 | +257 Ω at 170 GHz; zero at 182.5 | +257 Ω; 182.0 | Fig. 3A path | yes (within ±1 GHz) |
| C-05 | 17% not 25% | 17.4% | 1 − 0.465/0.563 | yes |
| B-04 | #1/#3 has no maximum near 160 GHz | smoothed maximum 38–43 at 157–163 GHz | medians over ±2.5, 5, 7.5, 10 GHz | **no: corrected** |
| C-07 | slot D_bot larger only above ~137 and 104–121 GHz | also below ~103 GHz | Fig. 3B inset at 800 dpi | corrected |
| A-01 (sampled) | ~0.1 nF | 1.15e-10 F | ε0 × 3.9 × 1e-6 / 3e-7 | yes |
| B-08 (sampled) | lens period 5–6 GHz | 5.5 GHz at L = 8 mm | c/(2 × 3.42 × L) | yes |
| C-04 (sampled) | 2500/515, 1000/515, 600/93 | 4.85, 1.94, 6.45 | arithmetic | yes |
| C-06 (sampled) | D_bot 2.7 and 0.87 | 2.7, 0.87 | Fig. 3B inset | yes |
| B-01 (added) | map ranges ±11, ±4, ±1 mV | confirmed | insets at 900 dpi | yes |

The figure `figures/model_vs_measured.png` was compared with the re-extracted curves and is correct; it was kept.

## 3. Quotations

All 39 claim texts were matched against the paper's text: 35 exactly, 3 as words only (B-09, C-01, C-04: symbols; checked by eye against pp. 3–4) and 1 not found (A-02: a hyphenated line break in "H-shaped"; verbatim on p. 2). Locations of the claims behind Major findings and Contradicted verdicts were checked on the page images.

## 4. Consistency

Before corrections the scrutiny blocks, synthesis table and `claims.json` agreed. After them, `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-09 (I-1) | The model's simplifications are stated, and "satisfactory" allows for them | partly | answered with evidence; severity stays Major | — (p. 4 states the limits, but the conclusion calls the design validated and the difference explained by directivity) |
| A-04 (I-2) | Only the antennas were meant to differ; #2 and #3 both have a single wedge, the oxide breakdown was unintentional | no | verdict lowered (Contradicted → Partially Supported), confidence High → Medium; severity stays Major | Fig. 1 caption and p. 3 ("unintentional breakdown"): #2 and #3 share the contact design. The conclusion on cause still has to be narrowed, since resistance and channel differ and #1 differs by design |
| D-02 (I-2) | The ratios are "nearly equal" (conclusion, p. 5), q differs by only 1.2, and the simulated directivity differs by 3 | partly | answered with evidence; unchanged | — (the model gives 3.8 of a measured 8.8 and reverses below ~157 GHz) |
| D-03 (I-3) | Three working devices under the same optics show the predicted advantage; the earlier study's spectrum is a responsivity, not a raw photovoltage | partly | caveat added; unchanged | — (no measurement of the antenna, one bow-tie device, model and data disagree; the 130 against 170 GHz difference is between simulations) |

No finding is Critical, and no severity was changed. B-04 and E-03 are Minor; their checks are in sections 2 and 1.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 said Contradicted because reference 26 compares "dipole and patch" antennas; the patch is a wide dipole, so both are nanogap dipoles | Partially Supported; reference verdict now Supports in part | group_E, ref_26, citations.json, synthesis, methods | E-03 | yes |
| 2 | A-04 Contradicted overstated: #2 and #3 share the contact design | Partially Supported, confidence Medium | group_A, synthesis, methods | A-04 | yes |
| 3 | B-04 reasoning said #1/#3 has no maximum near 160 GHz; smoothed data have one | Reasoning and summary rewritten; the verdict rests on the resonance label | group_B, synthesis | B-04 | no |
| 4 | Review said the paper does not say whether the slot design is that of reference 15; the Fig. 1 caption links them. Unlike spectra were compared without saying so | Caption cited; power-normalization caveat added | group_D, ref_15, synthesis | D-03 | no |
| 5 | Model #1/#2 ratio given as 1.6 throughout | 1.5–1.8 at 160–200 GHz, 1.1–2.4 over 100–200 GHz | group_A, group_C, synthesis | A-04, C-09 | no |
| 6 | "Nearly flat" measured ratios and "thirtyfold" model rise | Stated per device; fortyfold to 190 GHz; 170 GHz row added to the table | group_C, synthesis | C-09 | no |
| 7 | Slot directivity range omitted frequencies below 103 GHz | Added | group_C, synthesis | C-07 | no |
| 8 | Claims about C-009 went beyond its abstract | Reworded | group_C, methods, citations.json | C-07, C-09 | no |
| 9 | Scan-map ratios (about 11 and 4) not reported | Added as a note | group_B, synthesis | B-01, B-03 | no |
| 10 | D-02 did not acknowledge the paper's "nearly equal" wording | Added | group_D, synthesis | D-02 | no |
| 11 | C-010 reference text lacked the year | Added | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010, the publisher correction notice on the paper's reference 21; only the statement that such a notice exists (Phase 1, limits) rests on it, from the record lookup. C-004 and C-009 were read as abstracts only. Reference 27 was not opened, which limits E-03.
