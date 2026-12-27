# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ikeda et al. 2015, high-field ESR of YCrO3 | metadata | could not open (not read) | — | kept, marked unverified; A-08 and A-09 use it only as an order of magnitude |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

Notes. All seven records match on identifier lookup (C-004 after a retry following HTTP 429; the script could not compare the titles of C-003 and C-005, which were compared by hand with the OpenAlex records). C-003 is confirmed only for the statement that its abstract does not address twin variants; `04_references/ref_15.md` rates the paper's own use of it "Could not access", which is consistent with this.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Sec. 2, C-02, C-03 | 0.53 of variance in five components; nulls 0.35–0.46 | 0.527; 0.352–0.456 | recovery and PCA scripts rerun; maps identical to the saved set | yes |
| Sec. 2, C-04 | central feature positive 20, negative 20; weak static part 3.4% / 0.7%, p ≈ 0.01 | 20 / 20; 0.034 / 0.007, p = 0.009 | same scripts (the t-test figures use maps cropped by 3 pixels) | yes |
| C-04 | region correlations −0.09 to −0.14 | −0.09, −0.14, −0.13 | correlation of the three region means over 40 maps | yes |
| B-02 | P3 about 0.08 µT and 0.055–0.065 µT; normalized about 0.8 | same, read from Figs. S10, 2d | 0.063 / 0.08 ≈ 0.8 | yes |
| B-02 (added here) | correlation with 281.8 K map: 0.58, 0.52, −0.05 | — | Fig. S12b rendered at 300 dpi, colour scale inverted, 18-pixel box smoothing | new |
| A-03 | Particle 1 about 5 × 6 µm; P4 beyond 50 µm | about 4.7 × 5.5 µm; about 60 µm | scale bars in the Fig. 1 inset and Fig. S9 | yes |
| A-07 | about 2×10³ A/m | 2.15×10³ A/m | Ms = 3µB/(2 × 58.6 Å³) = 2.37×10⁵; 2 Ms sin 0.26° | yes |
| A-08, A-09 | about 0.6 mm; 2.5 T | 0.57 mm; 2.5 T | 36√(AK)/(µ0M²); K/M | yes |
| D-02 | about six times | 5.8 | 2.9 / 0.5 | yes |
| Sec. 4, linewidth | 3–30 kHz | 3.1–31 kHz | (1–10 µT/µm) × 0.11 µm × 28 kHz/µT | yes |

## 3. Quotations

The 36 claim texts were matched mechanically against the paper's text: 33 exact, 1 (A-01) as words only. C-01 and E-04 did not match because of hyphenation at line breaks ("micronscale", "singleparticle"); both were checked by hand and are verbatim. One paraphrase of Sec. IV A in C-05 was broader than the paper's sentence and was narrowed. The Sec. IV C phrase added to C-05 was checked against the text.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Particle 3's maps show a spatial pattern that appears on cooling and is absent at 298 K; the caption already states that its mean-magnitude curve is noise-limited | no (the patch was called faint; the maps were not tested) | concern withdrawn: verdict Partially Supported to Supported, severity Major to none | Fig. S12b (same two-lobed pattern at 281.8, 283.4, 285.0 K, none at 298.1 K) and Fig. 2 caption. The claim is about signatures appearing only below TN, which the maps show; the weak curve does not bear on it |
| C-05 | Sec. V says only "consistent with", and Sec. V's outlook says the link to crystallographic structure needs reconstruction | partly | answered with evidence; Major kept | — (Sec. IV C states the architecture "is fixed and structurally pinned", so the conclusions go beyond the hedge) |
| E-03 | Multidomain behaviour and impurity sources are shown, so the method probes both | partly | answered in the block; Major kept | — (domain number, size and position and the impurity phase are not determined; the abstract sentence must be narrowed) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rested on the scalar curve and understated the map evidence | rated Supported; the noise-limited curve kept as a note | group_B, 05_methods, synthesis | B-02 (B-05, D-02 wording) | yes |
| 2 | A-03 confidence High, although "characteristic lengths" can be read loosely | Medium | group_A, synthesis | A-03 | no |
| 3 | C-05 paraphrase of Sec. IV A too broad; the unhedged Sec. IV C statement was not quoted | narrowed and added | group_C, synthesis | C-05 | no |
| 4 | E-03 did not state the authors' reply | added | group_E | E-03 | no |
| 5 | Minor-point wording implied a ≥3 K offset for every particle; it was measured on Particle 1 in a later mounting | reworded | synthesis | B-05, B-07, E-04 | no |
| 6 | Cell volume in A-07 is a volume per Cr; P4 size made explicit | reworded | group_A | A-07, A-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (anisotropy K of order 10⁴ J/m³ for YCrO3, used in the order-of-magnitude checks A-08 and A-09). No Contradicted verdict or Major finding rests on it. Also not checked: the full text of [15], and values recalled rather than looked up (Cr moment, cell volume, exchange stiffness).
