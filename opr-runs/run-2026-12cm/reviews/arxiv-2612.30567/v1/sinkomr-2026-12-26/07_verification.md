# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No citation has the result error or could not open. `citations.json` holds all of them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016 (16 sources).

Record check (`verify_citations.py`): 16 of 16 records match; no retraction. C-007 has an addendum on its record. Titles it could not match because of markup or shortened text were compared by eye.

Quotations: those for C-001 to C-006, C-008, C-009, C-011, C-012 and C-015 were matched against the downloaded source text. C-010, C-013 and C-014 were matched against abstracts fetched in this phase. C-007 and C-016, not read by the writing phases, were opened and quoted. Abstract only: C-010, C-013, C-014 (the publisher had refused C-014 earlier; not retried).

One outside value was attached to a source that was not shown to contain it: E-07 gave Jeff = 1.1 K for Dy2Ti2O7 beside C-010, whose abstract gives no Jeff. The value was dropped.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, Topic 6 | Tc 62 / 70 (γ=1), 50 / 55 (γ=1.24), 34–37 mK (γ=1.5) | 62.4 / 70.4, 49.5 / 54.8, 33.5 / 36.7 mK | weighted grid fit of 1/λ = A(T−Tc)^γ, points at 80–200 mK with and without 80 mK; points checked on p.20 at 300 dpi | yes |
| B-11 | 0.62 K (0.59 K) | 0.616 (0.588) K | 2.5 × 0.6717 × Bc / 6, Bc = 2.2 (2.1) T | yes |
| B-11 | 5.95 and 2.98 µB | 5.95 and 2.98 µB | 12 or 6 × 0.7 / 2.1 / 0.6717 | yes |
| C-10, I-4 | cap 1.9 J/K mole-Pr; T1/τ = 1.35 | 1.91; 1.35 | 0.27 × 7.06; (1/0.27 − 1)/2; (1.3/2.5)² = 0.270; p.53 shows data near 6.7 where CM ≈ 0 | yes |
| Topic 5 | maximum 7.06; peaks 136 and 71 mK | 7.06; 136 and 71 mK | six equally spaced levels, spacing A µ/gJ with A = 0.052 K. This equals the printed 0.078 T times µB/kB (0.6717 K/T), so the paper is consistent; a note reading 0.078 as kelvin was removed from the synthesis after this pass | yes, with A now stated |
| B-09, I-2 | minimum near 2.7 T, about 35 % higher, offset about 0.6 T | 2.65 T; 1.21–1.34 times 2.2–2.0 T | p.19 at 300 dpi | yes |
| A-03 | ratios 11, 16, 20, 50; 2–4 for −0.1 to −0.2 K | same | |θ| / 0.05 | yes |
| B-05 | τ ≈ 20 s at 60 mK | 20 s | 5.1e-7 × exp(1.05/0.06), law quoted in C-002 | yes |
| C-05 | ratio about 5 to 9 | about 5 | 4.6e-4 / about 1e-4 (0.02 K curve, Fig. 4a of C-006) | no; corrected |
| B-03 | about 74 % of saturation | 0.74 | 0.93 / 1.25 (pp.49–50) | yes |

## 3. Quotations

All 46 claim texts were matched against the paper's text: 42 exact; A-02, C-07 and C-12 match apart from numbers and symbols, and B-04 was not found. All four were checked by hand and are verbatim (the differences are page numbers and a line-break hyphen). The paper passages behind the Major and Contradicted findings were reread at their locations. Two registry entries (F-02, F-05) listed ref. 26 as cited at the claim; the sentences cite no reference there, and the line was removed.

## 4. Consistency

`claims.json` was rebuilt from the blocks. After the changes below, scrutiny blocks, Appendix A and `claims.json` agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Hysteresis vanishes at 80 mK and the peak sharpens on cooling | yes | none; no rate test is given anywhere in the paper | — |
| B-07 | No symmetry is broken under a [111] field | yes | blocked-by B-05 added | — |
| B-09 | The offset is stated in the caption; "close to Bc" means the ultrasound's own field | no | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 1c caption, p.15, states the 35 % shift. The hysteresis, which B-05 uses, stands; the cause of the shift is carried by B-10 |
| B-10 | Quasi-static and MHz probes can differ | yes | none; one frequency only (p.34) | — |
| C-04, C-12 | Curves are smooth and reversible; earlier neutron work shows inelastic weight | yes | none | — |
| C-06 | Softening far exceeds that of Dy2Ti2O7 | yes | none | — |
| C-09 | f ≈ 1 argues against split, nonmagnetic doublets | partly | answered in the block | — |
| C-10 | On the high-temperature tail, amplitude and µ² are equivalent | yes, in the block | added to I-4; data near the peak break the equivalence (p.53) | — |
| E-01 | Wording is "suggests", and ref. 41 includes transverse exchange | yes | none; that calculation keeps the plateau | — |
| E-03 | Only a symmetry-level account is intended | yes | none; p.11 says the theory reproduces the softening as seen | — |
| F-01, F-02, F-03 | Several probes agree on no order and strong coupling | yes | none | — |
| F-04 | Stated only as "suggests" | yes | none; title and Fig. 1c state it without hedge | — |
| F-05 | Ref. 26 saw pinch points, and the anisotropy fits spin ice | yes | none; the stated T and B range is not measured | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-09 rated a disclosed offset as Major and Contradicted | Partially Supported, Minor; moved from I-2 to section 4 | group_B, synthesis | B-09 | yes |
| 2 | B-07 rests on B-05 without saying so | blocked-by B-05 | group_B | B-07 | no |
| 3 | Jeff for Dy2Ti2O7 not in the cited abstract | value removed | group_E | E-07 | no |
| 4 | Dy2Ti2O7 change misread | about 1e-4, ratio about 5 | group_C | C-05 | no |
| 5 | "One crystal" for ultrasound is not stated by the paper | "number of crystals not stated" | 05_methods | — | no |
| 6 | Hyperfine constant behind the Schottky check not stated | stated; printed value noted | 05_methods, synthesis | — (no verdict rests on it) | no |
| 7 | C-016 cited beside tests it does not cover | wording limited to reporting of uncertainty | 05_methods | — | no |
| 8 | Reference list on two registry entries | removed | 02_claims_registry | F-02, F-05 | no |
| 9 | C-09 reply from the paper not addressed | added | group_C | C-09 | no |
| 10 | C-007, C-016 unread; statuses and verification line | opened; appendices and header updated | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. C-010, C-013 and C-014 were confirmed from abstracts only; C-006, C-008 and other preprint readings were not compared with the published versions. The paper's journal version was not opened.
