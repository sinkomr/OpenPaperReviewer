# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

Records were checked by DOI lookup (9 matches; the C-006 title differs only by markup in the registry record). Quotations were matched against the copies on disk (C-001, C-003, C-005, C-006, C-007, C-009), a new fetch of the PubMed Central page (C-002; the file saved earlier was a server error page) and the OpenAlex abstracts (C-004, C-008). C-004 and C-008 were read as abstracts only.

One description was made more precise: Loudon et al. obtain the counter-rotating vortex appearance at about 10° between bubble axis and beam, in 200 nm MnNiGa. The review had not given the angle.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1: brightness, Fig. 2(b) | box p90 101; 97% of 117 windows brighter; feature "weaker than typical background" | feature p90 142 (about 70 nm radius) against median 82-98 for ring-free discs; 0-5% brighter, 10% at 90 nm radius; rings about 240 | 600 dpi embedded image, resized to 620 px, 5 px median filter, max of RGB; smoothed brightness above 100, 120 or 140 masked as ring | No. The old windows mostly included bright rings |
| E-04: Fig. 5(l) total | 164 (55, 6, 47, 40, 13, 3) | 164 | bins 1+2+6+11+15+30+36+26+31+6 | Yes |
| E-04: Fig. 5(k) at 240 mT | 58 | 58 | 34+18+6; 55 nucleations, so panels differ by 3 | Yes; wording "self-consistent" softened |
| F-01, F-03: Fig. 6(e) timing | all II→III→I done by 3 ns | last trace reaches 0 at about 2.75 ns | read from the panel | Yes |
| F-03: Fig. 7 sums at mid-plane | 1.55 against 0.62 | 1.55 against 0.63 | 0.28+1.45−0.18; 0.05+0.60−0.02 | Yes |
| F-02: term differences | others "as much or more" than Zeeman 0.2 | demag 0.16, exchange 0.85, Zeeman 0.23 | Fig. 7 at 38 nm | Partly; reworded |
| G-05 | μ0Ms 0.50 T (0.63 T) | 0.503 (0.628) | 4π×10⁻⁷ × 4×10⁵ (5×10⁵) | Yes |
| G-05 | 90 nm | 90 | 120 × 0.75 nm | Yes |
| D-01 | 31-35 nm | 31.4-35.4 | sqrt(λ × 500 µm), λ = 1.97, 2.51 pm | Yes |
| D-02 | p ≈ 0.0016 | 0.0015 | z = (135−77)/sqrt(14×11×26/12) | Yes |
| Topic 4 | exchange length ≈ 7 nm | 7.05 | sqrt(2×5×10⁻¹²/(μ0 × (4×10⁵)²)) | Yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text. Six were not found by the script and were checked by hand, all verbatim: C-06, D-05 and G-04 (a compound hyphen at a line end, which the text extraction drops: "Type-III", "mixed-topology"), E-02 (hyphenation in the abstract), F-03 (line break in "demagnetizing-energy") and G-05 (runs from page 9 to 10). The claim texts now carry the printed hyphens.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Appendix A was updated for D-01 and G-04. The group G count line was corrected. The verification line said `partial` although every cited source is confirmed; now `all`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The pattern persists over two frames where a stripe collapsed, is brighter than typical background, and weak contrast is expected | no | evidence statement rewritten; verdict and severity kept: one of 11 shown, no noise floor or raw image | — |
| C-03 | Sec. V cites Loudon and says projection alone is ambiguous; Fig. 3(c) and (e) differ | partly | answered with evidence (tilt angle, Sec. V) | — ; the abstract still says "inconsistent" |
| C-04 | "Consistent with" claims little, and Sec. III.A and V call the labels projected signatures | yes, C-04 and I-2 | none: "instead" still asserts a preference | — |
| C-06 | Fig. 3(f) does reproduce the hue arrangement of Fig. 3(e) | no | block now says so; severity kept, since no Fresnel-level or Type-II comparison is made | — |
| D-01 | The quantities were not inputs, and the paper does not offer them as proof of topology | no | severity lowered Major → Minor; removed the statement that a faint object is low in \|B\| by construction, since faintness was not a criterion | Sec. IV.B, p. 5: "These post-classification differences characterize the two experimental populations; ..." The Type-III reading is rested on precursor evolution and simulation, so no conclusion changes |
| F-01 | Sec. IV.E says the snapshot gives no barrier; flux closure by Néel caps is established | yes | none: the abstract says the analysis "shows" the tendency; headline claim held only in narrower form | — |
| F-02 | "Can" is modest, and Fig. 7(a) with Fig. 6(e) correlate alignment with retention | yes | numbers reworded | — |
| F-03 | Fig. 6(e) shows two outcomes with different Bloch-line histories | yes | caveat on the energy sum added | — |
| G-01 | The mechanism is stated as "support", and prior work makes it plausible | yes | none | — |
| G-04 | The 273 K run behaved similarly, and Type-III states are reported elsewhere | no | verdict Unsupported → Partially Supported; severity kept | Sec. II, p. 2 (refs [18,19]): Type-III states are reported in other simulations and materials, so they are not peculiar to this protocol; occurrence in this film remains unshown |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The finding that the marked bubble is fainter than most of the background came from windows dominated by bright rings, and does not hold | Re-measured against ring-free areas; summary, I-1, caption and blocks rewritten | group_B, group_C, synthesis | C-02, C-06, B-04 | no |
| 2 | "A faint object is by definition low in \|B\|" used against D-01 | Removed; D-01 re-rated | group_D, synthesis | D-01 | no; severity Major → Minor |
| 3 | G-04 rated Unsupported despite cited prior reports the review itself accepts | Verdict lowered | group_G, synthesis, citations | G-04 | yes |
| 4 | Loudon tilt angle omitted | Added | group_C, synthesis | C-03 | no |
| 5 | F-02 comparison of energy terms loosely worded; F-03 sum lacked its caveat | Reworded | group_F, synthesis | F-02, F-03 | no |
| 6 | Fig. 5 panels called self-consistent though they differ by 3 bubbles | Reworded | group_E | E-04 | no |
| 7 | Line-break artifacts in three claim texts | Restored | registry, groups C, D, G | C-06, D-05, G-04 | no |
| 8 | Verification line `partial` | `all` | synthesis, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 and C-008 rest on abstracts. The brightness, event-count and energy readings come from the published figures, not from data.
