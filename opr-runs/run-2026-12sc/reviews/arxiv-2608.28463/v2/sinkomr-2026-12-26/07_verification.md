# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Ruggiero et al., preprint of ref. [17] | full_text | error | unsupported | Total loss 2e-5 to 5e-5 is its best resonator only (others exceed Qi 1000; the paper's Table III gives 50 to 1000e-6); two of its authors are authors of the reviewed paper, so "independent" was wrong. Statement corrected in B-01, B-14, synthesis and ref_17; status corrected. |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources).

C-009 (ref. [45]) was cited by D-07 without a table entry; it was opened as arXiv:2012.10761 and added. Records: seven identifiers matched by verify_citations.py; C-009 matched by the title and authors on the arXiv copy (journal reference not checked against Crossref); C-008 is a DataCite DOI, reported not found by the script and confirmed at https://zenodo.org/api/records/22964967 (same title; files Fig.zip and notebook).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1 | 208±19; 222; 13 % | 208.3±19.2; 221.9; 12.6 % | median and sd of 7 points; /0.939; /197 | yes |
| B-03, I-2 | -12±290 (±130 SEM) | -12±290 (±122 to 129) | -2/0.17; 49/0.17; (21 to 22)/0.17 | yes |
| B-03, I-2 | layer 1.7 to 2.4 times Ge missed | 1.6 to 2.4 | (-12+122)/199+1; (-12+290)/199+1 | corrected |
| B-14 | Table III [12] 100-575, 132-608 | 132-608, 224-575, 100-370 | read Table III | corrected |
| D-04, I-4 | 736±112; largest as-grown 488 | 736±111; 488 to 491 | (847+625)/2; half difference | yes |
| D-07 | ratios 1.1, 1.7, 1.35 | 1.10, 1.74, 1.35 | 14.5/13.2; 18.1/10.4; 18.1/13.4 | yes |
| E-01 | 1/A_QP ≤ 4α/π ≤ 1.27 | holds for hf << Δ0; up to 1.5 times more here | derivation and numerical integrals, below | qualified |
| E-01 | Tc 0.17, 0.21 K (α est.) | 0.17-0.18, 0.20-0.22 K | 53 and 58 mK, below | yes, range widened |
| E-01 | α = 1: 0.22-0.23, 0.26-0.27 K | 0.22-0.24, 0.26-0.27 K | same | yes |
| E-03 | 38 and 46 % | 37.7 and 46.4 % | 1-3.8/6.1; 1-3.0/5.6 | yes |
| B-01 (random) | 199.1, 197.0 | 199.1, 197.0 | (6.715, 6.660 - 1.499)/0.0262 | yes |
| D-05 (random) | p = 0.11 | 0.114 | U = 4, n = 4, 6; 2×12/210 | yes |
| D-09 (random) | 2.18, 42.7 | 2.17, 42.7 | 11.7/5.4; 734.5/17.2 | yes |
| D-12 (random) | about 1 dB | 0.8 dB | 20 log10(3000/3300) | yes |
| E-02 (random) | exp(-Δ0/kT) about 1e-7 | 8e-8 | exp(-1.764×0.54/0.058) | yes |

**E-01, derived independently.** A thin or thick film has Z = A(σ1 - iσ2)^g with -1 ≤ g < 0, so R/X ≤ σ1/σ2 at small σ1/σ2. The film's kinetic inductance holds a fraction α of the sensor's inductive energy, so 1/Q = αR/X. Mattis-Bardeen for hf << Δ and kT << Δ gives σ1/σ2 = (4/π) exp(-Δ0/kT) sinh(x) K0(x), x = hf/2kT. Hence the paper's 1/A_QP = |g|·4α/π ≤ 1.27.

*Challenges.* (i) hf/Δ0 is not small (0.4 to 1.2): the Mattis-Bardeen integrals were evaluated numerically at 55 mK; σ1/σ2 exceeds the approximate form by 1.14 to 1.47 times. The bound loosens to under 2, against 10. Solving for Tc with the integrals shifts it by at most 0.011 K. (ii) α from Fig. 5: shifts read as 10 % and 8.7 %, α = 1-(1-s)² = 0.19 and 0.17; α = 1 is given as the limit that needs no estimate. (iii) Background: free fits of prefactor and Tc to all five points, background varied from 0.90 to 1.02 of the paper's, give Tc 0.13-0.22 K (PtSiGe) and 0.17-0.21 K (Nb-PtSiGe), prefactors 0.06 to 1.0. (iv) Data: the plotted points were matched to the released temperature tables; other Nb-PtSiGe resonators give the same Tc to about 0.02 K. (v) Inhomogeneity with several gaps, or states that bring hf near 2Δ, would break a single-gap form, which is also the form the paper fits. The finding stands: Unsupported, Major.

