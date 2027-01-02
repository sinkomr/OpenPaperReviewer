# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source's result is error or could not open.

Valid: C-001 to C-015, C-017, C-018 (17 sources).

Checks made: record lookup on all 17 (17 match after adding the published DOI to C-011, whose arXiv year, 2024, differed from the 2025 publication year); each recorded quotation matched mechanically against the copy Phase 4 read (17 of 17 found). Passages behind the Major findings and E-02 were looked at again: C-013 Table IV (-0.118 to +0.415 µB per electron), C-002 (domains in the superconducting phase, 9.5 µB per electron), C-014 (spin-orbit favoured out-of-plane direction), C-005 (Berry ring), C-009 (Pearl-length relation). Access levels are unchanged; several sources were read at abstract level only.

The paper's Ref. [29] could not be checked against its published version (deep dive, "Could not access"). The review's statement about it is limited to the preprint (C-015).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-3 | model 4.8, data 25 (×10^12 µB cm^-2); factors 5.2 and 3.4 | about 4.6; 5.2, 3.4 | Fig. 1h read at 2.5; 25/4.8 = 5.2; 25/(4.8+2.5) = 3.4 | yes, within the reading error |
| E-02 | m 1.01 inside zero resistance, 0.99 above; hump to 1.23-1.25 | 1.011 (s.d. 0.043); 0.991; peak 1.25 | Fig. 4f redigitized at 600 dpi | yes; the earlier "excess 0.15" averaged a range lying mostly outside the zero-resistance interval |
| E-02 | noise 0.11 µB | 0.11 | 5 nT / 45 nT per µB | yes |
| E-05 | ρs < 0.13-0.25 K | 0.12-0.24 K | Λ > a/(2×5 nT/500 µT) = 5-10 cm for a = 1-2 µm; ρs ≈ 1.2 cm·K/Λ (C-009) | corrected (constant was 1.25) |
| A-01 | about 33 nT | 33 nT | M = 10^16 m^-2 × 9.27×10^-24 = 9.3×10^-8 A; µ0M/π = 3.7×10^-14; × 10^-6/1.12×10^-12 | yes |
| A-02 | 2.3 µeV | 2.3 µeV | 5.79×10^-5 eV/T × 0.040 T | yes |
| A-05 | 27×10^12 needed at 2.44×10^12 | 26.8 | 11 × 2.44; and 16/1.5 = 10.7 µB | yes |
| F-03 | spacing about 10 nm | 10 nm | (10^12 cm^-2)^-1/2 | yes |

## 3. Quotations

All 37 claim texts were compared with the paper: 36 exact. E-01 was cut off at a page break; it was completed to "...associated with the onset of superconductivity." and checked by hand (end of p. 6 text, continuing below Fig. 4). The mechanical match does not find the completed form. Other double-quoted passages in the synthesis, methods and scrutiny files were matched mechanically; three in the synthesis were the review's own wording or a shortened form and were reworded.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no claim differs between block, synthesis table and `claims.json` (validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Easy-axis anisotropy demonstrates orbital magnetism even at 1 µB per carrier (Methods, pp. 13-14); a valley-polarized state generically has an orbital moment; Fig. E2d reaches 2.0 µB | Fig. E2d yes; the Methods argument no | answered with evidence; Major kept | — (the passage shows valley imbalance, not a measured orbital moment; p. 7 says the data are consistent with a vanishing orbital part) |
| C-05 | The inclusive definition needs only broken valley symmetry | yes | none; Major kept, blocked by C-01 | — (the sentence itself requires "finite orbital magnetization") |
| D-02 | Switching-like features appear in the superconducting state (p. 4; Fig. 2a inset, E3) and ΔB is bistable there (Fig. 4e) | yes | none; Major kept | — |
| B-03 | The claim is only "consistent with"; the fall after the peak is due to leaving the quarter metal (p. 3); single-state msr reaches 20-34 µB (Fig. 1f) | in part | none; Major kept | — (p. 3 answers the missing peak, not the factor of about five; a judgement experts may weigh differently) |
| E-02 | The bound concerns the change at the transition; m evolves smoothly into the adjacent valley-imbalanced metal, and the low-density hump belongs to the onset of valley polarization | no: the finding read the hump as a failure of the bound | verdict Partially Supported → Supported; severity Major → none | p. 7, col. 2 (M smooth across the boundary; bound 0.1 µB) with Fig. 4f: step about 0.02 at high density; the hump peaks outside R = 0, and values inside stay within about 0.1. What remains is a missing uncertainty, a caveat |
| F-01 | The 6L-2 position dependence is also shown in point phase diagrams whose zero does not come from the reference state | no | verdict Partially Supported → Supported; severity Major → none | Supplement, electric-field background subtraction and Fig. S2 (phase diagrams zeroed on low-density data), applied to Figs. 5h,j and E10k-n; Fig. E10d for 6L-1. The B∥ = 0 listing for the images is a clarification |
| F-03 | Contact-to-contact dependence within 6L-2 is independent of the hBN difference (p. 8; Fig. E10h) | no | answered with evidence; Major kept | — (the paper says the contacts only "appear to" touch the magnetized half) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 said the bound was not met at the low-density boundary | Block rewritten; finding I-2 removed; caveat moved to minor points | group_E, synthesis, methods | E-02 | yes: Supported, no severity |
| 2 | F-01 did not account for the zeroing of phase diagrams | Block rewritten; the image-reference question is a minor point; former I-5 now I-4, on F-03 only | group_F, synthesis, methods | F-01, F-03, F-05 | F-01 yes: Supported, no severity |
| 3 | The authors' Methods argument on orbital magnetism was not addressed | Added and answered | group_C, synthesis | C-01 | no |
| 4 | F-03 omitted the within-device contact dependence | Added | group_F, synthesis | F-03 | no |
| 5 | E-05 constant 1.25 cm·K | 1.2 cm·K; 0.12-0.24 K | group_E | E-05 | no |
| 6 | E-01 claim text truncated | Completed | registry, group_E | E-01 | no |
| 7 | Quoted wording not verbatim in the synthesis | Reworded | synthesis | B-03, B-04, E-03 | no |
| 8 | C-011 identified only by arXiv id | Published DOI added | citations, ref_11 | C-05 | no |
| 9 | Verification line "partial" with no unverified source | "all"; abstract-level reading noted in the limits | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several are confirmed at abstract level or from a preprint (see `citations.json`).
