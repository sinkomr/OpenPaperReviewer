# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-013 (13 sources). The record lookup (`verify_citations.py`) matched all 13; the C-011 title, which the record gives with markup, was compared by hand. C-001, C-002, C-003, C-005, C-007, C-008 and C-013 quotations were found in the preprint texts; C-004 and C-006 abstracts were re-read through OpenAlex.

Access correction, not a source error: Phase 4 recorded no open copy for refs. 36, 37 and 38 (C-010, C-011, C-012), but OpenAlex lists arXiv copies (1007.5399v1, 1911.02144v2, 1608.07851v2). They were downloaded and checked; access is now full text, and the C-010 quotation is taken from the preprint's wording.

Use correction: ref. 35 (C-009) was judged "Does not support" from an abstract that does not settle it; now "Could not access".

## 2. Numbers

Fig. 3 tick positions were re-extracted from the vector line objects of page 6 of the PDF (scale from the -0.5 and +0.5 axis ticks, 57.39 pt/eV), not from the image.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 00 tick table, k1–k11 | table | same within 0.01 eV | vector tick positions | yes |
| C-01, k10 and k11 shift | 90 and 50 meV | 93 and 55 meV | -0.195 to -0.288; -0.268 to -0.323 | yes |
| C-04, reference separation and detuning at k3 | 0.477 eV, +0.06 eV | 0.477, 0.062 | 0.247 + 0.230; minus 0.415 | yes |
| C-04, implied gap | 145 meV (139) | 145 (139) | sqrt(158² − 62²); sqrt(158² − 75²) | yes |
| C-05, reference separation and detuning at k9 | 0.29 eV, −0.125 eV | 0.290, −0.125 | 0.158 + 0.132; minus 0.415 | yes |
| C-05, implied gap | 181; 160 from ticks | 181; 165 | sqrt(220² − 125²); tick separation 0.207, sqrt(207² − 125²) | tick figures corrected |
| C-05, k8 separation and detuning | 0.21, 0.23 eV | 0.214, 0.231 | 0.281 − 0.067; 0.415 − 0.184 | yes |
| C-06, pump duration | 93 fs | 92.9 | sqrt(114² − 66²), Gaussian pulses | yes |
| C-06, scaled graphene gap | 320 to 380 meV | 320, 384 | 241 × sqrt(5.2/4.1) × (490/415) = 320; × sqrt(135/93) = 386. Uses Δ = evE/ω and E ∝ sqrt(F/τ) | yes, conditional on equal geometry and surface transmission |
| C-10, gap at ±67 fs and envelope | 60–66 %; 0.38, 0.62 | 60, 66 %; 0.38, 0.62 | 95/158, 105/158; exp(−4 ln2 (67/114)²) | yes |
| E-03, coherent time | 4 fs | 4.4 fs | 0.658 eV fs / 0.15 eV | yes |
| A-03, resonance energies | ±0.21 eV | 0.21 | 415/2 meV | yes |
| D-03, separation of gap centres | 0.42 eV | 0.42 | 0.22 − (−0.20) | yes |

## 3. Quotations

All 35 claim texts were matched by `build_claims.py` against the paper's text: 32 exact, 1 (C-05) as words only, 2 (B-03, C-04) not found by the script. The three were checked by hand and are verbatim; the misses come from hyphenation and symbols.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the changes below. No claim differs between block, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | "Scattering" means the relaxation that removes population, which P1 shows to be slow | yes, I-2: population decay is not scattering onset or dephasing | none | — |
| C-05 | 220 meV is a secondary value; no conclusion uses it, and the gap's existence rests on k3 and Fig. 4 | partly | severity lowered (Major to Minor); verdict unchanged | Abstract and Conclusions (p. 7) state no gap size; Fig. 3(e),(f) and Fig. 4(l) use k3 only, so the existence and timing of the gap do not depend on the k9 value |
| C-06 | "Overall similar ... at similar pump fluence" is an order-of-magnitude remark; photon energy, fluence and material differ | partly | severity lowered (Major to Minor); verdict unchanged | Results p. 6 words it loosely, and the Conclusions (p. 7) draw nothing from it; the scaling also depends on unstated geometry and transmission |
| D-01 | The claim is limited to the time domain, the sidebands are labelled Floquet-Volkov (Fig. 2), and the split peaks one photon apart support the gap | yes, D-01 and I-3: timing does not single out a Floquet–Bloch origin | none; a judgement experts may weigh differently | — |
| E-01 | Probing near H is stated, and the outlook names other kz as open | yes, I-1: the abstract and Conclusions still claim persistence despite interlayer coupling, so the stated limitation is ignored there | none | — |
| E-03 | The cited scattering times come from other excitation conditions; the gap is seen, so it forms despite scattering | yes, E-03: the sentence says it is detected before scattering sets in, which no measurement here shows | none; confidence stays Medium | — |
| E-05 | "Platform" is prospective; no realized phase is claimed | no | verdict lowered (Partially Supported to Supported) | Introduction p. 2 ("a promising platform") and Conclusions p. 7 ("opens opportunities", phases posed as open questions); the demonstrated resonant gap (Fig. 3e,f) is the coherent manipulation the platform statement rests on |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 severity too high for a value no conclusion rests on | Major to Minor; moved out of main problems | 03 group C, 06, claims.json | C-05 | severity only |
| 2 | C-06 severity too high | Major to Minor; scaling stated as conditional; moved to minor points | 03 group C, 06, ref_33, claims.json | C-06 | severity only |
| 3 | E-05 judged more strictly than the paper's own framing of "platform" warrants | Supported; former I-5 removed, other findings renumbered | 03 group E, 05, 06, claims.json | E-05 | yes |
| 4 | C-05 tick-based separation 0.20 eV and gap 160 meV | 0.21 eV and 165 meV; conduction-band separation at k9 (0.12 eV) added | 03 group C | C-05 | no |
| 5 | C-01 did not say that the k10 resonance is extrapolated | Stated | 03 group C | C-01 | no |
| 6 | Open copies of refs. 36–38 missed | Read; access, notes and limits updated | ref_36–38, citations.json, 06, 03 group E | E-08 | no |
| 7 | Ref. 35 "Does not support" from an inconclusive abstract | "Could not access"; wording narrowed | ref_35, 03 group E, 06 | E-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-006 and C-009 were read as abstracts only.
