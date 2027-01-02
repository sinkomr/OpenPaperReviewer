# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; sources checked against the copies opened in this run)

## 1. Sources

No source has the result error or could not open. One source used in F-01 had no entry and was added as C-007.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). All seven records match an identifier lookup (verify_citations.py). The quotations of C-001 to C-006 were found by text match in the copies read; C-007 was checked against the abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, C-01 | smallest implied width 0.0014 meV | 0.0014 meV | 2 x 2.1 meV^2 A^2 x 0.33 A^-2 eV^-1 (1 meV^2/eV = 0.001 meV) | yes |
| C-01 | largest implied width 0.5 meV | about 0.9 meV | 2 x 1.95e3 x 0.22e-3 (LM2, Gamma-Y, 297 K; chi digitised from Fig. 5c) | no, corrected |
| I-2 | Fig. 2c reaches about 0.003 meV | about 0.003 meV | read from the log axis | yes |
| I-4 | X-S rise 31-fold in g2, 2.6-fold in width | 31; 2.6 | 91/2.9; 31/(0.012/0.001) | yes |
| C-04 | widths 0.19 and 0.042 meV | same | 2 x 4.4e3 x 0.0215e-3; 2 x 1.1e3 x 0.019e-3 | yes |
| C-06, I-5 | 9 of 22 Gamma-Y pairs differ by more than 3-fold | 9 of 22 | TM1 1, LM2 1, LM3 2, TM2 2, TM3 2, TM4 1; one LM3 pair is marginal (3.4) | yes |
| C-07 | LM1 297/17 K = 7.6, 31, 107, 4.9, 3.1 | same within reading error | Fig. 4a | yes |
| I-7, E-03 | bulk crystal about 42 W/mK at 100 K | 42 (30 at 150 K, 18 at 300 K) | Xie et al. Fig. 2b, sample S3, current along a | yes; the citations note had named Fig. 1c |
| E-02 | electronic kappa about 1.3 W/mK | 1.33 | 2.44e-8 x 300 / 5.5e-6 | yes |
| E-02 | ratio about 4 | 4.05 | 0.77/0.19 | yes |

Axis match: Xie et al. apply heat current along the a axis. The paper's [100] curve is the lower one (10 W/mK at 297 K) and is the one compared with it.

## 3. Quotations

All 37 claim texts were matched by build_claims.py: 33 exact, 3 ignoring numbers and symbols, 1 not found (after the A-07 correction). A-07 had a hyphen the paper does not ("inter-band"), corrected. D-04 is verbatim but split in the text layer by the Fig. 3 caption. The location of C-05 ("Abstract of results") was corrected to Sec. I, p. 2.

## 4. Consistency

claims.json is rebuilt from the registry and blocks. Confidence of C-06 and C-08 lowered from High to Medium in the blocks, the synthesis appendix and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Fit errors are plotted and unreliable fits dropped; the rest is in the SI | yes: SI not supplied | none | — |
| A-04 | Eq. (4) is shorthand; units close with Fig. 3 | yes | none | — |
| A-05 | 45 meV comes from Ref. [19] | answered with evidence: [19] computes 14 meV and scales it | strengthened | — |
| A-06 | "Two of four" describes the DFT of Fig. 1b, where one pair survives | no | answered in block; verdict kept (the text presents it as what happens at the transition) | — |
| B-06 | At 17 K three-phonon widths are negligible; Ref. [35] shows electrons scatter phonons | yes | none | — |
| C-01, C-02, C-03 | The differences in g2 are far larger than fit errors | partly: no propagated errors are given | none | — |
| C-04 | Two of three X-S points are stronger at 17 K | yes | none | — |
| C-05 | All three S-Y points are higher at 297 K | yes | none | — |
| C-06 | "Comparatively" means relative to the zone boundary | no | answered with medians (2.7 against 4); confidence Medium | — |
| C-08 | The sentence concerns Gamma-X, where TM1 changes little | no | answered (cited panels c-g are Gamma-Y); confidence Medium | — |
| D-02 | The transition lies between the two temperatures and chi includes it | yes | reply noted in block; Critical kept: no narrower form of the attribution is isolated by the data | — |
| D-04, D-05 | Comparable widths and a changing chi imply the result | yes | none | — |
| D-06 | Coupling anisotropy implies anisotropic decoherence | yes: no electron quantity computed | none | — |
| D-07 | The matrix elements differ across a known transition | yes: the transition is an input | none | — |
| E-03 | The in-plane average of the calculation exceeds the TDTR data below 160 K | no | block and I-7 corrected; verdict kept because of the bulk crystal of [35] | — |
| E-04 | Extra scattering is needed and [35] names electrons | partly | added that the [35] crystal shows no overestimate along a | — |
| E-05 | A gap is qualitatively consistent with large widths | yes | none | — |

No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Largest implied width given as 0.5 meV | about 0.9 meV | group_C | C-01 | no |
| 2 | E-03 compared [100] alone and omitted that both directions average above the TDTR data | restated; bulk values at 150 K added | group_E, synthesis, 05 | E-03, E-04 | no |
| 3 | The computed 14 meV shift in [19] was not reported | added | group_A, synthesis, ref_19, citations | A-05 | no |
| 4 | Qin et al. background attributed only to surface disorder | surface roughness and instrumental broadening | group_B | B-06 | no |
| 5 | Preprint mentioned in F-01 had no citation entry | C-007 added | group_F, synthesis, citations | F-01 | no |
| 6 | Figure number for the bulk conductivity | Fig. 2b | citations | E-03 | no |
| 7 | Authors' replies on A-06, C-06, C-08, D-02 not addressed | added | group_A, C, D | A-06, C-06, C-08, D-02 | no (C-06, C-08 confidence) |
| 8 | Claim text and location slips | corrected | registry, group_A, group_C | A-07, C-05 | no |
| 9 | Bulk-crystal data bearing on E-01 and E-02 not stated | added | group_E, synthesis | E-01, E-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 was relied on at abstract level; five sources were read as arXiv versions.
