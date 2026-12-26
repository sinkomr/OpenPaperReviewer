# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` was run on the table before and after repairs. First run: C-005 did not match (the reference gave no author). Last run: 13 records with identifiers match; C-014 and C-015 have none. C-008's title was not compared by the program (small-capital markup in the record) and agrees by eye.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Comment on ref. 13, arXiv:2611.18048v1 | full_text | error | other | author name added to the reference; supported statement unchanged; status corrected |
| C-006 | Doshi and Dealy (1987) | metadata | could not open | — | unverified; no finding rests on it; Phase 4 logged the open-copy search |
| C-007 to C-013 | Background references of the paper named in Phases 1 and 6 | metadata | could not open (not opened) | — | entries added in this phase, unverified; no finding rests on them |
| C-014, C-015 | Patent application and unpublished paper (paper's refs. 30, 31) | none | could not open | — | entries added, unverified; no finding rests on them |

Valid: C-001, C-002, C-003, C-004 (4 sources).

Entries for C-009 and C-010 were first entered in this phase with wrong DOIs, caught by the record lookup and replaced from a title search before delivery.

C-002: the v2 preprint, held with the work files, was opened here; its Eq. (4) gives the effective rate as γ̇σ12/∆σ, the formula the review applies (access raised from abstract to full_text; published version not opened). C-004: the quotation began mid-word and now reads from "standard CaBER". C-001: the plateau statement and Fig. 15 were checked; the plateau is a brief levelling at one rate, now said in D-02.

## 2. Numbers

Figure values were re-read from 600 dpi renders of pages 9 and 10 with a separate pixel reading. Simulations were re-run with a separately written integrator.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-01: N1 limit | 81.49 kPa | 81.49 kPa | 2 × 20 N / (π × 0.0125² m²) | yes |
| I-1: limit/α, Wi = 5, 1, 2/3 | 1.16×10⁴, 5.79×10⁴, 8.68×10⁴ Pa s | 1.157×10⁴, 5.79×10⁴, 8.68×10⁴ | α = Wi/0.71 s = 7.04, 1.41, 0.939 s⁻¹ | yes |
| I-1: levels in Fig. 4(d) | ≈1.2×10⁴, 6×10⁴, 8.7×10⁴ | 1.17×10⁴, 6.0×10⁴, 8.75×10⁴ | log-axis pixel positions | yes |
| I-1: fall after the clip | factor 2–3 | 3.0 (Wi = 1), 2.5 (Wi = 2/3) | 6×10⁴/2×10⁴; 8.75×10⁴/3.5×10⁴ | yes |
| I-2, A-01: αeff/α, Wi = 2/3, ε = 6, 8, 10, 12, 16 | 3.7, 3.8, 2.8, 1.9, 1.7 | 3.6, 3.6, 2.6, 1.8, 1.6 | γ̇σxy/∆σ/α; γ̇ from Eq. (A34); stresses from Fig. 4(c) | yes, within reading error; range now written 1.6–3.8 |
| I-2: αeff/α, Wi = 1, ε = 5–9 | 2.8, 2.9, 2.2, 1.9, 1.7 | 2.9, 2.8, 2.1, 1.8, 1.6 | as above | yes, within reading error |
| A-02, I-2: FENE-CR at ε = 10 | 1.1×10⁴ vs 1.0×10³ (Wi = 1); 4.0×10⁵ vs 1.8×10³ (Wi = 5) | 1.097×10⁴ vs 1.00×10³; 4.00×10⁵ vs 1.80×10³ | L² = 1000; ratios 11 and 223 | yes |
| I-3, D-05: measured/UCM | 0.2, 0.2, 0.28, 3.6 (Wi = 2/3); 0.28, 0.56, 2 (Wi = 1) | 0.22, 0.20, 0.29, 3.5; 0.28, 0.58, 2.2 | Fig. 4(d) over the UCM formula, ηp = 0.33 Pa s | yes |
| I-4, D-03, D-04: in-range strain ratios | about 3, 1.7, 1.1 | 3.05, 1.7, 1.09 | 18.3/6; 10.2/6; 5.9/5.4 | yes |
| E-02: Σηiτi before and after | 0.234, 0.0122 Pa s² | 0.2340, 0.01223 | Table I modes; τ̄η = 0.711, 0.0771 s | yes |
| E-05: force limit onset | ε ≈ 10.2, 10.6 | 10.1, 10.7 | Fig. 5(b) at 600 dpi | yes |
| C-02: MEOW response at the planar plateau strain (added here) | — | 4.1 × (Wi = 1), 1.8 × (Wi = 2) the planar value, still rising | L² = 7500; Wi = 5 run did not finish | added |
| E-03 (random): ramp durations | 11.52 s, 0.914 s | 11.54 s, 0.913 s | ε/α | yes |
| B-04, B-05 (random): maximum waveform error | 9.4 %, 7.9 %, 8.9 % | 9.4 %, 7.9 %, 8.9 % | UCM forward integration, ε ≤ 10 | yes |
| A-05 (random): exponential-shear effective Wi | 0.67 to 1.17 | 0.667 to 1.167 | UCM forward integration | yes |
| C-01 (random): strain at motor limit, Wi = 1 | ≈17 | 17.15 | γ̇ = 9.17×10³ s⁻¹ | yes |
| Methods Topic 1 (random): slowest-mode Wi at nominal 0.4 | ≈4.7 | 4.66 | 0.563 × 8.27 | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's text by `build_claims.py`: 25 exact, 2 as words only (A-02, D-03: symbols), 4 not found (B-02, B-03, C-01, F-02). The six were read against pages 1, 2, 5 and 6–7 and are verbatim. The quotation from the Fig. 7 caption in E-02 was also checked. None was mislocated.

## 4. Consistency

No difference between the scrutiny blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The caption marks clipped segments; in-range data after them stay near the same level | partly | verdict lowered to Unsupported; Critical kept (headline) | Fig. 4(d), in-range segments at ε ≈ 11.4–16 (Wi = 1) and 19–25 (Wi = 2/3): within a factor of 3 of the clipped level, so the data do not show the opposite of saturation; after overload they cannot establish it |
| A-01 | "Designed to match" is an intention, and the abstract states that a priori knowledge is needed | yes: the text goes on to read ∆σ/α as the viscosity for all materials and for this fluid | none; sensitivity to ηs added | — |
| A-02 | Eq. (7) is the material function defined for this waveform; Sec. II gives its limits | yes, the abstract's "all viscoelastic materials" exceeds them | none | — |
| A-07 | Sec. I limits coaxiality to common closures | yes, Topic I-2 | none | — |
| B-02 | The preceding sentences and caption say the MEOW response keeps growing | no | verdict lowered to Partially Supported; severity Major to Minor | Sec. II A, two sentences before the claim, and Fig. 2 caption: the limitation is stated; the consequence for Fig. 3 is judged in C-02 |
| B-03 | "Worst case" means the simplest closure was used (opening of Sec. II) | yes: a simplest closure does not bound the error for a given fluid (Fig. 4) | none | — |
| C-02 | The caption defines the criterion as the planar plateau strain | yes, re-simulated at Wi = 1 and 2 | answered with evidence | — |
| D-02 | Ref. 2's plateau is a brief bend at one rate in a preprint; the sentence speaks of "different Wi" | partly | confidence lowered to Medium; limit of ref. 2's plateau stated | — |
| D-03 | Data return within range after the clip and extend past ε = 25 | yes, D-03 block | none | — |
| D-04 | At Wi = 0.4 and 0.5 the gain exceeds two | yes: N1 is below the floor there | none | — |
| D-05 | Shear stress follows UCM closely | partly | answered: the deficit is mainly in N1, 3.5–5 times in viscosity | — |
| E-01 | Sec. V calls scission a hypothesis; imaging excludes ejection | yes | none | — |
| E-02 | The extrapolation is disclosed in Fig. 7 | yes: text and abstract use τ as measured | none | — |
| E-05 | Frames reach near the force limit and G'' barely changes | yes | none | — |
| E-07 | Sec. V says "approximately" the same Wi, set by commanded α | yes: "truly achieving" claims more | none | — |
| E-08 | Chirp 2 differs from chirp 1 | yes | none | — |
| F-01 | Figs. 3 and 4 show longer strain ranges | yes: that narrower statement is credited | none | — |

E-04 (Minor, outside the pass) was also re-judged: rate amplitude and time constant do change, so the wording is not contradicted; only γ(ε) is unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted, although the block said saturation was "not determined" | Unsupported | group_D, synthesis, claims.json | D-01 | yes; headline assessment now "not established" |
| 2 | Limitation stated by the paper rated Major and Contradicted | Partially Supported, Minor | group_B, synthesis (I-9, Sec. 4), claims.json | B-02 | yes |
| 3 | Ambiguous wording judged Contradicted | Partially Supported, Medium confidence | group_E, synthesis, claims.json | E-04 | yes |
| 4 | Ref. 2's plateau described without its limited extent | stated; confidence Medium | group_D, ref_2, synthesis, claims.json | D-02 | confidence only |
| 5 | αeff range from one reading | 1.6–3.8; second reading and ηs sensitivity added | group_A, synthesis | A-01 | no |
| 6 | CaBER and shear relaxation times compared without saying they differ in kind | said | synthesis | none | no |
| 7 | Source access, reference and quotation errors (Sec. 1) and missing source entries | fixed | citations.json, ref_13, synthesis | A-01, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-005 is corrected, not removed).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 to C-015 support no finding, verdict or severity; they are named only as background or as items not opened.
