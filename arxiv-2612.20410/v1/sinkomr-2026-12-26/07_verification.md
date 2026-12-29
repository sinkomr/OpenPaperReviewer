# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Suzuki et al., Cluster multipole theory, arXiv:1611.06042 | full_text | error | misattributed (year given as 2017; record is 2016) | patched in place; supporting statement unchanged |

Valid: C-001, C-002, C-003, C-004 (abstract), C-005, C-006, C-008, C-009, C-010 (9 sources).

Records were checked with `verify_citations.py` (9 matches, the C-007 year mismatch). Quotations were compared with the copies read by the review (C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010); the C-004 abstract was fetched again from OpenAlex. The reading list named Deng et al. (ref. [3]) as read for findings; no finding cites it, so that mention was removed.

## 2. Numbers

Recomputed with a script written in this phase from the printed Tables 1 and 2.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D-05, I-2 | chirality sum −2.62 per layer, 32 triads | −2.622 at z = 0.25 and at z = 0.75; 32 triads, all nonzero | P-3m′1 expansion (48 Cr positions, no conflicts); unit-spin S1·(S2×S3), counter-clockwise about +c | yes |
| D-02 argument | inversion preserves chirality | preserved | axial spins unchanged; in-plane point inversion is a 180° rotation; threefold axis and m′ also preserve it | yes |
| D-05 (added) | — | summed solid angle 0 per layer | lattice topological charge on the same triads | new caveat |
| D-01, C-03, I-1 | FM plus single-q domains have zero chirality | 32 of 32 triads nonzero (up to 0.80) | q1 Fourier components of Table 2, amplitude × √3, plus q = 0 part | **no** |
| C-12, I-3 | half of Cr4 neighbour pairs at 60°, mean 0 | 24 at cos −0.5, 24 at +0.5; 2 of 8 triangles 120° | a = 2 × 7.8791 Å | yes |
| E-03 | mean cos 0.07; canted up to 73° | 0.067 (−0.83 to 0.86); largest angle from c is 90° − 17.2° = 72.8° for Cr2(1) | same expansion | yes |
| E-06 | −0.74, +0.97 | −0.741, +0.969 | face-sharing pairs | yes |
| E-05, I-4 | 66.6, 70.3, 70.3°; Cr1–Cr3 65.6° | same | Table 1 coordinates, shared Te | yes |
| C-07 | 3.908–3.917 µB | same | hexagonal-axis norm | yes |
| C-04, I-1 | net 1.78 µB/Cr | 1.783 | Cr4 weighted 0.2769; 39.32 Cr per magnetic cell | yes |
| C-13 | 17, 72, 41, 17° | 17.2, 72.5, 41.1, 16.5° | tilt from ab plane | yes |
| C-02 | c part 1/600 of (½½0) | |F⊥|² 2.93 against 2002, about 1/700 | no form factors | corrected |
| B-03 | 1.75 µB/Cr | 1.75 | 8 × 2.15 / 9.83 | yes |
| A-09 | 620 mJ/mol K²; 3NR = 322 J/mol K | 620; 322.3 | 24.67 + 3.97 × 150; 3 × 12.92 × 8.314 | yes |
| C-08 | +3.25 | 3.25 | 16/4.92 | yes |
| Topic 4 | χc gives about 2.7 µB | 2.69 | 1.5 × 10⁴ / 5585 | yes |

## 3. Quotations

All 46 claim texts were matched by `build_claims.py` against the paper's raw text: 30 exact, 10 as words only, 6 not found. The 16 not exact were compared again after removing spacing, symbols and page numbers. C-01, C-06 and C-08 still differ only through extraction of sub/superscripts and line order, and F-02 matches apart from omitted reference superscripts; all were read in the layout text. No mislocation was found. Fig. 2b, Fig. 2c and Fig. 5 were looked at again for A-05, A-06, C-06 and Topic 4.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Three M vectors, FM and a fitting trigonal model are all shown | yes, I-1 | none (noncoplanarity of the domain alternative corrected) | — |
| C-04 | Single-q forbids FM, so the FM component selects triple-q (p. 13–14) | yes: FM is a separate q = 0 order above Tt | none | — |
| C-05 | All maximal groups and subgroups were tried (p. 13) | yes: no numbers reported | none | — |
| C-09 | Symmetry economy; Cr2(1) refines to Mx ≈ −My unprompted (p. 14) | second point was not | answered with evidence | — |
| C-07 | Moments are "similar in magnitude" (p. 15) | yes: nine equal values with no stated constraint | none | — |
| C-11 | The sentence says the order "involves" these components; Table 2 prints every c value and p. 15 says c components differ | no | verdict Contradicted → Partially Supported; severity Major → Minor | p. 14 wording, Table 2 and p. 15: nothing asserts there are no other components, and the abstract's description and conclusions stand once the c-axis part is named |
| C-12 | Moments lie along three directions 120° apart | yes; p. 19 builds frustration on 120° order | none | — |
| D-01 | Chirality is present in the fitted model, and in its domain equivalent | no: review said the domain alternative had none | answered and corrected; still Partially Supported, Major (headline claim, refinement unverified); confidence High → Medium | — |
| D-02 | Chirality could mean summed solid angle, which is zero | no | caveat added; paper defines the triple product (p. 16) and argues from inversion | — |
| D-04 | Anisotropy between field geometries is still expected; measurements are called for (p. 21) | yes | none | — |
| D-05 | "Expected" only, under moderate field; zero solid angle | partly | caveat added; confidence High → Medium | — |
| D-06 | Cr5Te8 observations are real and only "support" the scenario; direct measurements requested | yes | none | — |
| E-01 | Cr4 orders below Tt and the low-Cr4 crystal does not | yes | none | — |
| E-02 | Ref. [21] states 12% from WDS, which it calls more reliable | yes | none | — |
| E-05 | 70° still deviates from 90°, and fitted pairs are antiparallel | yes: Cr1–Cr3 at 65.6° is assigned the opposite sign | none | — |
| F-03 | Composition clearly changes the low-temperature order | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "FM plus single-q spins lie in one plane, zero chirality" is false when M-point components are not collinear | Restated; domain equivalent of Table 2 is noncoplanar | group_C, group_D, synthesis | C-03, D-01 | no; D-01 confidence Medium |
| 2 | C-11 treated a non-exclusive sentence as contradicted | Partially Supported, Minor | group_C, synthesis | C-11 | yes |
| 3 | (½½0), listed by the paper as absent but strong in Table 2, not noticed; ratio 1/600; Cr2 non-longitudinal q1 components not noted | Added and corrected | group_C, synthesis | C-02 | no |
| 4 | Zero summed solid angle not mentioned | Caveat added | group_D, synthesis, methods | D-02, D-05 | no; D-05 confidence Medium |
| 5 | (100) intensity in Table 2 against Fig. 5c not checked | Added as an untestable point | group_C, synthesis | C-06 | no |
| 6 | Defence of C-09 (Mx ≈ −My) unanswered | Answered | group_C | C-09 | no |
| 7 | "ab values agree with Fig. 2c" overstated | "roughly agree", with numbers | methods | B-03, C-07 | no |
| 8 | C-007 year | 2016, status corrected | citations.json, synthesis, checklist | D-02–D-05 | no |
| 9 | "a week after" not checked; unused Deng mention | Removed | group_F, registry | F-01 | no |

`claims.json` was rebuilt with `build_claims.py --write`.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-007 is now corrected).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 was read only as an abstract; the correction to C-005 was not read.
