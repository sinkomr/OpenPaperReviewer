# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` matched all 20 entries (18 at the start, then C-019 and C-020 added here). The title of C-009 is cut off by markup in the Crossref record; the identifier, first author and year agree.

Recorded quotations: those of full-text entries were found again in the downloaded files by a plain text match (C-016 was replaced, see section 6); C-001, C-005, C-006, C-011 and C-013 were checked against OpenAlex abstracts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | [37] Zapata et al., Thin Solid Films 2025 | metadata | could not open | none | stays unverified; E-15 says so |
| C-014 | [38] Zapata et al., Solid State Commun. 2026 | metadata | could not open | none | stays unverified; A-07 rests on it |
| C-015 | [45] Zapata et al., Mater. Lett. 2026 | metadata | could not open | none | stays unverified; A-07 rests on it |
| C-020 | [48] Zapata et al., Mater. Sci. Eng. B 2026 | metadata | could not open | none | entry added; nothing is attributed to it |

Valid: C-001 to C-011, C-013, C-016 to C-019 (16 sources). C-019 ([27], cited in F-02 without an entry) was read here as arXiv:2310.18524v2.

## 2. Numbers

Values on Figs. 8c, 8f, 9a and 9b were re-read from 600 dpi renders.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-15, I-1 | 19 km/s at 3 mT, perpendicular stripes | 19.1 km/s at 3 mT is the 45° series; perpendicular is 18.8 at 4.5 mT | Fig. 8c symbols | no, corrected |
| E-15, I-1 | Fig. 9 values 5.7 km/s or less above 16 mT | 5.4 or less from 16 mT | Fig. 9a top point; Fig. 9b top 3.9 | no, corrected |
| E-09, I-2 | 8f parallel 2.9 and 3.3; 9b parallel 1.6 and 2.1 | 2.85–2.97 and 3.27–3.3 (18–19 mT); 1.6 (28 mT), 2.05 (42 mT) | Figs. 8f, 9b | yes; fields restated as 28 and 42 mT |
| E-09, I-2 | "about a factor of two" | 1.8 for the matching polarity, 2.1 for the other | 2.9/1.6; 3.3/1.6 | roughly, restated |
| E-09 | perpendicular/parallel ratio near 19 mT | Fig. 8 (I−): 1.3 and 1.3; Fig. 9: 2.3 and 1.1 | 3.7/2.9; 7.4/5.7; 3.75/1.6; 5.4/4.95 | added |
| 05 Topic 4 | 15 km/s from 3.6 mV at 6 mT | 15 km/s | 3.6e-3/(6e-3 × 4e-5) | yes |
| D-03 | 1.6e-20 J gain, 6e-20 J cost | 1.55e-20 J, 5.9e-20 J | Φ0B0d/(µ0λ²k²); (Φ0²d/4πµ0λ²) ln(1/kξ), ln = 1.06. The gain follows from integrating the vortex screening current against the source vector potential; the cut-off used is the small one, so the conclusion is conservative | yes |
| D-05 | λ = 218 nm, Λ = 9.7 µm | 218 nm, 9.5–9.7 µm | √(ħρ/πµ0Δ0); 2λ²/d with 218 or 220 nm | yes |
| D-06 | Idep 24 and 21 mA; 21% | 24.1, 21.1 mA; 0.213 | 0.74wΔ^1.5/(eRs√(ħD)) × (1−t²)^1.5 | yes |
| B-05 | 0.35 mT/mA | 0.347 | 0.0444 mT × (ln 900 + 1) | yes |
| E-11 | 4.5e13 W/m³ at 1 T | 4.5e13 | 54 mV × 1.5 mA / (40 µm × 4.5 µm × 10 nm) | yes |

## 3. Quotations

`build_claims.py` against the paper text: 60 of 66 claim texts exact, 6 matching as words only (A-12, C-08, D-12, E-01, E-09, F-04), none missing. E-09 (Major) was checked by hand with its numbers; C-08, D-12, E-01 and F-04 also read correctly against the text; A-12 was not checked by hand. The quoted claims in the scrutiny blocks were matched against the text as well, with no misses.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no verdict, severity or confidence differed from the synthesis table after the D-11 change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-15 | p. 13 compares with [37, 53], which may give higher low-field bare-film values; the velocities are called apparent (p. 11); the one bare value the review has is from near Tc | partly | kept Partially Supported, Major (headline claim, narrower form stands); added the near-Tc caveat and the p. 11 reply | — (p. 11 does not stop the abstract making the comparison) |
| E-09 | The claim reads Fig. 9b correctly; Figs. 8 and 9 are at different fields, possibly with different field sources (Sec. II), and configurations are not exact mirror images (p. 11); the persistent contrast lies where only Fig. 9 has data | partly | answered with evidence; kept Partially Supported, Major: the spacer-to-bare contrast ordering near 19–28 mT differs between figures, and no passage gives repeatability | — |
| D-11 | The sentence says "support a distinction", and the paper says transport cannot separate the contributions | no | severity lowered from Major to Minor | pp. 10–11 (Sec. III B): "without uniquely identifying their relative contributions"; p. 13: "Transport alone cannot distinguish". The abstract and headline conclusions do not use the pinning half, so they stand with a caveat on this one sentence. The p. 13 caveat concerns the interior state rather than what sets the onset, so this is a judgement |

Mapping check for E-09: (configuration II, I > 0) equals (configuration I, I < 0) by a 180° turn about the film normal at the same H, for an ideal bridge. The review's use is fair; both Fig. 8f polarities lie well above Fig. 9b, so the finding does not depend on it.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 19 km/s at 3 mT attributed to perpendicular stripes | 45° at 3 mT; perpendicular 18.8 at 4.5 mT | 00, 03 E, 06 | E-15, E-05 | no |
| 2 | Fig. 9 maximum given as 5.7 km/s in E-15 | 5.4 | 03 E, 06 | E-15 | no |
| 3 | Figs. 8 and 9 said to share the field range for the spacer sample (8f ends at 19 mT, 9b starts at 28 mT) | "nearby fields", fields stated | 03 E, 05, 06 | E-09 | no |
| 4 | E-09 lacked the authors' replies and the effect on the stack comparison | added | 03 E, 06 | E-09 | no |
| 5 | Bare-film value used without saying it is from near Tc | caveat added | 03 E, 06 | E-15 | no |
| 6 | D-11 rated Major | Minor; moved to the minor points | 03 D, 06 | D-11 | severity only |
| 7 | "L is not defined" (it is defined on p. 11) | reworded | 05, 06 | — | no |
| 8 | [27] used without a citations entry; [48] named without one | C-019, C-020 added | citations, 03 D, 03 F, 06 | F-02, D-08 | no |
| 9 | C-016 quotation did not bear on the statement | replaced | citations | D-06 | no |
| 10 | D-03 estimate did not say which way the logarithm errs | note added | 03 D | D-03 | no |
| 11 | Source table cut references mid-title | full references | 06 | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [37] (C-012), the bare-NbN comparison in E-15; [38] and [45] (C-014, C-015), the effective thickness in A-07; [48] (C-020), none.