## 3. Quotations

All 46 claim texts were matched by build_claims.py: 31 exact, 5 as words only, 10 not found. The unmatched and words-only texts of Major findings (B-03, D-04) and the others (A-02, B-02, B-08, B-09, B-13, C-01, C-04, D-09, E-03) were then compared letter by letter: all are present, the differences being symbols, hyphenation and page breaks. D-11 was located in Sec. III B-C; it is in Sec. III C (corrected). Source quotations C-001 to C-007 and C-009 were found in the saved source texts; C-008's is the Zenodo description.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; no verdict or severity differed from the synthesis table except those changed below, which were updated in both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The sentence says "at the present sensitivity". | yes: Sec. I and IV drop it | none | — |
| B-05 | Two methods agree within their uncertainties, and Sec. III A allows extra fabrication loss. | yes: one resonator, different surfaces; agreement can hide offsets | none | — |
| B-07 | Only says no large loss is "resolved", and Sec. III A says fabrication could add loss. | no | severity lowered Major to Minor | Sec. IV wording and Sec. III A, "could cause additional microwave losses": the sentence survives as a non-detection; only "confirming" is too strong. The comparison itself stays Major under B-05. |
| B-14 | "This" means only that avoiding a relaxed Ge layer costs no excess; a consistent comparison is left to future work. | partly | severity lowered Major to Minor; verdict kept | Sec. IV, "In the future, we can apply our technique to the other heterostructures noted here for a consistent comparison": no headline or design conclusion rests on the sentence. |
| D-04 | High-power loss also rose, and Fig. 4(a) shows one point. | yes: rise likely, size undetermined | none | — |
| D-07 | The coated film's absolute rise is tiny next to the bare film's. | no | answered in the block: bare film's high-power value is only about 10 % above its lossiest as-grown resonator | — |
| E-01 | A_QP is phenomenological and Tc an effective RF value; the conclusion that it lies below DC Tc holds. | partly | answered: a Mattis-Bardeen Tc cannot be read with a preset unphysical amplitude; the qualitative result is kept | — |
| E-02 | Only "consistent with", with other broadening allowed (Sec. III C); the deposit repeats the Nb-PtSiGe rise on other resonators. | no (review said one resonator per film) | claim of single resonators corrected; verdict and severity kept: the aging is still unstated and PtSiGe has one resonator | — |
| E-03 | App. E calls the transport values rough (10 months later, irregular piece); NbN calibrates the method. | no | severity lowered Major to Minor; confidence High to Medium | App. E ("resulting in potential systematic changes"; "irregular piece") and Sec. III D NbN check: the values stand as a few pH/sq and no other conclusion uses them; they need larger uncertainties. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [17] preprint's best resonator given as the stack's loss; study called independent | Spread stated, shared authors noted | group_B, ref_17, synthesis, citations | B-01, B-14 | no |
| 2 | "Single resonators were swept": Nb-PtSiGe sweeps of further resonators are in the deposit | One PtSiGe resonator; Nb-PtSiGe plotted one of several that agree | group_E, 05_methods, synthesis | E-01, E-02 | no |
| 3 | Prefactor bound stated without its hf << Δ0 condition | Condition and numerical correction added; Tc ranges widened; free fits added | group_E, 05_methods, synthesis | E-01 | no |
| 4 | Three excluded aged Nb-PtSiGe scans not mentioned | Noted with the README's reason | group_D, synthesis | D-07 | no |
| 5 | Layer bound "1.7" | 1.6 | synthesis | B-03 | no |
| 6 | Table III ranges for [12] | Corrected | group_B | B-14 | no |
| 7 | [45] used without a table entry and as unverified | Opened and added (C-009) | group_D, citations, synthesis | D-07 | no |
| 8 | D-11 location | Sec. III C | group_D, registry | D-11 | no |
| 9 | Severities (defence pass) | B-07, B-14, E-03 to Minor; I-5 removed from main problems; I-1, I-2 retitled | groups B and E, synthesis, claims | B-07, B-14, E-03 | no (severity only) |
| 10 | "four to nine resonators" | "three to nine" | 05_methods, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint versions were read for C-001, C-003 to C-007 and C-009, not the published versions.
