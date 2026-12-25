# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Kalarickal et al. 2006 | abstract | error | unsupported | patched: methods Topic 1 now attributes only the linear fit |
| C-005 | Ament et al. 2011 | abstract | error | unsupported | patched: methods Topic 3 now attributes only momentum and polarization dependence |
| C-006 | Lamsal and Montfrooij 2016 | abstract | error | unsupported | patched: C-03 block wording |
| C-008 | Naiden 1968 | metadata | could not open | - | stays unverified; E-02 stays Cannot Evaluate |
| C-014 | Han et al., Publisher's Note 2024 | metadata | could not open | - | record lookup flagged the year and the title calls it a Publisher's Note, not a correction; reference and wording changed; stays unverified |

Valid: C-001, C-003, C-004, C-007, C-009, C-010, C-011, C-012, C-013 (9 sources). Records looked up with verify_citations.py: 13 match; C-014 as above. C-011 (Fig. 4) and C-012 (Fig. 4(d)), behind the Contradicted E-04, were reopened in their arXiv versions and agree with the review. The antisite statement the paper takes from C-001 is not in its abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 gamma/epsilon | 1.2, 0.8, 0.6, 0.27, 0.26 | 1.24, 0.83, 0.62, 0.27, 0.26 | 51/41, 49/59, 36/58, 24/89, 23/89 (Figs. 3(d), 4(b)) | yes |
| C-11 softening | 57 meV (49 %), 34 meV (28 %), 1.5x | 57, 49 %, 34, 28 %, 1.48 | 117-60; 57/117; 123-89; 34/123; 89/60 | yes; 45 meV if the lowest branch at X (105) is taken, now stated |
| D-01 ratio, widths | about 4x; FWHM 52 against 23 | 4.2 | 23/5.5 | yes |
| E-04 YIG and manganite widths | 0.3-4; 2 to 8-12.5 meV | same | read from C-012 Fig. 4(d), C-011 Fig. 4 | yes |
| C-03 peak of Eq. (1) | 19; 86 meV | 18.7; 86.0 | x = [(2e^2-4g^2)+sqrt((2e^2-4g^2)^2+12e^4)]/6, peak = sqrt(x) | yes |
| C-02 r.l.u. | 0.75 Å-1 | 0.748 | 2 pi / 8.4 | yes |
| D-03 half widths | 26-33, mean 29 | 26-33, 28.8 | (54, 63, 66, 53, 52)/2 | yes |
| E-01 wavelengths | 34-9 Å | 33-9.0 Å | 2 pi / (0.19, 0.70) | yes |
| A-02 alpha from lines | 7.3, 5.5e-4 | 7.34, 5.54e-4 | 0.262, 0.198 x 2.80e-3 | yes (slopes not re-read) |

## 3. Quotations

All 38 claim texts were matched with build_claims.py: 28 exact, 6 as words only (A-01, B-05, B-06, C-01, C-06, E-03), 4 not found (A-04, B-04, B-07, C-09). All ten were compared by hand with the extracted text; the differences are line or page breaks and symbols. No mislocation was found.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | p. 5 already says gamma is about epsilon and hard to determine as q goes to 0; nothing concluded rests on the overdamped regime | partly | severity lowered Major to Minor; verdict kept | p. 5, Fig. 4 discussion ("disrupts accurate determination of gamma especially as q goes to 0", FWHM used instead); abstract and p. 6 conclusion claim broadening and softening only. The conclusions survive because D-01 rests on gamma and FWHM at large q, not on the regime |
| C-11 | The text says "several aspects" and that quantitative differences remain | no | answered with evidence; Major kept | the stated difference (p. 4-5) is the slope toward the zone centre, while the degree of softening is listed as well described; calculation-based account of the dopant effect is a stated aim (p. 1) and must be narrowed |
| D-01 | Calculated branches are only 7 meV apart and cannot make a 52 meV line; static short-range disorder does shorten a momentum state's lifetime; films are comparably good (p. 2, p. 5) | no | answered; argument narrowed; Major kept | p. 2 and p. 5 statements rest on the unposted supplement; one film pair differs in thickness and substrate |
| D-07 | "Can dramatically alter" is an existence statement | no | answered; wording of the block changed; Major kept | the one example still has to isolate the substituent (D-01), and only damping is shown to be alike at long wavelength (Fig. 1(b),(c)) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 rated Major although no conclusion depends on it; intervals at intermediate q not mentioned | severity Minor; finding moved to the minor list; Major issues renumbered | group_C, synthesis, claims.json | C-04 | no (severity only) |
| 2 | D-01 leaned on two calculated branches that are too close (7 meV) to explain the width, and treated disorder broadening as not a lifetime | alternatives rewritten | group_D, synthesis, methods | D-01 | no |
| 3 | D-07 did not address "can" | block and I-1 wording | group_D, synthesis | D-07 | no |
| 4 | C-11 did not say that the LFO calculated value depends on which branch is followed, or that the paper states some differences | added | group_C, synthesis | C-11 | no |
| 5 | Three sources credited with more than their abstracts say | attribution narrowed; status corrected | group_C, methods, citations.json, synthesis | C-03 | no |
| 6 | Publisher's Note described as a correction | reworded | checklist, synthesis, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the neutron evidence for antisites, E-02, Cannot Evaluate); C-014 (existence of a Publisher's Note on ref. [3], content not read; no claim rests on it).
