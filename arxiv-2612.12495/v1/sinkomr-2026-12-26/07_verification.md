# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source in `citations.json` is in error or could not be opened.

Valid: C-001, C-002, C-003, C-004 (4 sources). `verify_citations.py`: 4 matches; Crossref lists a correction record on C-004 (ref. 19). C-001 to C-003 were checked against the full texts downloaded in this run, C-004 against its arXiv abstract.

The reference-list lookups behind "All 28 reference records" were repeated. The saved lookup list had a non-resolving DOI for ref. 18; the correct one, doi:10.1073/pnas.2426850122, matches the cited authors, title, journal and year. Refs. 10, 11, 24 and 25 match under the corrected identifiers of the second list.

## 2. Numbers

Figure readings were redone from the embedded images with a new script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, image scale | 1 ring step = 0.22 µm | 0.222 µm; 1.185 figure px/µm | λ/(2n) = 630/2.84; dashed circle r = 108 µm is 128.0 px; 50 µm bar is 59-60 px | yes |
| C-02, t = 0 | θ ≈ 1.5°, R ≈ 153 µm | 1.50°, R = 153.5 µm | 9 dark and 9 bright minima/maxima, Δ(r²) = 2610 µm² per ring; b = 0.222/2610; θ = 2bR | yes |
| C-02, t = 10 s | θ ≈ 2.9°, R ≈ 122 µm | 2.96-2.98°, R = 122-123 µm | 14 dark and 14 bright, mean Δ(r²) ≈ 1048 µm² (975 inner to 1150 outer) | yes |
| C-02, volume | 7.4×10⁴ µm³ both times; ratio 0.94-0.99 | 7.4×10⁴ and 7.2-7.6×10⁴; ratio 0.98-1.02 | πbR⁴/2, and ring-by-ring integration without assuming a parabola (7.38 and 7.22×10⁴) | yes; range widened to 0.94-1.02 |
| C-02, constant angle | 0.51 | 0.507 | (122/153)³ | yes |
| C-02, aliasing | excluded | excluded | finest spacing at t = 10 s is about 5 µm, 6 figure px; spacing changes smoothly and monotonically | yes |
| B-01, Fig. 1 distances | 237 µm to 13 µm from beam centre; raft outside | 236.7 and 13.3 µm; raft about 149 µm | centres of the fitted outlines and dashed circle | yes |
| B-01, Fig. 2(c), (e) | droplet 5-11, raft 2-3 µm/s; 30 and 6 µm/s | same | read from Fig. 2 | yes; order of raft slowing and leaving the light reworded |
| A-03, phase condition | h = (2m-1)λ/(4n) | same | r(water/oil) = -0.033, r(oil/air) = +0.174, opposite signs; offset λ/(4n) = 111 nm | yes |
| A-03, diameters | 55, 389, 357, 301, 227 µm; mean 1.50° | 55.2, 388.5, 356.7, 300.8, 226.6 µm; 1.501° | 2R·sqrt((h0-0.111)/h0) with h0 read from Fig. S1 | yes |
| B-02, Fig. S2 | peaks 0.62-0.94; lags -0.05, +0.5, +0.5, 0, -2.0 s | same | read from Fig. S2 | yes |
| E-01, E-02 | 10 cm/s per K; 10⁻³-10⁻² K | same | 10⁻⁴×1/10⁻³ = 0.1 m/s; 10-100 µm/s over 1 cm/s per K | yes |
| E-03 | 2.8-7.3 K | 2.81-7.26 K | 3.42×0.519×5/3.15; 6.84×0.669×5/3.15 | yes |
| A-04, A-05 | 19 and 1.9 µm/s; window cannot act | same | 0.941 µm / 0.05 s or 0.5 s; second order needs three points | yes |

`figures/fig1_fringes.png` was compared with Fig. 1: same crops at a common scale, ring indices and slopes (0.39 and 0.94 per 1000 µm²) as recomputed within reading error. The caption describes it correctly. Some of the paper's overlay labels are cut at the crop edges.

## 3. Quotations

All 27 claim texts match the paper's text exactly (`build_claims.py`). Short quotations in the scrutiny blocks behind Major and Contradicted findings were checked by hand; none was wrong or mislocated.

## 4. Consistency

No disagreement was found before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | A particle-free oil lens absorbs little at 532 nm; the droplet trails the raft with matching bursts | partly | answered in block and I-1: no passage reports a raft-free test; stays Major | — |
| E-06 | The conclusion says "consistent with interfacial coupling" and allows a thin oil layer | yes, in E-06 | none; the abstract says "demonstrate" and it is blocked by B-01 | — |
| B-02 | The text already says "in most events" and that the lag varies; four of five events have peaks within 0.5 s of zero | no | verdict raised to Supported, severity Major removed; the missing null test and vector analysis are notes | Sec. III ("correlated variations in most events") and SI II.A (lag varies, no response time). The sentence holds for (a)-(d), as Fig. S2 shows; reversed order in (e) bears on causation and is now under B-01 |
| C-02 | The wording is only "consistent with", the constant angle is stated as an assumption, and one event is not all five | partly | none: the assumption is never tested and the paper's own rings break it, and both offered explanations presume loss; any loss in this event is at most about a tenth | — |
| D-01 | Moving the stage sets where the light falls, and Video S3 shows a longer run | partly | stays Major; added that the stage is described as following the raft | — |
| D-02 | A "can induce" claim needs one demonstration, and the raft sits at the junction in Fig. S7 | yes | none: the pair are already neighbours at the first frame and no comparison is given | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major although the paper states the limitation | Verdict Supported, no severity, confidence Medium; main issue I-3 replaced by a minor note; former I-4 is now I-3 | group_B, 06_synthesis, claims.json | B-02 | yes: Partially Supported to Supported |
| 2 | Volume ratio range narrower than a recheck gives | 0.94-1.02; bound on any loss added | group_C, 06_synthesis | C-02 | no |
| 3 | Fig. 2(c) wording put leaving the light before the raft slowing | Reworded | group_B, 06_synthesis | B-01 | no |
| 4 | Authors' likely reply on light absorption not addressed | Added, with the lag reversal in (e) | group_B, 06_synthesis | B-01 | no |
| 5 | D-01 did not note that the stage is moved to follow the raft | Added | group_D, 06_synthesis | D-01 | no |
| 6 | Source notes recorded one quotation for several uses | Further checked statements added to notes | citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the cited sources. Refs. 3, 21 and 22 of the paper were checked as records only, and no statement rests on them. The thin-film phase condition is the reviewer's own derivation. Videos S1-S3 were not available.

Verdicts after verification: 15 Supported, 9 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate. Severities: 0 Critical, 5 Major, 7 Minor, 0 Cosmetic.
