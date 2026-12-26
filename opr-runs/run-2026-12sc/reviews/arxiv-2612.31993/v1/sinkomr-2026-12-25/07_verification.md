# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 12 sources match on the registry lookup (scripts/verify_citations.py). Full texts of C-001, C-002, C-003, C-004 and C-006 were reopened from arXiv; abstracts of the others from OpenAlex. No source is misattributed or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | O'Mahony et al., PNAS 2022 | abstract | could not open (full text) | — | unverified; no verdict rests on it |
| C-011 | Wördenweber 1999 | abstract | could not open (full text) | — | unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-012 (10 sources). Two statements attached to valid sources went further than the source and were reworded (corrections 5 and 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | X satellites 0.42, Y 0.38 nm⁻¹ | 0.42, 0.39 | crops of Fig. 1b,d at 300 dpi: 12.9 and ≈12.1 px; scale 310 px = 10 nm⁻¹ | yes |
| A-04 | 14 Å needs 0.71 nm⁻¹ | 0.71 | 1/1.402 nm | yes |
| D-03, C-01 | Hφ ≈ 250 T; f for 1/10 ≈ 1/80 | 249.7 T; 1/81 | Φ0/(2.879 nm)²; 3.09/249.7 | yes |
| D-03 | f for 0.039 T ≈ 1/6000 | 1/6400 | 0.039/249.7 | rounded; made 1/6400 |
| B-08 | a0/λsm = 85.8; ±6 | 85.8; ±5.7 | 246.87/2.879; 0.066 × 86 | yes |
| A-07 | 90 and 2.8 g/cm³ | 90.4; 2.78 | 2.535 mg/0.02805 mm³; 1.0 mg/0.3596 mm³ | yes |
| A-07 | Bean Jc ≈ 4×10⁹, 7×10⁸ A/m² | 5×10⁹, 7×10⁸ | 2ΔM/[a(1−a/3b)], ΔM ≈ 1.25×10⁶ and 2.9×10⁵ A/m | same order |
| A-07 | SI-4(d) 28 and 11 ×10⁹ | 28, 11 | read at 130 dpi; ratios to estimate ≈ 5 and 16 | yes |
| C-04 | 65 K window 0.15–0.8 T | 0.15–0.79 | H = 1.155 Φ0/a0², a0 = 55–125 nm | yes |
| A-02 | split 2.2:1; Cu = 3 gives 2.60:2.60:1.70 | same | 1/0.45; (2.9, 2.9, 1.9) × 3/3.35 | yes |
| Table II remark | (1/3, 3) gives 1/27 | 1/27 | (1/3)/3²; table image viewed | yes |

## 3. Quotations

build_claims.py found 29 of 31 claim texts exactly. B-03 and B-09 were checked by hand: both are verbatim on p. 5 and differ only by a hyphen at a line break.

## 4. Consistency

claims.json was built from the registry and blocks; the synthesis table was updated to match after the changes below. 00_extraction.md still lists the Jc corroboration among the headline claims it first identified; the registry now governs.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02, E-01 (Critical) | Features recur across T and field sign and vanish in the annealed crystal | yes | none | — |
| D-03 (Critical) | Table II says the assignment is not unique and only parametrises r | yes: any choice still compares a length ratio with a density ratio | none | — |
| A-04 (Critical) | HRTEM shows 14 Å fringes directly | yes (harmonic; diffraction) | none | — |
| D-06 (Critical) | The body text says "may" | partly: the abstract says "points to" | none | — |
| B-08 (was Critical) | Features well below 1/10 are visible in raw loops | no | verdict lowered to Partially Supported; severity Major | Fig. 2a (1/36 line), SI-4(b,c), SI-6(a) 20 and 22.5 K: features down to 1/36 are shown, so a narrower hierarchy stands; 1/82 does not |
| A-01 (was Major) | The mixture and its ratio are stated openly, and the conclusions say BSCCO | partly | severity lowered to Minor | p. 4 and SI-1(d) state 1:3; conclusion (p. 9) speaks of BSCCO, so renaming leaves it standing |
| B-02 (was Major) | p. 4 says Jc is extracted from the loop width | no | severity lowered to Minor; marked not headline | p. 4; Fig. 2a shows the features without Jc, so B-01 stands. It is supporting evidence for B-01, not a separate result |
| D-02 (was Major) | The model is offered as minimal, for generic commensurability physics, and the claim says no more | no | verdict changed: Partially Supported to Supported | p. 7 ("To capture the generic commensurability physics") and Fig. 4b–d; the mismatch with the measured fields is carried by D-03 |
| A-07 (Major) | Typing errors; features unaffected | yes: Jc and Fp magnitudes and the X–Y comparison remain unreliable | none | — |
| B-07 (Major) | p. 5 says some weak peaks are not clear in raw M(H) | yes | none | — |
| C-01, C-03, C-05 (Major) | p. 5–6 and Table II present an interpretation consistent with Fig. 1 | yes | none | — |
| C-04, C-07 (Major) | Thermal fluctuations overcome only "conventional" pinning above Hirr | no | answered with evidence: a reversible loop shows no pinned state; Fig. 3f band unchanged across Hirr | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 judged without its supported narrower form | Partially Supported, Major, Medium; narrower statement given | group_B, synthesis | B-08 | yes |
| 2 | A-01 rated Major | Minor | group_A, synthesis | A-01 | no |
| 3 | B-02 headline and Major | not headline, Minor | registry, group_B, synthesis | B-02 | no |
| 4 | D-02 faulted for something the claim does not say | Supported, Medium | group_D, synthesis | D-02 | yes |
| 5 | Sample-width form of Bean's formula attributed to C-005 (abstract only) | marked as textbook form, not checked in source | group_A, group_B | A-07, B-02 | no |
| 6 | "h ≈ 0.22–0.33 is the point-pinning signature" | 0.33 point; 0.22 read as grain-boundary pinning in C-006 | group_B | B-03 | no |
| 7 | "none of the cited work reports it" though not all cited work was read | limited to the work opened | group_C, synthesis | C-02 | no |
| 8 | Blocked-by on claims that also fail on their own | removed from D-03 and D-06 | group_D | D-03, D-06 | no |
| 9 | Tc of 111 K given without its condition | "after high-pressure oxygen annealing" | group_A, synthesis | A-01 | no |
| 10 | f ≈ 1/6000 against 1/6400 in Methods | 1/6400 | group_C, group_D, synthesis | C-01, D-03 | no |
| 11 | Sources marked "Phase 7 to check" | statuses set | synthesis, citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (whether it supports the paper's statement on the origin of the modulation) and C-011 (whether it gives the paper's exponent criterion). No verdict or severity rests on either.
