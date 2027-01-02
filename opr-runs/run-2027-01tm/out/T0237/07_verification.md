# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source resulted in error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources).

- Records: `verify_citations.py` matched C-001 to C-011. For C-004 and C-009 the title was not string-matched because the record holds markup; compared by hand, they agree. C-012 was added in this phase (cited in 01 and 06 without an entry); its record was read on the publisher page.
- Quotations re-found in the downloaded text: C-001 (OSTI abstract), C-002 to C-009 (arXiv text), C-010 and C-011 (OpenAlex abstract).
- C-010: a repository copy is listed by OpenAlex; the session network settings refused the host, so access stays abstract. No Major finding rests on it alone (B-02 rests on Fig. 2).
- The 10.6 GPa value for 4:1 methanol-ethanol is Klotz et al. as quoted in C-007; not opened, stated as second-hand.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 | 30 K / 300 K at 0 GPa 0.46 | 0.46 | 0.90/1.96 | yes |
| C-05 | platelet demagnetising field about 0.9 T | 0.93 T | μ0Ms, Ms = 18×2.17 µB/489 Å3 = 7.4×10⁵ A/m; saturation field with K1 = −75 kJ/m3 about 1.1 T | yes; added |
| C-12, I-2 | area ratio about 0.6–0.7 | 0.54 (shaded pixels); 0.52–0.70 (digitised traces) | shaded pixels/edge step, mean 300 K 0–22 GPa and 30 K 0–27 GPa; traces integrated with four baselines and two windows | partly: restated as 0.5–0.7 |
| C-12 | 0.41 from Fig. 3d | 0.41 | 0.73/1.76 | yes |
| C-02, I-2 | noise 25–35% of 300 K signal | 27% (trace-level baseline); about 23% of the shaded-baseline area | rms of five signal-free 5 eV windows over five spectra | roughly: restated as about a quarter |
| C-06 | 38 GPa area three times noise | 2.4 | 0.44/0.18 | restated as two to three |
| B-02 | 80% of shoulder remains | 80% | 0.078/0.097 | yes |
| B-03 | 86% at 22 GPa | 86% | 1.69/1.96 | yes |
| B-04 | midpoints 19.7 and 23.5 GPa | 19.6, 23.4 | pixel positions on Fig. 2b | yes |
| D-06 | 11% fall | 11% | 1 − 1.90/2.14 | yes |
| D-10 | D/J 0.02 to 0.04, 1–2° | 0.021, 0.036; 1.2°, 2.0° | 0.48/22.37, 0.92/25.88 | yes |
| D-11 | tilts of 60–67° | 63°, 67° | arccos 0.46, arccos 0.39 | yes |
| D-01 | 21.7 GPa belongs to −14% | −14% (21.6 GPa at V/V0 = 0.857; 5.8 GPa at 0.95) | Birch–Murnaghan, B 102.8 GPa, B′ 4 assumed | yes |
| D-04 | 4.8σ | 4.8σ | (102.8 − 79)/5 | yes |

Pixel values are approximate: traces are a few pixels wide and cross the XAS curves near the peak.

## 3. Quotations

All 40 claim texts were matched with `build_claims.py --paper`: 38 exact, 2 as words only (C-11, D-01, symbols and line breaks), none missing. Both are on non-Major claims; D-01 was read against the PDF and differs only in how the formula is extracted. Quotations inside block text were not separately matched.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The cited study used nitrogen and also saw transitions in Fe3Sn2 | partly | answered with evidence in I-3; verdict and severity kept | — |
| A-04 | The paper says the model is incomplete and builds no conclusion on Pnma | no | severity lowered | End of Sec. III states the positions do not reproduce the pattern; abstract and Sec. VII claim only a lower-symmetry phase, which stands on Fig. 1a |
| A-06 | Same; symmetry lowering is shown by new peaks | no | severity lowered | Same passages; Fig. 1a |
| B-02 | Two groups of spectra are the usual sign of a spin transition | yes, B-02 | none | — |
| B-03 | The offset is due to media | yes, B-03 and B-04 | wording softened: "cannot both describe one state" was stronger than an uncalibrated size allows | — |
| C-01 | XMCD is a projection probe on oriented crystals | yes | none | — |
| C-02 | Ambient easy axis at 300 K is c and the signal persists | yes | none (headline rule) | — |
| C-05 | Other samples; K-edge is not magnetometry; platelet shape | partly | answered with a saturation-field estimate; Contradicted, Major, Medium kept | — |
| C-06 | The signal visibly survives to higher pressure | yes | none (headline rule) | — |
| C-10 | The 100 K step is visible | yes | none (headline rule) | — |
| C-12 | Only ordering is used in the text; no moment value is quoted; all spectra are shown; Fig. 2b has error bars | no | severity lowered; finding restated | Sec. V compares signals as strong, reduced or comparable; Figs. 3a–c show the spectra; the ordering holds at every baseline tried for 30 K against 300 K |
| D-06 | "In line with" means both decrease | yes, D-06 | none: Sec. VII repeats the agreement, which must be narrowed to the sign | — |
| D-10 | Sec. VI.B says only weakly canted | yes | none (headline rule) | — |
| D-11 | The anisotropy grows, as a higher reorientation temperature needs | yes, D-11 | none (headline rule) | — |
| D-12 | The word is loose; the conclusions use the isotherms | no | severity lowered | Sec. V (300 K keeps its orientation; 100 K steps) and Sec. VII, third paragraph |
| D-13 | A passing suggestion in Sec. VI.B | no | severity lowered | Sec. VII ties the magnetic change to the structural and spin-state changes and does not repeat it |
| E-02 | 4:1 methanol-ethanol is a common medium; changes are seen in the data | yes | none (headline rule) | — |
| E-03 | The 100 K step occurs below the moment transition | yes | none (headline rule) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Area ratio given as 0.6–0.7; baseline offset of the shading and error bars of Fig. 2b not mentioned | 0.5–0.7; both added; severity Major to Minor | group_C, 05, 00, 06 | C-12, C-02 | no (severity) |
| 2 | A-04, A-06 rated Major though no conclusion uses Pnma | Minor; moved to section 4 | group_A, 06 | A-04, A-06 | no (severity) |
| 3 | D-12, D-13 rated Major though the conclusions do not repeat them | Minor; moved to section 4 | group_D, 06 | D-12, D-13 | no (severity) |
| 4 | Incomplete saturation from crystal shape offered as open alternative | estimate shows 1.3 T suffices; misalignment kept | group_C, 06 | C-05 | no |
| 5 | B-03 block overstated the XES–XMCD inconsistency | softened | group_B | B-03 | no |
| 6 | Noise figures and "about three times" imprecise | restated | group_C, 05, 06 | C-02, C-06, C-09 | no |
| 7 | Solidification 10.5 GPa in A-01, source says 10.6 | 10.6 | group_A | A-01 | no |
| 8 | Author correction cited without a table entry | C-012 added | citations.json, 01, 06 | none | no |
| 9 | Appendix C omitted C-002 and C-009 as preprint reads | added | 06 | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001, C-010 and C-011 were read as abstracts only.
