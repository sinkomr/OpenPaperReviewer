# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No entry has the result error or could not open.

Valid: C-001 to C-008 (8 sources). C-001, C-003, C-004, C-005 and C-006 quotations were matched mechanically against the downloaded arXiv PDFs; C-002 and C-007 against the OpenAlex abstracts; C-008 was read in the arXiv PDF. Records: all DOI and arXiv records matched on the lookup; a repeat lookup of C-002 was rate-limited (HTTP 429) after an earlier match.

C-008 (the paper's ref. [21]) was added in this phase as the main basis for E-03. The open repository copy of ref. [28] was refused by the network proxy, so C-002 stays at abstract level. Ref. [36] (thesis) was not opened; no review statement rests on it, so it has no table entry and is listed in the limits.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 2, C-06, I-1 | b/k 1.00 to 0.07 with θ = 3.6 K in tanh[µs µB H/kB(T − θ)] | formula undefined at 1.8 K (T < θ); replaced | self-consistent m = tanh[(µs µB H/kB + θm)/T], θ = 5.25 K from M(10 K, 7 T) = 1.45; least-squares intercept over 9–14 T: 1.00, 0.99, 0.95, 0.91, 0.80, 0.68, 0.44, 0.27, 0.14, 0.09 | no, corrected; conclusion unchanged |
| Fig. 2e readings at 7 T | 1.71, 1.45, 0.9, 0.6 µB | same within ±0.05 | read from a render of p.5; data stop at 7 T | yes; the 7 T limit is now stated |
| Fig. S5 | ≈0 at EF; peak ≈165 at about 2.3 eV; ±30 to −165 | same | read from a render of p.14 (the peak is negative) | yes |
| C-04 | σ at saturation 415–430 | 415 | 1.35e-6 / (57e-6)² Ω⁻¹cm⁻¹ | yes |
| C-07 | σxx span about 9%; change about 45 | 9.3%; 46 | (1.77 − 1.62)/1.62; × 500 | yes |
| C-11 | 1.62° | 1.62° | atan(500/17700) | yes |
| D-02 | TK ≃ 0.2t of order 2000 K | 2300 K | 0.2 eV / kB | yes |
| D-04, I-12 | 0.01 eV = µB × 170 T | 173 T | 0.01 eV / 5.788e-5 eV/T | yes |

## 3. Quotations

All 34 claim texts were matched against the column-ordered text: 27 exact, 1 as words only (B-07), 6 not found (B-04, B-09, C-04, C-05, D-01, D-02). The six, and B-07, differ only by line-break hyphens or symbols and were checked by hand against the text. Page locations were checked against a page-by-page extraction: C-12 is on p.6 (was p.7) and D-04 on p.7 (was p.8).

## 4. Consistency

Before the changes below, no verdict, severity or confidence differed between blocks, synthesis table and `claims.json`. `claims.json` was rebuilt from the blocks after the changes. The extraction listed a headline claim "E-04" that is not in the registry; the note was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The cited study finds P43 in a flux-grown crystal, and these are flux-grown | yes: only some crystals, none of these examined | none | — |
| A-02 | The kink lies in the 100–300 K window from neutron data | yes | none | — |
| A-04 | Symmetry shows P43 adds Kramers–Weyl crossings that I41md lacks | partly | verdict and severity lowered (Partially Supported, Major) | Results p.4 and SM Sec. VI: the theoretical role of chirality stands; no observed effect is tied to it |
| B-07 | Offered only as an estimate | yes: the abstract and C-06 rely on it | none | — |
| B-08 | No log upturn is expected when TN and TK are comparable | yes | none | — |
| B-09 | γ exceeds LaGaGe and entropy is reduced; the body says moderate correlation | partly | verdict and severity lowered (Partially Supported, Major; confidence Medium) | Results p.2–3: the narrower "moderately correlated" statement survives |
| C-03 | The analysis uses the high-field polarised regime | yes: linearity at 100 K does not test 1.8 K | none | — |
| C-06 | The spin-polarised state is reached at 0.3 T, so the 9–14 T fit is in saturation | yes: true only at low T (Fig. 2e) | none; estimate corrected | — |
| C-07 | Scaling and the good-metal regime favour intrinsic | yes: side jump shares both | none | — |
| C-08 | The body discusses scalar chirality and only favours Kondo | yes | verdict changed to Unsupported (no data or source is inconsistent with the claim; it is untested); severity stays Critical | — (the body's caveat p.6–7 does not reach the abstract) |
| C-09 | SM Sec. V allows a shifted Fermi level and missing 4f states | yes | verdict changed to Unsupported (a calculation that cannot show the effect does not contradict it) | — |
| C-10 | The shortfall motivates 4f bands | yes | none | — |
| D-02 | Stated as a model result; the text says "candidate" | yes: not shown for the material | none | — |
| D-04 | Exchange amplifies the Zeeman scale | yes | none | — |
| E-01 | The Discussion says only "likely to host" | partly: the abstract says "evidence", and the offered evidence fails | none | — |
| E-02 | Ref. [28] has no band probe either, so it is no realisation | no | verdict changed to Unsupported; severity stays Critical | — |
| E-03 | No material with demonstrated topology is known | yes: the sentence asks only for chirality, non-symmorphic symmetry and Kondo correlations | none; basis strengthened with C-008 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Magnetisation model undefined below θ; 7 T limit of the M data not stated | self-consistent mean-field model, new numbers | 05, group_C, 06 | C-06 | no |
| 2 | A-04 rated as if no narrower form stood | Partially Supported, Major | group_A, 06, claims.json | A-04 | yes |
| 3 | B-09 rated as if no narrower form stood | Partially Supported, Major | group_B, 06, claims.json | B-09 | yes |
| 4 | Contradicted used for untested statements | Unsupported | group_C, group_E, 06, ref_28, ref_37, claims.json | C-08, C-09, E-02 | yes |
| 5 | E-03 rested on an abstract and on a recalled space-group property | basis now the paper's ref. [21] (C-008) | group_E, registry, citations.json, ref_21, ref_28, 06 | E-03 | no |
| 6 | Wrong page numbers | p.6 and p.7 | registry, group_C, group_D, claims.json | C-12, D-04 | no |
| 7 | Stray headline id in the extraction | removed | 00 | none | no |
| 8 | Synthesis issues renumbered (I-1 to I-12) and section 8 item list | follows from 2–5 | 06 | — | — |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-004, C-005 and C-007 were read at abstract level (C-005 also its introduction).
