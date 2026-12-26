# Verification log

Done in a fresh context: yes
Web access: yes (the publisher site of one source, C-009, was not reachable; its abstract was read from the Crossref record)

## 1. Sources

No source was in error or could not be opened at all. `verify_citations.py` reported 11 matches of 11 and no correction or retraction.

Valid: C-001 to C-007, C-009, C-010, C-011 (10 sources). Unverified: C-008 (record only).

How they were checked: the supporting quotations of C-001 to C-007, C-010 and C-011 were matched mechanically against the source text (C-001, C-002 and C-005 downloaded again in this phase; the others from the text files saved in the work folder). C-001, C-002 and C-005 were also read at the passages that bear on E-01, and C-004's Eq. (10) and C-011's film thickness were checked. C-009 had no quotation from Phase 4; its abstract was read and a quotation recorded. The title in C-010 is the one on the version read (v2); the arXiv record gives "Magnetic penetration depth of Aluminum thin films".

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, amplitude over 10 µm | about 0.002 | 0.0019 | exp(-10/1.6) = exp(-6.25) | yes |
| C-11, T_c of the induced gap | about 0.66 K | 0.658 K | 100 µeV / (1.764 × 86.17 µeV/K) | yes |
| D-01, junction conductance | about 5.0 (2e²/h) | 5.00 | star network: g_LL + |g_LR| = 3.35 + 1.65 | yes |
| D-01, gap-line slope | about 2 | 2.0 | x = 1.65/5.0 = 0.33; (1-x)/x | yes |
| B-02, D-01, common resistance | about 2.6 kΩ | 2.5 kΩ | g_c = 5.0²/1.65 - 2×5.0 = 5.15 (2e²/h); 1/(5.15 × 77.48 µS) = 2.51 kΩ | no, corrected |
| C-09, Chandrasekhar-Clogston field | above 1 T | 1.2 to 2.2 T | Δ/(√2 µ_B) for Δ = 100 to 180 µeV | yes |

Figure readings behind E-01 (Fig. S4b, S4c, cropped at 300 dpi): g_RL has negative bands near V_a = +0.11 and -0.09 mV of roughly -0.1 (2e²/h), and g_LR shows no negative colour. Behind C-11: Fig. 3b dips close near 1.1 K, and the Fig. S3b trace at 610 mK is essentially flat.

## 3. Quotations

`build_claims.py --paper` over the 33 claim texts: 32 exact, 1 (E-04) matched as words only, 0 not found. E-04 was checked by hand against p.5 ("≈ 1.6 µm"): correct. The new claim C-11 is exact.

## 4. Consistency

No difference between scrutiny blocks and synthesis table was found before the changes below. `claims.json` was built from the registry and the blocks after them.

## 5. Defence pass

Findings rated Major before this phase. A headline claim that is Partially Supported must be Major under the rubric, so lowering one means judging it Supported as written.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | "Pristine" means never exposed to air; [28] reports atomically sharp epitaxial interfaces with this kind of interlayer; Fig. S2 shows the layered Pt+TI interface | no ([28] had not been read) | verdict lowered to Supported (Major → none); severity gone | p.2, in-situ sentence and its citation of [28]; Fig. S2. The claim is about how the junctions were made and their interfaces, which these support; a soft gap is a separate matter the conclusion (p.6) acknowledges |
| B-03 | The abstract says only that negative nonlocal conductance is observed under anti-symmetric bias, and p.5 names g_RL | no | verdict lowered to Supported | p.5 "In gRL, two pronounced NNLC patches also appear near the anti-symmetric bias configuration"; Fig. 4c; Fig. S4c. The statement is existential; one element showing it is enough. The missing exchange of electronics is an optional control |
| C-02 | The paper calls the agreement qualitative, names deviations and says the negative regions are not modelled | partly | verdict lowered to Supported | p.3 "good qualitative agreement"; p.4 "Remaining deviations"; p.5 "This feature is not captured by our transport model". The conclusion's sentence refers to the features from BTK transport and heating and treats the negative regions separately. Missing parameters stay under C-01 (Minor) |
| C-03 | Switching heating off isolates the electrical features; varying cross-terms shows the thermal ones | partly | verdict lowered to Supported | Fig. S7b,c (p.14); Fig. S6; Fig. 3a. The abstract claims a separation by experiment plus model, not numbers |
| C-04 | The quoted sentence associates the ellipses with Joule heating at the electrodes; closed contours that shrink with bath temperature support that | no | verdict lowered to Supported; the "local gap" statement split off as C-11 (Partially Supported, Minor) | p.4; Figs. 1, 3a,b. The objection was to which gap closes, which the quoted sentence does not assert. The ellipses-from-heating conclusion stands either way |
| C-05 | The abstract claims the role was identified by experiment plus model; the model shows cross-terms are needed for closed contours | partly | verdict lowered to Supported | p.4 "In the absence of cross-heating"; Figs. 3a, S6. The fitted ratio is not part of the claim |
| E-01 | The wording is "signatures consistent with", the text says "could", and self-gating is flagged (p.5) | yes | none (Major kept) | — the abstract carries neither caveat, and CAR across 10 µm is a tier-3 statement with no test |
| E-05 | Dependence of the sign on both biases implies self-gating in the framework of [31]; the conclusion speaks of possible mechanisms | no | verdict raised from Unsupported to Partially Supported; severity lowered Major → Minor | p.5 (voltage division and heating absent near zero nonlocal conductance); p.6 "discuss possible microscopic mechanisms". The headline statement of the mechanism is E-01; a caveat on this sentence leaves the conclusions standing |
| F-01 | p.4 says the data are consistent with robust induced correlations; gap features appear at both ends | yes | none (Major kept) | — nothing probes the ribbon between the ends |
| F-02 | A working device was made by a wafer-scale stencil process also used in [25]; the parasitic junction is disclosed | yes | none (Major kept) | — the intended grounded-superconductor geometry is not realized in the one device shown, and the abstract does not say so |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 judged without reading [28] | Abstract read; block, reference file, C-009 updated | group_A, ref_28, 05, 06, citations | A-02 | yes |
| 2 | B-03, C-02, C-03, C-05 faulted for things the claims do not assert or the paper states | Verdicts and strongest readings revised; 06 issues rewritten | group_B, group_C, 05, 06 | B-03, C-02, C-03, C-05 | yes |
| 3 | C-04 judged on a sentence other than the one quoted | New claim C-11 carries the gap objection | 02, group_C, 05, 06 | C-04, C-11 | yes |
| 4 | E-05 rated above what it affects | Verdict and severity revised | group_E, 06 | E-05 | yes |
| 5 | Common resistance 2.6 kΩ | 2.5 kΩ | group_B, group_D, 06 | B-02, D-01 | no |
| 6 | `figures/s4_nonlocal.png` cut off axis labels and included part of Fig. S5 | Re-cropped from the PDF at 300 dpi; caption updated | figures, 06 | E-01 | no |

Final sweep: after corrections, no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Blonder, Tinkham and Klapwijk 1982), record only; it is named as the basis of the paper's model in C-01, and no finding rests on it.
