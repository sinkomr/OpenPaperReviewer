# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No entry had result error or could not open.

Valid: C-001 to C-013 (13 sources). All 13 records match (`verify_citations.py`; the DOI entries also against OpenAlex for venue, volume and page). Quotations for abstract-level entries were found in the OpenAlex abstracts. The preprints read for C-001, C-002, C-009 and C-010 were re-searched in the copies from Phase 4.

Limits of those results: C-001, C-002 and C-009 were read as preprints, not as published. C-003 to C-008 and C-011 to C-013 are abstract only. C-005, C-007 and C-013 are confirmed only for the narrow statement in their notes. Phase 1 and section 6 also make record-level remarks about the paper's references (for example the correction to its ref. [15]) that have no citation entry; no finding rests on them and they were not re-checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-2 static rotation | A = 0.023, 5.8 mrad | 0.022-0.024, 5.6-6.0 mrad | rotation = (R_perp - R_par)/(4R) from Fresnel at 45°; 0.059 mV / 2.647 mV | yes |
| B-04: "84% of P squared remains" | 84% | not valid as stated | ignored that the pump changes only about 31 nm; layer factor x²/(1+x²), x = 4πnδ/λ = 1.15 at 800 nm, gives 0.57 (checked by a transfer-matrix calculation), 0.84 at 400 nm | no |
| Fig. 3b at 0.30 mJ/cm2 | -3.2 mrad | -3.0 to -3.2 mrad | (0.010-0.011 - 0.023)/4 | yes |
| Fig. 2b largest change, five delays | 0.88-0.98 mrad | same | points minus vertical offsets of 0.31 mrad | yes |
| Fig. 2b minima | 0.50, 0.46, 0.42, 0.42, 0.40 | 0.50, 0.47, 0.42, 0.41, 0.40 | three-point parabola on enlarged crop | yes |
| Fig. 3d minimum, depth | 0.62; 10% | 0.62; 9.7% | parabola on 0.5, 0.6, 0.7; 0.18/1.86 | yes |
| Fig. 3c anisotropy, 0.05 and 0.58 | 2.1%; 0.5-0.6% | 2.1%; 0.48-0.56% | cos 2θ fit, radius scale 0.9 to 1 | yes |
| Fig. 4 drawn fit curve | 0.68, 0.82, 0.25 + 0.93 ps | same | refit of the digitized curve (rms 0.017, 0.004, 0.004) | yes |
| C-05 | 0.012 at 0.30 | 0.0114-0.012 | A(n²-1)/4, n = 2.36 assumed | yes |
| D-01, D-05 | 52 K, 9 K; 1.0 and 6 mJ/cm2 | same | recalled inputs as stated | yes |
| D-04 | 250 | 250 | 5e-3 / 2e-5 | yes |

## 3. Quotations

Claim texts were matched against the plain text of the paper by `build_claims.py` (40 claims: 33 exact, 2 as words only, 5 not found). Not matched: B-05, B-07, D-07, E-02, E-05; matched as words only: E-03, F-02. The two Major ones (E-05, F-02) were checked by hand against the two-column layout text and are verbatim; B-05, D-07 and E-02 were also seen there. B-07 (Minor) opens in the paper with words split by the Fig. 3 caption.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 | The transition is only proposed (p. 3) and theory predicts it | partly | none; answered with evidence | — (the abstract asserts evidence without the hedge) |
| B-04 | The static rotation is a bulk value and the signal comes only from the pumped layer; Fig. 3d falls by 90% | no | verdict Contradicted to Unsupported; severity stays Critical (a headline claim that does not stand) | p. 3 (31 nm pump depth, differential detection) and Fig. 3d answer the contradiction, not the lack of support: the size mismatch with Fig. 2b remains |
| C-09 | Residual anisotropy in Fig. 3c comes from unexcited crystal | no | verdict Contradicted to Unsupported; severity stays Critical | Figs. 3c, 3d and p. 3: a large reduction is shown; near-vanishing polarization is not |
| A-04 | Notes 1-3 derive it | yes | none | — |
| C-02 | The attribution is a caption aside on which nothing rests | no | severity Major to Minor | p. 3: the readout rests on the statement judged in A-04, not on this caption |
| C-06 | The lowest Δn point, 0.6, lies within 0.56 ± 0.04 | no | text and confidence (High to Medium) amended; severity stays Major by the headline rule | — |
| D-10 | The paper says only "plausible" and lists alternatives (p. 5) | partly | wording amended; severity stays Major by the headline rule, since it depends on A-04 | — |
| B-02 | A threshold need not be the minimum | partly | none | — (no definition is given) |
| C-07 | Both are sub-mJ valleys; fluence calibration may differ | yes | none | — |
| C-05, C-08 | Note 3 gives the fit; a layer model explains the residue | partly | text amended | — |
| E-04, E-05, F-02 | The order of magnitude holds | yes | none | — |
| F-01 | Ref. [26] is a film and does not image the potential surface | yes | wording added | — (preprint of [26] reports sub-ps non-thermal polarization change from bond softening) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Static rotation compared with the pump-induced change without allowing for the thin pumped layer | Redone with the layer factor; "84% remains" dropped | group_B, group_C, 05_methods, 06_synthesis | B-04, C-09, C-08 | yes: B-04, C-09 |
| 2 | C-02 severity not matching the rubric's test | Major to Minor | group_C, 06_synthesis | C-02 | no |
| 3 | Quotations for two sources identified the subject only | Replaced by sentences carrying the stated point; notes narrowed | citations.json | A-03, D-07 | no |

A stray fragment of a neighbouring panel was also blanked in the review's figure.

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those in the citations table. Not verified: the recalled values n = 2.36, surface reflectivity 0.25 and heat capacity 2.6 J/cm3 K (used in estimates), the probe wavelength assumed for the layer factor, Supplementary Notes 1-6, and the published versions of sources read as preprints.
