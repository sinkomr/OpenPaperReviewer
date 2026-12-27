# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a citation error and none could not be opened.

Valid: C-001 to C-009 (9 sources). The record lookup matched all nine. A first run failed for C-003 (HTTP 429); that record was also confirmed directly at Crossref.

Quotations: those of C-001 to C-006 and C-008 matched the source text by program. C-007 was checked by eye (two-column layout). C-009 was checked against a freshly fetched abstract.

Two source descriptions were incomplete and were corrected without changing a citation's status:

- C-004 (ref. [18]) notes a weak upturn of about 1% below 15 K for Nd. The review had said only that no minimum is observed.
- C-002 (ref. [21]) reports the a–b difference narrowing near 30 K, and describes it as a expanding and b contracting although both parameters increase. The review had not said so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | b forms the representations that occur once | same | Re-derived from P4/nmm. Little group of (δ,0,½): E, 2x, m_y, m_z. The Tb site is fixed by m_y, under which m_b is even and m_a, m_c odd. Induced representations: b once each in the two even ones; a and c once each in both odd ones, so those occur twice | yes |
| B-02, C-04, Topic 2: neutron misfit b++, b+−, c++, a++ | 0.17, 0.31, 0.39, 0.56 | 0.16, 0.31, 0.39, 0.56 | New code; Tb3+ <j0>+(1/3)<j2> from the periodictable library; z = 0.2394 | yes |
| Topic 2: b++ at z = 0.23 | 0.21; paper's model within 6% | 0.21; within about 8% | same | no, for the 8% |
| B-02: tilts | not bounded | misfit 0.16 to 0.17 for a c-tilt up to 40° or an a-tilt up to 15–20° | same | wording made specific |
| B-03, Topic 2: XRMS ++ | 3.6, 0.9, 2.5 | 3.65, 0.84, 2.52 | amplitude (k′·m), 1/sin2θ, scanned azimuth | yes |
| B-03: +− "in agreement" with Fig. 1f | maximum at 4.5 | 1.0, 2.2, 0.4 | same; the plotted Γ2 curve is 0.85, 2.15, 3.45 | no: not in agreement at L = 5.5 |
| B-06: moments along c | in-plane rather than c | c fits worse at every azimuth (rms at least 0.5, against 0.11) | same | wording made specific |
| E-03: \|Q\| for k = (0.302,0,0.5) | 0.58, 1.07, 1.17, 1.48 Å⁻¹ | 0.583, 1.073, 1.174, 1.479 | \|Q\| = 2π√((h²+k²)/a² + l²/c²) | yes |
| D-05: a/a0 and b/b0 at 20, 13, 10, 5 K; fraction of rise by 10 K | 90% (a), 60% (b) | 89%, 61% | marker coordinates read from the vector figure in the PDF | yes |
| D-09: change of the a–b difference | 3×10⁻⁵, comparable to reading uncertainty | 3×10⁻⁵, well above the reading precision | marker coordinates | no, for "comparable" |
| D-02: (b−a)/a from the splitting | about 1×10⁻³ | 1.0×10⁻³ | Δd/d = Δθ/tanθ; divided by the in-plane share 0.62 | yes |
| D-11: GdCuAs2 steps | about 0.002 Å | 0.0015 to 0.003 Å | read from Fig. 6b of C-002 | adjusted |
| C-02: model minus observed | +13, +7, −27, −37% | same | from Fig. 2f | yes |

## 3. Quotations

All 38 claim texts were compared with the paper by program: 33 exact, 2 as words only (A-04, B-04), 3 not found (A-03, A-05, B-05). The five were checked by eye and are verbatim apart from extraction of symbols, figure text and page breaks. The source quotations are covered in section 1.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the corrections; the script reports no problems. No verdict, severity or confidence differs between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | A second domain is expected, and its moments along a would give no intensity | yes: the domain is not shown to diffract | none | — |
| B-05 | Only the labels are wrong; the structure and calculated intensities use the moment arrangement | partly | severity lowered, Major to Minor: relabelling is a correction after which the conclusions on direction and stacking stand | Sec. III, "Taken together, the Tb moments are oriented perpendicular…"; Figs. 1f, 2f. Those conclusions do not use the labels |
| B-06 | Stacking is fixed and neutrons fix the direction | yes | wording on c moments made specific | — |
| D-02 | The 0.02° mosaic excludes two grains | no | answered in the block: aligned regions of different lattice constant are still allowed, as the paper itself suggests for (0,0,4) | — |
| D-05 | Onset "near TN" within cryostat thermometry | yes | none | — |
| D-06 | "near TN" is all that is claimed | yes: c unresolved, rise mostly above TN | none | — |
| D-09 | a expands and b contracts relative to the mean | no | answered in the block; severity lowered, Major to Minor: the sentence needs correction, and the summary's conclusion does not use it | Sec. III, "both a and b decrease slightly or remain nearly constant upon cooling, followed by a slight increase"; Sec. III summary, "anomalies near TN". The a–b difference does narrow (Fig. 3d) |
| E-03 | The paper states its structure differs and that single crystals remove powder ambiguity | no: the review said it never compared them | wording corrected; confidence High to Medium | — |
| F-02 | Splitting and order coexist at low temperature | yes | none | — |
| F-03 | "Microscopic basis" means structural input, not a transport theory | yes: strongest reading | none | — |
| F-04 | It is offered only as a suggestion | yes | none | — |
| F-05 | The interplay is the lattice anomaly shown in Fig. 3 | yes | none | — |

Headline flags: the eleven headline claims match the registry. Every headline claim that is Partially Supported is Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 severity above what the rubric's test gives | Major to Minor; moved from main problems to minor points | group_B, synthesis | B-05 | severity |
| 2 | D-08 Contradicted, but the source does not report the opposite; it could not resolve the change | Contradicted to Unsupported; added what C-002 does report | group_D, ref_21, synthesis | D-08 | yes |
| 3 | D-09 severity; "comparable to reading uncertainty"; relative reading not considered | Major to Minor; text corrected | group_D, ref_21, synthesis, citations | D-09 | severity |
| 4 | "My calculation … in agreement" with the plotted Γ2 curve | Stated that it is not reproduced | group_B, synthesis, methods | B-03 | no |
| 5 | Tilt and c-moment statements vague or too strong | Made specific | group_B | B-02, B-06 | no |
| 6 | "The paper never compares it with the powder result" | Corrected; confidence Medium | group_E, synthesis | E-03 | confidence |
| 7 | Nd description of refs. [18], [19] | Corrected | group_E, ref_18, ref_19, synthesis, citations | E-01 | no |
| 8 | GdCuAs2 step size; "6%"; form factor "from recall" | 4–8×10⁻⁴; "about 8%"; checked against tabulated coefficients | group_D, methods, synthesis | D-11, C-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review cites. Paper refs. [20], [24] and [30] were not read, and no verdict rests on their content; E-01 notes that the unread thesis [20] could report otherwise for Nd.
