# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources cited in phases 1 to 6 were collected. One was missing from the citations table (ref. [5] of the paper, whose record the review reports); it was added as C-006. No entry ended as an error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-006 (6 sources). Records looked up with `verify_citations.py`: 6 matches. C-006 carries a publisher correction, which the review states. The C-001 to C-005 quotations were found in the opened files (ignoring line breaks and symbols). The C-004 quotation had been about earlier optics work and did not support its use; it was replaced by a figure-caption quotation, and the entry now says the support is graphical. Ref. [17] Fig. 3 was re-inspected as an image: the low-energy resonance at 300 K is higher (about 20%) and lower in incident energy than at 30 K, as the review states.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 1, optics | ε2 ≈ 30; δ 21–28 nm; R 0.56–0.60 | 30.0; 20.6–28.1 nm; 0.555–0.60 | σ1/(ε0ω); N = √(ε1+iε2) | yes |
| Topic 1, temperatures | 1100 K, 440 K, >2000 K | 1090, 440, >2500 K | u = F(1−R)/δ; Debye enthalpy | yes |
| Topic 1, lowest case | several hundred K | about 250 K final at R = 0.8 | Fresnel at 20° to surface | no: corrected to about 200 K rise |
| Topic 1, diffusion | 16 nm in 50 ps | 15.8 nm | √(Dt) | yes |
| Topic 3, sensitivity table | as tabulated | same | `mom.py` rerun | yes |
| C-01 | 30%, 24% | 30%, 23.8% | (151−116)/116; (375−303)/303 | yes |
| C-04, C-07 | 0.31 | 0.31, 0.31 | (127−116)/35; (325−303)/72 | yes |
| A-05 | q∥ = 0.21 Å⁻¹ | 0.214 | 0.359 × (cos20° − cos70°) | yes |
| C-09 | offset about 2 eV | 1.5–1.8 eV | 707.6 − 706.1; 709.7 − 707.9 | no: corrected |
| B-02, B-05 | M extremum 0.45 ps, P 0.1 ps | about 0.4 ps; 0.1–0.2 ps | Fig. 1d,e at 600 dpi | approximately: corrected |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 32 exact, 1 as words only (D-02, checked), 4 not found by the script (A-03, C-09, D-06, D-09). Those four and D-02 match in full once line-break hyphens and symbols are ignored. Outside quotations: see section 1.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated to the same verdicts, severities and confidences. No other differences found by the final check.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | Particle-hole excitations in a correlated system necessarily involve many-body reconfiguration; the framework is called qualitative | partly | answered in the block and I-1; verdict kept. The premise is general and the abstract says the observations require the picture | — |
| A-01 | "Typically" allows exceptions; NiO's energy-gain peak recovers within 5 ps and its slow part may be thermal | no | verdict lowered, Contradicted to Unsupported; confidence High to Medium; severity Major kept | p. 4 allows longer-time lattice effects after the weakening; one long-lived case [27] does not disprove a generalization. The claim is still unshown |
| B-02 | Gain and loss are of similar size; [17] identifies pre-edge as localized and main peak as continuum | yes | none | — |
| B-04 | The text says only "suggests" | no | verdict raised from Unsupported to Partially Supported (as B-02); severity Major kept | p. 2, "which suggests": compatibility holds, identification of the states does not |
| B-07 | "Metastable" is used for the observed long-lived response | partly | verdict changed from Unsupported to Partially Supported, matching its own stated narrower reading; severity Major kept | p. 2, plateau of Fig. 1d,e: persistence holds |
| C-04 | M1 and M2 are both molecular-orbital excitations and fill most of both windows; the long-delay difference peaks at them | no | verdict lowered to Supported; severity Major removed | p. 3 and Fig. 2(c), Fig. 3(a),(c),(e): the excess sits at M1 and M2 while gain and high-loss sides nearly recover, so persistence of these intensities holds as written; cause is judged under B-07 and D-02 |
| C-05 | "Discernible" is a non-detection; a shift of the equilibrium M2 size would show | partly | answered in the block; Major kept: the paper does not give the bound on peak positions, only on moments. Experts might weigh this differently | — |
| D-01 | "Reduction or broadening" is literally true ([17] on M1 and M2) | no | answered in the block; kept, because p. 4 uses it to call an intensity rise unexpected; confidence High to Medium | — |
| D-02 | An increase with no shift is opposite to the cited expectations | yes | none | — |
| D-03 | The argument on p. 4 is offered as a general principle | yes | none | — |
| D-05 | The argument is given in the text, with details in the supplement | yes | none (supplement not supplied) | — |
| D-07 | The sentence says "favoring"; phonons are far too small | partly | verdict changed from Unsupported to Partially Supported; severity Major kept | p. 5: the size of the gain shows a transient electronic excitation |
| D-11 | Restates D-04 in weaker words | yes | none | — |

Non-Major verdicts changed while checking consistency: C-09 to Supported (p. 4 claims only "qualitative" consistency; M1 and M2 fall within or near the momentum range of [17] Fig. 2D, so the earlier statement that M1 differs by 0.1 eV was unfair); C-08 to Partially Supported (p. 4 "additional components such as phonons": the presence of extra components holds).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted verdict rested on one counter-case to "typically" | Unsupported, reasoning rewritten | group_A, synthesis, ref_27 | A-01 | yes |
| 2 | C-04 verdict inconsistent with C-01 and Fig. 2(c) | Supported; I-3 rewritten around C-05 only | group_C, synthesis, methods, ref_17 | C-04 | yes |
| 3 | Verdicts stricter than the block's own narrower reading | Partially Supported | group_B, group_D, synthesis | B-04, B-07, D-07 | yes |
| 4 | M1 compared with [17] at a different momentum; offset overstated | momentum dependence stated; 1.5–2 eV | group_C, synthesis, methods, ref_17 | C-09 | yes |
| 5 | C-08 ignored the part of the claim that holds | Partially Supported | group_C, synthesis | C-08 | yes |
| 6 | Heating lower bound ignored pump polarization | range added; about 200 K rise | methods, synthesis, group_B | B-07 | no |
| 7 | Homes quotation did not support its use | replaced; note added | citations, ref_25 | A-06 | no |
| 8 | Ref. [5] record not in the citations table | C-006 added | citations, synthesis | — | no |
| 9 | Timing values of Fig. 1d,e slightly off | corrected | group_B | B-02, B-05 | no |
| 10 | Authors' replies missing for C-05, D-01, D-04 | added | group_C, group_D, synthesis | — | no |

Final sweep: no source is marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources. The thermodynamic constants in Topic 1 are recalled textbook-type values, labelled there as such; the journal forms of [1] and [30] were not confirmed and nothing rests on them.
