# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | [32] Baziljevich 2002 | metadata | could not open | — | stays unverified; E-04 rests on C-001 and C-003 |
| C-011 | Ziegler et al. 2010, SRIM | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-003 to C-010 (9 sources). The record lookup matched all 11 records. The quotations from C-003, C-006 and C-009 were matched in the downloaded preprints; those from C-001, C-004, C-005, C-007, C-008 and C-010 were matched in the OpenAlex abstracts, fetched again. No further search was made for C-002 or C-011: Phase 4 logged one for C-002, and C-011 is a checklist benchmark only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, B-04 | onset at 2 K 29, 29, 32, 64 Oe | 28, 29, 32, 63 | Fig. 5 image, log-axis positions | yes |
| B-01 | upper boundary at 4 K 1600, 1050, 850, 800 Oe | same within reading error | Fig. 5 image | yes |
| D-03, E-01 | Nb-I5E16 upper threshold 2300 Oe (2 K), about 100 Oe (3.5 K); region ends near 3.8 K | 2290; 97; 3.85 | Fig. 8 image | yes |
| E-02 | \|m\| at 1 kOe 18, 9.3, 6.4; maxima 25, 20, 14.5 (1e-3 emu) | same within 0.5 | Fig. 9 image; 9.3/18 = 0.52 | yes |
| B-08 to B-12 | bar counts and totals 144, 123, 147, 145 | same | Fig. 4(c) crop, bar by bar | yes |
| B-11 | means 3.24, 3.24, 3.22, 3.03 | same | 467/144, 399/123, 473/147, 439/145 | yes |
| B-09 | standard deviations 1.89, 1.42 | 1.89, 1.42 | from the counts | yes |
| B-09 (added) | width at half maximum | 1.8 (Nb), 3.8 (Cu) | linear interpolation between bars | changes the verdict |
| B-07 | S = 159, 64, 9.7 (180 nm); 173.5, 69.9, 10.5 (165 nm) | same | (1000/d_s) x sigma_m/24.8 | yes |
| A-02, methods Topic 1 | depth 169 nm, straggle 68; 0.42-0.63 inside 165 nm | same | reran the reviewer's Monte Carlo; its scattering integral, ZBL potential and Lindhard-Scharff prefactor were checked by reading the code. The Ar-in-Si validation was not rerun | yes |
| A-02 | about 5 at.% Ar retained | 5.5 % | 0.5e17/1.65e-5 cm = 3.0e21; /5.55e22 | yes |
| Methods Topic 1 | sputter thinning of order 10 nm | 18 nm for yield 1 | 1e17/5.55e22 cm | corrected |
| D-07, extraction | Fig. 10 traces coincide above about 150 Oe | about 200 Oe | Fig. 10 image | corrected |

## 3. Quotations

All 40 claim texts were compared with the paper's text: 36 matched exactly. B-10, C-06, D-02 and D-05 did not match because a page break, figure caption or hyphenation splits them; each was checked by eye and is verbatim. The other short quotations from the paper in the scrutiny blocks of the Major findings were read against the text; none was wrong.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before or after the corrections. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | All metals raise the onset at least slightly, and the sentence already says Cu is strongest | partly | answered with evidence: Ag equals bare Nb at 2-3 K; its rise at 4-5 K (about 10 % at most) is now stated. Major stands (headline claim, holds in narrower form) | — |
| D-03 | 2 K is the harshest case shown, to 20 kOe; 3.5 K shows both branches and MOI | yes | none: the return branch is tested only at 3.5 K, where irradiation alone is unstable only from about 30 to 100 Oe on the virgin branch | — |
| E-01 | The combination is not inferred; it is demonstrated | no | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | Sec. IV.C, "This combined effect is demonstrated in Fig. 9": the route stands on the measurement, and no conclusion depends on the mechanism |
| E-02 | The comparison is with pristine Nb, which the combined film matches; lower shielding current is stated | no | answered with evidence: the pristine reference is suppressed by avalanches, and Sec. V does not carry the cost. Text now states the pristine comparison; confidence High to Medium; Major stands | — |
| E-03 | "Practical route" means dc flux stability, not device performance | yes | none: Secs. I and V name resonators, qubit circuits and sensitive devices, and nothing tests them | — |
| B-11 | The share of events above 2e-4 emu rises and the modal bin moves up; nothing later depends on it | partly | answered with evidence (same median bin and mean, shorter tail; verdict stays); severity lowered (Major to Minor); confidence High to Medium | Sec. V (lines on onset, upper threshold and combination) uses no jump amplitude, so every conclusion stands once the sentence is corrected |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-09 judged Contradicted on standard deviation alone; the Cu peak is about twice as wide at half maximum | Partially Supported, confidence Medium | group_B, synthesis, claims, methods | B-09 | yes |
| 2 | B-11 rated Major, though not a headline claim and no conclusion rests on it | Minor, confidence Medium; moved to minor points | group_B, synthesis, claims | B-11 | no |
| 3 | E-01 Unsupported and Major although Fig. 9 demonstrates the combination | Partially Supported, Minor; moved to minor points | group_E, synthesis, claims | E-01 | yes |
| 4 | E-02 did not say that the combined film screens as well as pristine Nb at low fields, or that Sec. IV.B states the lower shielding current | Added; summary of the synthesis reworded; confidence Medium | group_E, synthesis, claims | E-02 | no |
| 5 | B-02 said Ag has no measurable effect without limiting temperature; missed that [33] expects a thermal shunt to shift onset | Both added | group_B, synthesis, ref_33 | B-02 | no |
| 6 | Fig. 10 coincidence field; sputter thickness; garbled C-05 summary | Fixed | group_C, group_D, extraction, methods, claims | C-05, D-07 | no |
| 7 | Figure crop cut the axis label | Recropped from the embedded image | figures | B-09, B-11 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 ([32], the origin of the heat-sink explanation, E-04, also carried by C-001 and C-003); C-011 (SRIM as standard practice, A-02 and methods Topic 1). No Critical or Major finding and no Contradicted verdict rests on either.
