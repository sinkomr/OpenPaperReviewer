# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py` (11 entries). The three year mismatches (C-006, C-007, C-011) are arXiv preprint years against journal years; Crossref confirms the journal records given.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Brubaker et al., HAYSTAC analysis procedure | full_text | error: Phase 5 cited it for cut efficiency measured by injection through the whole pipeline | unsupported | statement rewritten (simulated signals for efficiency, hardware injections as a fail-safe check); status corrected; no verdict rested on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011 (10 sources). C-008 supports the statements made from it; a synthesis sentence that leaned on it for amplified shield noise was reworded, since the design assumes a superconducting enclosure.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 overlap R at 1, 3, 6, 9, 12 steps | 0.90, 0.53, 0.16, 0.039, 0.008 | 0.95, 0.68, 0.28, 0.083, 0.021 | Eqs. (A25)–(A27), θ = 0, 233 km/s, 0.2167 Hz step; the earlier calculation had dropped the factor (\|f\| − fa)/fa of Eq. (A25). A Monte Carlo of the velocity distribution matches the formula with the factor (difference 0.0004) and not without it (0.11–0.19) | no, corrected |
| D-02 run length at 5×, 10×, 30× threshold excess | 11, 15, 19 | 13, 17, 23 | count of steps with S·R(k) > 1 | no, corrected |
| D-02 strength needed for more than twelve | about 6× | about 4× (3.65, 3.8, 4.75 at θ = 0, 45, 90°) | same | no, corrected; finding stronger |
| D-02 "R(12) reproduces the paper's 1%" | 0.8% | 1.3–2.1% | same | order only; wording corrected |
| Trial grid | not examined | stated step 10^-5 gives about 1.3×10^6 trials, p = 4×10^-8; Fig. 3 line at p = 1.2×10^-9 gives about 4×10^7; Fig. 17 step 2.2×10^-7 gives 6×10^7 | ln(4 MHz/10 Hz)/step; p = 0.051/N | added to D-02 |
| E-02 typical best limit (Fig. 4 left, 500 dpi) | 1.7×10^-10 | line centre about 2×10^-10; dark-pixel lower edge 1.7×10^-10; band lower edge 1.0×10^-10, minimum 9.5×10^-11 | pixel colours between 3×10^-12 and 10^-11 eV | partly; now "about 2×10^-10" |
| E-03 factors over torsion pendulum | 43 and 75 | 37 and 75 | 7.5×10^-9 / 2×10^-10 and / 1.0×10^-10; 7.5×10^-9 = sqrt(5.5×10^-17) | yes, with new typical value |
| E-03 XENONnT | 50–90× stronger | 53–105× | (1.0 to 2×10^-10) / 1.9×10^-12 | now "50 to 100" |
| F-05 gain to solar-neutrino bound | 6 | 6–7 | 1.7 to 2×10^-10 / 2.8×10^-11 | yes |
| F-05 gain to red-giant bound | 1,300 (1,400 in the Summary) | 770 (best) to 1,540 (typical) | / 1.3×10^-13; paper's factors: >10 × 11 × 6 ≈ 700, stated total 10^2–10^3 | restated |
| A-10 | 2.1×10^-4 | 2.09×10^-4 | 2π×2.5/75,000 | yes |
| C-05 window response sum | zero | 1/2 − 1/4 − 1/4 = 0 | limits of Eq. (A121) at k = 0, ±1 | yes |
| B-01 | 184 aT² | 183.8 aT² | 105²/60 | yes |
| E-01 | 4.14×10^-14, 1.65×10^-8 eV | same | h f | yes |
| C-02 | 1.2×10^5 s | 1.2×10^5 s | 1.2×10^6 / 10 | yes |
| A-05 | S = 73 | 73.0 | 1 + (2/3)(45,000)(3/1250) | yes |

## 3. Quotations

All 37 claim texts were matched against a plain-text extraction with `build_claims.py`: 36 exact, E-01 as words only (checked by hand against p.1), none missing. The quotations added in this phase ("current experimental limits [11, 37]", p.7; "with mean limits (dark red)", Fig. 4 caption) were checked in the text.

## 4. Consistency

Before changes, `claims.json` matched the blocks. After them it was rebuilt from the registry and the blocks and the synthesis tables were updated: E-02 (Partially Supported, Major, High → Supported, none, Medium) and E-03 (confidence High → Medium).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | "Down to" means the strongest value reached; Fig. 4 shows the mean and the spread, and the spread reaches 1.0×10^-10 | partly | verdict lowered to no finding (Supported); typical value kept as a note | Abstract wording "down to"; Fig. 4 left and caption, p.6. Limits of 1.0×10^-10 are set at individual frequencies, so the sentence stands |
| E-03 | The Outlook names the comparators, [11, 37]; XENONnT is a solar-axion search; "up to" is a maximum | partly | answered with evidence; Major kept, confidence Medium | p.7 names the comparators, but the abstract does not, and Fig. 4 classes XENONnT and the USTC search as laboratory limits, so the headline sentence needs the restriction |
| D-02 | The trial step is 10^-5 of the frequency (p.5, App. A 3 b), so a signal gives one candidate | no | answered with evidence; Major kept | Fig. 17 and the Fig. 3 threshold contradict that step; the discrepancy is now stated |
| D-02 | The limits do not depend on the candidate search (p.6) | yes | none | — |
| D-05 | No candidate survives, and the rejected clusters are interference | yes | none; Major kept | No passage shows the origin of the rejected clusters or the cut efficiency |
| F-05 | "Could" is prospective; the solar-neutrino bound needs only a factor of 6–7; p.7 gives 10^2–10^3 and Fig. 4 the projections | partly | answered with evidence; Major kept | p.11 puts wall and external noise where the limits are best, and p.7 applies no such floor |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Lineshape in the D-02 calculation lacked a factor of Eq. (A25) | overlap, run lengths and strength threshold recomputed | group_D, synthesis | D-02, D-05 | no |
| 2 | The paper's stated 10^-5 trial step was not mentioned | added, with the two checks against it | group_D, synthesis | D-02 | no |
| 3 | Headline "down to" limit judged as if it were a typical value | E-02 Supported; typical value moved to a note; issues renumbered | group_E, synthesis | E-02 | yes: Partially Supported/Major to Supported |
| 4 | Outlook's named comparators not mentioned | added and answered | group_E, synthesis | E-03 | no (confidence Medium) |
| 5 | Red-giant factor inconsistent; concentrator sentence overstated its source | restated | group_F, synthesis, citations | F-05 | no |
| 6 | HAYSTAC cited for something it does not say | rewritten; C-009 corrected | methods, group_D, synthesis, citations | none | no |
| 7 | Figure behind the comparison finding not shown | cropped Fig. 4 added | synthesis, figures | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Background references of the paper that no finding rests on were not read.
